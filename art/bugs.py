"""The bug collection: six real bugs, each drawn as the insect it behaves like."""
from itertools import pairwise

import numpy as np

from lettering import Lettering
from look import THEMES, esc
from pixels import Layer, paths, rgb, shade

W, H, SCALE = 90, 50, 3          # the picture of one insect, in pixels, and how big a pixel is
CARD = (270, 290)
MID = (W - 1) / 2
INK = "#14121c"

LETTERS = {
    "K": ["XX...XX", "XX..XX.", "XX.XX..", "XXXX...", "XXXX...", "XX.XX..", "XX..XX.", "XX...XX"],
    "C": [".XXX.", "XX.XX", "XX...", "XX...", "XX...", "XX.XX", ".XXX."],
    "0": [".XXX.", "XX.XX", "XX.XX", "XX.XX", "XX.XX", "XX.XX", ".XXX."],
    "1": [".XX", "XXX", ".XX", ".XX", ".XX", ".XX", ".XX"],
    "3": ["XXXX.", "...XX", "...XX", ".XXX.", "...XX", "...XX", "XXXX."],
    "8": [".XXX.", "XX.XX", "XX.XX", ".XXX.", "XX.XX", "XX.XX", ".XXX."],
    "\\": ["XX....", "XX....", ".XX...", ".XX...", "..XX..", "..XX..", "...XX.", "...XX."],
    "n": ["......", "......", "XXXXX.", "XX..XX", "XX..XX", "XX..XX", "XX..XX", "XX..XX"],
}


class Insect(Layer):
    """A layer that knows that insects are the same on both sides."""

    def __init__(self):
        super().__init__(W, H)

    def both(self, mask):
        return mask | mask[:, ::-1]

    def line(self, *points):
        m = np.zeros((H, W), bool)
        for (x0, y0), (x1, y1) in pairwise(points):
            n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
            for i in range(n + 1):
                x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
                if 0 <= x < W and 0 <= y < H:
                    m[y, x] = True
        return m

    def ball(self, cx, cy, rx, ry, color):
        return self.fill(self.oval(cx, cy, rx, ry), color, round_=(cx, cy, rx, ry))

    def dashes(self, cx, cy, rx, ry):
        """The edge of an oval, two pixels drawn and one left out, all the way round."""
        on = self.oval(cx, cy, rx, ry)
        inner = on & np.roll(on, 1, 0) & np.roll(on, -1, 0) & np.roll(on, 1, 1) & np.roll(on, -1, 1)
        edge = np.argwhere(on & ~inner)
        edge = edge[np.argsort(np.arctan2(edge[:, 0] - cy, edge[:, 1] - cx))]
        m = np.zeros((H, W), bool)
        for i, (y, x) in enumerate(edge):
            m[y, x] = i % 3 < 2
        return m

    def legs(self, color, *lines):
        for points in lines:
            self.fill(self.both(self.line(*points)), color, lit=.35)
        return self

    def rim(self, color=INK):
        return self.outline(color)


