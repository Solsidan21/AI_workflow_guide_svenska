"""Bygger kontextdiagrammen till exempelsidorna.

Diagrammen ritas av scripts/diagram/lib.py med innehållet i scripts/diagram/data.py
(samma generator som artefakten Mallar som kontextdiagram). Resultatet skrivs som
HTML-snuttar till diagram/<persona>/ och tas in i sidorna med pymdownx.snippets.

Kör: python3 scripts/build_diagrams.py
"""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "diagram"))
import lib
from data import PERSONAS, STUDENT_PLACES, STUDENT_MOMENTS, STUDENT_FLOWS, EXTRA

PERSONAS[0]["projects"][0].update(places=STUDENT_PLACES, moments=STUDENT_MOMENTS, flows=STUDENT_FLOWS)
for p in PERSONAS:
    for pr in p["projects"]:
        pr.update(EXTRA.get(pr["id"], {}))

OUT = os.path.join(os.path.dirname(HERE), "diagram")
LEG = ('<span class="legend">'
       '<span><span class="sw"></span>äger och skriver</span>'
       '<span><span class="sw" style="border-top:2px dashed #9aa3b5"></span>läser</span>'
       '<span><span class="sw" style="border-top:2px dotted #d9730d"></span>föreslår</span>'
       '<span><span class="sw" style="border-top:2px solid #2a5bd7"></span>skriver eller använder koppling</span>'
       '<span><span class="sw" style="border-top:2px dashed #3ecf9e"></span>du, för hand</span>'
       '</span>')


def fig(svg, cls="kd", legend=True, attrs=""):
    # En rad per snutt, så att Markdown inte bryter sönder SVG:n.
    svg = " ".join(line.strip() for line in svg.splitlines())
    return f'<figure class="{cls}"{attrs}>{svg}{LEG if legend else ""}</figure>\n'


def slug(s):
    t = s.lower()
    for a, b in (("å", "a"), ("ä", "a"), ("ö", "o"), ("é", "e")):
        t = t.replace(a, b)
    return "".join(c if c.isalnum() else "-" for c in t).strip("-")


# Bara personamapparna byggs om. Andra mappar i diagram/ (till exempel min-setup) är handskrivna.
for p in PERSONAS:
    d = os.path.join(OUT, p["id"])
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    w = lambda name, html: open(os.path.join(d, name), "w").write(html)
    w("n1.html", fig(lib.level1(p["l1"])))
    for pr in p["projects"]:
        b = pr["id"]
        w(f"{b}-n2.html", fig(lib.level2(pr["l2"])))
        if "places" in pr:
            w(f"{b}-n3.html", fig(lib.places(pr["places"])))
        else:
            w(f"{b}-n3.html", fig(lib.level3(pr["l3"])))
        for m in pr.get("moments", []):
            w(f"{b}-moment-{slug(m['title'])}.html",
              fig(lib.moment(m), "kd mom", False, f' data-moment="{slug(m["title"])}"'))
        for f in pr.get("flows", []):
            w(f"{b}-flode-{slug(f['title'])}.html", fig(lib.swim(f), "kd flode", False))
# Nybörjarvarianten på studentsidan: bara kursprojektet, utan second brain och interna ord.
START = dict(PERSONAS[0]["projects"][0]["l2"])
START.update(aria="Ett kursprojekt: instruktioner, minne, arbetsytan och kursmappen. Materialet kommer från lärplattformen. Streckat till vänster ett valfritt second brain för senare.",
             du="pluggar", sub="ett projekt i Claude-appen",
             boxes=[("Instruktioner", "hur Claude ska", "hjälpa dig"), ("Minne", "kursfakta som", "datum och kursbok"),
                    ("Arbetsytan", "där du pluggar,", "en chatt per pass"), ("Kursmappen", "hela kursen som text,", "på din dator")],
             sb=[], sb_valfritt=["när du har flera kurser:", "din profil och terminens", "datum, som ett ark eller", "två filer i en mapp"], ext=[("Lärplattformen", "till exempel Canvas", None, "läser")])
