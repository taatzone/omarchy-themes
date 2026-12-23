#!/usr/bin/env python3
"""Draws the wallpapers as SVG pages, from the same drawing code as github.com/taatzone.

Run: python3 scripts/wallpapers.py OUTDIR [WORD], then node scripts/render.cjs OUTDIR [THEMES]
WORD is the name in the corner of the first one (letters: a e n o r t u y z).
Needs the profile's repo next to this one (../taatzone-profile) for the name and the figures.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("profile_build", ROOT.parent / "taatzone-profile/scripts/build.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
WORD = sys.argv[2] if len(sys.argv) > 2 else "yourzone"
W, H, M = 2560, 1440, 56
LETTERS = dict(b.LETTERS, y=("M4-60L26-2M48-60L22 12Q16 26 4 26", 52, []), u=("M4-60V-24A22 24 0 0 0 48-24V-60M48-24V0", 52, [(26, -24, 22, 24)]),
               r=("M4 0V-60M4-36Q6-60 32-60", 34, []))
for p in b.PLUGINS:
    p["status"] = "listed"                       # no review marks on a wallpaper


def page(name, mode, c, body, title, k=2):
    """The sheet: paper, squares, border with zone marks, and a small title block."""
    d = f'<rect width="{W}" height="{H}" fill="{c["paper"]}"/><rect width="{W}" height="{H}" fill="url(#shade)"/><g transform="scale({k})"><rect width="{W / k}" height="{H / k}" fill="url(#g)"/><rect width="{W / k}" height="{H / k}" fill="url(#G)"/></g>'
    top, low = M + 26, H - M                     # leaves the top edge to the bar
    d += f'<g class="s"><path class="t" d="M{M} {top}H{W - M}V{low}H{M}z"/><path class="i" d="M{M + 34} {top + 34}H{W - M - 34}V{low - 34}H{M + 34}z"/>'
    for i in range(12):
        x = M + (W - 2 * M) / 12 * i
        if i:
            d += f'<path class="t" d="M{x:.0f} {top}v34M{x:.0f} {low - 34}v34"/>'
        for y in (top + 23, low - 11):
            d += b.text(x + (W - 2 * M) / 24, y, str(i + 1), 17, c["thin"])
    for i in range(7):
        y = top + (low - top) / 7 * i
        if i:
            d += f'<path class="t" d="M{M} {y:.0f}h34M{W - M - 34} {y:.0f}h34"/>'
        for x in (M + 17, W - M - 17):
            d += b.text(x, y + (low - top) / 14 + 6, "ABCDEFG"[i], 17, c["thin"])
    x, y = W - M - 34, low - 34
    d += f'<path class="i" d="M{x - 560} {y}v-84H{x}M{x - 250} {y}v-84"/>' + b.text(x - 540, y - 54, "DRAWING", 15, c["thin"], "start") + b.text(x - 540, y - 22, title, 25, c["ink"], "start") + b.text(x - 230, y - 54, "DRAWN BY", 15, c["thin"], "start") + b.text(x - 230, y - 22, "taatzone", 25, c["ink"], "start") + "</g>"
    css = b.CSS.replace("INK", c["ink"]).replace("THIN", c["thin"]).replace("mono,ui-monospace", "'JetBrainsMono Nerd Font','JetBrains Mono'")
    mid, edge = (("#2368ad", .30), ("#03101f", .55)) if mode == "night" else (("#ffffff", .6), ("#c9dcef", .4))
    shade = f'<defs><radialGradient id="shade" cx=".5" cy=".45" r=".78"><stop offset="0" stop-color="{mid[0]}" stop-opacity="{mid[1]}"/><stop offset=".5" stop-color="{c["paper"]}" stop-opacity="0"/><stop offset=".5" stop-color="{edge[0]}" stop-opacity="0"/><stop offset="1" stop-color="{edge[0]}" stop-opacity="{edge[1]}"/></radialGradient></defs>'
    (out / f"{mode}-{name}.html").write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0}}{css}.s .i{{stroke-width:2.6}}.s .t{{stroke-width:1.5}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{shade}{b.grid(c)}{d}{body}</svg>')


def wordmark(word, c, x0=170, base=1180, k=1.12):
    """The name, small and in the lower left corner, with its construction lines and sizes."""
    gap, half = 24, 7.6
    total = sum(LETTERS[ch][1] for ch in word) + gap * (len(word) - 1)
    left, right = x0 - half * k, x0 + total * k + half * k
    tall = any(ch in "t" for ch in word)
    top, xh, low = base - ((86 if tall else 60) + half) * k, base - (60 + half) * k, base + half * k
    g = "".join(f'<path class="t" d="M{left - 46:.1f} {y:.1f}H{right + 80:.1f}"/>' for y in sorted({top, xh, low}))
    g += "".join(f'<path class="t c" opacity=".6" d="M{left - 24:.1f} {y:.1f}H{right + 24:.1f}"/>' for y in (base, base - 60 * k))
    rounds = edge = hatch = bone = ""
    x = 0
    for i, ch in enumerate(word):
        d, w, circles = LETTERS[ch]
        t = f'<g transform="translate({x0 + x * k:.1f} {base}) scale({k})">'
        pen = 'fill="none" stroke-linejoin="round" stroke-linecap="round"'
        rounds += t + "".join(f'<ellipse class="t" cx="{a}" cy="{e}" rx="{p}" ry="{q}"/><path class="t c" d="M{a - p - 9} {e}h{2 * p + 18}M{a} {e - q - 9}v{2 * q + 18}"/>' for a, e, p, q in circles) + "</g>"
        edge += f'{t}<path d="{d}" {pen} stroke="{c["ink"]}" stroke-width="{2 * half}"/><path d="{d}" {pen} stroke="{c["paper"]}" stroke-width="{2 * half - 4.4}"/></g>'
        hatch += f'{t}<path d="{d}" {pen} stroke="url(#hatch)" stroke-width="{2 * half - 4.4}"/></g>'
        bone += f'{t}<path d="{d}" {pen} stroke="{c["ink"]}" stroke-width="2"/></g>'
        if i:
            g += f'<path class="t h" opacity=".55" d="M{x0 + (x - gap / 2) * k:.1f} {top - 26:.1f}V{low + 14:.1f}"/>'
        x += w + gap
    def size(x1, y1, x2, y2, label):
        mx, my, flat = (x1 + x2) / 2, (y1 + y2) / 2, y1 == y2
        a = f"M{x1 + 11:.1f} {y1 - 4:.1f}L{x1:.1f} {y1:.1f}L{x1 + 11:.1f} {y1 + 4:.1f}M{x2 - 11:.1f} {y1 - 4:.1f}L{x2:.1f} {y1:.1f}L{x2 - 11:.1f} {y1 + 4:.1f}" if flat else f"M{x1 - 4:.1f} {y1 + 11:.1f}L{x1:.1f} {y1:.1f}L{x1 + 4:.1f} {y1 + 11:.1f}M{x1 - 4:.1f} {y2 - 11:.1f}L{x1:.1f} {y2:.1f}L{x1 + 4:.1f} {y2 - 11:.1f}"
        shaft = f"M{x1:.1f} {y1:.1f}H{mx - 30:.1f}M{mx + 30:.1f} {y1:.1f}H{x2:.1f}" if flat else f"M{x1:.1f} {y1:.1f}V{y2:.1f}"
        return f'<path class="t" d="{shaft}{a}"/>' + (b.text(mx, y1 + 6, label, 18, c["ink"]) if flat else b.text(x1 + 12, my + 6, label, 18, c["ink"], "start"))
    drop = 74 if "y" in word else 56                 # room for the tail of a y
    g += f'<path class="t" d="M{left:.1f} {low + 8:.1f}V{low + drop + 10:.1f}M{right:.1f} {low + 8:.1f}V{low + drop + 10:.1f}"/>'
    g += size(left, low + drop, right, low + drop, f"{right - left:.0f}") + size(right + 52, top, right + 52, low, f"{low - top:.0f}")
    return f'<g class="s">{g}{rounds}{edge}{hatch}{bone}</g>'


def machine(c):
    """A laptop taken apart: every layer in the same oblique view, lifted off the one below."""
    ox, oy = W / 2, 0
    shift = [0]                                  # moves a layer towards the front
    P = lambda x, y, z: (ox - 130 + (x - y - shift[0]) * .87, oy + (x + y + shift[0]) * .26 - z)      # x to the right, y to the left, z up
    path = lambda pts, z, close=True: "M" + "L".join("%.1f %.1f" % P(x - 400, y - 270, z) for x, y in pts) + ("z" if close else "")
    box = lambda x, y, w, h: [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    paper = f'style="fill:{c["paper"]}"'
    def slab(z, t, x=0, y=0, w=800, h=540):
        side = [P(x - 400, y + h - 270, z), P(x + w - 400, y + h - 270, z), P(x + w - 400, y - 270, z)]
        s = "M" + "L".join("%.1f %.1f" % q for q in side) + "L" + "L".join("%.1f %.1f" % (q[0], q[1] + t) for q in side[::-1]) + "z"
        return f'<path class="i" {paper} d="{s}M{side[1][0]:.1f} {side[1][1]:.1f}v{t}"/><path class="i" {paper} d="{path(box(x, y, w, h), z)}"/>'
    T = lambda pts, z, close=True: f'<path class="t" d="{path(pts, z, close)}"/>'
    I = lambda pts, z: f'<path class="i" d="{path(pts, z)}"/>'
    def round_(x, y, r, z, cls="t"):
        import math
        return f'<path class="{cls}" d="{path([(x + r * math.cos(a / 20 * math.pi), y + r * math.sin(a / 20 * math.pi)) for a in range(40)], z)}"/>'
    zs = dict(base=-1128, cells=-945, board=-770, keys=-560, screen=-312)
    g = ""
    posts = lambda a, z: "".join('<path class="t h" d="M%.1f %.1fV%.1f"/>' % (*P(x - 400, y - 270, zs[a]), P(x - 400, y - 270, zs[z])[1]) for x, y in ((0, 0), (800, 0), (0, 540), (800, 540)))
    # base
    z = zs["base"]; g += slab(z, 26) + T(box(24, 24, 752, 492), z) + "".join(T(box(90 + i * 34, 60, 16, 120), z) for i in range(7)) + "".join(round_(x, y, 12, z) for x, y in ((50, 50), (750, 50), (50, 490), (750, 490)))
    g += posts("base", "cells")
    # battery
    z = zs["cells"]; g += "".join(slab(z, 22, 60 + i * 172, 290, 160, 200) + T(box(74 + i * 172, 304, 132, 172), z) for i in range(4)) + f'<path d="{path([(120, 390), (160, 390)], z, False)}{path([(140, 370), (140, 410)], z, False)}" stroke="{c["red"]}" stroke-width="4" fill="none"/>'
    g += posts("cells", "board")
    # board: chip, memory, fan
    z = zs["board"]; shift[0] = 200; g += slab(z, 10, 0, 0, 800, 330) + round_(120, 140, 92, z, "i") + round_(120, 140, 30, z)
    import math
    g += "".join(T([(120 + 32 * math.cos(a), 140 + 32 * math.sin(a)), (120 + 88 * math.cos(a + .45), 140 + 88 * math.sin(a + .45))], z, False) for a in [i / 11 * math.tau for i in range(11)])
    g += T([(212, 110), (330, 110)], z, False) + T([(212, 130), (330, 130)], z, False) + T([(212, 150), (330, 150)], z, False)
    g += slab(z + 14, 14, 330, 70, 130, 130) + T(box(350, 90, 90, 90), z + 14)
    g += "".join(T([(338 + i * 14, 200), (338 + i * 14, 240 + i % 3 * 14), (520, 240 + i % 3 * 14)], z, False) for i in range(3)) + "".join(I(box(530, 60 + i * 60, 220, 40), z) + "".join(T(box(542 + k * 52, 67 + i * 60, 40, 26), z) for k in range(4)) for i in range(2)) + "".join(I(box(530 + i * 60, 220, 36, 30), z) for i in range(4))
    shift[0] = 0
    g += posts("board", "keys")
    # keyboard
    z = zs["keys"]; g += slab(z, 18)
    for r in range(5):
        for k in range(14):
            if r == 4 and 3 < k < 10:
                continue
            g += T(box(48 + k * 50.6, 40 + r * 50, 44, 43), z)
    g += T(box(48 + 4 * 50.6, 240, 6 * 50.6 - 6, 43), z) + I(box(270, 330, 260, 160), z)
    g += posts("keys", "screen")
    # screen, face up, with a window or two
    z = zs["screen"]; g += slab(z, 16) + I(box(28, 28, 744, 470), z) + T([(28, 54), (772, 54)], z, False) + I(box(48, 74, 400, 404), z) + I(box(468, 74, 284, 192), z) + I(box(468, 286, 284, 192), z)
    g += "".join(T([(70, 104 + i * 30), (70 + (230, 310, 180, 340, 260, 120, 290, 200, 330, 150)[i], 104 + i * 30)], z, False) for i in range(10)) + T([(490, 220), (540, 160), (590, 190), (640, 120), (700, 150), (730, 105)], z, False)
    # notes
    for n, (key, name, y) in enumerate((("screen", "screen", 0), ("keys", "keys", 0), ("board", "board and fan", 0), ("cells", "battery", 0), ("base", "base", 0))):
        px, py = P(400, -270, zs[key]) if key not in ("cells", "board") else P(336, 20, zs[key]) if key == "cells" else P(400, -70, zs[key])
        qx = 1800
        g += f'<path class="t" d="M{px:.0f} {py:.0f}H{qx}"/><circle cx="{px:.0f}" cy="{py:.0f}" r="5" fill="{c["red"]}"/><circle class="i" cx="{qx + 26}" cy="{py:.0f}" r="26"/>' + b.text(qx + 26, py + 8, str(n + 1), 23, c["ink"]) + b.text(qx + 72, py + 8, name, 25, c["ink"], "start")
    return f'<g class="s">{g}</g>'


for mode, c in (("night", dict(b.NIGHT, paper="#0c3158")), ("day", b.DAY)):
    got = {}
    b.save = lambda name, m, c, x, y, w, h, body, label, css="": got.__setitem__(name, (x, y, w, h, body))
    b.drawings(mode, c)
    page(f"1-{WORD}", mode, c, wordmark(WORD, c), "name")
    page("2-laptop", mode, c, machine(c), "laptop, apart")
    figs = "".join(v[4] for n, v in got.items() if n.startswith("fig-"))
    k, x0, y0 = 2.42, b.L, b.FIGS
    rules = "".join(f'<path class="t" d="M{x0} {y0 + i * b.ROW}H{b.R}"/>' for i in (1, 2)) + "".join(f'<path class="t" d="M{x0 + 205 * i} {y0 + 8}V{b.WORK}"/>' for i in (1, 2, 3))
    page("3-figures", mode, c, f'<g transform="translate({(W - 820 * k) / 2 - x0 * k:.0f} {135 - y0 * k:.0f}) scale({k})">{rules}{figs}</g>', "figures 1 to 12")
    mid = f'<g class="s"><path class="t c" d="M{M + 34} {H / 2 + 13}H{W - M - 34}M{W / 2} {M + 60}V{H - M - 34}"/><circle class="t" cx="{W / 2}" cy="{H / 2 + 13}" r="16"/><circle cx="{W / 2}" cy="{H / 2 + 13}" r="4" fill="{c["red"]}"/></g>'
    page("4-blank", mode, c, mid, "blank sheet")