def butterfly():
    """Littera occulta. The two wings carry two letters that only look alike."""
    b = Insect()
    hind = b.both(b.poly([(46, 24), (60, 24), (68, 30), (66, 39), (58, 44), (51, 38)]))
    fore = b.both(b.poly([(46, 19), (53, 8), (66, 3), (76, 5), (75, 14), (68, 23), (56, 27), (46, 26)]))
    b.fill(hind, "#2a4fae", normal=(0, -.2, 1)).rim()
    b.tint(b.both(b.poly([(47, 26), (59, 26), (64, 31), (62, 37), (57, 40), (52, 36)])), "#4f86ea")
    b.tint(b.both(b.oval(62, 36, 1.5, 1.5) | b.oval(58, 40, 1.5, 1.5) | b.oval(65, 32, 1.1, 1.1)), "#dfeaff")
    f = Insect()
    f.fill(fore, "#1f3c8c", normal=(0, -.2, 1)).rim()
    f.tint(f.both(f.poly([(47, 20), (54, 10), (66, 6), (72, 8), (71, 13), (65, 20), (55, 24), (47, 24)])), "#4f86ea")
    f.tint(f.both(f.poly([(48, 20), (54, 13), (58, 11), (55, 21), (49, 23)])), "#7fb0ff")
    for x, y in [(73, 8), (73, 12), (70, 17), (66, 21)]:
        f.tint(f.both(f.box(x, y, 1, 2)), "#dfeaff")
    for x in (22, 61):
        f.tint(f.art(LETTERS["K"], x, 8, "X"), "#ffffff")
    tail = Insect()
    tail.fill(tail.box(27, 16, 2, 3), "#ffd33d", lit=0)
    c = Insect()
    c.legs(INK, [(45, 13), (48, 9), (53, 4), (54, 4)])
    c.fill(c.both(c.box(54, 3, 2, 2)), INK, lit=.35)
    c.ball(MID, 26, 2.1, 10, "#4a3a55").ball(MID, 15, 2.6, 2.6, "#5b4868").rim()
    for y in (22, 26, 30, 34):
        c.tint(c.box(43, y, 4, 1), "#2d2338")
    return [(b, ""), (f, ""), (tail, "odd"), (c, "")]


def keycap():
    """Clavis cyrillica. A beetle with a key for a back."""
    b = Insect()
    b.legs("#2b2a38", [(56, 18), (62, 13), (66, 14)], [(58, 27), (66, 27), (69, 30)], [(56, 36), (62, 41), (63, 45)])
    b.legs("#2b2a38", [(57, 18), (62, 14)], [(58, 28), (66, 28)], [(56, 37), (61, 42)])
    b.legs("#2b2a38", [(47, 8), (51, 3), (56, 2)])
    b.ball(MID, 11, 7, 5, "#4b4a63").rim()
    b.fill(b.both(b.box(48, 7, 2, 2)), "#f4f1ea", lit=0)
    k = Insect()
    k.fill(k.box(31, 13, 28, 29) & ~k.both(k.box(58, 13, 1, 1) | k.box(58, 41, 1, 1)), "#8b93a8", normal=(0, .5, .8)).rim()
    k.fill(k.box(34, 13, 22, 23), "#f2efe8", normal=(0, -.25, 1))
    k.tint(k.box(34, 13, 22, 1), "#ffffff").tint(k.box(34, 35, 22, 1), "#cfd2dc")
    k.tint(k.box(44, 13, 2, 23), "#d6d6dd")
    k.tint(k.art(LETTERS["C"], 36, 16, "X"), "#272433").tint(k.art(LETTERS["C"], 49, 25, "X"), "#d8402f")
    return [(b, ""), (k, "press")]


def ladybird():
    """Coccinella octopunctata. The common one has seven spots."""
    b = Insect()
    b.legs(INK, [(55, 17), (61, 13), (63, 10)], [(59, 27), (65, 27), (67, 30)], [(55, 37), (60, 41), (61, 45)])
    b.legs(INK, [(56, 17), (61, 14)], [(59, 28), (65, 28)], [(55, 38), (60, 42)])
    b.legs(INK, [(47, 7), (51, 3), (52, 3)])
    b.ball(MID, 10, 6.5, 4.5, "#2c2938")
    b.ball(MID, 14, 11, 5.5, "#2c2938").rim()
    b.fill(b.both(b.oval(52, 12, 2.2, 2.2) | b.box(48, 7, 2, 1)), "#f4f1ea", lit=.3)
    s = Insect()
    s.ball(MID, 29, 17, 16, "#e0392c").rim()
    s.tint(s.box(44, 14, 2, 32), "#7c1a18")
    s.tint(s.oval(MID, 17, 3.6, 3.2) | s.both(s.oval(53.5, 22, 3, 3) | s.oval(57.5, 31, 2.5, 3) | s.oval(51, 38.5, 3, 2.6)), "#211a26")
    e = Insect()
    e.fill(e.oval(50.5, 30, 4, 4), "#ffd33d", lit=0).fill(e.oval(50.5, 30, 2.8, 2.8), "#211a26", lit=0)
    return [(b, ""), (s, ""), (e, "odd")]


