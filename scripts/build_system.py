"""Bygger det zoombara systemdiagrammet (förhandsvisning, docs/system.md).

En enda ritning ("världen") med tre nivåer inuti varandra: två AI-system
(ditt personliga och bolagets), det personliga systemet med områden och projekt,
och ett kursprojekt inifrån. docs/javascripts/system.js flyttar en kamera
(SVG:ns viewBox) när läsaren scrollar, och i sista steget när hen klickar.

Två ritningar: en bred för större skärmar och en stående för mobilen. Varje del
som går att klicka på är en <g class="mal" data-mal="..."> och kamerans ramar
står i data-kam på <svg>. Detaljer tonas in med zoomen (data-in="från,till",
data-ut="från,till", mätt som förstoring mot hela bilden).

Kör: python3 scripts/build_system.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "diagram", "system")

ARIA = ("Två AI-system som arbetar ihop. Ditt personliga AI-system i ditt eget konto har områden med projekt: "
        "plugget med en kurs per projekt, jobbet med dina egna arbetsflöden, karriären och vardagen. "
        "Projekten delar ett second brain som en förvaltare håller ordning på. "
        "Bolagets AI-system i jobbets konto har ett company brain med kunder, mallar och regler, en förvaltare "
        "och delade projekt som flera arbetar i. Dina jobbprojekt läser company brain, du arbetar i de delade "
        "projekten och föreslår ändringar som bolagets förvaltare bestämmer om. Bolagets data stannar hos bolaget. "
        "Inzoomat: ett kursprojekt med instruktioner, kursmappen som text, trådar och artefakter, "
        "som hämtar material från lärplattformen.")

# Vad varje del hör till. Klick på bakgrunden zoomar ut till föräldern.
FORALDER = {
    "personligt": "alla", "bolag": "alla",
    "plugget": "personligt", "jobbet": "personligt", "karriar": "personligt", "vardag": "personligt",
    "sb": "personligt", "forv": "personligt",
    "kurs": "plugget", "kursb": "plugget", "exjobb": "plugget",
    "veckorapport": "jobbet", "kundanalys": "jobbet", "delat": "jobbet",
    "jobbsok": "karriar", "cv": "karriar", "mat": "vardag", "ekonomi": "vardag",
    "cb": "bolag", "bforv": "bolag", "delade": "bolag", "kunda": "delade", "kundb": "delade", "intern": "delade",
    "kollegor": "bolag",
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class W:
    """En ritning med kameraramar."""

    def __init__(s, w, h, cls):
        s.w, s.h, s.cls, s.o, s.kam = w, h, cls, [], {"alla": [0, 0, w, h]}

    def a(s, x):
        s.o.append(x)

    def g(s, f="", mal=None, lod=None, extra=""):
        at = f' data-f="{f}"' if f is not None else ""
        if mal:
            at += f' class="mal" data-mal="{mal}"'
        if lod:
            at += f' {lod}'
        s.a(f'<g{at}{extra}>')

    def end(s):
        s.a('</g>')

    def t(s, x, y, txt, size, cls="", anchor="start", lod=None, w=None):
        c = f' class="{cls}"' if cls else ""
        l_ = f' {lod}' if lod else ""
        fw = f' font-weight="{w}"' if w else ""
        s.a(f'<text x="{x}" y="{y}" font-size="{size}"{fw} text-anchor="{anchor}"{c}{l_}>{esc(txt)}</text>')

    def r(s, x, y, w, h, kind, rx=14, lod=None):
        l_ = f' {lod}' if lod else ""
        s.a(f'<rect class="b {kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"{l_}/>')

    def line(s, d, kind, lod=None):
        l_ = f' {lod}' if lod else ""
        s.a(f'<path class="l {kind}" d="{d}"{l_}/>')

    def mapp(s, x, y, sc=1.0, lod=None):
        l_ = f' {lod}' if lod else ""
        s.a(f'<g transform="translate({x},{y}) scale({sc})"{l_}><path class="mapp" d="M0 4h12l4 4h22v20h-38z"/>'
            + "".join(f'<rect class="mapp-rad" x="5" y="{13 + k * 5}" width="{26 - k * 6}" height="2" rx="1"/>' for k in range(3))
            + '</g>')

    def proj(s, mal, x, y, w, h, title, size, sub=None, kind="proj", lod_text=None, kam=True):
        """Ett projekt: blå ruta med namn och en liten mapp (projektets material)."""
        s.g(mal=mal)
        s.r(x, y, w, h, kind, rx=12)
        s.t(x + size * .8, y + size * 1.55, title, size, "pt", lod=lod_text, w="700")
        if sub:
            s.t(x + size * .8, y + size * 2.75, sub, size * .78, "s", lod='data-in="1.3,1.7"')
        s.mapp(x + w - size * 2.9, y + size * .7, size / 17, lod=lod_text)
        s.end()
        if kam:
            s.kam[mal] = [x, y, w, h]

    def svg(s):
        body = "\n".join(s.o)
        kam = esc(json.dumps(s.kam, separators=(",", ":")))
        return (f'<svg class="sy-svg {s.cls}" viewBox="0 0 {s.w} {s.h}" data-kam=\'{kam}\' '
                f'preserveAspectRatio="xMidYMid meet" role="img" aria-label="{ARIA}">\n'
                f'<defs>'
                + "".join(f'<marker id="{s.cls}-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="pil {k}" d="M0 0 L10 5 L0 10 z"/></marker>'
                          for k in ("read", "write", "you"))
                + f'</defs>\n{body}\n</svg>')


def marker(svg_cls, html):
    """Pilspetsar per ritning (id:n får inte krocka mellan den breda och den smala)."""
    for k in ("read", "write", "you"):
        html = html.replace(f'class="l {k}"', f'class="l {k}" marker-end="url(#{svg_cls}-{k})"')
    # egna linjer (own) och linjer utan spets
    return html


# ---------------------------------------------------------------- nivå 3: kursprojektet inifrån

def kurs_bred(s, X, Y, sc):
    """Kursprojektet i lokala koordinater 1120 x 700, skalat till rutan i Plugget."""
    L3 = 'data-in="3.2,4.6"'
    s.a(f'<g transform="translate({X},{Y}) scale({sc})" {L3} class="niva3">')
    s.r(0, 0, 1120, 700, "kort", rx=40)
    s.t(40, 62, "Kursprojektet", 34, "pt", w="700")
    s.t(40, 96, "ett projekt för en kurs, i ditt konto", 18, "s")
    # Du
    s.r(800, 22, 290, 74, "du", rx=16)
    s.t(945, 54, "Du", 24, anchor="middle", w="700")
    s.t(945, 82, "frågar, skriver, lämnar in", 16, "s", anchor="middle")
    # utanför projektet
    s.r(30, 150, 240, 120, "ext", rx=16)
    s.t(50, 190, "Lärplattformen", 22, w="700")
    s.t(50, 218, "kursplan, föreläsningar,", 16, "s")
    s.t(50, 240, "gamla tentor", 16, "s")
    s.r(30, 310, 240, 120, "sb", rx=16)
    s.t(50, 350, "Second brain", 22, "sbt", w="700")
    s.t(50, 378, "profil · terminen", 16, "s")
    s.t(50, 400, "om du har ett, valfritt", 16, "s")
    s.r(850, 430, 240, 120, "ext", rx=16)
    s.t(870, 470, "Examination", 22, w="700")
    s.t(870, 498, "tenta, inlämning,", 16, "s")
    s.t(870, 520, "presentation", 16, "s")
    # projektets insida
    s.a('<rect class="b grans" x="300" y="130" width="520" height="540" rx="26"/>')
    s.t(322, 162, "I projektet", 17, "s", w="600")
    s.r(320, 178, 480, 84, "inre", rx=14)
    s.t(340, 212, "Instruktioner", 22, "pt", w="700")
    s.t(340, 240, "vem du är, hur kursen examineras, vad Claude gör", 15, "s")
    s.r(320, 278, 232, 214, "inre", rx=14)
    s.t(340, 312, "Kursmappen", 22, "pt", w="700")
    s.mapp(492, 290, 1.1)
    for i, t in enumerate(["föreläsningar som text", "boken, ett kapitel per fil", "gamla tentor", "_original/ orörda"]):
        s.t(340, 346 + i * 30, t, 15, "s")
    s.r(568, 278, 232, 214, "inre", rx=14)
    s.t(588, 312, "Trådar", 22, "pt", w="700")
    for i, t in enumerate(["studieplan", "tentaplugg", "inlämning", "en tråd per sak"]):
        s.a(f'<rect class="bubbla" x="588" y="{330 + i * 30}" width="18" height="14" rx="4"/>')
        s.t(614, 342 + i * 30, t, 15, "s")
    s.r(320, 508, 480, 84, "inre", rx=14)
    s.t(340, 542, "Artefakter", 22, "pt", w="700")
    s.t(340, 570, "sammanfattningar · övningstentor · studieplanen", 15, "s")
    s.t(320, 640, "PDF:er blir text en gång. Sedan räcker en kort fråga.", 17, "s", w="600")
    # pilar
    s.line("M272 210 C 300 210 296 330 318 330", "write")
    s.t(150, 140, "laddas ned, blir text", 15, "s", anchor="middle")
    s.line("M272 370 C 292 370 296 230 318 224", "read")
    s.line("M900 98 C 900 200 860 320 803 330", "you")
    s.line("M802 550 C 830 550 830 490 848 490", "write")
    s.line("M1040 98 V 428", "you")
    s.t(1028, 280, "du lämnar in", 15, "s", anchor="end")
    s.a('</g>')


def kurs_smal(s, X, Y, sc):
    """Kursprojektet för mobilen i lokala koordinater 600 x 750."""
    L3 = 'data-in="2.6,3.8"'
    s.a(f'<g transform="translate({X},{Y}) scale({sc})" {L3} class="niva3">')
    s.r(0, 0, 600, 750, "kort", rx=30)
    s.t(24, 46, "Kursprojektet", 28, "pt", w="700")
    s.r(24, 70, 300, 74, "ext", rx=14)
    s.t(40, 100, "Lärplattformen", 21, w="700")
    s.t(40, 126, "kursplan, föreläsningar, tentor", 15, "s")
    s.r(344, 70, 232, 74, "du", rx=14)
    s.t(460, 100, "Du", 21, anchor="middle", w="700")
    s.t(460, 126, "frågar, lämnar in", 15, "s", anchor="middle")
    s.a('<rect class="b grans" x="24" y="170" width="552" height="440" rx="22"/>')
    s.r(42, 190, 516, 72, "inre", rx=12)
    s.t(60, 220, "Instruktioner", 21, "pt", w="700")
    s.t(60, 246, "vem du är, hur kursen examineras", 15, "s")
    s.r(42, 276, 250, 184, "inre", rx=12)
    s.t(60, 306, "Kursmappen", 21, "pt", w="700")
    for i, t in enumerate(["föreläsningar", "boken", "gamla tentor", "_original/"]):
        s.t(60, 338 + i * 28, t, 15, "s")
    s.r(308, 276, 250, 184, "inre", rx=12)
    s.t(326, 306, "Trådar", 21, "pt", w="700")
    for i, t in enumerate(["studieplan", "tentaplugg", "inlämning"]):
        s.a(f'<rect class="bubbla" x="326" y="{326 + i * 28}" width="16" height="13" rx="4"/>')
        s.t(350, 338 + i * 28, t, 15, "s")
    s.r(42, 474, 516, 72, "inre", rx=12)
    s.t(60, 504, "Artefakter", 21, "pt", w="700")
    s.t(60, 530, "sammanfattningar · övningstentor", 15, "s")
    s.t(42, 586, "PDF:er blir text en gång.", 16, "s", w="600")
    s.r(24, 640, 262, 90, "sb", rx=14)
    s.t(40, 674, "Second brain", 21, "sbt", w="700")
    s.t(40, 700, "profil · terminen", 15, "s")
    s.r(314, 640, 262, 90, "ext", rx=14)
    s.t(330, 674, "Examination", 21, w="700")
    s.t(330, 700, "tenta, inlämning", 15, "s")
    s.line("M120 146 V 158 H 33 V 366 H 40", "write")
    s.line("M500 146 V 158 H 567 V 366 H 560", "you")
    s.line("M155 638 V 612", "read")
    s.line("M445 548 V 638", "write")
    s.a('</g>')


# ---------------------------------------------------------------- bred ritning

def bred():
    s = W(2000, 1100, "sy-bred")
    L2 = 'data-in="1.3,1.7"'
    UT3 = 'data-ut="2.6,3.6"'

    # Du
    s.g("koppling")
    s.r(860, 24, 280, 72, "du", rx=16)
    s.t(1000, 58, "Du", 28, anchor="middle", w="700")
    s.t(1000, 84, "en person, flera roller", 17, "s", anchor="middle")
    s.line("M880 70 C 760 70 640 90 600 156", "you")
    s.line("M1120 70 C 1240 70 1420 90 1480 156", "you")
    s.end()

    # regionerna
    s.g("", mal="personligt")
    s.a('<rect class="b region hit" x="40" y="160" width="1040" height="900" rx="34"/>')
    s.t(80, 220, "Ditt personliga AI-system", 44, w="700")
    s.t(80, 252, "ditt eget konto · dator och mobil", 19, "s")
    s.end()
    s.kam["personligt"] = [40, 160, 1040, 900]
    s.g("", mal="bolag")
    s.a('<rect class="b region bolag hit" x="1240" y="160" width="720" height="900" rx="34"/>')
    s.t(1280, 220, "Bolagets AI-system", 44, w="700")
    s.t(1280, 252, "jobbets eller bolagets konto · delas av alla", 19, "s")
    s.end()
    s.kam["bolag"] = [1240, 160, 720, 900]

    # Plugget
    s.g("omr", mal="plugget")
    s.r(80, 280, 300, 470, "omrade hit", rx=22)
    s.t(100, 320, "Plugget", 26, lod=UT3, w="700")
    s.end()
    s.kam["plugget"] = [80, 280, 300, 470]
    s.g("omr")
    s.g(None, mal="kurs")
    s.r(100, 340, 260, 162.5, "proj start", rx=12)
    s.t(116, 372, "Kurs A", 19, "pt", lod=UT3, w="700")
    s.t(116, 398, "ett projekt per kurs", 15, "s", lod='data-in="1.3,1.7" data-ut="2.6,3.6"')
    s.mapp(306, 352, 1.1, lod=UT3)
    s.t(116, 488, "börja här", 15, "pt", lod=UT3, w="600")
    kurs_bred(s, 100, 340, 260 / 1120)
    s.end()
    s.kam["kurs"] = [100, 340, 260, 162.5]
    s.proj("kursb", 100, 520, 260, 90, "Kurs B", 19)
    s.proj("exjobb", 100, 628, 260, 90, "Examensarbete", 19, sub="när det är dags", kind="proj streck")
    s.end()

    # Karriär
    s.g("omr", mal="karriar")
    s.r(80, 780, 300, 250, "omrade hit", rx=22)
    s.t(100, 820, "Karriär", 26, lod=UT3, w="700")
    s.end()
    s.kam["karriar"] = [80, 780, 300, 250]
    s.g("omr")
    s.proj("jobbsok", 100, 836, 260, 80, "Jobbsök", 19)
    s.proj("cv", 100, 928, 260, 80, "CV och nätverk", 19)
    s.end()

    # förvaltare och second brain
    s.g("sb", mal="forv")
    s.r(410, 280, 300, 150, "forv", rx=18)
    s.t(430, 324, "Förvaltare", 26, "ft", w="700")
    s.t(430, 354, "projektet Second Brain Admin", 16, "s")
    s.t(430, 380, "städar och fastställer", 16, "s", lod=L2)
    s.t(430, 402, "förslag från projekten", 16, "s", lod=L2)
    s.end()
    s.kam["forv"] = [410, 280, 300, 150]
    s.g("sb")
    s.line("M560 430 V 480", "own")
    s.end()
    s.g("sb", mal="sb")
    s.r(410, 480, 300, 270, "sb", rx=20)
    s.t(430, 526, "Second brain", 30, "sbt", w="700")
    s.t(430, 560, "det projekten delar", 17, "s")
    for i, t in enumerate(["profil · regler", "uppgifter · läge", "anteckningar och idéer"]):
        s.t(430, 600 + i * 28, t, 17, lod=L2)
    s.t(430, 726, "ett ark eller en mapp i molnet", 15, "s", lod=L2)
    s.end()
    s.kam["sb"] = [410, 480, 300, 270]

    # Vardag
    s.g("omr", mal="vardag")
    s.r(410, 780, 300, 250, "omrade hit", rx=22)
    s.t(430, 820, "Vardag", 26, lod=UT3, w="700")
    s.end()
    s.kam["vardag"] = [410, 780, 300, 250]
    s.g("omr")
    s.proj("mat", 430, 836, 260, 80, "Mat och inköp", 19)
    s.proj("ekonomi", 430, 928, 260, 80, "Privatekonomi", 19)
    s.end()

    # Jobbet
    s.g("jobb", mal="jobbet")
    s.r(740, 280, 300, 750, "omrade hit", rx=22)
    s.t(760, 320, "Jobbet", 26, lod=UT3, w="700")
    s.t(760, 346, "dina egna arbetsflöden", 16, "s", lod=L2)
    s.end()
    s.kam["jobbet"] = [740, 280, 300, 750]
    s.g("jobb")
    s.proj("veckorapport", 760, 366, 260, 90, "Veckorapport", 19)
    s.proj("kundanalys", 760, 474, 260, 90, "Kundanalys", 19)
    s.proj("delat", 760, 582, 260, 90, "Kund A, delat", 19, sub="ligger hos bolaget", kind="proj spok")
    s.r(760, 700, 260, 300, "not", rx=14, lod=L2)
    for i, t in enumerate(["Bolagets data stannar", "i bolagets system.", "", "Till ditt second brain", "går bara dina egna", "anteckningar, till", "exempel vad du lärt dig."]):
        if t:
            s.t(778, 736 + i * 28, t, 16, "s" if i > 2 else "", lod=L2, w=None if i > 2 else "600")
    s.end()

    # läslinjer inom det personliga systemet
    s.g("sb", lod=L2)
    s.line("M380 600 H 408", "read")
    s.line("M330 780 L 420 752", "read")
    s.line("M560 780 V 752", "read")
    s.line("M740 520 L 712 560", "read")
    s.end()

    # bolagets system
    s.g("bolag", mal="bforv")
    s.r(1280, 280, 640, 120, "forv", rx=18)
    s.t(1300, 324, "Förvaltare", 26, "ft", w="700")
    s.t(1300, 356, "äger company brain och fastställer förslag", 17, "s")
    s.t(1300, 382, "en person eller ett team på bolaget", 15, "s", lod=L2)
    s.end()
    s.kam["bforv"] = [1280, 280, 640, 120]
    s.g("bolag")
    s.line("M1600 400 V 420", "own")
    s.end()
    s.g("bolag", mal="cb")
    s.r(1280, 420, 640, 220, "cb", rx=20)
    s.t(1300, 468, "Company brain", 30, "cbt", w="700")
    s.t(1300, 500, "bolagets gemensamma kunskap", 17, "s")
    for i, t in enumerate(["kunder", "mallar", "regler", "beslut"]):
        s.a(f'<rect class="chip" x="{1300 + i * 150}" y="530" width="136" height="40" rx="20" {L2}/>')
        s.t(1368 + i * 150, 556, t, 17, anchor="middle", lod=L2)
    s.t(1300, 612, "original blir text, sedan sammanställt", 15, "s", lod=L2)
    s.end()
    s.kam["cb"] = [1280, 420, 640, 220]
    s.g("bolag", mal="delade")
    s.r(1280, 670, 640, 200, "omrade hit", rx=22)
    s.t(1300, 708, "Delade projekt", 26, w="700")
    s.end()
    s.kam["delade"] = [1280, 670, 640, 200]
    s.g("bolag")
    s.proj("kunda", 1300, 730, 190, 116, "Kund A", 19, sub="flera arbetar här")
    s.proj("kundb", 1505, 730, 190, 116, "Kund B", 19)
    s.proj("intern", 1710, 730, 190, 116, "Intern", 19)
    s.end()
    s.g("bolag", lod=L2)
    for x in (1395, 1600, 1805):
        s.line(f"M{x} 728 V 642", "read")
    s.end()
    s.g("bolag", mal="kollegor")
    s.t(1280, 912, "Kollegornas personliga system", 20, "s", w="600")
    for i in range(3):
        s.a(f'<rect class="b kollega hit" x="{1280 + i * 220}" y="930" width="200" height="96" rx="16"/>')
        s.t(1300 + i * 220, 972, "Kollega", 19, w="700")
        s.t(1300 + i * 220, 998, "eget system", 15, "s")
    s.end()
    s.kam["kollegor"] = [1280, 890, 640, 140]

    # kopplingarna mellan systemen
    s.g("koppling")
    s.line("M1042 340 H 1276", "write")
    s.t(1160, 312, "föreslår", 21, anchor="middle", w="600")
    s.t(1160, 334, "ändringar", 21, anchor="middle", w="600")
    s.line("M1278 520 H 1044", "read")
    s.t(1160, 494, "läser", 21, anchor="middle", w="600")
    s.t(1160, 548, "mallar, regler,", 16, "s", anchor="middle")
    s.t(1160, 568, "kunder", 16, "s", anchor="middle")
    s.line("M1022 627 C 1150 627 1150 788 1296 788", "you")
    s.t(1160, 690, "arbetar i", 21, anchor="middle", w="600")
    s.end()

    s.kam["jobb-bolag"] = [720, 260, 1240, 800]
    return s


# ---------------------------------------------------------------- smal ritning (mobil)

def smal():
    s = W(1080, 2240, "sy-smal")
    L2 = 'data-in="1.25,1.6"'
    UT3 = 'data-ut="2.2,3.0"'

    s.g("koppling")
    s.r(360, 16, 360, 84, "du", rx=18)
    s.t(540, 56, "Du", 34, anchor="middle", w="700")
    s.t(540, 86, "en person, flera roller", 22, "s", anchor="middle")
    s.line("M540 100 V 126", "you")
    s.end()

    s.g("", mal="personligt")
    s.a('<rect class="b region hit" x="20" y="130" width="960" height="1290" rx="40"/>')
    s.t(50, 200, "Ditt personliga AI-system", 52, w="700")
    s.t(50, 240, "ditt eget konto · dator och mobil", 26, "s")
    s.end()
    s.kam["personligt"] = [20, 130, 960, 1290]
    s.g("", mal="bolag")
    s.a('<rect class="b region bolag hit" x="20" y="1480" width="960" height="740" rx="40"/>')
    s.t(50, 1550, "Bolagets AI-system", 52, w="700")
    s.t(50, 1590, "jobbets konto · delas av alla", 26, "s")
    s.end()
    s.kam["bolag"] = [20, 1480, 960, 740]

    # Plugget
    s.g("omr", mal="plugget")
    s.r(50, 280, 430, 680, "omrade hit", rx=28)
    s.t(74, 332, "Plugget", 40, lod=UT3, w="700")
    s.end()
    s.kam["plugget"] = [50, 280, 430, 680]
    s.g("omr")
    s.g(None, mal="kurs")
    s.r(65, 350, 400, 500, "proj start", rx=16)
    s.t(90, 400, "Kurs A", 34, "pt", lod=UT3, w="700")
    s.t(90, 440, "ett projekt per kurs", 24, "s", lod='data-in="1.25,1.6" data-ut="2.2,3.0"')
    s.mapp(380, 370, 1.8, lod=UT3)
    s.t(90, 820, "börja här", 26, "pt", lod=UT3, w="600")
    kurs_smal(s, 65, 350, 400 / 600)
    s.end()
    s.kam["kurs"] = [65, 350, 400, 500]
    s.proj("kursb", 65, 866, 195, 80, "Kurs B", 26)
    s.proj("exjobb", 270, 866, 195, 80, "Exjobb", 26, kind="proj streck")
    s.end()

    # förvaltare, second brain, karriär
    s.g("sb", mal="forv")
    s.r(510, 280, 440, 140, "forv", rx=22)
    s.t(534, 336, "Förvaltare", 38, "ft", w="700")
    s.t(534, 376, "Second Brain Admin", 24, "s")
    s.end()
    s.kam["forv"] = [510, 280, 440, 140]
    s.g("sb")
    s.line("M730 420 V 446", "own")
    s.end()
    s.g("sb", mal="sb")
    s.r(510, 446, 440, 254, "sb", rx=24)
    s.t(534, 504, "Second brain", 42, "sbt", w="700")
    s.t(534, 544, "det projekten delar", 24, "s")
    s.t(534, 596, "profil · regler", 24, lod=L2)
    s.t(534, 632, "uppgifter · läge", 24, lod=L2)
    s.t(534, 668, "anteckningar", 24, lod=L2)
    s.end()
    s.kam["sb"] = [510, 446, 440, 254]
    s.g("omr", mal="karriar")
    s.r(510, 730, 440, 230, "omrade hit", rx=28)
    s.t(534, 780, "Karriär", 38, lod=UT3, w="700")
    s.end()
    s.kam["karriar"] = [510, 730, 440, 230]
    s.g("omr")
    s.proj("jobbsok", 526, 806, 200, 130, "Jobbsök", 25)
    s.proj("cv", 736, 806, 200, 130, "CV", 25)
    s.end()

    # Vardag och Jobbet
    s.g("omr", mal="vardag")
    s.r(50, 990, 430, 400, "omrade hit", rx=28)
    s.t(74, 1042, "Vardag", 40, lod=UT3, w="700")
    s.end()
    s.kam["vardag"] = [50, 990, 430, 400]
    s.g("omr")
    s.proj("mat", 70, 1066, 390, 140, "Mat och inköp", 28)
    s.proj("ekonomi", 70, 1224, 390, 140, "Privatekonomi", 28)
    s.end()
    s.g("jobb", mal="jobbet")
    s.r(510, 990, 440, 400, "omrade hit", rx=28)
    s.t(534, 1042, "Jobbet", 40, lod=UT3, w="700")
    s.end()
    s.kam["jobbet"] = [510, 990, 440, 400]
    s.g("jobb")
    s.proj("veckorapport", 526, 1062, 408, 92, "Veckorapport", 27)
    s.proj("kundanalys", 526, 1168, 408, 92, "Kundanalys", 27)
    s.proj("delat", 526, 1274, 408, 100, "Kund A, delat", 27, kind="proj spok")
    s.end()

    s.g("sb", lod=L2)
    s.line("M480 560 H 508", "read")
    s.line("M730 730 V 702", "read")
    s.line("M480 1000 L 560 702", "read")
    s.end()

    # bolaget, uppifrån: delade projekt närmast ditt jobb
    s.g("bolag", mal="delade")
    s.r(50, 1620, 900, 190, "omrade hit", rx=28)
    s.t(74, 1668, "Delade projekt", 36, w="700")
    s.end()
    s.kam["delade"] = [50, 1620, 900, 190]
    s.g("bolag")
    s.proj("kunda", 70, 1690, 270, 100, "Kund A", 27)
    s.proj("kundb", 360, 1690, 270, 100, "Kund B", 27)
    s.proj("intern", 650, 1690, 280, 100, "Intern", 27)
    s.end()
    s.g("bolag", mal="cb")
    s.r(50, 1840, 900, 200, "cb", rx=24)
    s.t(74, 1900, "Company brain", 44, "cbt", w="700")
    s.t(74, 1942, "bolagets gemensamma kunskap", 26, "s")
    s.t(74, 1996, "kunder · mallar · regler · beslut", 26, lod=L2)
    s.end()
    s.kam["cb"] = [50, 1840, 900, 200]
    s.g("bolag")
    s.line("M500 2040 V 2066", "own")
    s.end()
    s.g("bolag", mal="bforv")
    s.r(50, 2066, 900, 120, "forv", rx=22)
    s.t(74, 2120, "Förvaltare", 38, "ft", w="700")
    s.t(74, 2160, "äger company brain, fastställer förslag", 24, "s")
    s.end()
    s.kam["bforv"] = [50, 2066, 900, 120]
    s.g("bolag", lod=L2)
    for x in (205, 495, 790):
        s.line(f"M{x} 1838 V 1792", "read")
    s.end()

    # kopplingar mellan systemen, i högermarginalen och genom glappet
    s.g("koppling")
    s.line("M730 1376 V 1688", "you")
    s.t(746, 1456, "arbetar i", 26, w="600")
    s.line("M952 1940 H 1004 V 1120 H 954", "read")
    s.line("M952 1060 H 1052 V 2126 H 954", "write")
    s.a('<text class="rot" font-size="24" font-weight="600" transform="translate(1032 1560) rotate(-90)" text-anchor="middle">läser</text>')
    s.a('<text class="rot" font-size="24" font-weight="600" transform="translate(1074 1860) rotate(-90)" text-anchor="middle">föreslår</text>')
    s.end()

    s.kam["jobb-bolag"] = [20, 980, 1060, 1240]
    return s


# ---------------------------------------------------------------- prompter per val

GUIDE_RAW = "https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main"
SETUP = (f"Det här är en set-up-session. Läs och följ instruktionerna här:\n{GUIDE_RAW}/setup/setup-session.md\n\n"
         "Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.")
BYGGA = (f"Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:\n{GUIDE_RAW}/llms-full.txt\n"
         "Guiden beskriver en persons upplägg och är inget facit.\n"
         "Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.\nStäll en fråga i taget.\n\n"
         "Det här vill jag göra: ")
KURS = (f"Hjälp mig sätta upp det här projektet för en kurs. Läs och följ instruktionerna här:\n{GUIDE_RAW}/setup/kursprojekt.md\n\n"
        "Kursen:\nLärosäte:")
JOBB = (f"Hjälp mig sätta upp det här projektet för mitt jobb. Läs och följ instruktionerna här:\n{GUIDE_RAW}/setup/fokusprojekt.md\n\n"
        "Bakgrund:\n- Mall: jobbprojekt\n- Uppdraget, kunden eller rollen:\n- Arbetsplatsens regler för AI, om jag vet dem:")
BOLAG = (f"Hjälp mig sätta upp det här projektet för ett arbetsflöde i mitt företag. Läs och följ instruktionerna här:\n{GUIDE_RAW}/setup/fokusprojekt.md\n\n"
         "Bakgrund:\n- Mall: bolagsprojekt\n- Bolaget, hur många vi är och vilket konto vi har:\n- Uppgifter: (till exempel löpande bokföring, fakturering, moms)\n- Arbetsflödet:")


def privat(omr, mal):
    return (f"Hjälp mig sätta upp det här projektet för något privat. Läs och följ instruktionerna här:\n{GUIDE_RAW}/setup/fokusprojekt.md\n\n"
            f"Bakgrund:\n- Mall: privat projekt som i guiden\n- Området: {omr}\n- Det jag vill ha hjälp med: {mal}")


NY_UTANFOR = "Klistra in i en ny chatt utanför alla projekt."
NYTT_PROJ = "Skapa ett nytt projekt och klistra in i en ny chatt där."
I_PROJ = "Klistra in i en ny chatt i det projekt du använder mest."

PROMPTER = {
    "alla": ("Hela bilden", "Vet du inte var du ska börja? Claude frågar hur du arbetar och sätter upp ett första projekt. " + NY_UTANFOR, SETUP),
    "personligt": ("Ditt personliga AI-system", "Claude börjar med det du gör mest och bygger resten när det skaver. " + NY_UTANFOR, SETUP),
    "plugget": ("Plugget", "Ett projekt per kurs, klart på några minuter. " + NYTT_PROJ, KURS),
    "kurs": ("Ett kursprojekt", "Claude hittar lärplattformen och kursinfon själv. Du loggar bara in. " + NYTT_PROJ, KURS),
    "kursb": ("Ett kursprojekt till", "Samma prompt för varje kurs. " + NYTT_PROJ, KURS),
    "exjobb": ("Examensarbetet", "Börja som ett kursprojekt. Faserna kommer när du är där. " + NYTT_PROJ, KURS),
    "jobbet": ("Jobbet", "Ett projekt per uppdrag eller arbetsflöde, med det arbetsplatsen tillåter. " + NYTT_PROJ, JOBB),
    "veckorapport": ("Ett eget arbetsflöde", "Det du gör varje vecka, som ett projekt. " + NYTT_PROJ, JOBB),
    "kundanalys": ("Ett uppdrag", NYTT_PROJ, JOBB),
    "delat": ("Ett delat projekt", "Delade projekt ligger i jobbets konto. " + NYTT_PROJ, JOBB),
    "karriar": ("Karriär", NYTT_PROJ, privat("Karriär", "")),
    "jobbsok": ("Jobbsök", NYTT_PROJ, privat("Karriär", "jobbsök")),
    "cv": ("CV och nätverk", NYTT_PROJ, privat("Karriär", "CV, LinkedIn och nätverk")),
    "vardag": ("Vardag", NYTT_PROJ, privat("Vardag", "")),
    "mat": ("Mat och inköp", NYTT_PROJ, privat("Vardag", "matplanering och inköp")),
    "ekonomi": ("Privatekonomi", NYTT_PROJ, privat("Privatekonomi", "")),
    "sb": ("Second brain", "För dig som redan har några projekt som behöver samma sak. " + I_PROJ,
           BYGGA + "ett second brain som mina projekt delar"),
    "forv": ("Förvaltare", "För dig som redan har ett second brain. " + I_PROJ,
             BYGGA + "en förvaltare som håller ordning på mitt second brain"),
    "bolag": ("Bolagets AI-system", "För dig som driver eller leder ett företag. Börja med ett arbetsflöde, company brain växer ur projekten. " + NYTT_PROJ, BOLAG),
    "cb": ("Company brain", "Company brain växer ur bolagets projekt. Börja med ett arbetsflöde. " + NYTT_PROJ, BOLAG),
    "bforv": ("Bolagets förvaltare", "Kommer när bolaget har flera projekt. Börja med ett arbetsflöde. " + NYTT_PROJ, BOLAG),
    "delade": ("Delade projekt", "Ett projekt per kund eller uppdrag, i jobbets konto. " + NYTT_PROJ, JOBB),
    "kunda": ("Ett delat kundprojekt", NYTT_PROJ, JOBB),
    "kundb": ("Ett delat kundprojekt", NYTT_PROJ, JOBB),
    "intern": ("Ett internt projekt", NYTT_PROJ, JOBB),
    "kollegor": ("Kollegornas system", "Varje kollega bygger sitt eget, precis som du. " + NY_UTANFOR, SETUP),
}


NAMN = {
    "alla": "Hela bilden", "personligt": "Ditt system", "bolag": "Bolagets system", "plugget": "Plugget",
    "kurs": "Kurs A", "kursb": "Kurs B", "exjobb": "Examensarbete", "jobbet": "Jobbet", "veckorapport": "Veckorapport",
    "kundanalys": "Kundanalys", "delat": "Kund A, delat", "karriar": "Karriär", "jobbsok": "Jobbsök", "cv": "CV och nätverk",
    "vardag": "Vardag", "mat": "Mat och inköp", "ekonomi": "Privatekonomi", "sb": "Second brain", "forv": "Förvaltare",
    "cb": "Company brain", "bforv": "Bolagets förvaltare", "delade": "Delade projekt", "kunda": "Kund A", "kundb": "Kund B",
    "intern": "Intern", "kollegor": "Kollegorna",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    b, sm = bred(), smal()
    html = ('<div class="sy-ritning" aria-hidden="false">'
            + marker("sy-bred", b.svg()) + marker("sy-smal", sm.svg()) + "</div>\n")
    with open(os.path.join(OUT, "ritning.html"), "w") as f:
        f.write(html)
    data = {"forelder": FORALDER, "namn": NAMN, "prompter": {k: {"titel": t, "rad": r, "prompt": p} for k, (t, r, p) in PROMPTER.items()}}
    with open(os.path.join(OUT, "data.html"), "w") as f:
        f.write('<script type="application/json" id="sy-data">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>\n")
    print("skrev", OUT)


if __name__ == "__main__":
    main()
