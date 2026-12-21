"""Kontrollen som körs på varje PR (.github/workflows/check.yml).

Kör samma sak lokalt innan du pushar:

    python3 scripts/kontroll.py            # allt
    python3 scripts/kontroll.py --snabb    # allt utom webbläsarprovet

Delarna:
  1. mkdocs build --strict: döda interna länkar och ankare är fel (se validation i mkdocs.yml).
  2. Genererade filer är aktuella: llms.txt, llms-full.txt och diagrammen.
  3. Länkar till repots råfiler (raw.githubusercontent.com, github.com/.../blob/main) pekar på filer som finns.
  4. Inga tankstreck i docs/, setup/ och begrepp/, inte heller i rubriker (CLAUDE.md, Skrivregler),
     och varje sida i docs/ har ett granskningsdatum i front matter: `granskad: ÅÅÅÅ-MM-DD`.
     Är det äldre än 90 dagar blir det en varning.
  5. Inga skyddade ord i repots filer eller i grenens commit-meddelanden. Listan är privat och
     står aldrig här: den läses från miljövariabeln SKYDDADE_ORD (hemligheten med samma namn på
     GitHub) eller från ../second-brain/rules/protected-words.md. Kontrollen visar fil och rad,
     aldrig ordet, eftersom loggarna är publika. Saknas listan blir det en varning.
  6. Startsidans prompter är ordagrant samma som på exempelsidorna, i Kom igång och i setup-session.md.
  7. Webbläsarprov på dator och mobil (scripts/kontroll_layout.cjs): ingen sida scrollar i sidled
     och ingen text sticker ut ur sin ruta, även i diagrammen.
"""
import datetime
import html
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERATORER = ["build_diagrams.py", "build_system.py", "build_stegen.py",
               "build_hela.py", "build_varv.py", "build_llms.py"]
TEXTMAPPAR = ["docs", "setup", "begrepp"]

fel = []


def rubrik(text):
    print(f"\n== {text}", flush=True)


def kor(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, **kw)


def textfiler():
    for mapp in TEXTMAPPAR:
        for dirpath, _, filer in os.walk(os.path.join(ROOT, mapp)):
            for f in sorted(filer):
                if f.endswith(".md"):
                    yield os.path.join(dirpath, f)


def bygg(site):
    rubrik("1. mkdocs build --strict")
    env = dict(os.environ, NO_MKDOCS_2_WARNING="1")
    r = kor(["mkdocs", "build", "--strict", "-d", site], env=env)
    rader = [l for l in (r.stdout + r.stderr).splitlines() if re.match(r"^(WARNING|ERROR)", l)]
    for l in rader:
        print("  " + l)
    if r.returncode != 0:
        if not rader:
            print(r.stdout + r.stderr)
        fel.append("mkdocs build --strict misslyckades (se raderna ovan)")
    else:
        print("  ok")


def lage():
    """Ändrade och nya filer med en kontrollsumma av innehållet."""
    import hashlib
    r = kor(["git", "status", "--porcelain", "--untracked-files=all", "-z"])
    ut = {}
    for post in r.stdout.split("\0"):
        if len(post) > 3:
            f = post[3:]
            p = os.path.join(ROOT, f)
            ut[f] = hashlib.sha1(open(p, "rb").read()).hexdigest() if os.path.isfile(p) else "borta"
    return ut


def genererat():
    rubrik("2. Genererade filer är aktuella")
    fore = lage()
    for g in GENERATORER:
        r = kor([sys.executable, os.path.join("scripts", g)])
        if r.returncode != 0:
            print(r.stdout[-2000:] + r.stderr[-2000:])
            fel.append(f"scripts/{g} kraschade")
    # Jämför med läget före, så att egna ocommittade ändringar inte räknas.
    efter = lage()
    andrat = sorted(f for f in set(fore) | set(efter) if fore.get(f) != efter.get(f))
    if andrat:
        for l in andrat:
            print("  " + l)
        fel.append("genererade filer är inte aktuella: kör " + " och ".join(
            f"python3 scripts/{g}" for g in GENERATORER) + " och commita resultatet")
    else:
        print("  ok")