def caterpillar():
    """Linea abscissa. What came after the first line end never arrived."""
    wave = [30, 29, 27, 25, 25, 27, 29, 30, 29]
    g = Insect()
    for i in range(8, 2, -1):
        cx, cy = 16 + i * 7.6, wave[i]
        g.on[g.oval(cx, cy, 5.4, 7)] = False
        g.fill(g.dashes(cx, cy, 5.4, 7), "#8b93a8", lit=0)
    b = Insect()
    for i in (2, 1):
        b.ball(16 + i * 7.6, wave[i], 5.4, 7, "#58b75f").rim()
        b.fill(b.oval(16 + i * 7.6, wave[i] - 2, 1.5, 1.5), "#ffd76a", lit=.3)
    for x, y in ((21, 37), (25, 36), (29, 35), (33, 34)):
        b.fill(b.box(x, y, 2, 3), "#3c8d49", lit=0).fill(b.box(x, y + 2, 2, 1), INK, lit=0)
    b.fill(b.line((12, 22), (9, 16), (8, 15)) | b.line((17, 22), (19, 15), (20, 14)), INK, lit=.35)
    b.ball(14, 29, 6.8, 7.2, "#7ccf7a").rim()
    b.fill(b.box(10, 27, 2, 3) | b.box(15, 27, 2, 3), INK, lit=0).fill(b.box(12, 33, 3, 1), "#2f6b3c", lit=0)
    cut = Insect()
    cut.fill(cut.box(37, 4, 1, 42) & (cut.y % 4 < 2), "#ff6b4a", lit=0)
    cut.fill(cut.art(LETTERS["\\"], 41, 5, "X") | cut.art(LETTERS["n"], 47, 5, "X"), "#ff6b4a", lit=0)
    return [(g, "ghost"), (b, ""), (cut, "flat")]


def tab(layer, x, y, lit):
    """A browser tab the size of a fingernail."""
    layer.fill(layer.box(x, y, 14, 8), "#f2f5fa" if lit else "#7a8194", lit=0)
    layer.fill(layer.box(x, y, 14, 3), "#3fb950" if lit else "#565d70", lit=0)
    layer.fill(layer.box(x + 1, y + 1, 1, 1) | layer.box(x + 3, y + 1, 1, 1), "#ffffff" if lit else "#8f96a8", lit=0)
    for i, w in enumerate((9, 6) if lit else ()):
        layer.fill(layer.box(x + 2, y + 4 + i * 2, w, 1), "#9aa6bd", lit=0)


def ant():
    """Tabula septima. Six legs, six connections, and a seventh tab that waits."""
    t = Insect()
    spots = [(5, 6), (5, 20), (5, 34), (71, 3), (71, 14), (71, 25)]
    for x, y in spots:
        tab(t, x, y, True)
    t.rim()
    d = Insect()
    tab(d, 71, 37, False)
    d.rim()
    dots = [Insect().fill(d.box(x, 41, 2, 2), "#ffd33d", lit=0) for x in (73, 77, 81)]
    b = Insect()
    ends = [(19, 11), (19, 25), (19, 39), (70, 8), (70, 19), (70, 30)]
    roots = [(40, 20), (40, 23), (40, 26), (48, 20), (48, 23), (48, 26)]
    for (x0, y0), (x1, y1) in zip(roots, ends, strict=True):
        knee = ((x0 + x1) / 2, (y0 + y1) / 2 - 3)
        b.fill(b.line((x0, y0), knee, (x1, y1)), "#5d2c20", lit=.35)
        b.fill(b.line((x0, y0 + 1), (knee[0], knee[1] + 1)), "#5d2c20", lit=.35)
    b.fill(b.both(b.line((47, 8), (49, 4), (53, 2), (55, 3))), "#5d2c20", lit=.35)
    b.ball(MID, 37, 7.5, 8.5, "#a8492c").ball(MID, 23, 4, 6, "#b9573a").ball(MID, 12.5, 6, 5, "#b9573a").rim("#2a1310")
    b.fill(b.both(b.box(48, 10, 2, 2)), "#f4f1ea", lit=0)
    for y in (34, 38, 42):
        b.tint(b.box(36, y, 18, 1), "#7c3320")
    return [(t, ""), (d, ""), *[(dot, f"wait w{i}") for i, dot in enumerate(dots)], (b, "")]