open(os.path.join(OUT, "student", "student-projekt-n2-start.html"), "w").write(fig(lib.level2(START), legend=False))
# Nybörjarvarianter för de andra exempelsidorna, samma form som studentens.
def start(persona, idx, namn, **kw):
    pr = [p for p in PERSONAS if p["id"] == persona][0]["projects"][idx]
    d = dict(pr["l2"]); d.update(sb=[], **kw)
    open(os.path.join(OUT, persona, f"{namn}-n2-start.html"), "w").write(fig(lib.level2(d), legend=False))

start("anstalld", 0, "anstalld-projekt",
      aria="Ett uppdrag på jobbet: instruktioner, minne, arbetsytan och uppdragsmappen, som är uppdragets project brain. Till höger bolagets company brain, om arbetsgivaren har ett, som projektet bara läser. Streckat till vänster ditt eget second brain, valfritt, med hur du jobbar men aldrig bolagets data.",
      du="arbetar", sub="ett projekt på jobbets konto",
      boxes=[("Instruktioner", "bolagets format", "och dina regler"), ("Minne", "kunden, frågan,", "vem som granskar"), ("Arbetsytan", "där du arbetar,", "en chatt per uppgift"), ("Uppdragsmappen", "uppdragets", "project brain")],
      sb_valfritt=["ditt eget: hur du", "jobbar och", "vill ha hjälp. Aldrig", "bolagets data."],
      ext=[("Company brain", "om arbetsgivaren har ett", "läser", "läser"), ("Bolagets filer", "SharePoint eller Drive", "koppling", "båda")])
start("smaforetagare", 0, "smaforetagare-projekt",
      aria="Ett arbetsflöde i bolaget: instruktioner, minne, arbetsytan och underlaget. Streckat till vänster bolagets company brain, som du äger och som kommer när fler delar behöver samma sak.",
      du="driver bolaget", sub="ett projekt för ett arbetsflöde",
      boxes=[("Instruktioner", "hur bolaget", "gör det här"), ("Minne", "kunder, priser,", "vem gör vad"), ("Arbetsytan", "där arbetet görs,", "en chatt per uppgift"), ("Underlaget", "flödets", "project brain")],
      sb_titel="Company brain", sb_etikett="senare, du äger det",
      sb_valfritt=["när fler delar behöver", "samma regler, priser", "och mallar. Ett ark", "eller filer i en mapp."])
start("privatliv", 0, "privat-karriar",
      aria="Ett område i privatlivet, här Karriär: instruktioner, minne, arbetsytan och mappen. Streckat till vänster ett valfritt second brain för när flera områden behöver samma sak.",
      sub="ett projekt för ett område",
      sb_valfritt=["när flera områden", "behöver samma sak:", "din profil och dina", "regler, ett ark eller", "filer i en mapp."])
print("klart:", sorted(os.listdir(OUT)))
for p in sorted(os.listdir(OUT)):
    print(p, sorted(os.listdir(os.path.join(OUT, p))))