RAW = re.compile(
    r"(?:raw\.githubusercontent\.com/Solsidan21/AI_workflow_guide_svenska/main/"
    r"|github\.com/Solsidan21/AI_workflow_guide_svenska/(?:blob|tree)/main/)"
    r"([^\s)\"'<>`\]]*)", re.I)


def raalankar():
    rubrik("3. Länkar till repots råfiler")
    trasiga = 0
    for f in textfiler():
        for nr, rad in enumerate(open(f, encoding="utf-8"), 1):
            for m in RAW.finditer(rad):
                sokvag = m.group(1).split("#")[0].split("?")[0].rstrip(".,;:!")
                mal = os.path.join(ROOT, sokvag)
                if not os.path.exists(mal):
                    trasiga += 1
                    print(f"  {os.path.relpath(f, ROOT)}:{nr}: {sokvag} finns inte i repot")
    if trasiga:
        fel.append(f"{trasiga} länk(ar) till råfiler som inte finns")
    else:
        print("  ok")


def tankstreck():
    rubrik("4. Tankstreck och granskningsdatum")
    traffar = 0
    for f in textfiler():
        i_kod = False
        for nr, rad in enumerate(open(f, encoding="utf-8"), 1):
            if rad.lstrip().startswith(("```", "~~~")):
                i_kod = not i_kod
                continue
            if not i_kod and "—" in rad:
                traffar += 1
                print(f"  {os.path.relpath(f, ROOT)}:{nr}: {rad.strip()[:100]}")
    if traffar:
        fel.append(f"{traffar} rad(er) med tankstreck: skriv om med punkt, komma eller kolon")
    else:
        print("  ok, inga tankstreck")


def granskningsdatum():
    idag = datetime.date.today()
    saknas = 0
    for f in sorted(os.listdir(os.path.join(ROOT, "docs"))):
        if not f.endswith(".md"):
            continue
        text = open(os.path.join(ROOT, "docs", f), encoding="utf-8").read()
        huvud = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
        m = huvud and re.search(r"^granskad: (\d{4}-\d\d-\d\d)$", huvud.group(1), flags=re.M)
        try:
            datum = datetime.date.fromisoformat(m.group(1)) if m else None
        except ValueError:
            datum = None
        # En dags marginal, eftersom GitHub räknar i UTC.
        if not datum or datum > idag + datetime.timedelta(days=1):
            saknas += 1
            print(f"  docs/{f}: saknar ett giltigt datum (granskad: ÅÅÅÅ-MM-DD)")
        elif (idag - datum).days > 90:
            text = f"docs/{f} granskades senast {datum}, läs igenom den och kontrollera källorna"
            print(("::warning::" if os.environ.get("CI") else "  varning: ") + text)
    if saknas:
        fel.append(f"{saknas} sida/sidor i docs/ utan giltigt granskningsdatum")
    else:
        print("  ok, alla sidor har granskningsdatum")


def ordlista():
    """Skyddade ord från SKYDDADE_ORD eller från listan i second-brain. Tom lista om ingen finns."""
    text = os.environ.get("SKYDDADE_ORD", "")
    if text.strip():
        rader = re.split(r"[\n,]", text)
    else:
        fil = os.environ.get("SKYDDADE_ORD_FIL") or os.path.join(
            os.path.dirname(ROOT), "second-brain", "rules", "protected-words.md")
        if not os.path.isfile(fil):
            return []
        innehall = open(fil, encoding="utf-8").read()
        innehall = re.sub(r"\A---\n.*?\n---\n", "", innehall, flags=re.S)
        rader = [r[2:] for r in innehall.splitlines() if r.startswith("- ")]
    return [r.strip().strip("`").strip() for r in rader if r.strip().strip("`").strip()]


