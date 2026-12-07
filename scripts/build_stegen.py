"""Bygger animationen "Så växer det" för exempelsidorna: mappar med innehållet synligt,
ett steg i taget, med ett varv (använd, utvärdera, städa) mellan stegen.
Skriver diagram/stegen/<spår>.html. JS i docs/javascripts/stegen.js, CSS i diagram.css."""
from pathlib import Path
from html import escape

UT = Path(__file__).resolve().parent.parent / "diagram" / "stegen"

SPAR = {
    "allman": {
        "rubrik": "Så växer ett system, ett varv i taget",
        "steg1": {"namn": "Projekt", "filer": [("regler", "hur Claude arbetar"), ("material", "dina filer"), ("resultat", "det du tar fram"), ("minne", "det Claude sparar")]},
        "steg2": {"a": "Projekt A", "b": "Projekt B", "sb": "Second brain", "sub": "delas av projekten", "filer": ["profil", "gemensamma regler", "uppgifter", "läge", "logg"]},
        "steg3": {"sb": "Second brain", "rad": "profil · regler · uppgifter · läge · logg"},
        "knappar": ["Ett projekt", "Second brain", "Förvaltare"],
        "text": [
            "<b>Steg 1: Ett projekt.</b> Här börjar alla, för det du gör mest. För många räcker det.",
            "<b>Steg 2: Ett second brain.</b> När flera projekt behöver samma sak. Projekten läser därifrån.",
            "<b>Steg 3: En förvaltare.</b> Ett projekt håller ordning. De andra föreslår ändringar.",
        ],
    },
    "student": {
        "rubrik": "Så växer det, ett varv i taget",
        "steg1": {"namn": "Kursprojekt", "filer": [("regler", "hur Claude hjälper dig"), ("material", "kursen i Markdown"), ("resultat", "studieplan, sammanfattningar"), ("minne", "det Claude sparar")]},
        "steg2": {"a": "Kurs A", "b": "Kurs B", "sb": "Gemensam mapp", "sub": "valfri", "filer": ["profil.md", "terminen.md"]},
        "steg3": None,
        "knappar": ["Ett kursprojekt", "Flera kurser"],
        "text": [
            "<b>Steg 1: Ett kursprojekt.</b> Här börjar du. Kursens material i ordning och regler för hur Claude hjälper dig. För många räcker det.",
            "<b>Steg 2: En gemensam mapp.</b> När du har flera kurser. Din profil och terminens datum på ett ställe, och kursprojekten läser därifrån.",
        ],
    },
    "anstalld": {
        "rubrik": "Så växer det, ett varv i taget",
        "ovan": "Company brain, om det finns: du läser",
        "steg1": {"namn": "Uppdragsmappen", "filer": [("regler", "vad som gäller i uppdraget"), ("material", "underlag du får använda"), ("resultat", "leveranser, utkast"), ("minne", "det Claude sparar")]},
        "steg2": {"a": "Uppdrag A", "b": "Uppdrag B", "sb": "Second brain", "sub": "ditt eget, aldrig bolagets data", "filer": ["profil", "hur du jobbar", "mallar", "läge"]},
        "steg3": {"sb": "Second brain", "rad": "profil · hur du jobbar · mallar · läge"},
        "knappar": ["Ett uppdrag", "Second brain", "Förvaltare"],
        "text": [
            "<b>Steg 1: Ett uppdrag.</b> Här börjar du. Uppdragsmappen är projektets kunskapsbas. Har arbetsgivaren ett company brain läser du därifrån.",
            "<b>Steg 2: Ett second brain.</b> När flera uppdrag behöver samma sak om dig: hur du jobbar och vill ha hjälp. Aldrig bolagets data.",
            "<b>Steg 3: En förvaltare.</b> Ett projekt håller ordning på ditt second brain. Uppdragen föreslår ändringar.",
        ],
    },
    "foretagare": {
        "rubrik": "Så växer det, ett varv i taget",
        "steg1": {"namn": "Ett arbetsflöde", "filer": [("regler", "hur offerter görs"), ("material", "priser, tidigare offerter"), ("resultat", "färdiga offerter"), ("minne", "det Claude sparar")]},
        "steg2": {"a": "Offerter", "b": "Kundfrågor", "sb": "Company brain", "sub": "du äger det", "filer": ["kunder", "priser", "rutiner", "mallar", "läge"]},
        "steg3": {"sb": "Company brain", "rad": "kunder · priser · rutiner · mallar · läge"},
        "knappar": ["Ett arbetsflöde", "Company brain", "Förvaltare"],
        "text": [
            "<b>Steg 1: Ett arbetsflöde.</b> Här börjar du, med det som tar mest tid, till exempel offerter. För många räcker det länge.",
            "<b>Steg 2: Ett company brain.</b> När flera arbetsflöden behöver samma sak om bolaget: kunder, priser och rutiner. Du äger det.",
            "<b>Steg 3: En förvaltare.</b> Ett projekt håller ordning på bolagets company brain. Arbetsflödena föreslår ändringar.",
        ],
    },
    "privatliv": {
        "rubrik": "Så växer det, ett varv i taget",
        "steg1": {"namn": "Karriär", "filer": [("regler", "hur Claude hjälper dig"), ("material", "CV, annonser, brev"), ("resultat", "ansökningar"), ("minne", "det Claude sparar")]},
        "steg2": {"a": "Karriär", "b": "Vardag", "sb": "Second brain", "sub": "bara ditt", "filer": ["profil", "mål", "regler", "läge"]},
        "steg3": {"sb": "Second brain", "rad": "profil · mål · regler · läge · logg"},
        "knappar": ["Ett område", "Second brain", "Förvaltare"],
        "text": [
            "<b>Steg 1: Ett område.</b> Här börjar du, med det du vill ha hjälp med nu, till exempel jobbsöket. För många räcker det.",
            "<b>Steg 2: Ett second brain.</b> När flera områden behöver samma sak om dig: vem du är och vad du vill. Projekten läser därifrån.",
            "<b>Steg 3: En förvaltare.</b> Ett projekt håller ordning. De andra föreslår ändringar.",
        ],
    },
}


