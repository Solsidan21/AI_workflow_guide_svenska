"""Kontrollen som körs på varje PR (.github/workflows/check.yml).

Kör samma sak lokalt innan du pushar:

    python3 scripts/kontroll.py            # allt
    python3 scripts/kontroll.py --snabb    # allt utom webbläsarprovet

Delarna:
  1. mkdocs build --strict: döda interna länkar och ankare är fel (se validation i mkdocs.yml).
  2. Genererade filer är aktuella: llms.txt, llms-full.txt och diagrammen.
  3. Länkar till repots råfiler (raw.githubusercontent.com, github.com/.../blob/main) pekar på filer som finns.
  4. Inga tankstreck i löpande text i docs/, setup/ och begrepp/ (CLAUDE.md, Skrivregler).
  5. Webbläsarprov på dator och mobil (scripts/kontroll_layout.cjs): ingen sida scrollar i sidled
     och ingen text sticker ut ur sin ruta, även i diagrammen.
"""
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
    rubrik("4. Tankstreck i löpande text")
    traffar = 0
    for f in textfiler():
        i_kod = False
        for nr, rad in enumerate(open(f, encoding="utf-8"), 1):
            if rad.lstrip().startswith(("```", "~~~")):
                i_kod = not i_kod
                continue
            if i_kod or rad.lstrip().startswith("#") or "—" not in rad:
                continue
            # Rubriker i HTML (<h1>–<h6>) och title-attribut räknas som rubriker.
            utan = re.sub(r"<h[1-6][^>]*>.*?</h[1-6]>|title=\"[^\"]*\"", "", rad)
            if "—" in utan:
                traffar += 1
                print(f"  {os.path.relpath(f, ROOT)}:{nr}: {rad.strip()[:100]}")
    if traffar:
        fel.append(f"{traffar} rad(er) med tankstreck i löpande text: skriv om med punkt, komma eller kolon")
    else:
        print("  ok")


def layout(site):
    rubrik("5. Webbläsarprov på dator och mobil")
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
