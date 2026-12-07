"""Ritmall för kontextdiagram i tre nivåer, i workflowguidens designsystem."""
P = "#2a5bd7"; S = "#0e8a6d"; F = "#d9730d"; M = "#3ecf9e"; G = "#9aa3b5"
_n = [0]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class D:
    def __init__(s, w, h, label):
        _n[0] += 1
        s.p = f"m{_n[0]}"
        s.w, s.h = w, h
        s.o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" font-family="Inter, system-ui, sans-serif">',
               f'<defs>'
               f'<marker id="{s.p}h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{G}"/></marker>'
               f'<marker id="{s.p}p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{P}"/></marker>'
               f'<marker id="{s.p}o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{F}"/></marker>'
               f'<marker id="{s.p}m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
               f'</defs>']

    def a(s, x): s.o.append(x)

    def t(s, x, y, txt, size=12, w="400", fill="currentColor", op=None, anchor="start"):
        o_ = f' opacity="{op}"' if op else ''
        s.a(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{o_}>{esc(txt)}</text>')

    def plug(s, x, y, label=None, above=True):
        s.a(f'<rect x="{x-9}" y="{y-11}" width="18" height="22" rx="4" fill="#ffffff" stroke="currentColor" stroke-opacity=".7" stroke-width="1.5"/>')
        if label:
            s.t(x, y - 18 if above else y + 30, label, 11.5, "600", op=".8", anchor="middle")

    def read(s, d): s.a(f'<path d="{d}" fill="none" stroke="{G}" stroke-width="1.8" stroke-dasharray="6 5" marker-end="url(#{s.p}h)"/>')
    def write(s, d, op="1"): s.a(f'<path d="{d}" fill="none" stroke="{P}" stroke-opacity="{op}" stroke-width="1.8" marker-end="url(#{s.p}p)"/>')
    def you(s, d): s.a(f'<path d="{d}" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#{s.p}m)"/>')

    def du(s, cx, sub, y=8, w=250):
        s.a(f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="52" rx="12" fill="none" stroke="{M}" stroke-width="2"/>')
        s.t(cx, y + 22, "Du", 15, "600", anchor="middle")
        s.t(cx, y + 40, sub, 12, op=".7", anchor="middle")

    def done(s):
        s.a('</svg>')
        return "\n".join(s.o)


def level1(d):
    """Översikt: hubben och förvaltaren, de som arbetar, kopplingar, tjänster utanför."""
    workers = d["workers"]          # [(namn, kind p/s/c, anchor or None)]
    ext = d["ext"]                  # [(namn, sub)]
    links = d["links"]              # [(worker, ext)]
    ROW_P, ROW_S = 46, 42
    y = 150; wy = {}; kinds = {}
    groups = [("p", "Projekt"), ("s", "Schemalagda uppgifter"), ("c", None)]
    labels = []
    for k, lab in groups:
        ws = [w for w in workers if w[1] == k]
        if not ws:
            continue
        if lab:
            labels.append((y - 26, lab))
        for w in ws:
            wy[w[0]] = y; kinds[w[0]] = k
            y += ROW_P if k == "p" else ROW_S
        y += 40
    wend = y - 40
    ey = {}
    step = max(56, min(64, (wend - 150) / max(1, len(ext) - 1))) if len(ext) > 1 else 0
    for i, (n, sub) in enumerate(ext):
        ey[n] = 150 + i * step
    eend = 150 + (len(ext) - 1) * step
    hub_h = 420
    bottom = max(wend + 30, eend + 50, 206 + hub_h + 40)
    H = bottom + 20
    D_ = D(1100, H, d["aria"])
    D_.du(555, d["du"])
    D_.a(f'<rect x="20" y="86" width="780" height="{bottom-86}" rx="22" fill="none" stroke="currentColor" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="8 6"/>')
    D_.t(44, 114, d["boundary"], 13, "600", op=".7")
    # förvaltare och hubb
    D_.a(f'<rect x="44" y="132" width="320" height="50" rx="12" fill="#fbf1e6" stroke="{F}" stroke-width="2"/>')
    D_.t(204, 154, d["admin"][0], 14, "600", "#8a4b00", anchor="middle")
    D_.t(204, 172, d["admin"][1], 12, fill="#8a4b00", anchor="middle")
    D_.a(f'<line x1="204" y1="182" x2="204" y2="206" stroke="{F}" stroke-width="4"/>')
    D_.a(f'<path d="M430 34 H 300 Q 284 34 284 50 V 130" fill="none" stroke="{M}" stroke-width="2" marker-end="url(#{D_.p}m)"/>')
    D_.t(352, 26, "fastställer förslag", 12, op=".75", anchor="middle")
    D_.a(f'<path d="M610 60 V 122" fill="none" stroke="{M}" stroke-width="2" marker-end="url(#{D_.p}m)"/>')
    D_.t(620, 96, "arbetar med", 12, op=".75")
    D_.a(f'<rect x="44" y="206" width="320" height="{hub_h}" rx="18" fill="#e9f6f1" stroke="{S}" stroke-width="2"/>')
    D_.t(204, 236, d["hub"][0], 18, "600", "#0b6b55", anchor="middle")
    D_.t(204, 256, d["hub"][1], 12, fill="#0b6b55", anchor="middle")
    pos = [(60, 272), (208, 272), (60, 446), (208, 446)]
    for (t, rows), (x, yy) in zip(d["hubboxes"], pos):
        D_.a(f'<rect x="{x}" y="{yy}" width="140" height="164" rx="14" fill="#ffffff" stroke="{S}" stroke-opacity=".35"/>')
        D_.t(x + 14, yy + 24, t, 14, "600", "#0b6b55")
        for i, r in enumerate(rows):
            D_.t(x + 14, yy + 48 + i * 19, r, 12, fill="#3d4556")
    for yy, lab, col, dash, mk, rev in [(190, "läser", G, "6 5", "h", False), (236, "skriver", P, "", "p", True), (282, "föreslår", F, "2 4", "o", True)]:
        x1, x2 = (364, 424) if not rev else (424, 368)
        dd = f' stroke-dasharray="{dash}"' if dash else ''
        D_.a(f'<line x1="{x1}" y1="{yy}" x2="{x2}" y2="{yy}" stroke="{col}" stroke-width="2"{dd} marker-end="url(#{D_.p}{mk})"/>')
        D_.t(394, yy - 8, lab, 10.5, op=".75", anchor="middle")
    WX0, WX1 = 430, 640
    for yy, lab in labels:
        D_.t(WX0, yy, lab, 12, "600", op=".7")
    for n, k, anchor in workers:
        yy = wy[n]
        if anchor:
            D_.a(f'<a href="#{anchor}">')
        if k == "p":
            D_.a(f'<rect x="{WX0}" y="{yy-18}" width="{WX1-WX0}" height="36" rx="10" fill="{P}"/>')
            D_.t(WX0 + 14, yy + 5, n, 14, "600", "#ffffff")
        elif k == "s":
            D_.a(f'<rect x="{WX0}" y="{yy-16}" width="{WX1-WX0}" height="32" rx="10" fill="none" stroke="currentColor" stroke-opacity=".5" stroke-width="1.5"/>')
            D_.t(WX0 + 14, yy + 5, n, 13.5)
        else:
            D_.a(f'<rect x="{WX0}" y="{yy-16}" width="{WX1-WX0}" height="32" rx="10" fill="none" stroke="currentColor" stroke-opacity=".35" stroke-dasharray="5 4"/>')
            D_.t(WX0 + 14, yy + 5, n, 13.5)
        if anchor:
            D_.a('</a>')
    PLUG, EX0, EX1 = 800, 880, 1080
    for w, e in links:
        y1, y2 = wy[w], ey[e]; k = kinds[w]
        col = P if k == "p" else G
        op = ".75" if k == "p" else ".9"
        dash = ' stroke-dasharray="5 4"' if k == "c" else ''
        D_.a(f'<path d="M{WX1} {y1} C {WX1+80} {y1}, {PLUG-80} {y2}, {PLUG-6} {y2}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1.8"{dash}/>')
    D_.t(PLUG, 126, "Kopplingar", 12, "600", op=".7", anchor="middle")
    D_.t(EX1, 126, "Tjänster utanför", 12, "600", op=".7", anchor="end")
    for n, sub in ext:
        yy = ey[n]
        manual = sub.endswith("(för hand)")
        if manual:
            D_.a(f'<line x1="{PLUG}" y1="{yy}" x2="{EX0}" y2="{yy}" stroke="{M}" stroke-width="2" stroke-dasharray="6 5"/>')
            D_.a(f'<circle cx="{PLUG}" cy="{yy}" r="6" fill="#ffffff" stroke="{M}" stroke-width="2"/>')
        else:
            D_.a(f'<line x1="{PLUG+8}" y1="{yy}" x2="{EX0}" y2="{yy}" stroke="currentColor" stroke-opacity=".4" stroke-width="1.8"/>')
            D_.plug(PLUG, yy)
        D_.a(f'<rect x="{EX0}" y="{yy-22}" width="{EX1-EX0}" height="44" rx="10" fill="none" stroke="currentColor" stroke-opacity=".3"/>')
        D_.t(EX0 + 12, yy - 3, n, 13.5, "600")
        D_.t(EX0 + 12, yy + 13, sub.replace(" (för hand)", ", via dig"), 11, op=".7")
    return D_.done()


def level2(d):
    """Ett projekt i stora drag: fyra rutor, second brain till vänster, tjänster till höger."""
    sb = d["sb"]        # [(namn, 'läser'/'skriver')]
    ext = d["ext"]      # [(namn, sub, connector-namn eller None för för hand, 'läser'/'skriver'/'båda')]
    n_sb = len(sb)
    sb_top = 130
    sb_h = 70 + n_sb * 50
    proj_h = 410
    H = max(sb_top + sb_h, 100 + proj_h, 130 + len(ext) * 80) + 30
    D_ = D(1100, H, d["aria"])
    D_.du(550, d["du"])
    D_.a(f'<path d="M550 60 V 96" stroke="{M}" stroke-width="2" marker-end="url(#{D_.p}m)"/>')
    D_.a(f'<rect x="330" y="100" width="440" height="{proj_h}" rx="22" fill="#eef3fd" stroke="{P}" stroke-width="2"/>')
    D_.t(354, 132, d["title"], 18, "600", "#1b3f9e")
    D_.t(354, 151, d["sub"], 12, fill="#1b3f9e")
    pos = [(354, 166), (558, 166), (354, 330), (558, 330)]
    for i, ((title, l1, l2), (x, y)) in enumerate(zip(d["boxes"], pos)):
        if i == 2:
            D_.a(f'<a href="#{d["zoom"]}"><rect x="{x}" y="{y}" width="188" height="152" rx="14" fill="{P}"/>')
            D_.t(x + 16, y + 30, title, 15, "600", "#ffffff"); D_.t(x + 16, y + 56, l1, 12.5, fill="#ffffff"); D_.t(x + 16, y + 75, l2, 12.5, fill="#ffffff")
            D_.t(x + 16, y + 132, "zoomas in nedan", 11.5, "600", "#ffffff", op=".85"); D_.a('</a>')
        else:
            D_.a(f'<rect x="{x}" y="{y}" width="188" height="152" rx="14" fill="#ffffff" stroke="{P}" stroke-opacity=".35"/>')
            D_.t(x + 16, y + 30, title, 15, "600", "#1b3f9e"); D_.t(x + 16, y + 56, l1, 12.5, fill="#3d4556"); D_.t(x + 16, y + 75, l2, 12.5, fill="#3d4556")
    D_.write("M542 406 H 554")
    # second brain (utelämnas när sb är tom, till exempel i nybörjarvarianten)
    if sb:
        _second_brain(D_, d, sb, sb_top, sb_h)
    elif d.get("sb_valfritt"):
        # Valfritt second brain: streckat, utan innehåll, med var det kan ligga.
        y0 = 190
        D_.a(f'<rect x="20" y="{y0}" width="236" height="196" rx="18" fill="none" stroke="{S}" stroke-width="2" stroke-dasharray="8 6"/>')
        D_.t(138, y0 + 34, d.get("sb_titel", "Second brain"), 16, "600", "#0b6b55", anchor="middle")
        D_.t(138, y0 + 56, d.get("sb_etikett", "valfritt, senare"), 12.5, "600", "#0b6b55", anchor="middle")
        for i, rad in enumerate(d["sb_valfritt"]):
            D_.t(138, y0 + 92 + i * 20, rad, 12, fill="#3d4556", anchor="middle")
        D_.a(f'<path d="M256 300 H 318" fill="none" stroke="{G}" stroke-width="1.8" stroke-dasharray="6 5" stroke-opacity=".7" marker-end="url(#{D_.p}h)"/>')
    # tjänster
    _tjanster(D_, ext)
    return D_.done()


def _second_brain(D_, d, sb, sb_top, sb_h):
    D_.a(f'<rect x="20" y="{sb_top}" width="236" height="{sb_h}" rx="18" fill="#e9f6f1" stroke="{S}" stroke-width="2"/>')
    D_.t(138, sb_top + 30, d.get("hubname", "Second brain"), 16, "600", "#0b6b55", anchor="middle")
    PX, PY = 330, 300
    for i, (n, v) in enumerate(sb):
        y = sb_top + 70 + i * 50
        D_.a(f'<rect x="36" y="{y-20}" width="204" height="40" rx="10" fill="#ffffff" stroke="{S}" stroke-opacity=".35"/>')
        D_.t(50, y - 2, n, 13, "600", "#0b6b55"); D_.t(50, y + 13, v, 11, fill="#3d4556")
        if v.startswith("skriver"):
            D_.write(f"M{PX-10} {PY} C 290 {PY}, 290 {y}, 244 {y}")
        else:
            D_.read(f"M240 {y} C 290 {y}, 290 {PY}, {PX-14} {PY}")
    D_.plug(PX, PY, d.get("hubconn", "Koppling"))


def _tjanster(D_, ext):
    RX = 850
    for i, (n, sub, conn, mode) in enumerate(ext):
        y = 150 + i * 80
        D_.a(f'<rect x="{RX}" y="{y-24}" width="230" height="48" rx="12" fill="none" stroke="currentColor" stroke-opacity=".35"/>')
        D_.t(RX + 14, y - 4, n, 13.5, "600"); D_.t(RX + 14, y + 14, sub, 11.5, op=".75")
        py = min(max(y, 130), 490)
        if conn is None:
            D_.you(f"M770 {py} H {RX-6}" if mode != "läser" else f"M{RX} {y} H 776")
            D_.t(810, py - 8, "du, för hand", 10.5, op=".8", anchor="middle")
        else:
            D_.plug(770, py)
            D_.t(810, py - 10, conn, 10.5, "600", op=".8", anchor="middle")
            if mode == "läser":
                D_.read(f"M{RX} {y} H 784")
            elif mode == "skriver":
                D_.write(f"M779 {py} H {RX-4}")
            else:
                D_.read(f"M{RX} {y-6} H 784")
                D_.write(f"M779 {py+6} H {RX-4}")


def level3(d):
    """Arbetsytan inzoomad: spår från pågående arbete till slutprodukt."""
    lanes = d["lanes"]   # [{title, sub, dashed, cards:[(namn, var)], prod:[rader], out:(namn, sub, kind sb/conn/hand, label)}]
    LH = 196
    top = 176
    H = top + len(lanes) * (LH + 14) + 14 + 110
    D_ = D(1100, H, d["aria"])
    D_.du(550, d["du"])
    D_.a(f'<path d="M550 60 V 96" stroke="{M}" stroke-width="2" marker-end="url(#{D_.p}m)"/>')
    bh = len(lanes) * (LH + 14) + 90
    D_.a(f'<rect x="200" y="100" width="700" height="{bh}" rx="22" fill="#eef3fd" stroke="{P}" stroke-width="2"/>')
    D_.t(224, 132, d.get("title", "Arbetsytan"), 18, "600", "#1b3f9e")
    D_.t(224, 160, "Pågående arbete", 12.5, "600", "#1b3f9e"); D_.t(676, 160, "Slutprodukt", 12.5, "600", "#1b3f9e")
    for li, L in enumerate(lanes):
        y = top + li * (LH + 14)
        dd = ' stroke-dasharray="7 5"' if L.get("dashed") else ''
        D_.a(f'<rect x="224" y="{y}" width="652" height="{LH}" rx="16" fill="#ffffff" fill-opacity=".55" stroke="{P}" stroke-width="1.5" stroke-opacity=".6"{dd}/>')
        D_.t(240, y + 26, L["title"], 14.5, "600", "#1b3f9e")
        if L.get("sub"):
            D_.t(240 + len(L["title"]) * 7.8 + 10, y + 26, L["sub"], 11.5, fill="#535c6e")
        for i, (n, w) in enumerate(L["cards"]):
            x = 240 + (i % 2) * 206; cy = y + 44 + (i // 2) * 66
            D_.a(f'<rect x="{x}" y="{cy}" width="196" height="50" rx="10" fill="#ffffff" stroke="{P}" stroke-opacity=".3"/>')
            D_.t(x + 12, cy + 21, n, 12.5, "600", "#141a26")
            D_.a(f'<rect x="{x+12}" y="{cy+28}" width="{len(w)*6.2+14}" height="16" rx="5" fill="#eef3fd"/>')
            D_.t(x + 19, cy + 40, w, 10.5, "600", "#1b3f9e")
        D_.a(f'<rect x="676" y="{y+44}" width="184" height="116" rx="12" fill="{P}"/>')
        for i, r in enumerate(L["prod"]):
            D_.t(690, y + 70 + i * 20, r, 13 if i == 0 else 12, "600" if i == 0 else "400", "#ffffff")
        D_.a(f'<line x1="648" y1="{y+102}" x2="670" y2="{y+102}" stroke="{P}" stroke-width="2.5" marker-end="url(#{D_.p}p)"/>')
        out = L.get("out")
        if out:
            n, sub, kind, lab = out
            oy = y + 102
            if kind == "sb":
                D_.a(f'<rect x="930" y="{oy-38}" width="150" height="76" rx="14" fill="#e9f6f1" stroke="{S}" stroke-width="2"/>')
                D_.t(944, oy - 12, n, 13.5, "600", "#0b6b55"); D_.t(944, oy + 8, sub, 11.5, fill="#0b6b55"); D_.t(944, oy + 25, lab, 11, fill="#0b6b55")
                D_.write(f"M860 {oy} H 924")
            else:
                D_.a(f'<rect x="930" y="{oy-30}" width="150" height="60" rx="14" fill="none" stroke="currentColor" stroke-opacity=".35"/>')
                D_.t(944, oy - 4, n, 13.5, "600"); D_.t(944, oy + 15, sub, 11.5, op=".75")
                if kind == "hand":
                    D_.you(f"M860 {oy} H 924")
                else:
                    D_.write(f"M860 {oy} H 924")
                D_.t(892, oy - 10, lab, 10.5, op=".8", anchor="middle")
    # vänster
    lt = d["left"]
    D_.a(f'<rect x="20" y="200" width="160" height="{60 + len(lt["rows"]) * 22 + 30}" rx="14" fill="#ffffff" stroke="{P}" stroke-opacity=".35"/>')
    D_.t(34, 226, lt["title"], 12.5, "600", "#1b3f9e")
    for i, r in enumerate(lt["rows"]):
        D_.t(34, 252 + i * 22, r, 12.5, fill="#3d4556")
    D_.t(34, 252 + len(lt["rows"]) * 22 + 12, lt["note"], 11, op=".7")
    D_.read("M180 260 H 216")
    # lagring under
    st = d["store"]
    sy = 100 + bh + 28
    D_.a(f'<rect x="224" y="{sy}" width="652" height="60" rx="14" fill="#ffffff" stroke="{P}" stroke-opacity=".35"/>')
    D_.t(240, sy + 25, st[0], 13.5, "600", "#1b3f9e")
    D_.t(240, sy + 44, st[1], 12, fill="#3d4556")
    D_.write(f"M550 {100+bh-8} V {sy-6}")
    return D_.done()


def places(d):
    """Arbetsytan som platser: var det pågående arbetet och slutprodukten ligger."""
    D_ = D(1100, 480, d["aria"])
    D_.du(550, d["du"])
    D_.a(f'<path d="M550 60 V 96" stroke="{M}" stroke-width="2" marker-end="url(#{D_.p}m)"/>')
    D_.a(f'<rect x="250" y="100" width="600" height="300" rx="22" fill="#eef3fd" stroke="{P}" stroke-width="2"/>')
    D_.t(274, 132, d.get("title", "Arbetsytan"), 18, "600", "#1b3f9e")
    D_.t(274, 151, d["sub"], 12, fill="#1b3f9e")
    xs = [274, 466, 658]
    for (name, what, rows, chip), x in zip(d["places"], xs):
        D_.a(f'<rect x="{x}" y="168" width="176" height="208" rx="14" fill="#ffffff" stroke="{P}" stroke-opacity=".35"/>')
        D_.t(x + 14, 194, name, 15, "600", "#1b3f9e")
        D_.t(x + 14, 213, what, 11.5, fill="#535c6e")
        for i, r in enumerate(rows):
            D_.t(x + 14, 240 + i * 20, r, 12.5, fill="#3d4556")
        cw = len(chip) * 6.4 + 16
        fill, tc = ("#2a5bd7", "#ffffff") if chip == "slutprodukt" else ("#eef3fd", "#1b3f9e")
        D_.a(f'<rect x="{x+14}" y="346" width="{cw}" height="20" rx="6" fill="{fill}"/>')
        D_.t(x + 22, 360, chip, 11, "600", tc)
    # pilar mellan platserna
    D_.a(f'<line x1="452" y1="250" x2="462" y2="250" stroke="{P}" stroke-width="2" marker-end="url(#{D_.p}p)"/>')
    D_.a(f'<line x1="644" y1="250" x2="654" y2="250" stroke="{P}" stroke-width="2" marker-end="url(#{D_.p}p)"/>')
    # vänster: second brain
    D_.a(f'<rect x="20" y="168" width="190" height="96" rx="14" fill="#e9f6f1" stroke="{S}" stroke-width="2"/>')
    D_.t(34, 194, d["hubname"], 14, "600", "#0b6b55")
    for i, r in enumerate(d["hubrows"]):
        D_.t(34, 216 + i * 19, r, 12, fill="#0b6b55")
    D_.write("M274 300 H 240 Q 226 300 226 286 V 230 H 216")
    D_.t(232, 318, "skriver läget", 10.5, op=".8")
    D_.read("M210 190 H 268")
    D_.t(238, 182, "läser", 10.5, op=".8", anchor="middle")
    # höger: dit slutprodukten går
    for i, (n, sub, kind) in enumerate(d["targets"]):
        y = 190 + i * 76
        D_.a(f'<rect x="890" y="{y-26}" width="190" height="52" rx="12" fill="none" stroke="currentColor" stroke-opacity=".35"/>')
        D_.t(904, y - 4, n, 13.5, "600"); D_.t(904, y + 14, sub, 11.5, op=".75")
        if kind == "hand":
            D_.you(f"M850 {y} H 884")
        else:
            D_.write(f"M850 {y} H 884")
    # undertext
    D_.t(550, 436, d["note1"], 12.5, op=".8", anchor="middle")
    D_.t(550, 458, d["note2"], 12.5, op=".8", anchor="middle")
    return D_.done()


def moment(d):
    """Ett examinerande moment: underlag, arbete med Claude, slutprodukt, vart det går."""
    D_ = D(1100, 196, d["title"])
    D_.a(f'<rect x="1" y="1" width="1098" height="194" rx="18" fill="none" stroke="{P}" stroke-opacity=".35"/>')
    D_.t(24, 34, d["title"], 16, "600", "#1b3f9e")
    D_.t(24, 54, d["sub"], 12, op=".7")
    cols = [("Underlag", d["in"], 24, 230, False), ("Arbete med Claude", d["work"], 286, 330, False), ("Slutprodukt", d["out"], 648, 230, True)]
    for title, rows, x, w, strong in cols:
        fill = P if strong else "#ffffff"
        stroke = "" if strong else f' stroke="{P}" stroke-opacity=".3"'
        tc = "#ffffff" if strong else "#1b3f9e"
        bc = "#ffffff" if strong else "#3d4556"
        D_.a(f'<rect x="{x}" y="70" width="{w}" height="106" rx="12" fill="{fill}"{stroke}/>')
        D_.t(x + 14, 92, title, 12, "600", tc)
        for i, (r, where) in enumerate(rows):
            D_.t(x + 14, 114 + i * 20, r, 12.5, fill=bc)
            if where:
                D_.t(x + w - 12, 114 + i * 20, where, 10.5, "600", tc if strong else "#2a5bd7", op=".8" if strong else None, anchor="end")
    D_.a(f'<line x1="256" y1="123" x2="280" y2="123" stroke="{P}" stroke-width="2.5" marker-end="url(#{D_.p}p)"/>')
    D_.a(f'<line x1="618" y1="123" x2="642" y2="123" stroke="{P}" stroke-width="2.5" marker-end="url(#{D_.p}p)"/>')
    n, sub, kind = d["to"]
    D_.a(f'<rect x="910" y="97" width="166" height="52" rx="12" fill="none" stroke="currentColor" stroke-opacity=".35"/>')
    D_.t(924, 119, n, 13.5, "600"); D_.t(924, 137, sub, 11.5, op=".75")
    if kind == "hand":
        D_.you("M880 123 H 904")
    else:
        D_.write("M880 123 H 904")
    return D_.done()


LANE_STYLE = {"du": ("#ffffff", M, "currentColor"), "claude": ("#eef3fd", P, "#1b3f9e"), "plats": ("#ffffff", G, "currentColor"),
              "sb": ("#e9f6f1", S, "#0b6b55"), "ute": ("#ffffff", G, "currentColor")}


def swim(d):
    """Simbanediagram: vem gör vad, i vilken ordning."""
    lanes = d["lanes"]       # [(namn, stil)]
    steps = d["steps"]       # [(lane, col, rad1, rad2)]
    LW, LH, TOP = 140, 78, 56
    ncol = max(s[1] for s in steps) + 1
    CW = (1100 - LW - 30) / ncol
    H = TOP + len(lanes) * LH + 20 + (24 if d.get("loop") else 0)
    D_ = D(1100, H, d["title"])
    D_.t(20, 30, d["title"], 16, "600", "#1b3f9e")
    D_.t(1080, 30, d.get("sub", ""), 12, op=".7", anchor="end")
    for i, (name, st) in enumerate(lanes):
        y = TOP + i * LH
        fill, stroke, tc = LANE_STYLE[st]
        D_.a(f'<rect x="20" y="{y}" width="1060" height="{LH}" fill="{"#f4f6f9" if i % 2 else "#ffffff"}" fill-opacity=".6" stroke="currentColor" stroke-opacity=".12"/>')
        D_.t(34, y + LH / 2 + 4, name, 12.5, "600", tc)
    pos = []
    for lane, col, r1, r2 in steps:
        st = lanes[lane][1]
        fill, stroke, tc = LANE_STYLE[st]
        x = 20 + LW + col * CW + 6
        y = TOP + lane * LH + 12
        w = CW - 22
        dash = ' stroke-dasharray="5 4"' if st == "du" else ''
        D_.a(f'<rect x="{x}" y="{y}" width="{w}" height="{LH-24}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.6"{dash if st=="ute" else ""}/>')
        D_.t(x + 10, y + 21, r1, 12, "600", tc)
        if r2:
            D_.t(x + 10, y + 38, r2, 11, op=".75")
        pos.append((x, y, w, LH - 24))
    for (x1, y1, w1, h1), (x2, y2, w2, h2) in zip(pos, pos[1:]):
        if abs(y1 - y2) < 1:
            D_.a(f'<line x1="{x1+w1}" y1="{y1+h1/2}" x2="{x2-4}" y2="{y2+h2/2}" stroke="{G}" stroke-width="1.8" marker-end="url(#{D_.p}h)"/>')
        else:
            sx, sy = x1 + w1, y1 + h1 / 2
            ex, ey = x2 + w2 / 2, (y2 - 4) if y2 > y1 else (y2 + h2 + 4)
            D_.a(f'<path d="M{sx} {sy} H {ex} V {ey}" fill="none" stroke="{G}" stroke-width="1.8" marker-end="url(#{D_.p}h)"/>')
    if d.get("loop"):
        a_, b_ = d["loop"]  # från steg-index till steg-index, går tillbaka
        x1, y1, w1, h1 = pos[a_]; x2, y2, w2, h2 = pos[b_]
        by = TOP + len(lanes) * LH + 12
        D_.a(f'<path d="M{x1+w1/2} {y1+h1} V {by} H {x2+w2/2} V {y2+h2+4}" fill="none" stroke="{P}" stroke-width="1.8" stroke-dasharray="6 5" marker-end="url(#{D_.p}p)"/>')
        D_.t((x1 + x2 + w2) / 2, by - 4, d.get("looplabel", "nästa varv"), 11, "600", "#1b3f9e", anchor="middle")
    return D_.done()


def oversikt(d, smal=False):
    """Översikten överst på en exempelsida: samma system utan och med projekt.

    Med projekt (standard, och det som syns utan skript): hela systemet, och varje vinst
    sitter som en siffra på den del som ger den, med ett kort som säger vad den ersätter.
    Utan projekt: lösa chattar som får samma bakgrund om och om igen. zoom.js växlar
    mellan lägena (knapparna i figuren). Projektrutan länkar till nästa steg i zoomen.
    smal=True ger en stående version för mobilen."""
    W, H = (420, 720) if smal else (1100, 600)
    D_ = D(W, H, d["aria"])
    v = d["vinster"]  # [(rubrik, i_stallet_for, utan, mal)], mal = radindex eller "konto"
    C = W / 2
    # gemensamt: du
    D_.a(f'<rect x="{C-110}" y="6" width="220" height="56" rx="14" fill="#ffffff" stroke="{M}" stroke-width="2.5"/>')
    D_.t(C, 30, "Du", 19, "700", anchor="middle")
    D_.t(C, 51, d["du"], 14, op=".7", anchor="middle")
    if smal:
        PX, PY, PW = 24, 204, 372
        KX, KY, KW, KH = 8, 180, 404, 414
    else:
        PX, PY, PW = 360, 124, 380
        KX, KY, KW, KH = 336, 96, 428, 414
    RY0, RH, RS = PY + 76, 46, 56
    PH = 76 + 4 * RS + 10
    rader = [RY0 + i * RS + RH / 2 for i in range(4)]
    # in och ut
    if smal:
        inpos = [(8 + i * 208, 88) for i in range(len(d["in"]))]
        utpos = [(8 + i * 208, 640) for i in range(len(d["ut"]))]
        BW, BH = 196, 70
    else:
        inpos = [(14, 116 + i * 92) for i in range(len(d["in"]))]
        utpos = [(822, 116 + i * 92) for i in range(len(d["ut"]))]
        BW, BH = 264, 70

    def ruta(x, y, namn, sub, stroke, streck=False, fill="#ffffff", tc="#141a26"):
        dash = ' stroke-dasharray="8 6"' if streck else ""
        D_.a(f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="16" fill="{fill}" stroke="{stroke}" stroke-opacity=".7" stroke-width="2"{dash}/>')
        D_.t(x + 18, y + 30, namn, 17, "600", tc)
        D_.t(x + 18, y + 52, sub, 13.5, fill=tc, op=".7")

    for (x, y), (namn, sub, streck) in zip(inpos, d["in"]):
        ruta(x, y, namn, sub, "#535c6e", streck)

    # ---------- utan projekt ----------
    D_.a('<g class="ov-utan">')
    chattar = ([(30, 200), (50, 300), (30, 400)] if smal else [(KX - 14, 134), (KX + 100, 240), (KX + 6, 346)])
    for n, (x, y) in enumerate(chattar, 1):
        D_.you(f"M{C} 62 L {x + 170} {y - 4}")
    for n, (x, y) in enumerate(chattar, 1):
        D_.a(f'<rect x="{x}" y="{y}" width="340" height="84" rx="16" fill="#f4f6f9" stroke="{G}" stroke-width="1.6"/>')
        D_.t(x + 16, y + 26, f"Ny chatt {n}", 15, "600", fill="#535c6e")
        cx = x + 16
        for chip in d["klistras"]:
            w = 14 + len(chip) * 6.9
            D_.a(f'<rect x="{cx}" y="{y + 42}" width="{w}" height="28" rx="8" fill="#ffffff" stroke="#c3cad8"/>')
            D_.t(cx + 7, y + 61, chip, 12, fill="#535c6e")
            cx += w + 6
    D_.t(C, KY + KH + (-50 if smal else 26), d["utan_rubrik"], 16, "700", fill="#535c6e", anchor="middle")
    for (x, y) in inpos:
        if smal:
            D_.read(f"M{x + BW/2} {y + BH} V {chattar[0][1] - 4}")
        else:
            D_.read(f"M{x + BW} {y + BH/2} L {chattar[0][0] + 4} {chattar[0][1] + 40}")
    for i_, ((x, y), (namn, sub)) in enumerate(zip(utpos, d["ut_utan"])):
        ruta(x, y, namn, sub, G, fill="#f4f6f9", tc="#535c6e")
        if smal:
            D_.read(f"M{C} {chattar[2][1] + 84} V {y - 4}")
        else:
            D_.read(f"M{chattar[min(i_, 2)][0] + 340} {chattar[min(i_, 2)][1] + 43} L {x - 4} {y + BH/2}")
    D_.a('</g>')

    # ---------- med projekt ----------
    D_.a('<g class="ov-med">')
    D_.you(f"M{C} 62 V {PY - 4}")
    D_.a(f'<rect x="{KX}" y="{KY}" width="{KW}" height="{KH}" rx="26" fill="none" stroke="{G}" stroke-width="2" stroke-dasharray="8 6"/>')
    D_.t(C, KY + KH - 12, d["konto"], 14, "600", fill="#535c6e", anchor="middle")
    # fler projekt i samma form: en bunt bakom och en rad under
    for o in ((12, 6) if smal else (18, 9)):
        D_.a(f'<rect x="{PX + o}" y="{PY - o}" width="{PW}" height="{PH}" rx="20" fill="#f6f8fd" stroke="{P}" stroke-opacity=".45" stroke-width="1.6"/>')
    px_ = PX + (34 if any(x[3] == "syskon" for x in v) else 0)
    for k, namn in enumerate(d.get("syskon", []) + ["+ nästa"]):
        w_ = 30 + len(namn) * 8.4
        sista = k == len(d.get("syskon", []))
        dash = ' stroke-dasharray="5 4"' if sista else ""
        D_.a(f'<rect x="{px_}" y="{PY + PH + 10}" width="{w_}" height="34" rx="17" fill="{"#ffffff" if sista else "#eef3fd"}" stroke="{P}" stroke-opacity=".55" stroke-width="1.5"{dash}/>')
        D_.t(px_ + w_ / 2, PY + PH + 32.5, namn, 15, "600", fill="#1b3f9e", anchor="middle")
        px_ += w_ + 8
    D_.a(f'<a href="#{d["nasta"]}"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="20" fill="#eef3fd" stroke="{P}" stroke-width="3"/>')
    D_.t(PX + 24, PY + 36, d["projekt"], 21, "700", fill="#1b3f9e")
    D_.t(PX + 24, PY + 58, d["projekt_sub"], 14, fill="#1b3f9e", op=".8")
    for i, rad in enumerate(d["inuti"]):
        D_.a(f'<rect x="{PX + 24}" y="{RY0 + i * RS}" width="{PW - 48}" height="{RH}" rx="10" fill="#ffffff" stroke="{P}" stroke-opacity=".35"/>')
        D_.t(PX + 66, RY0 + i * RS + 29, rad, 16, "500", fill="#1b3f9e")
    D_.a('</a>')
    for (x, y) in inpos:
        if smal:
            D_.read(f"M{x + BW/2} {y + BH} V {PY - 4}")
        else:
            D_.read(f"M{x + BW} {y + BH/2} H {PX - 4}")
    for (x, y), (namn, sub) in zip(utpos, d["ut"]):
        ruta(x, y, namn, sub, P)
        if smal:
            D_.write(f"M{x + BW/2} {PY + PH + (52 if d.get('syskon') else 0)} V {y - 4}")
        else:
            D_.write(f"M{PX + PW} {y + BH/2} H {x - 4}")
    D_.a('</g>')

    # ---------- korten med vinsterna, ett läge per tillstånd ----------
    if smal:
        kort = [(0 if i % 2 == 0 else W, 0, 0, 0) for i in range(4)]
    else:
        kort = [(10, 330, 316, 108), (774, 330, 316, 108), (10, 466, 316, 108), (774, 466, 316, 108)]
    # vilket kort som står var: platser[i] = kortplats för vinst i (vänster uppe, höger uppe, vänster nere, höger nere)
    plats = d.get("platser", [0, 1, 2, 3])
    kort = [kort[plats[i]] for i in range(4)]
    # siffror på delarna i med-läget
    D_.a('<g class="ov-med">')
    tagna = []
    for n, (rubrik, ist, utan, mal) in enumerate(v, 1):
        x, y, w, h = kort[n - 1]
        vanster = x < C and not smal
        malen = mal if isinstance(mal, list) else [mal]
        for m in malen:
            if m == "konto":
                bx, by = (KX + 26 if vanster or smal else KX + KW - 26), KY + KH - 22
            elif m == "syskon":
                bx, by = PX + 14, PY + PH + 27
            elif m == "projekt":
                bx, by = (PX + 4 if vanster else PX + PW - 4), PY + 4
            elif isinstance(m, tuple):  # ("in", i): en ruta som går in
                ix, iy = inpos[m[1]]
                bx, by = (ix + BW - 22, iy + BH - 4) if not smal else (ix + BW - 22, iy + 18)
            else:
                bx, by = (PX + 44 if vanster else PX + PW - 44), rader[m]
            while any(abs(bx - tx) < 30 and abs(by - ty) < 30 for tx, ty in tagna):
                bx += 34 if bx < C else -34
            tagna.append((bx, by))
            if not smal:
                ex = x + w if x < C else x
                D_.a(f'<path d="M{ex} {y + 36} L {bx + (-15 if x < C else 15)} {by}" fill="none" stroke="{P}" stroke-opacity=".45" stroke-width="1.6"/>')
            D_.a(f'<circle cx="{bx}" cy="{by}" r="15" fill="{P}" stroke="#ffffff" stroke-width="2.5"/>')
            D_.t(bx, by + 5.5, str(n), 15, "700", fill="#ffffff", anchor="middle")
    D_.a('</g>')
    for n, (rubrik, ist, utan, mal) in enumerate(v if not smal else [], 1):
        x, y, w, h = kort[n - 1]
        D_.a('<g class="ov-utan">')
        D_.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#ffffff" stroke="#d5dae4" stroke-width="1.5"/>')
        D_.a(f'<circle cx="{x + 30}" cy="{y + 36}" r="15" fill="#e3e7ee"/>')
        D_.a(f'<path d="M{x+24} {y+30} l12 12 M{x+36} {y+30} l-12 12" stroke="#6b7385" stroke-width="2.4" stroke-linecap="round"/>')
        for k, rad in enumerate(utan):
            D_.t(x + 56, y + 42 + k * 23, rad, 17, "600", fill="#535c6e")
        D_.a('</g><g class="ov-med">')
        D_.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#ffffff" stroke="{P}" stroke-opacity=".5" stroke-width="2"/>')
        D_.a(f'<circle cx="{x + 30}" cy="{y + 36}" r="15" fill="{P}"/>')
        D_.t(x + 30, y + 41.5, str(n), 15, "700", fill="#ffffff", anchor="middle")
        D_.t(x + 56, y + 42, rubrik, min(18, round((w - 66) / (len(rubrik) * 0.55), 1)), "700", fill="#141a26")
        for k, rad in enumerate(ist):
            D_.t(x + 56, y + 67 + k * 20, rad, 15, fill="#535c6e")
        D_.a('</g>')
    return D_.done()