def skyddade_ord():
    rubrik("5. Skyddade ord")
    ord = ordlista()
    if not ord:
        text = "listan över skyddade ord saknas (SKYDDADE_ORD eller ../second-brain/rules/protected-words.md), inget kontrollerat"
        print(("::warning::" if os.environ.get("CI") else "  varning: ") + text)
        return
    # Ordet matchas från början av ett ord, så att böjningar också räknas.
    monster = re.compile("|".join(r"(?<!\w)" + re.escape(o) for o in ord), re.I)
    traffar = 0
    filer = kor(["git", "ls-files", "-co", "--exclude-standard", "-z"]).stdout.split("\0")
    for f in sorted(x for x in filer if x):
        p = os.path.join(ROOT, f)
        if not os.path.isfile(p):
            continue
        try:
            rader = open(p, encoding="utf-8").read().splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        if monster.search(f):
            traffar += 1
            print(f"  filnamnet {f}: skyddat ord")
        for nr, rad in enumerate(rader, 1):
            if monster.search(rad):
                traffar += 1
                print(f"  {f}:{nr}: skyddat ord")
    if kor(["git", "rev-parse", "--verify", "-q", "origin/main"]).returncode == 0:
        logg = kor(["git", "log", "--format=%h%x00%B%x01", "origin/main..HEAD"]).stdout
        for post in logg.split("\x01"):
            sha, _, meddelande = post.strip().partition("\0")
            if sha and monster.search(meddelande):
                traffar += 1
                print(f"  commit {sha}: skyddat ord i meddelandet")
    if traffar:
        fel.append(f"{traffar} träff(ar) på skyddade ord: ta bort dem innan du pushar (ordet visas inte här)")
    else:
        print(f"  ok ({len(ord)} ord)")


# Prompterna på startsidan (id i docs/index.md) och filerna där samma prompt också står.
PROMPTER = {
    "p-plugget": ["docs/kursprojekt.md"],
    "p-jobbet": ["docs/jobbprojekt.md"],
    "p-foretag": ["docs/eget-bolag.md"],
    "p-privat": ["docs/privatliv.md"],
    "p-vet": ["docs/kom-igang.md"],
    "p-vidare": ["docs/kom-igang.md", "setup/setup-session.md"],
}


def prompter():
    rubrik("6. Samma prompt på startsidan som på de andra sidorna")
    start = open(os.path.join(ROOT, "docs", "index.md"), encoding="utf-8").read()
    olika = 0
    for namn, filer in PROMPTER.items():
        m = re.search(rf'<code id="{namn}">(.*?)</code>', start, flags=re.S)
        if not m:
            olika += 1
            print(f"  docs/index.md: prompten {namn} saknas")
            continue
        block = f"```text\n{html.unescape(m.group(1))}\n```"
        for f in filer:
            if block not in open(os.path.join(ROOT, f), encoding="utf-8").read():
                olika += 1
                print(f"  {f}: prompten är inte densamma som {namn} i docs/index.md")
    if olika:
        fel.append(f"{olika} prompt(er) skiljer sig mellan startsidan och en annan sida: gör dem likadana")
    else:
        print(f"  ok ({len(PROMPTER)} prompter)")


def layout(site):
    rubrik("7. Webbläsarprov på dator och mobil")
    r = subprocess.run(["node", os.path.join(ROOT, "scripts", "kontroll_layout.cjs"), site], cwd=ROOT, text=True)
    if r.returncode != 0:
        fel.append("webbläsarprovet hittade text utanför rutor eller sidor som scrollar i sidled")


def main():
    snabb = "--snabb" in sys.argv
    with tempfile.TemporaryDirectory() as site:
        bygg(site)
        genererat()
        raalankar()
        tankstreck()
        granskningsdatum()
        skyddade_ord()
        prompter()
        if not snabb and os.path.exists(os.path.join(site, "index.html")):
            layout(site)
    print()
    if fel:
        print("RÖTT:")
        for f in fel:
            print("  - " + f)
        sys.exit(1)
    print("GRÖNT" + (" (utan webbläsarprovet)" if snabb else ""))


if __name__ == "__main__":
    main()
