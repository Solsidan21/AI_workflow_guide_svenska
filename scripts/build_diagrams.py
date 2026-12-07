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
