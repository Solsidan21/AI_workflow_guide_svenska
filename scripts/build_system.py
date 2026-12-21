"""Bygger det zoombara systemdiagrammet (startsidan, docs/index.md).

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
    "jobbsok": "karriar", "mat": "vardag", "ekonomi": "vardag",
    "cb": "bolag", "bforv": "bolag", "delade": "bolag", "kunda": "delade", "kundb": "delade", "intern": "delade",
    "kollegor": "bolag", "analys": "alla",
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class W:
    """En ritning med kameraramar."""

    def __init__(s, w, h, cls):
        s.w, s.h, s.cls, s.o, s.kam, s.inre, s.later = w, h, cls, [], {"alla": [0, 0, w, h]}, [], []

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

    def proj(s, mal, x, y, w, h, title, size, sub=None, kind="proj", lod_text=None, kam=True, inner=None, cw=None):
        """Ett projekt: blå ruta med namn och en liten mapp (projektets material).
        Med inner öppnas rutan till ett kort när man zoomar in (kortet får rutans bredd)."""
        s.g(mal=mal)
        s.r(x, y, w, h, kind, rx=12)
        ut = f'data-frut="0.5,0.68" data-w="{w}" data-h="{h}" data-c="{x + w / 2:.1f},{y + h / 2:.1f}"' if inner else lod_text
        s.t(x + size * .8, y + size * 1.55, title, size, "pt", lod=ut, w="700")
        if sub:
            s.t(x + size * .8, y + size * 2.75, sub, size * .78, "s", lod=(ut + ' ' if inner else '') + 'data-in="1.3,1.7"' if not inner else ut)
        s.mapp(x + w - size * 2.9, y + size * .7, size / 17, lod=ut)
        if inner and inner[2].get("auto"):
            klocka(s, x + w - size * 3.9, y + size * 1.55, size * .5, lod=ut)
        if inner:
            fn, aspect, sp = inner
            cw = cw or w
            cx = x + w / 2 - cw / 2
            ch = cw / aspect
            cy = y + h / 2 - ch / 2
            s.later.append((mal, fn, (cx, cy, cw) + ((sp,) if sp is not None else ())))
            s.kam[mal] = [cx, cy, cw, ch]
            s.inre.append(mal)
        s.end()
        if kam and not inner:
            s.kam[mal] = [x, y, w, h]

    def svg(s):
        # Korten för projekt inifrån ritas sist, så att de ligger överst när man zoomat in.
        for mal, fn, args in s.later:
            s.a(f'<g class="mal" data-mal="{mal}">')
            fn(s, *args)
            s.a('</g>')
        s.later = []
        body = "\n".join(s.o)
        kam = esc(json.dumps(s.kam, separators=(",", ":")))
        return (f'<svg class="sy-svg {s.cls}" viewBox="0 0 {s.w} {s.h}" data-kam=\'{kam}\' data-inre="{" ".join(s.inre)}" '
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


# ---------------------------------------------------------------- nivå 3: projekt inifrån

# Ett projekt inifrån följer samma mall: något som kommer in (src), sammanhang som läses (ctx),
# dit resultatet går (dst), och projektets insida. Små etiketter ger AI-begreppen.
SPEC = {
    "kurs": dict(titel="Kursprojektet", sub="ett projekt för en kurs, i ditt konto",
                 src=("Lärplattformen", ["kursplan, föreläsningar,", "gamla tentor"], "ext"), src_l="laddas ned, blir text",
                 ctx=("Second brain", ["profil · terminen", "om du har ett, valfritt"], "sb"),
                 dst=("Examination", ["tenta, inlämning,", "presentation"], "ext"), dst_l="du lämnar in",
                 du="frågar, skriver, lämnar in", instr="vem du är, hur kursen examineras, vad Claude gör",
                 mapp=("Kursmappen", ["föreläsningar som text", "boken, ett kapitel per fil", "gamla tentor", "_original/ orörda"]),
                 tradar=["studieplan", "tentaplugg", "inlämning", "en tråd per sak"],
                 art="sammanfattningar · övningstentor · studieplanen",
                 note="PDF:er blir text en gång. Sedan räcker en kort fråga.",
                 auto=[("Söndagar, valfritt", "läser schemat, momenten och kalendern", "veckoplanen i kursmappen", "du justerar")],
                 kan="kursens kalender och schemat i TimeEdit"),
    "exjobb": dict(titel="Examensarbetet", sub="ett projekt för hela arbetet, i faser med respons emellan",
                 src=("Lärplattformen", ["riktlinjer, mall,", "bedömningskriterier"], "ext"), src_l="laddas ned, blir text",
                 ctx=("Källor och data", ["artiklar som text,", "rådata orörd"], "ext"),
                 dst=("Handledaren", ["respons efter varje fas,", "sist examinator"], "ext"), dst_l="du lämnar till",
                 du="väljer, skriver, bestämmer", instr="kraven, faserna, du är författaren",
                 mapp=("Exjobbsmappen", ["kraven som text", "planen och loggen", "källor, data, skript", "_original/ orörda"]),
                 tradar=["en tråd per fas", "inför handledning", "källor och metod"],
                 art="planen · analys och figurer · respons på din text",
                 note="Claude föreslår och förklarar. Du skriver och är författaren.",
                 auto=[("Söndagar", "läser planen, loggen och kalendern", "veckans steg före nästa grind", "du justerar")],
                 kan="nya artiklar på dina sökord, referenser i Zotero"),
    "veckorapport": dict(titel="Ett arbetsflöde: veckorapporten", sub="ett projekt för något du gör varje vecka, där jobbet tillåter",
                 src=("Mejl och kalender", ["veckans möten och", "beslut, via koppling"], "ext"), src_l="hämtas fredag morgon",
                 src_auto=True,
                 ctx=("Company brain", ["bolagets mallar, regler", "läses, kopieras inte"], "cb"),
                 dst=("Chefen", ["läser rapporten", "varje fredag"], "ext"), dst_l="du skickar",
                 du="granskar och skickar", instr="jobbets regler för AI, formatet, vem som läser",
                 mapp=("Arbetsmappen", ["förra veckornas rapporter", "veckans anteckningar", "mallen, _original/ orörda"]),
                 tradar=["en tråd per vecka", "förbereda ett möte", "öppna punkter"],
                 art="veckans rapport · utkast",
                 note="Kolla först vad arbetsplatsen tillåter. Utan koppling klistrar du in veckans punkter.",
                 auto=[("Fre 07", "läser veckans mejl, kalender och anteckningar", "utkast i formatet", "du granskar")],
                 kan="ärenden i Jira, Asana eller Linear"),
    "jobbsok": dict(titel="Jobbsök", sub="ett projekt i området Karriär, CV och nätverk ingår",
                 src=("Annonser", ["Platsbanken och jobbmejl,", "blir rader i arket"], "ext"), src_l="hämtas mån och tors",
                 src_auto=True,
                 ctx=("Second brain", ["profil · erfarenheter", "vad du lärt dig"], "sb"),
                 dst=("Arbetsgivaren", ["ansökan, intervju", "och kontakter"], "ext"), dst_l="du skickar",
                 du="väljer, skriver, skickar", instr="vad du söker, din ton, inget skickas utan ditt ja",
                 mapp=("Jobbmappen", ["grund-CV och erfarenheter", "brev och mallar", "skickat, per ansökan", "_original/ orörda"]),
                 tradar=["en tråd per ansökan", "intervjuträning", "nätverk och kontakter"],
                 art="anpassat CV · brev · förberedelser",
                 note="Allt om dig finns redan. Varje ansökan börjar inte från noll.",
                 auto=[("Mån och tors 07", "Platsbanken och jobbmejl", "nya rader i Annonser", "du väljer"),
                       ("Varje morgon", "mejl från bolagen", "status i Sökta", None)],
                 kan="intervjutider till kalendern, efter ditt ja"),
    "mat": dict(titel="Mat och inköp", sub="ett projekt i området Vardag",
                 src=("Det som tar slut", ["från vilken chatt som helst,", "blir en rad i loggen"], "ext"), src_l="du säger till",
                 ctx=("Second brain", ["profil · hushållet", "allergier, budget"], "sb"),
                 dst=("Matbutiken", ["Claude fyller korgen,", "du beställer"], "ext"), dst_l="väntar på ditt ja",
                 du="väljer, ändrar, beställer", instr="hushållet, vad ni inte äter, inget köps utan ditt ja",
                 mapp=("Matarket", ["lagret och loggen", "veckomeny · inköpslista", "recept som text", "_original/ orörda"]),
                 tradar=["vad ska jag laga i dag", "veckans meny", "fyll korgen"],
                 art="veckomeny · recept med egen twist",
                 note="Arket ligger i molnet, så att mobilen når det. Claude föreslår, du bestämmer.",
                 auto=[("Sön 16", "läser lagret och kalendern", "menyförslag och inköpslista", "du väljer"),
                       ("Mån 18", "läser den godkända listan", "fyller korgen, datorn på", "du beställer")],
                 kan="digitala kvitton som uppdaterar lagret"),
    "ekonomi": dict(titel="Privatekonomi", sub="ett projekt i området Vardag, med dina egna siffror",
                 src=("Kontoutdrag", ["du laddar ned, eller en", "egen koppling hämtar"], "ext"), src_l="laddas ned eller hämtas",
                 ctx=("Second brain", ["profil · mål", "det som är viktigt för dig"], "sb"),
                 dst=("Banken", ["sparande, betalningar,", "uppsägningar"], "ext"), dst_l="du gör själv",
                 du="laddar ned, förklarar, bestämmer", instr="kategorier, målet, bara läsa, inga råd",
                 mapp=("Ekonomimappen", ["ekonomiarket", "fasta kostnader", "_original/ kontoutdrag"]),
                 tradar=["månadskollen", "budgeten", "inför ett stort köp"],
                 art="månadsrapport · budget · lägesrapport",
                 note="Claude flyttar inga pengar. Ändringar i banken gör du.",
                 auto=[("Den 25:e", "läser kontoutdraget i mappen", "kategorier och avvikelser i arket", "du förklarar"),
                       ("Varje måndag", "läser fakturor i mejlen", "förfallodagar i arket", "du betalar")],
                 kan="kontoutdragen direkt från banken (PSD2)"),
    "forv": dict(k="forvk", tk="ft", titel="Förvaltaren", sub="ett eget projekt som äger second brain",
                 src=("Förslag", ["från projekten,", "väntar på beslut"], "proj"), src_l="samlas in varje natt",
                 src_auto=True,
                 ctx=("Lägesrapporter", ["projektens läge,", "läses, ändras inte"], "proj"),
                 dst=("Second brain", ["det som är", "fastställt"], "sb"), dst_l="du fastställer",
                 du="fastställer, säger ja", instr="vad som får ändras, hur förslag prövas",
                 mapp=("Loggen", ["vad som ändrats och varför", "upphävt markeras,", "raderas aldrig"]),
                 tradar=["städrunda", "fastställ förslag", "självvärdering"],
                 art="städförslag · lägesrapport",
                 note="Bara förvaltaren skriver i second brain. Det kallas en skrivare per dokument.",
                 auto=[("Varje natt", "läser förslag och lägesrapporter", "städförslag i loggen", "du fastställer")],
                 kan="morgonbrevet, utanför projekten, läser det städade"),
}
TAGG = {"instr": "systemprompt", "mapp": "kunskapsbas", "tradar": "chattar", "art": "resultat"}


def tagg(s, xr, y, txt, size):
    w = len(txt) * size * .56 + size * 1.2
    s.a(f'<rect class="tagg" x="{xr - w}" y="{y - size * 1.05}" width="{w}" height="{size * 1.5}" rx="{size * .75}"/>')
    s.t(xr - w / 2, y, txt, size, "tg", anchor="middle")


def klocka(s, cx, cy, r, lod=None):
    """En liten klocka: det som går av sig självt (schemalagda uppgifter)."""
    l_ = f' {lod}' if lod else ""
    s.a(f'<g class="klocka"{l_}><circle cx="{cx}" cy="{cy}" r="{r}"/>'
        f'<path d="M{cx} {cy - r * .55} V {cy} L {cx + r * .45} {cy + r * .3}"/></g>')


def bryt(txt, n):
    """Radbryter en text till rader på högst n tecken."""
    rader, rad = [], ""
    for w_ in txt.split():
        if rad and len(rad) + len(w_) + 1 > n:
            rader.append(rad)
            rad = ""
        rad += (" " if rad else "") + w_
    return rader + [rad]


def bakgrund(s, w, h):
    """En stor ogenomskinlig yta bakom ett öppet kort, så att syskonprojekten runt om inte syns igenom
    när kameran tar med mer än kortet. Tonas med kortet och släpper igenom klick."""
    s.a(f'<rect class="bakom" x="{-w * 2}" y="{-h * 2}" width="{w * 5}" height="{h * 5}"/>')


def kort_lod(w, aspect, x=0, y=0):
    return f'data-fr="0.6,0.82" data-w="{w}" data-h="{w / aspect:.1f}" data-c="{x + w / 2:.1f},{y + w / aspect / 2:.1f}"'


def inner_bred(s, X, Y, W, sp):
    """Ett projekt inifrån i lokala koordinater 1120 x 700."""
    sc = W / 1120
    s.a(f'<g transform="translate({X},{Y}) scale({sc})" {kort_lod(W, 1.6, X, Y)} class="niva3">')
    bakgrund(s, 1120, 700)
    s.r(0, 0, 1120, 700, "kort " + sp.get("k", ""), rx=40)
    s.t(40, 62, sp["titel"], 34, sp.get("tk", "pt"), w="700")
    s.t(40, 96, sp["sub"], 18, "s")
    s.r(800, 22, 290, 74, "du", rx=16)
    s.t(945, 54, "Du", 24, anchor="middle", w="700")
    s.t(945, 82, sp["du"], 16, "s", anchor="middle")
    for (n, subs, k), y, x in ((sp["src"], 150, 30), (sp["ctx"], 310, 30), (sp["dst"], 430, 850)):
        s.r(x, y, 240, 120, k, rx=16)
        s.t(x + 20, y + 40, n, 22, {"sb": "sbt", "cb": "cbt", "forv": "ft", "proj": "pt"}.get(k, ""), w="700")
        for i, t in enumerate(subs):
            s.t(x + 20, y + 68 + i * 22, t, 16, "s")
    auto = sp.get("auto")
    s.a(f'<rect class="b grans" x="300" y="130" width="520" height="{474 if auto else 540}" rx="26"/>')
    s.t(322, 162, "I projektet", 17, "s", w="600")
    s.r(320, 178, 480, 84, "inre", rx=14)
    s.t(340, 212, "Instruktioner", 22, "pt", w="700")
    tagg(s, 786, 212, TAGG["instr"], 13)
    s.t(340, 240, sp["instr"], 15, "s")
    s.r(320, 278, 232, 214, "inre", rx=14)
    s.t(340, 312, sp["mapp"][0], 22, "pt", w="700")
    tagg(s, 540, 342, TAGG["mapp"], 13)
    for i, t in enumerate(sp["mapp"][1]):
        s.t(340, 376 + i * 28, t, 15, "s")
    s.r(568, 278, 232, 214, "inre", rx=14)
    s.t(588, 312, "Trådar", 22, "pt", w="700")
    tagg(s, 788, 312, TAGG["tradar"], 13)
    for i, t in enumerate(sp["tradar"]):
        s.a(f'<rect class="bubbla" x="588" y="{336 + i * 30}" width="18" height="14" rx="4"/>')
        s.t(614, 348 + i * 30, t, 15, "s")
    s.r(320, 508, 480, 84, "inre", rx=14)
    s.t(340, 542, "Artefakter", 22, "pt", w="700")
    tagg(s, 786, 542, TAGG["art"], 13)
    s.t(340, 570, sp["art"], 15, "s")
    if auto:
        # noten flyttar till vänsterkolumnen, raden Av sig själv tar botten
        for i, r_ in enumerate(bryt(sp["note"], 26)):
            s.t(30, 500 + i * 22, r_, 15, "s", w="600")
        s.r(30, 608, 1060, 30 + 28 * len(auto), "auto", rx=16)
        klocka(s, 60, 638, 13)
        s.t(84, 644, "Av sig själv", 18, "pt", w="700")
        for i, (nar, las, skr, vant) in enumerate(auto):
            y = 644 + i * 28
            s.t(220, y, nar, 15, w="600")
            s.t(370, y, f"{las}  →  {skr}", 15, "s")
            if vant:
                bw = len(vant) * 8.4 + 30
                s.a(f'<rect class="vantar" x="{1074 - bw}" y="{y - 17}" width="{bw}" height="24" rx="12"/>')
                s.t(1074 - bw / 2, y, vant, 14, "vt", anchor="middle", w="600")
    else:
        s.t(320, 640, sp["note"], 17, "s", w="600")
    if sp.get("kan"):
        # det som också går att koppla, under mottagaren till höger
        s.t(850, 566, "Går också att koppla", 15, "pt", w="700")
        for i, r_ in enumerate(bryt(sp["kan"], 30)[:2]):
            s.t(850, 584 + i * 17, r_, 14, "s")
    s.line("M272 210 C 300 210 296 330 318 330", "write auto" if sp.get("src_auto") else "write")
    s.t(150, 140, sp["src_l"], 15, "s", anchor="middle")
    if sp.get("src_auto"):
        klocka(s, 150 - len(sp["src_l"]) * 4.2 - 16, 135, 9)
    s.line("M272 370 C 292 370 296 230 318 224", "read")
    s.t(150, 456, "läses", 15, "s", anchor="middle")
    s.line("M900 98 C 900 200 860 320 803 330", "you")
    s.line("M802 550 C 830 550 830 490 848 490", "write")
    s.line("M1040 98 V 428", "you")
    s.t(1028, 280, sp["dst_l"], 15, "s", anchor="end")
    s.a('</g>')


def inner_smal(s, X, Y, W, sp):
    """Ett projekt inifrån för mobilen i lokala koordinater 600 x 750."""
    sc = W / 600
    s.a(f'<g transform="translate({X},{Y}) scale({sc})" {kort_lod(W, .8, X, Y)} class="niva3">')
    bakgrund(s, 600, 750)
    s.r(0, 0, 600, 750, "kort " + sp.get("k", ""), rx=30)
    s.t(24, 46, sp["titel"] if len(sp["titel"]) < 26 else sp["titel"].split(": ")[-1].capitalize(), 28, sp.get("tk", "pt"), w="700")
    (sn, ss, sk), (cn, cs, ck), (dn, ds, dk) = sp["src"], sp["ctx"], sp["dst"]
    cls = {"sb": "sbt", "cb": "cbt", "forv": "ft", "proj": "pt"}
    s.r(24, 70, 300, 74, sk, rx=14)
    s.t(40, 100, sn, 21, cls.get(sk, ""), w="700")
    s.t(40, 126, ss[0].strip(", "), 14, "s")
    s.r(344, 70, 232, 74, "du", rx=14)
    s.t(460, 100, "Du", 21, anchor="middle", w="700")
    s.t(460, 126, sp["du"], 14, "s", anchor="middle")
    s.a('<rect class="b grans" x="24" y="170" width="552" height="440" rx="22"/>')
    s.r(42, 190, 516, 72, "inre", rx=12)
    s.t(60, 220, "Instruktioner", 21, "pt", w="700")
    tagg(s, 544, 220, TAGG["instr"], 13)
    s.t(60, 246, sp["instr"][:44], 14, "s")
    s.r(42, 276, 250, 184, "inre", rx=12)
    s.t(60, 306, sp["mapp"][0], 21, "pt", w="700")
    tagg(s, 280, 334, TAGG["mapp"], 12)
    for i, t in enumerate(sp["mapp"][1][:3]):
        s.t(60, 364 + i * 26, t[:24], 14, "s")
    s.r(308, 276, 250, 184, "inre", rx=12)
    s.t(326, 306, "Trådar", 21, "pt", w="700")
    tagg(s, 546, 306, TAGG["tradar"], 12)
    for i, t in enumerate(sp["tradar"][:3]):
        s.a(f'<rect class="bubbla" x="326" y="{334 + i * 28}" width="16" height="13" rx="4"/>')
        s.t(350, 346 + i * 28, t[:22], 14, "s")
    s.r(42, 474, 516, 72, "inre", rx=12)
    s.t(60, 504, "Artefakter", 21, "pt", w="700")
    tagg(s, 544, 504, TAGG["art"], 13)
    s.t(60, 530, sp["art"][:48], 14, "s")
    s.t(42, 586, sp["note"][:50], 15, "s", w="600")
    s.r(24, 640, 262, 90, ck, rx=14)
    s.t(40, 674, cn, 21, cls.get(ck, ""), w="700")
    s.t(40, 700, cs[0][:30], 14, "s")
    s.r(314, 640, 262, 90, dk, rx=14)
    s.t(330, 674, dn, 21, cls.get(dk, ""), w="700")
    s.t(330, 700, " ".join(ds)[:30], 14, "s")
    s.line("M120 146 V 158 H 33 V 366 H 40", "write")
    s.line("M500 146 V 158 H 567 V 366 H 560", "you")
    s.line("M155 638 V 612", "read")
    s.line("M445 548 V 638", "write")
    s.a('</g>')


SB_SORTER = [("Profil", "vem du är, mål,", "hur du lär dig"), ("Regler", "hur Claude arbetar,", "i alla projekt"),
             ("Uppgifter", "att göra, från", "alla områden"), ("Läge", "en lägesrapport", "per område"),
             ("Anteckningar", "idéer och det", "du lärt dig"), ("Förslag", "projekten föreslår,", "förvaltaren beslutar")]
BEGREPP = [("Kontext", "det Claude har framför sig när den svarar. Second brain är kontext som alla projekt delar."),
           ("Minne", "det som finns kvar mellan chattar. Här ligger det öppet, så du kan läsa och rätta det."),
           ("Var", "textfiler i ett privat repo på GitHub, så att du når det från datorn och mobilen.")]


def sb_bred(s, X, Y, W):
    """Second brain inifrån, lokala koordinater 1000 x 900."""
    sc = W / 1000
    s.a(f'<g transform="translate({X},{Y}) scale({sc})" {kort_lod(W, 1000 / 900, X, Y)} class="niva3">')
    bakgrund(s, 1000, 900)
    s.r(0, 0, 1000, 900, "kort sbk", rx=40)
    s.t(40, 64, "Second brain", 36, "sbt", w="700")
    s.t(40, 100, "delad kontext: det alla projekt läser innan Claude svarar", 19, "s")
    s.r(30, 150, 170, 170, "proj", rx=16)
    s.t(48, 190, "Projekten", 23, "pt", w="700")
    for i, t in enumerate(["kurs, jobb,", "karriär,", "vardag"]):
        s.t(48, 222 + i * 24, t, 16, "s")
    s.r(800, 150, 170, 170, "forv", rx=16)
    s.t(818, 190, "Förvaltaren", 23, "ft", w="700")
    for i, t in enumerate(["fastställer", "förslag och", "städar"]):
        s.t(818, 222 + i * 24, t, 16, "s")
    for i, (n, a, b) in enumerate(SB_SORTER):
        x, y = 270 + (i % 2) * 248, 140 + (i // 2) * 146
        s.r(x, y, 232, 130, "sort", rx=14)
        s.t(x + 18, y + 38, n, 21, "sbt", w="700")
        s.t(x + 18, y + 72, a, 15, "s")
        s.t(x + 18, y + 94, b, 15, "s")
    s.line("M268 210 H 204", "read")
    s.t(236, 196, "läser", 15, "s", anchor="middle")
    s.line("M204 290 C 236 290 236 360 268 360", "write")
    s.t(236, 344, "föreslår", 15, "s", anchor="end")
    s.line("M752 235 H 796", "own")
    s.t(775, 220, "äger", 15, "s", anchor="middle")
    s.r(30, 600, 940, 270, "not", rx=18)
    for i, (n, t) in enumerate(BEGREPP):
        y = 660 + i * 76
        s.a(f'<rect class="tagg sbtag" x="54" y="{y - 24}" width="120" height="36" rx="18"/>')
        s.t(114, y, n, 17, "sbt", anchor="middle", w="700")
        words, rad, rader = t.split(), "", []
        for w_ in words:
            if len(rad) + len(w_) > 72:
                rader.append(rad); rad = ""
            rad += (" " if rad else "") + w_
        rader.append(rad)
        for j, r_ in enumerate(rader):
            s.t(196, y - (len(rader) - 1) * 11 + j * 23, r_, 17)
    s.a('</g>')


def sb_smal(s, X, Y, W):
    """Second brain inifrån för mobilen, lokala koordinater 600 x 750."""
    sc = W / 600
    s.a(f'<g transform="translate({X},{Y}) scale({sc})" {kort_lod(W, .8, X, Y)} class="niva3">')
    bakgrund(s, 600, 750)
    s.r(0, 0, 600, 750, "kort sbk", rx=30)
    s.t(24, 48, "Second brain", 30, "sbt", w="700")
    s.t(24, 78, "delad kontext för alla projekt", 16, "s")
    s.r(24, 100, 262, 70, "proj", rx=12)
    s.t(40, 132, "Projekten", 20, "pt", w="700")
    s.t(40, 156, "läser och föreslår", 14, "s")
    s.r(314, 100, 262, 70, "forv", rx=12)
    s.t(330, 132, "Förvaltaren", 20, "ft", w="700")
    s.t(330, 156, "fastställer och städar", 14, "s")
    s.line("M155 172 V 196", "read")
    s.line("M445 172 V 196", "own")
    for i, (n, a, b) in enumerate(SB_SORTER):
        x, y = 24 + (i % 2) * 290, 198 + (i // 2) * 104
        s.r(x, y, 262, 92, "sort", rx=12)
        s.t(x + 14, y + 30, n, 19, "sbt", w="700")
        s.t(x + 14, y + 56, a, 13.5, "s")
        s.t(x + 14, y + 76, b, 13.5, "s")
    s.r(24, 518, 552, 212, "not", rx=14)
    for i, (n, t) in enumerate(BEGREPP):
        y = 556 + i * 64
        s.t(40, y, n, 16, "sbt", w="700")
        words, rad, rader = t.split(), "", []
        for w_ in words:
            if len(rad) + len(w_) > 54:
                rader.append(rad); rad = ""
            rad += (" " if rad else "") + w_
        rader.append(rad)
        for k, r_ in enumerate(rader[:2]):
            s.t(40, y + 22 + k * 19, r_, 13.5, "s")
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
    s.r(80, 280, 300, 470, "omrade valfri hit", rx=22)
    s.t(100, 320, "Plugget", 26, lod='data-frut="0.85,1.05" data-w="300"', w="700")
    s.end()
    s.kam["plugget"] = [80, 280, 300, 470]
    s.g("omr")
    s.g(None, mal="kurs")
    s.r(100, 340, 260, 162.5, "proj start", rx=12)
    KU = 'data-frut="0.5,0.68" data-w="260" data-h="162.5" data-c="230,421"'
    s.t(116, 372, "Kurs A", 19, "pt", lod=KU, w="700")
    s.t(116, 398, "ett projekt per kurs", 15, "s", lod='data-in="1.3,1.7" ' + KU)
    s.mapp(306, 352, 1.1, lod=KU)
    s.t(116, 488, "börja här", 15, "pt", lod=KU, w="600")
    s.later.append(("kurs", inner_bred, (100, 340, 260, SPEC["kurs"])))
    s.end()
    s.kam["kurs"] = [100, 340, 260, 162.5]
    s.inre.append("kurs")
    s.proj("kursb", 100, 520, 260, 90, "Kurs B", 19)
    s.proj("exjobb", 100, 628, 260, 90, "Examensarbete", 19, sub="när det är dags", kind="proj streck", inner=(inner_bred, 1.6, SPEC["exjobb"]))
    s.end()

    # Karriär
    s.g("omr", mal="karriar")
    s.r(80, 780, 300, 250, "omrade valfri hit", rx=22)
    s.t(100, 820, "Karriär", 26, lod='data-frut="0.85,1.05" data-w="300"', w="700")
    s.end()
    s.kam["karriar"] = [80, 780, 300, 250]
    s.g("omr")
    s.proj("jobbsok", 100, 836, 260, 172, "Jobbsök", 19, sub="CV och nätverk ingår", inner=(inner_bred, 1.6, SPEC["jobbsok"]))
    s.end()

    # förvaltare och second brain
    s.g("sb", mal="forv")
    s.r(410, 280, 300, 150, "forv", rx=18)
    FU = 'data-frut="0.5,0.68" data-w="300" data-h="150" data-c="560,355"'
    s.t(430, 324, "Förvaltare", 26, "ft", lod=FU, w="700")
    s.t(430, 354, "ett eget projekt som äger second brain", 15, "s", lod=FU)
    s.t(430, 380, "städar och fastställer", 16, "s", lod=L2 + " " + FU)
    s.t(430, 402, "förslag från projekten", 16, "s", lod=L2 + " " + FU)
    s.later.append(("forv", inner_bred, (410, 355 - 93.75, 300, SPEC["forv"])))
    s.end()
    s.kam["forv"] = [410, 355 - 93.75, 300, 187.5]
    s.inre.append("forv")
    s.g("sb")
    s.line("M560 430 V 480", "own")
    s.end()
    s.g("sb", mal="sb")
    s.r(410, 480, 300, 270, "sb", rx=20)
    SU = 'data-frut="0.5,0.68" data-w="300" data-h="270" data-c="560,615"'
    s.t(430, 526, "Second brain", 30, "sbt", lod=SU, w="700")
    s.t(430, 560, "det projekten delar", 17, "s", lod=SU)
    for i, t in enumerate(["profil · regler", "uppgifter · läge", "anteckningar och idéer"]):
        s.t(430, 600 + i * 28, t, 17, lod=L2 + " " + SU)
    s.t(430, 726, "ett privat repo på GitHub", 15, "s", lod=L2 + " " + SU)
    s.later.append(("sb", sb_bred, (410, 480, 300)))
    s.end()
    s.kam["sb"] = [410, 480, 300, 270]
    s.inre.append("sb")

    # Vardag
    s.g("omr", mal="vardag")
    s.r(410, 780, 300, 250, "omrade valfri hit", rx=22)
    s.t(430, 820, "Vardag", 26, lod='data-frut="0.85,1.05" data-w="300"', w="700")
    s.end()
    s.kam["vardag"] = [410, 780, 300, 250]
    s.g("omr")
    s.proj("mat", 430, 836, 260, 80, "Mat och inköp", 19, inner=(inner_bred, 1.6, SPEC["mat"]))
    s.proj("ekonomi", 430, 928, 260, 80, "Privatekonomi", 19, inner=(inner_bred, 1.6, SPEC["ekonomi"]))
    s.end()

    # Jobbet
    s.g("jobb", mal="jobbet")
    s.r(740, 280, 300, 750, "omrade valfri hit", rx=22)
    s.t(760, 320, "Jobbet", 26, lod='data-frut="0.85,1.05" data-w="300"', w="700")
    s.t(760, 346, "dina egna arbetsflöden", 16, "s", lod=L2)
    s.end()
    s.kam["jobbet"] = [740, 280, 300, 750]
    s.g("jobb")
    s.proj("veckorapport", 760, 366, 260, 90, "Veckorapport", 19, inner=(inner_bred, 1.6, SPEC["veckorapport"]))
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
    s.r(50, 280, 430, 680, "omrade valfri hit", rx=28)
    s.t(74, 332, "Plugget", 40, lod='data-frut="0.85,1.05" data-w="430"', w="700")
    s.end()
    s.kam["plugget"] = [50, 280, 430, 680]
    s.g("omr")
    s.g(None, mal="kurs")
    s.r(65, 350, 400, 500, "proj start", rx=16)
    KU = 'data-frut="0.5,0.68" data-w="400" data-h="500" data-c="265,600"'
    s.t(90, 400, "Kurs A", 34, "pt", lod=KU, w="700")
    s.t(90, 440, "ett projekt per kurs", 24, "s", lod='data-in="1.25,1.6" ' + KU)
    s.mapp(380, 370, 1.8, lod=KU)
    s.t(90, 820, "börja här", 26, "pt", lod=KU, w="600")
    s.later.append(("kurs", inner_smal, (65, 350, 400, SPEC["kurs"])))
    s.end()
    s.kam["kurs"] = [65, 350, 400, 500]
    s.inre.append("kurs")
    s.proj("kursb", 65, 866, 195, 80, "Kurs B", 26)
    s.proj("exjobb", 270, 866, 195, 80, "Exjobb", 26, kind="proj streck", inner=(inner_smal, .8, SPEC["exjobb"]))
    s.end()

    # förvaltare, second brain, karriär
    s.g("sb", mal="forv")
    s.r(510, 280, 440, 140, "forv", rx=22)
    FU = 'data-frut="0.5,0.68" data-w="440" data-h="140" data-c="730,350"'
    s.t(534, 336, "Förvaltare", 38, "ft", lod=FU, w="700")
    s.t(534, 376, "äger second brain", 24, "s", lod=FU)
    s.later.append(("forv", inner_smal, (510, 350 - 275, 440, SPEC["forv"])))
    s.end()
    s.kam["forv"] = [510, 350 - 275, 440, 550]
    s.inre.append("forv")
    s.g("sb")
    s.line("M730 420 V 446", "own")
    s.end()
    s.g("sb", mal="sb")
    s.r(510, 446, 440, 254, "sb", rx=24)
    SU = 'data-frut="0.5,0.68" data-w="440" data-h="254" data-c="730,573"'
    s.t(534, 504, "Second brain", 42, "sbt", lod=SU, w="700")
    s.t(534, 544, "det projekten delar", 24, "s", lod=SU)
    s.t(534, 596, "profil · regler", 24, lod=L2 + " " + SU)
    s.t(534, 632, "uppgifter · läge", 24, lod=L2 + " " + SU)
    s.t(534, 668, "anteckningar", 24, lod=L2 + " " + SU)
    s.later.append(("sb", sb_smal, (510, 573 - 275, 440)))
    s.end()
    s.kam["sb"] = [510, 573 - 275, 440, 550]
    s.inre.append("sb")
    s.g("omr", mal="karriar")
    s.r(510, 730, 440, 230, "omrade valfri hit", rx=28)
    s.t(534, 780, "Karriär", 38, lod='data-frut="0.85,1.05" data-w="440"', w="700")
    s.end()
    s.kam["karriar"] = [510, 730, 440, 230]
    s.g("omr")
    s.proj("jobbsok", 526, 806, 410, 130, "Jobbsök", 25, sub="CV och nätverk ingår", inner=(inner_smal, .8, SPEC["jobbsok"]), cw=420)
    s.end()

    # Vardag och Jobbet
    s.g("omr", mal="vardag")
    s.r(50, 990, 430, 400, "omrade valfri hit", rx=28)
    s.t(74, 1042, "Vardag", 40, lod='data-frut="0.85,1.05" data-w="430"', w="700")
    s.end()
    s.kam["vardag"] = [50, 990, 430, 400]
    s.g("omr")
    s.proj("mat", 70, 1066, 390, 140, "Mat och inköp", 28, inner=(inner_smal, .8, SPEC["mat"]))
    s.proj("ekonomi", 70, 1224, 390, 140, "Privatekonomi", 28)
    s.end()
    s.g("jobb", mal="jobbet")
    s.r(510, 990, 440, 400, "omrade valfri hit", rx=28)
    s.t(534, 1042, "Jobbet", 40, lod='data-frut="0.85,1.05" data-w="440"', w="700")
    s.end()
    s.kam["jobbet"] = [510, 990, 440, 400]
    s.g("jobb")
    s.proj("veckorapport", 526, 1062, 408, 92, "Veckorapport", 27, inner=(inner_smal, .8, SPEC["veckorapport"]))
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
BYGGA = (f"Jag vill bygga vidare på mitt AI-system. Läs AI-workflowguide på svenska:\n{GUIDE_RAW}/llms-full.txt\n"
         "Guiden beskriver en persons AI-system och är inget facit.\n"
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


def mall(vad, fil, rader):
    """Prompt för ett projekt med en mall i setup/mallar/. Prompten är kort, mallen bär resten.
    rader: bakgrundsrader att fylla i, till exempel ["Det jag vill ha hjälp med:"]."""
    return (f"Hjälp mig sätta upp det här projektet för {vad}. Läs och följ instruktionerna här:\n{GUIDE_RAW}/setup/fokusprojekt.md\n\n"
            f"Bakgrund:\n- Mall: {GUIDE_RAW}/setup/mallar/{fil}\n" + "\n".join("- " + r for r in rader))


# Analysera mitt system: för den som redan har ett AI-system. Börjar ordagrant med bygga-vidare-prompten.
ANALYS = (BYGGA + "Analysera mitt system. Jämför det med hela bilden på guidens startsida (projekt, second brain, förvaltare) "
          "och säg vad jag redan har, vad som saknas och vad som är värt att bygga härnäst. Allt behöver inte byggas.")

# Second brain är inget projekt, så prompten pekar direkt på second-brain.md i stället för på mall().
SB = (f"Hjälp mig sätta upp ett second brain som mina projekt delar. Läs och följ instruktionerna här:\n{GUIDE_RAW}/setup/second-brain.md\n\n"
      "Bakgrund:\n- Mina projekt:\n- Det som behövs i flera av dem:")
NY_UTANFOR = "Klistra in i en ny chatt utanför alla projekt."
NYTT_PROJ = "Skapa ett nytt projekt och klistra in i en ny chatt där."
I_PROJ = "Klistra in i en ny chatt i det projekt du använder mest."

PROMPTER = {
    "alla": ("Hela bilden", "Vet du inte var du ska börja? Claude frågar hur du arbetar och sätter upp ett första projekt. " + NY_UTANFOR, SETUP),
    "personligt": ("Ditt personliga AI-system", "Claude börjar med det du gör mest och bygger resten när det skaver. " + NY_UTANFOR, SETUP),
    "plugget": ("Plugget", "Ett projekt per kurs, klart på cirka 6 minuter. " + NYTT_PROJ, KURS),
    "kurs": ("Ett kursprojekt", "Claude hittar lärplattformen och kursinfon själv. Du loggar bara in. " + NYTT_PROJ, KURS),
    "kursb": ("Ett kursprojekt till", "Samma prompt för varje kurs. " + NYTT_PROJ, KURS),
    "exjobb": ("Examensarbetet", "Ett projekt för hela arbetet. Claude hämtar kraven och gör planen med dig, du är författaren. " + NYTT_PROJ,
               mall("ett examensarbete", "examensarbete.md", ["Lärosäte och program:", "Ensam eller i grupp:", "Var jag är i arbetet:"])),
    "jobbet": ("Jobbet", "Ett projekt per uppdrag eller arbetsflöde, med det arbetsplatsen tillåter. " + NYTT_PROJ, JOBB),
    "veckorapport": ("Ett eget arbetsflöde", "Det du gör varje vecka, som ett projekt. Claude frågar först vad arbetsplatsen tillåter. " + NYTT_PROJ,
                     mall("något som återkommer på mitt jobb", "arbetsflode.md",
                          ["Det som återkommer: (till exempel veckorapporten till chefen)",
                           "Arbetsplatsens regler för AI och om jobbet har ett eget Claude-konto, om jag vet:"])),
    "kundanalys": ("Ett uppdrag", "Ett projekt per uppdrag eller kund, med det arbetsplatsen tillåter. " + NYTT_PROJ, JOBB),
    "delat": ("Ett delat projekt", "Delade projekt skapas i jobbets konto (Team eller Enterprise) av den som äger projektet, "
              "och kollegorna bjuds in. Är det du, skapa det där och klistra in i en ny chatt i projektet.",
              JOBB + "\n- Vi som delar projektet:"),
    "karriar": ("Karriär", "Ett projekt för jobbsök, CV och nätverk. " + NYTT_PROJ,
                mall("min karriär", "karriar.md", ["Det jag vill ha hjälp med: (jobbsök, CV, nätverk eller intervjuer)"])),
    "jobbsok": ("Jobbsök", "CV, LinkedIn och nätverk ingår. " + NYTT_PROJ,
                mall("mitt jobbsök", "karriar.md", ["Det jag söker: (roll, ort, när)", "Det som skaver mest i dag:"])),
    "vardag": ("Vardag", "Börja med det som tar mest tid, oftast maten. " + NYTT_PROJ,
               mall("vardagen", "mat.md", ["Det som tar mest tid i vardagen:"])),
    "mat": ("Mat och inköp", "Veckomeny, lagret och inköpslistan, nåbart från mobilen. " + NYTT_PROJ,
            mall("maten och inköpen", "mat.md", ["Vilka som äter hemma:", "Det jag vill ha hjälp med: (till exempel veckomeny, inköpslista, beställa hem)"])),
    "ekonomi": ("Privatekonomi", "Överblick, budget och månadskoll med dina egna kontoutdrag, nedladdade eller via en egen koppling. " + NYTT_PROJ,
                mall("min privatekonomi", "privatekonomi.md", ["Hur jag håller koll på pengarna i dag:", "Det jag vill ha hjälp med först:"])),
    "sb": ("Second brain", "För dig som har flera projekt som behöver samma sak. " + I_PROJ, SB),
    "forv": ("Förvaltare", "För dig som har ett second brain och flera projekt som läser det. " + NYTT_PROJ,
             mall("att förvalta mitt second brain", "forvaltare.md",
                  ["Var mitt second brain ligger:", "Projekten som läser det:", "Det som skaver:"])),
    "bolag": ("Bolagets AI-system", "För dig som driver eller leder ett företag. Börja med ett arbetsflöde, company brain växer ur projekten. " + NYTT_PROJ, BOLAG),
    "cb": ("Company brain", "Company brain växer ur bolagets projekt. Börja med ett arbetsflöde. " + NYTT_PROJ, BOLAG),
    "bforv": ("Bolagets förvaltare", "Kommer när bolaget har flera projekt. Börja med ett arbetsflöde. " + NYTT_PROJ, BOLAG),
    "delade": ("Delade projekt", "Ett projekt per kund eller uppdrag, i jobbets konto. " + NYTT_PROJ, JOBB),
    "kunda": ("Ett delat kundprojekt", NYTT_PROJ, JOBB),
    "kundb": ("Ett delat kundprojekt", NYTT_PROJ, JOBB),
    "intern": ("Ett internt projekt", NYTT_PROJ, JOBB),
    "analys": ("Analysera mitt system", "Claude frågar hur ditt system ser ut, jämför det med hela bilden och föreslår ett nästa steg. " + NY_UTANFOR, ANALYS),
    "kollegor": ("Kollegornas system", "Varje kollega bygger sitt eget, precis som du. " + NY_UTANFOR, SETUP),
}


NAMN = {
    "alla": "Hela bilden", "personligt": "Ditt system", "bolag": "Bolagets system", "plugget": "Plugget",
    "kurs": "Kurs A", "kursb": "Kurs B", "exjobb": "Examensarbete", "jobbet": "Jobbet", "veckorapport": "Veckorapport",
    "kundanalys": "Kundanalys", "delat": "Kund A, delat", "karriar": "Karriär", "jobbsok": "Jobbsök",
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
