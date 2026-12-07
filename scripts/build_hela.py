"""Bygger bilden av ett fullt utbyggt system till startsidan.

Två SVG:er i samma snutt: en bred för större skärmar och en stående för mobilen.
Delarna har siffror 1–4 i den ordning guiden föreslår att man bygger. CSS i
docs/stylesheets/hela.css tänder dem i tur och ordning (av med minskad rörelse).

Kör: python3 scripts/build_hela.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "diagram", "start")

ARIA = ("Så kan ett fullt utbyggt system se ut. I ditt eget konto: flera projekt, till exempel kurser, "
        "karriär, vardag och ekonomi, som läser från ett gemensamt second brain med profil, regler, uppgifter och läge. "
        "En förvaltare håller ordning på second brain, och ett morgonbrev sammanfattar dagen. "
        "I jobbets eller bolagets konto: ett company brain med kunder, mallar och regler, som uppdragen läser från. "
        "Siffrorna visar ordningen: 1 ett projekt, här börjar du, 2 second brain, 3 förvaltare, 4 company brain.")


class S:
    def __init__(s, w, h):
        s.w, s.h, s.o = w, h, []

    def a(s, x):
        s.o.append(x)

    def box(s, x, y, w, h, kind, title, subs=(), rx=14, size=16, sub_dy=20, ty=28):
        s.a(f'<rect class="hb {kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>')
        s.a(f'<text class="ht {kind}-t" x="{x + 16}" y="{y + ty + (6 if subs and size >= 20 else 0)}" font-size="{size}">{title}</text>')
        for i, t in enumerate(subs):
            s.a(f'<text class="hs" x="{x + 16}" y="{y + ty + 6 * (size >= 20) + sub_dy * (i + 1) + 4}">{t}</text>')

    def proj(s, x, y, w, h, title, start=False):
        cls = "hb proj" + (" start" if start else "")
        s.a(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>')
        s.a(f'<text class="ht proj-t" x="{x + 12}" y="{y + 24}" font-size="15">{title}</text>')
        # en liten mapp: projektets material, dess project brain
        fx, fy = x + 12, y + 34
        s.a(f'<path class="mapp" d="M{fx} {fy + 4}h12l4 4h22v20h-38z"/>')
        for k in range(3):
            s.a(f'<rect class="mapp-rad" x="{fx + 5}" y="{fy + 13 + k * 5}" width="{26 - k * 6}" height="2" rx="1"/>')
        if start:
            s.a(f'<text class="ht start-t" x="{x + 12}" y="{y + h - 10}" font-size="13">börja här</text>')

    def line(s, d, kind):
        s.a(f'<path class="hl {kind}" d="{d}"/>')

    def nr(s, x, y, n):
        s.a(f'<g class="nr"><circle cx="{x}" cy="{y}" r="13"/><text x="{x}" y="{y + 5}" text-anchor="middle">{n}</text></g>')

    def region(s, x, y, w, h, label, lx, ly, anchor="start"):
        s.a(f'<rect class="region" x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/>')
        s.a(f'<text class="region-t" x="{lx}" y="{ly}" text-anchor="{anchor}">{label}</text>')

    def chips(s, x, y, items):
        for t in items:
            w = 22 + len(t) * 7.6
            s.a(f'<rect class="chip" x="{x}" y="{y}" width="{w}" height="26" rx="13"/>')
            s.a(f'<text class="hs" x="{x + 11}" y="{y + 18}">{t}</text>')
            x += w + 8

    def g(s, cls):
        s.a(f'<g class="{cls}">')

    def end(s):
        s.a('</g>')

    def svg(s, cls):
        body = "".join(s.o)
        return (f'<svg class="{cls}" viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{ARIA}">{body}</svg>')


def bred():
    s = S(760, 404)
    s.a('<rect class="hb du" x="320" y="4" width="120" height="40" rx="12"/>')
    s.a('<text class="ht" x="380" y="30" text-anchor="middle" font-size="17">Du</text>')
    s.line("M350 44 L250 58", "you")
    # steg 1: ett projekt
    s.g("d1")
    s.region(8, 58, 468, 302, "Ditt eget konto", 460, 350, "end")
    s.proj(24, 214, 80, 86, "Kurs 1", start=True)
    s.end()
    # steg 2: fler projekt och second brain
    s.g("d2")
    s.box(180, 74, 280, 116, "sb", "Second brain", ["profil · regler", "uppgifter · läge"], size=20, sub_dy=24)
    for i, t in enumerate(["Kurs 2", "Karriär", "Vardag", "Ekonomi"]):
        s.proj(112 + i * 88, 214, 80, 86, t)
    s.a('<rect class="chip streck" x="24" y="314" width="84" height="28" rx="14"/><text class="hs" x="38" y="333">+ nästa</text>')
    for cx in (64, 152, 240, 328, 416):
        tx = min(max(cx, 210), 430)
        s.line(f"M{cx} 212 L{tx} 192", "read")
    s.end()
    # steg 3: förvaltare och det som går av sig självt
    s.g("d3")
    s.box(24, 74, 140, 52, "forv", "Förvaltare", size=17, ty=32)
    s.line("M164 100 H178", "own")
    s.box(24, 138, 140, 52, "vy", "Morgonbrev", size=17, ty=32)
    s.line("M178 164 H166", "read")
    s.end()
    # steg 4: company brain
    s.g("d4")
    s.line("M410 44 L580 58", "you")
    s.region(490, 58, 262, 302, "Jobbets eller bolagets konto", 621, 350, "middle")
    s.box(506, 74, 230, 116, "cb", "Company brain", ["kunder · mallar", "bolagets regler"], size=20, sub_dy=24)
    s.proj(506, 214, 111, 86, "Uppdrag A")
    s.proj(625, 214, 111, 86, "Uppdrag B")
    s.line("M561 212 L580 192", "read")
    s.line("M680 212 L662 192", "read")
    s.end()
    s.g("d3")
    s.chips(8, 372, ["Kopplingar: mejl, kalender, Drive", "Schemalagt: städning varje natt"])
    s.end()
    s.g("d1"); s.nr(24, 214, 1); s.end()
    s.g("d2"); s.nr(180, 74, 2); s.end()
    s.g("d3"); s.nr(24, 74, 3); s.end()
    s.g("d4"); s.nr(506, 74, 4); s.end()
    return s.svg("hela-bred")


def smal():
    s = S(420, 808)
    s.a('<rect class="hb du" x="140" y="4" width="140" height="46" rx="14"/>')
    s.a('<text class="ht" x="210" y="25" text-anchor="middle" font-size="16">Du</text>')
    s.a('<text class="hs" x="210" y="42" text-anchor="middle">dator och mobil</text>')
    s.line("M210 50 V64", "you")
    s.g("d1")
    s.region(8, 66, 404, 436, "Ditt eget konto", 210, 490, "middle")
    s.proj(24, 262, 116, 94, "Kurs 1", start=True)
    s.end()
    s.g("d2")
    s.box(24, 152, 372, 88, "sb", "Second brain", ["profil · regler · uppgifter · läge"], size=19)
    for i, (t, x, y) in enumerate([("Kurs 2", 152, 262), ("Karriär", 280, 262), ("Vardag", 24, 366), ("Ekonomi", 152, 366)]):
        s.proj(x, y, 116, 94, t)
    s.a('<rect class="chip streck" x="280" y="398" width="116" height="30" rx="15"/><text class="hs" x="310" y="418">+ nästa</text>')
    for cx in (82, 210, 338):
        s.line(f"M{cx} 260 V242", "read")
    s.end()
    s.g("d3")
    s.box(24, 80, 176, 58, "forv", "Förvaltare", size=17, ty=35)
    s.line("M112 138 V150", "own")
    s.box(220, 80, 176, 58, "vy", "Morgonbrev", size=17, ty=35)
    s.line("M308 150 V140", "read")
    s.end()
    s.g("d4")
    s.region(8, 516, 404, 206, "Jobbets eller bolagets konto", 210, 710, "middle")
    s.box(24, 532, 372, 76, "cb", "Company brain", ["kunder · mallar · bolagets regler"], size=19)
    s.proj(24, 622, 176, 70, "Uppdrag A")
    s.proj(220, 622, 176, 70, "Uppdrag B")
    s.end()
    s.g("d3")
    s.chips(8, 736, ["Kopplingar: mejl, kalender, Drive"])
    s.chips(8, 772, ["Schemalagt: städning varje natt"])
    s.end()
    s.g("d1"); s.nr(24, 262, 1); s.end()
    s.g("d2"); s.nr(24, 152, 2); s.end()
    s.g("d3"); s.nr(24, 80, 3); s.end()
    s.g("d4"); s.nr(24, 532, 4); s.end()
    return s.svg("hela-smal")


def main():
    os.makedirs(OUT, exist_ok=True)
    html = '<div class="hela-bild">' + bred() + smal() + "</div>\n"
    with open(os.path.join(OUT, "hela.html"), "w") as f:
        f.write(html)
    print("skrev", os.path.join(OUT, "hela.html"))


if __name__ == "__main__":
    main()