def doc(x, y):
    return f'<path class="st-doc" d="M{x} {y}h8l4 4v10h-12z"/>'


def mapp(x, y, w, h, kind, tab_w=None, r=14):
    tw = tab_w or min(74, w * .35)
    th = 18 if h > 100 else 14
    return (f'<rect class="st-tab-{kind}" x="{x+4}" y="{y-th+8}" width="{tw:.0f}" height="{th}" rx="5"/>'
            f'<rect class="st-f st-f-{kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>')


def t(x, y, s, cls, anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return f'<text class="{cls}" x="{x}" y="{y}"{a}>{escape(s)}</text>'


def steg1(d, ovan):
    s = d["steg1"]
    y0 = 70 if ovan else 36
    h = 208 - y0 + (6 if ovan else 0)
    out = []
    if ovan:
        out.append('<rect class="st-ovan" x="20" y="6" width="280" height="30" rx="10"/>')
        out.append(t(160, 25, ovan, "st-sm", "middle"))
        out.append('<path class="st-read" d="M160 38V58"/>')
    out.append(mapp(20, y0, 280, h, "proj"))
    out.append(t(40, y0 + 28, s["namn"], "st-hd st-h-proj"))
    step = 26 if ovan else 28
    for i, (n, sub) in enumerate(s["filer"]):
        y = y0 + 48 + i * step
        out.append(doc(40, y) + t(60, y + 11, n, "st-fil st-b") + t(130, y + 11, sub, "st-sm"))
    return "".join(out)


def steg2(d):
    s = d["steg2"]
    out = []
    for x, namn in ((14, s["a"]), (176, s["b"])):
        out.append(mapp(x, 22, 130, 78, "proj", 44, 12))
        out.append(t(x + 14, 46, namn, "st-hd st-h-proj st-14"))
        out.append(t(x + 14, 66, "regler · material", "st-sm"))
        out.append(t(x + 14, 84, "resultat · minne", "st-sm"))
    out.append('<path class="st-read" d="M80 102V128M240 102V128"/>')
    out.append(mapp(14, 132, 292, 86, "sb", 64))
    out.append(t(30, 156, s["sb"], "st-hd st-h-sb"))
    out.append(t(292, 156, s["sub"], "st-sm", "end"))
    x, y = 30, 180
    for n in s["filer"]:
        w = 26 + len(n) * 6.6
        if x + w > 300:
            x, y = 30, y + 24
        out.append(doc(x, y - 11) + t(x + 18, y, n, "st-fil"))
        x += w + 8
    return "".join(out)


def steg3(d):
    s = d["steg3"]
    return "".join([
        mapp(100, 18, 120, 58, "forv", 50, 12),
        t(160, 42, "Förvaltare", "st-hd st-h-forv st-14", "middle"),
        t(160, 61, "äger strukturen", "st-sm", "middle"),
        mapp(10, 87, 78, 46, "proj", 36, 10), t(49, 115, d["steg2"]["a"], "st-hd st-h-proj st-12", "middle"),
        mapp(232, 87, 78, 46, "proj", 36, 10), t(271, 115, d["steg2"]["b"], "st-hd st-h-proj st-12", "middle"),
        '<path class="st-own" d="M160 78V144"/>',
        '<path class="st-prop" d="M64 135L96 150M256 135L224 150"/>',
        mapp(14, 148, 292, 72, "sb", 64),
        t(30, 172, s["sb"], "st-hd st-h-sb"),
        t(30, 192, s["rad"], "st-sm"),
        '<rect class="st-forslag" x="30" y="198" width="150" height="16" rx="5"/>',
        t(38, 210, "+ förslag från projekten", "st-sm st-h-forv"),
    ])


VARV = ('<div class="st-varv" aria-hidden="true"><svg viewBox="0 0 44 44">'
        '<path class="st-ring st-ring-a" d="M22 6a16 16 0 0 1 16 16"/><path class="st-ring st-ring-a" d="M38 22a16 16 0 0 1-16 16"/>'
        '<path class="st-ring st-ring-b" d="M22 38A16 16 0 0 1 6 22"/><path class="st-ring st-ring-b" d="M6 22A16 16 0 0 1 18 6.5"/>'
        '<path class="st-pil" d="M15 2l7 4.5-6.5 5"/></svg>'
        '<span>Ett varv</span><small>använd · utvärdera · städa</small></div>')


def bygg(spar, d):
    n = 3 if d["steg3"] else 2
    delar = [steg1(d, d.get("ovan")), steg2(d)] + ([steg3(d)] if n == 3 else [])
    aria = " ".join(
        [f"Steg 1: {d['steg1']['namn']} med " + ", ".join(f for f, _ in d["steg1"]["filer"]) + "."]
        + [f"Steg 2: {d['steg2']['a']} och {d['steg2']['b']} läser från {d['steg2']['sb']} ({d['steg2']['sub']}) med " + ", ".join(d["steg2"]["filer"]) + "."]
        + ([f"Steg 3: en förvaltare äger {d['steg3']['sb']}, och projekten lämnar förslag."] if n == 3 else [])
        + ["Mellan stegen ett varv: använd, utvärdera, städa."])
    if d.get("ovan"):
        aria = aria.replace("Steg 1:", f"Steg 1 ({d['ovan']}):", 1)
    lager = "".join(f'<g class="st-lag st-s{i+1}">{x}</g>' for i, x in enumerate(delar))
    texter = "".join(f' data-text{i+1}="{escape(x)}"' for i, x in enumerate(d["text"]))
    knappar = "".join(f'<button type="button" data-n="{i+1}" aria-pressed="{"true" if i == 0 else "false"}"><i></i>{escape(k)}</button>'
                      for i, k in enumerate(d["knappar"]))
    html = (f'<div class="stegen" data-steg="1" data-antal="{n}"{texter}>\n'
            f'<p class="st-rubrik">{escape(d["rubrik"])}</p>\n'
            f'<div class="st-yta"><svg viewBox="0 0 320 230" role="img" aria-label="{escape(aria)}">{lager}</svg>{VARV}</div>\n'
            f'<p class="st-bild" aria-live="polite">{d["text"][0]}</p>\n'
            f'<div class="st-knappar">{knappar}<button type="button" class="st-igen">Spela igen</button></div>\n'
            f'</div>\n')
    (UT / f"{spar}.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    UT.mkdir(parents=True, exist_ok=True)
    for spar, d in SPAR.items():
        bygg(spar, d)
        print("skrev", UT / f"{spar}.html")
