"""Bygger varvdiagrammet: en spiral där systemet växer ett varv i taget.

Varje varv har fyra steg (uppsättning, användning, utvärdering, städning) och
färgas efter byggstenen det tillför: projekt (blått), second brain (grönt),
förvaltare (orange). stor.html är huvudbilden i kapitel 04. liten-<sida>.html är
nästa steg-bilden sist på exempelsidorna, där första varvet är markerat.

Kör: python3 scripts/build_varv.py
"""
import math, os
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "diagram", "varv")
os.makedirs(OUT, exist_ok=True)
CX, CY, R0, K = 300, 262, 26, 10
KLASS = ["varv-p", "varv-s", "varv-f"]


def punkt(t):
    r = R0 + t * K
    return CX + r * math.sin(t), CY - r * math.cos(t)


def varv(k, steg=0.04):
    a, b = 2 * math.pi * k, 2 * math.pi * (k + 1)
    pts, t = [], a
    while t < b:
        pts.append(punkt(t)); t += steg
    pts.append(punkt(b))
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def svg(aria, etiketter, liten=False, markerat=None):
    o = [f'<svg viewBox="0 0 600 524" role="img" aria-label="{aria}">',
         '<defs><marker id="varvspets" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="varv-spets"/></marker></defs>']
    for k in range(3):
        kl = KLASS[k]
        if markerat is not None and k != markerat:
            kl += " varv-svag"
        sista = ' marker-end="url(#varvspets)"' if k == 2 else ""
        o.append(f'<path d="{varv(k)}" class="varv {kl}"{sista}/>')
    for k, text in enumerate(etiketter):
        if not text:
            continue
        x, y = punkt(2 * math.pi * k)
        kl = KLASS[k] + (" varv-svag" if markerat is not None and k != markerat else "")
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{9 if liten else 6}" class="varv-prick {kl}"/>')
        o.append(f'<text x="{x+16:.1f}" y="{y-12:.1f}" text-anchor="start" class="varv-etikett {kl}">{text}</text>')
    if not liten:
        o.append(f'<text x="{CX}" y="{CY+30}" text-anchor="middle" class="varv-liten">start</text>')
        o += ['<text x="300" y="22" text-anchor="middle" class="varv-steg">1. Uppsättning</text>',
              '<text x="592" y="256" text-anchor="end" class="varv-steg">2. Användning</text>',
              '<text x="300" y="516" text-anchor="middle" class="varv-steg varv-motvikt">3. Utvärdering</text>',
              '<text x="8" y="256" class="varv-steg varv-motvikt">4. Städning</text>']
    o.append("</svg>")
    return "".join(o)


stor = ('<figure class="varv-bild">'
        + svg("Spiral med tre varv. Varje varv går genom uppsättning, användning, utvärdering och städning och slutar i ett större system: "
              "varv 1 ett projekt, varv 2 ett second brain, varv 3 en förvaltare.",
              ["Varv 1: ett projekt", "Varv 2: second brain", "Varv 3: förvaltare"])
        + '<figcaption><b>Systemet växer ett varv i taget</b>Varje varv går genom samma fyra steg och slutar i ett större system än det började i. '
          'Färgen visar byggstenen varvet tillför.</figcaption></figure>\n')
open(os.path.join(OUT, "stor.html"), "w").write(stor)

SIDOR = {
    "student": ("kursprojektet", "second brain"),
    "anstalld": ("uppdraget", "arbetsanteckningar"),
    "foretagare": ("ett arbetsflöde", "company brain"),
    "privatliv": ("ett område", "second brain"),
}
for sida, (forsta, andra) in SIDOR.items():
    html = ('<figure class="varv-bild liten">'
            + svg(f"Spiral med tre varv där det första är markerat: {forsta}. Nästa varv är {andra}.",
                  ["Du är här", "Nästa varv", ""], liten=True, markerat=0)
            + '</figure>\n')
    open(os.path.join(OUT, f"liten-{sida}.html"), "w").write(html)
print("klart:", sorted(os.listdir(OUT)))