# Översikten överst på exempelsidorna: hela systemet utifrån, vinsterna i bilden.
OVERSIKT = {
    "anstalld": ("anstalld-oversikt", dict(
        aria="Översikt: du och ditt uppdragsprojekt på jobbets konto. Bolagets filer och, om arbetsgivaren har ett, bolagets company brain går in. Leveranser i ert format och svar på korta frågor kommer ut. Vinsterna: 1 du slipper förklara bakgrunden, 2 svar i ert format, 3 hela uppdraget på ett ställe, 4 jobbets data stannar på jobbet.",
        du="arbetar", konto="Jobbets konto", nasta="anstalld-projekt",
        projekt="Uppdragsprojektet", projekt_sub="ett projekt per uppdrag",
        inuti=["Instruktioner", "Minne", "Arbetsytan", "Uppdragsmappen"],
        **{"in": [("Bolagets filer", "SharePoint eller Drive", False), ("Company brain", "om arbetsgivaren har ett", True)]},
        ut=[("Leveranser", "rapporter och utkast"), ("Svar", "på en kort fråga")],
        syskon=["Uppdrag 2", "Uppdrag 3"],
        klistras=["bakgrunden", "riktlinjerna", "förra rapporten"],
        platser=[0, 1, 3, 2],
        utan_rubrik="Utan projekt: varje chatt börjar från noll",
        ut_utan=[("Svar", "gäller bara där")],
        vinster=[("Slipper förklara bakgrunden", ["i stället för att klistra in", "den i varje chatt"], ["Bakgrunden klistras", "in i varje chatt"], [1, 3]),
                 ("Svar i ert format", ["i stället för allmänna svar", "som du skriver om"], ["Allmänna svar som", "du skriver om"], 0),
                 ("Hela uppdraget samlat", ["en chatt per uppgift i stället", "för lösa chattar överallt"], ["Uppdraget utspritt", "i lösa chattar"], 2),
                 ("Jobbets data på jobbet", ["allt ligger på jobbets konto,", "inget i ditt privata"], ["Lätt att jobbet hamnar", "i ditt privata konto"], "konto")])),
    "student": ("student-oversikt", dict(
        aria="Översikt: du och ditt kursprojekt i Claude-appen. Material från lärplattformen och kursens webbsida går in. En studieplan och svar som följer kursen kommer ut. Vinsterna: 1 en kort fråga räcker, 2 svar som följer din kurs, 3 anpassat efter examinationen, 4 mindre användning per fråga.",
        du="pluggar", konto="Claude-appen", nasta="student-projekt",
        projekt="Kursprojektet", projekt_sub="ett projekt per kurs",
        inuti=["Instruktioner", "Minne", "Arbetsytan", "Kursmappen"],
        **{"in": [("Lärplattformen", "till exempel Canvas", False), ("Kursens webbsida", "kursplan och gamla tentor", False)]},
        ut=[("Studieplan", "efter hur kursen examineras"), ("Svar", "som följer kursboken")],
        syskon=["Kurs 2", "Kurs 3"],
        klistras=["kursinfo", "PDF:erna", "gamla tentor"],
        utan_rubrik="Utan projekt: varje chatt börjar från noll",
        ut_utan=[("Svar", "gäller bara där")],
        vinster=[("En kort fråga räcker", ["i stället för att förklara", "kursen i varje chatt"], ["Kursen förklaras", "i varje chatt"], 1),
                 ("Svar som följer din kurs", ["rätt kapitel och begrepp", "i stället för allmänna svar"], ["Allmänna svar som inte", "följer kursboken"], 3),
                 ("Anpassat efter examinationen", ["tenta, inlämning eller", "presentation"], ["Samma upplägg oavsett", "hur kursen examineras"], 0),
                 ("Mindre användning per fråga", ["materialet är redan text,", "PDF:erna läses inte om"], ["PDF:erna läses om", "i varje chatt"], 3)])),
    "smaforetagare": ("smaforetagare-oversikt", dict(
        aria="Översikt: du och ett projekt för bolagets ekonomi. Kvitton och fakturor går in, och senare bolagets company brain. Bokföringsunderlag och svar kommer ut. Vinsterna: 1 du slipper klistra in samma sak, 2 svar som går att följa tillbaka, 3 du har kvar kontrollen, 4 ett company brain som du äger.",
        du="driver bolaget", konto="Bolagets konto", nasta="smaforetagare-projekt",
        projekt="Ekonomiprojektet", projekt_sub="ett projekt per arbetsflöde",
        inuti=["Instruktioner", "Minne", "Arbetsytan", "Underlaget"],
        **{"in": [("Kvitton och fakturor", "som PDF, mejl eller foto", False), ("Company brain", "senare, du äger det", True)]},
        ut=[("Bokföringsunderlag", "med källa till varje rad"), ("Svar", "på en kort fråga")],
        syskon=["Offerter", "Personal"],
        klistras=["prislistan", "kunderna", "kvittot"],
        utan_rubrik="Utan projekt: varje chatt börjar från noll",
        ut_utan=[("Svar", "gäller bara där")],
        platser=[0, 1, 3, 2],
        vinster=[("Slipper klistra in samma sak", ["priser och kunder finns redan", "i stället för att klistras in"], ["Priser och kunder", "klistras in igen"], 1),
                 ("Svar du kan följa tillbaka", ["till kvittot eller fakturan,", "i stället för svar utan källa"], ["Svar utan källa", "som du måste kolla"], 3),
                 ("Du har kvar kontrollen", ["originalen orörda,", "du godkänner"], ["Svårt att se vad", "som har ändrats"], 0),
                 ("Ett company brain du äger", ["när fler delar behöver", "samma regler och priser"], ["Varje del av bolaget", "börjar om från noll"], ("in", 1))])),
    "privatliv": ("privat-oversikt", dict(
        aria="Översikt: du och ett projekt för ett område i livet, här Karriär, i ditt eget konto. Ditt material och annonser går in. Ansökningar och förslag som du godkänner kommer ut. Vinsterna: 1 nästa ansökan börjar från förra, 2 du bestämmer, Claude förbereder, 3 samma form för mat och pengar, 4 privat i ditt eget konto.",
        du="söker jobb", konto="Ditt eget konto", nasta="privat-karriar",
        projekt="Karriär", projekt_sub="ett projekt per område",
        inuti=["Instruktioner", "Minne", "Arbetsytan", "Dokumenten"],
        **{"in": [("Ditt material", "CV, betyg och intyg", False), ("Annonser", "som du hittar", False)]},
        ut=[("Ansökningar", "anpassade per annons"), ("Förslag", "som du godkänner")],
        syskon=["Vardag", "Privatekonomi"],
        klistras=["CV:t", "förra brevet", "annonsen"],
        utan_rubrik="Utan projekt: varje chatt börjar från noll",
        ut_utan=[("Svar", "gäller bara där")],
        vinster=[("Nästa ansökan från förra", ["CV och brev finns redan", "i stället för att börja om"], ["Varje ansökan", "börjar från noll"], 3),
                 ("Du bestämmer", ["Claude förbereder,", "inget skickas utan ditt ja"], ["Inga regler för vad", "Claude får göra"], 0),
                 ("Samma form för mat och pengar", ["Vardag och Privatekonomi", "byggs likadant, senare"], ["Varje område", "uppfinns på nytt"], "projekt"),
                 ("Privat i ditt eget konto", ["inga bankinloggningar,", "inget på jobbets konto"], ["Privat och jobb", "blandas lätt"], "konto")])),
}
for persona, (namn, d) in OVERSIKT.items():
    if "klistras" not in d:
        continue
    svg = (lib.oversikt(d).replace('<svg ', '<svg class="ov-bred" ', 1)
           + lib.oversikt(d, smal=True).replace('<svg ', '<svg class="ov-smal" ', 1))
    # Korten som HTML för mobilen, där bilden är för smal för dem.
    kort = "".join(f'<li><span class="ov-nr">{n}</span><span class="ov-med"><b>{lib.esc(r)}</b> {lib.esc(" ".join(ist))}</span>'
                   f'<span class="ov-utan">{lib.esc(" ".join(ut))}</span></li>'
                   for n, (r, ist, ut, mal) in enumerate(d["vinster"], 1))
    # Två figurer, ett scrollsteg var: först utan projekt, sedan med (systemet). Utan-läget tonar över i med-läget.
    for lage, fil in (("utan", f"{namn}-utan.html"), ("med", f"{namn}.html")):
        html = fig(svg + f'<ol class="ov-kort">{kort}</ol>', cls=f"kd ov lage-{lage}", legend=False, attrs=' data-tona="1"' if lage == "utan" else "")
        open(os.path.join(OUT, persona, fil), "w").write(html)