def pagemoth():
    """Pagina mendax. Two wings, two different numbers."""
    b = Insect()
    hind = b.both(b.poly([(47, 30), (62, 32), (66, 38), (62, 45), (54, 46), (48, 39)]))
    b.fill(hind, "#b98f5f", normal=(0, -.2, 1)).rim()
    b.tint(b.both(b.oval(58.5, 39, 3.2, 3.2)), "#f3e6c8").tint(b.both(b.oval(58.5, 39, 1.7, 1.7)), "#5d4026")
    p = Insect()
    slope = .22
    lean = np.round((np.abs(p.x - MID)) * slope)      # a page rises towards its outer edge
    flat = p.y + lean
    page = (np.abs(p.x - MID) > 1) & (np.abs(p.x - MID) < 31) & (flat >= 15) & (flat < 38)
    p.fill(page, "#f6eedb", normal=(0, -.2, 1)).rim()
    p.tint(page & (np.abs(p.x - MID) < 4), "#dccfae").tint(page & (flat >= 37), "#dccfae")
    for row, (a, z) in enumerate([(6, 27), (6, 24), (6, 26)]):
        p.tint(page & (flat == 29 + row * 3) & (np.abs(p.x - MID) >= a) & (np.abs(p.x - MID) < z), "#b9ae93")
    lie = Insect()
    for layer, text, x, color in ((p, "310", 20, "#1f7a3d"), (lie, "83", 57, "#d8402f")):
        for ch in text:
            layer.fill(layer.art(LETTERS[ch], x, 14, "X"), color, lit=0)
            x += len(LETTERS[ch][0]) + 1
    c = Insect()
    c.fill(c.both(c.line((46, 12), (50, 6), (55, 3)) | c.line((49, 8), (52, 8)) | c.line((51, 6), (55, 6)) | c.line((50, 6), (50, 4)) | c.line((52, 5), (52, 2))), "#4a3524", lit=.35)
    c.ball(MID, 28, 3.4, 13, "#8a6238").ball(MID, 14, 4, 3.6, "#9a7044").rim()
    c.fill(c.both(c.box(47, 12, 1, 2)), INK, lit=0)
    for y in (22, 26, 30, 34):
        c.tint(c.box(41, y, 8, 1), "#5f4223")
    return [(b, ""), (p, ""), (lie, "odd"), (c, "")]


# file, drawing, name, what it means, what went wrong, where it was, what happened to it
BUGS = [
    ("letter", butterfly, "Littera occulta", "hidden letter",
     ("Search for казакша did not find", "Қазақша because of the tails."), "Dreamshift #9212", "merged"),
    ("key", keycap, "Clavis cyrillica", "Cyrillic key",
     ("The C key types Cyrillic С in", "Russian, and shortcuts ignore it."), "Dreamshift #9211", "in review"),
    ("number", ladybird, "Coccinella octopunctata", "ladybird, one spot too many",
     ("8 701 is +7 701 in Kazakhstan,", "but it is saved as +8 701."), "Dreamshift #9213", "confirmed"),
    ("line", caterpillar, "Linea abscissa", "line cut short",
     ("Windows cut the instructions", "for AI agents after line one."), "Rens Office b3633bc", "fixed"),
    ("tab", ant, "Tabula septima", "seventh tab",
     ("Browsers allow six connections", "per site, so tab seven froze."), "Rens Office 3898bcc", "fixed"),
    ("page", pagemoth, "Pagina mendax", "lying page",
     ("The page computed with 310", "and told its reader 83."), "Will it glow? 09e136c", "fixed"),
]
STATES = {"merged": "purple", "in review": "green", "confirmed": "yellow", "fixed": "green"}
CSS = """
.odd{animation:odd 5.5s steps(1) infinite}
@keyframes odd{0%{opacity:1}70%{opacity:0}78%{opacity:1}86%{opacity:0}94%{opacity:1}}
.ghost{animation:ghost 2.8s ease-in-out infinite alternate}
@keyframes ghost{from{opacity:1}to{opacity:.3}}
.press{animation:press 4.6s steps(1) infinite}
@keyframes press{0%{transform:none}60%{transform:translateY(1px)}64%{transform:none}70%{transform:translateY(1px)}74%{transform:none}}
.wait{animation:wait 1.8s steps(1) infinite}
.w1{animation-delay:.3s}.w2{animation-delay:.6s}
@keyframes wait{0%{opacity:1}50%{opacity:.15}}
""".replace("\n", "")


def bug(theme, entry):
    """One specimen: the insect on its pin, and the label under it."""
    _, draw, name, meaning, text, where, state = entry
    t, pen, night = THEMES[theme], Lettering(), theme == "dark"
    w, h = CARD
    board = "#2c3460" if night else "#f4efe4"
    ambient = (.58, .58, .60) if night else (.58, .57, .56)
    parts = draw()

    rows = np.flatnonzero(np.any([layer.on for layer, _ in parts], axis=(0, 2)))
    down = round((H - 3 - rows[0] - rows[-1]) / 2)
    solid = np.zeros((H, W), bool)
    for layer, kind in parts:
        if kind not in ("ghost", "flat"):  # these two are not things, so they throw no shadow
            solid |= layer.on
    shadow = np.zeros((H, W), bool)
    shadow[2:, 2:] = solid[:-2, :-2]
    ground = np.ones((H, W, 3)) * rgb(board)
    drawn = [paths(ground * .74, shadow & ~solid)]
    for layer, kind in parts:
        picture = paths(shade(layer, ambient, [dict(at=(30, -14, 46), color=(.62, .60, .58))]), layer.on)
        drawn.append(f'<g class="{kind}">{picture}</g>' if kind else picture)
    color = t[STATES[state]]

    top, x = H * SCALE, 14
    label = f"{name}, {meaning}. {' '.join(text)} {where}, {state}."
    words = (pen.write(x, top + 27, 14.5, name, t["text"], italic=True) + pen.write(x, top + 46, 12, meaning, t["dim"])
             + pen.write(x, top + 73, 12.2, text[0], t["text"]) + pen.write(x, top + 91, 12.2, text[1], t["text"])
             + pen.write(x, top + 122, 11.5, where, t["dim"])
             + pen.write(w - x, top + 122, 11.5, state, t["text"], anchor="end")
             + f'<circle cx="{w - x - len(state) * 11.5 * .6 - 9:.1f}" cy="{top + 118}" r="4" fill="{color}"/>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
        f"<title>{esc(label)}</title><style>{CSS}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
        f'<defs><clipPath id="w"><rect width="{w}" height="{h}" rx="10"/></clipPath>{pen.defs()}</defs>'
        f'<g clip-path="url(#w)"><rect width="{w}" height="{h}" fill="{t["bg"]}"/><rect width="{w}" height="{top}" fill="{board}"/>'
        f'<g transform="scale({SCALE}) translate(0 {down})" shape-rendering="crispEdges">{"".join(drawn)}</g>'
        f'<path d="M0 {top + .5}h{w}M{x} {top + 103.5}h{w - 2 * x}" stroke="{t["line"]}"/>{words}</g>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="9.5" fill="none" stroke="{t["line"]}"/></svg>\n')
