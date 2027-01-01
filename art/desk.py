"""The animated window with the desk."""
import numpy as np

from look import BAR, window
from pixels import paths
from scene import H, W, flat, render

SCALE = 3
NOTE = ["..X.", "..XX", "..X.", "XXX.", "XXX."]
ZED = ["XXX", "..X", ".X.", "X..", "XXX"]


def dots(points, color, cls="", style=""):
    d = "".join(f"M{x} {y}h1v1h-1z" for x, y in points)
    return f'<path fill="{color}" d="{d}"' + (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "") + "/>"


def glyph(rows, x, y, color, cls, style=""):
    return dots([(x + i, y + j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch == "X"], color, cls, style)


def disc(cx, cy, rx, ry):
    """A pixel oval as one path."""
    out = []
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        xs = [x for x in range(W) if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1]
        if xs and 0 <= y < H:
            out.append(f"M{xs[0]} {y}h{len(xs)}v1h-{len(xs)}z")
    return "".join(out)


CSS = """
.show{animation:show 1.1s steps(19) backwards}
@keyframes show{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0)}}
.nod{animation:nod 1.3s steps(1) infinite}
@keyframes nod{0%{transform:none}50%{transform:translateY(1px)}}
.lids{animation:lids 5.2s steps(1) infinite;visibility:hidden}
@keyframes lids{0%,46%{visibility:hidden}47%{visibility:visible}50%,58%{visibility:hidden}59%{visibility:visible}62%{visibility:hidden}}
.t1{animation:t1 7s steps(1) infinite}.t2{animation:t2 7s steps(1) infinite;visibility:hidden}
@keyframes t1{0%{visibility:visible}60%{visibility:hidden}64%{visibility:visible}68%{visibility:hidden}72%{visibility:visible}}
@keyframes t2{0%{visibility:hidden}60%{visibility:visible}64%{visibility:hidden}68%{visibility:visible}72%{visibility:hidden}}
.bub{animation:bub 2.6s steps(9) infinite;opacity:0}
@keyframes bub{0%{transform:none;opacity:.95}85%{opacity:.95}100%{transform:translateY(-9px);opacity:0}}
.glow{animation:glow 3.4s steps(6) infinite alternate}
@keyframes glow{from{opacity:.35}to{opacity:1}}
.up{animation:up 4.8s steps(1) infinite;opacity:0}
@keyframes up{0%{transform:none;opacity:0}6%{transform:translate(-1px,-1px);opacity:.95}18%{transform:translate(-3px,-1px);opacity:.95}30%{transform:translate(-5px,-3px);opacity:.95}42%{transform:translate(-7px,-5px);opacity:.95}54%{transform:translate(-9px,-5px);opacity:.9}66%{transform:translate(-11px,-7px);opacity:.75}78%{transform:translate(-13px,-9px);opacity:.5}90%{transform:translate(-15px,-9px);opacity:.25}97%{opacity:0}}
.zz{animation:zz 4.8s steps(18) infinite;opacity:0}
@keyframes zz{0%{transform:none;opacity:0}12%{opacity:.95}70%{opacity:.8}100%{transform:translate(-3px,-18px);opacity:0}}
.tw{animation:tw 3.6s steps(1) infinite}
@keyframes tw{0%{opacity:1}55%{opacity:.25}75%{opacity:1}}
.cloud{animation:cloud 46s steps(92) infinite}
@keyframes cloud{from{transform:translateX(-22px)}to{transform:translateX(38px)}}
""".replace("\n", "")


def desk(theme):
    when = "night" if theme == "dark" else "day"
    done = render(when)

    def g(*names, cls=""):
        body = "".join(paths(*done[n]) for n in names)
        return f'<g class="{cls}">{body}</g>' if cls else body

    # everything that never moves behind the person is one flat picture
    back = {n: done[n] for n in ("wall", "sky")}
    img, on = flat(back), np.ones((H, W), bool)
    still_back = paths(img, on)
    if when == "night":
        sky = "".join(dots([p], "#fdf6d8", "tw", f"animation-delay:-{d}s") for p, d in [((9, 12), .4), ((14, 19), 1.7), ((17, 10), 2.9), ((29, 24), .9), ((11, 27), 2.2)])
        sky += "".join(dots([p], "#0f1330", "tw", f"animation-duration:{d}s;animation-delay:-{d / 3:.1f}s") for p, d in [((12, 37), 9), ((23, 35), 13), ((26, 34), 11)])
    else:
        puff = disc(8, 24, 6, 2.2) + disc(6, 22, 3, 2.4) + disc(10, 21.4, 3.4, 3)
        sky = f'<g clip-path="url(#pane)"><path class="cloud" fill="#fff" d="{puff}"/></g>'
    bubbles = "".join(dots([(x, 108)], "#e6ffee", "bub", f"animation-delay:-{d}s;animation-duration:{t}s") for x, d, t in [(90, .3, 2.6), (94, 1.5, 3.1), (97, 2.2, 2.3), (92, .9, 3.7)])
    glow = ""
    if when == "night":
        glow = '<g class="glow" fill="#3dff8c">' + "".join(f'<path fill-opacity="{o}" d="{disc(93.5, 103, r, r * .82)}"/>' for r, o in [(27, .05), (20, .06), (14, .08)]) + "</g>"
    ink = "#aebcf0" if when == "night" else "#3f5fae"
    notes = glyph(NOTE, 31, 64, ink, "up") + glyph(NOTE, 31, 64, ink, "up", "animation-delay:-2.4s")
    zeds = glyph(ZED, 8, 90, ink, "zz") + glyph(ZED, 10, 90, ink, "zz", "animation-delay:-2.4s")

    body = (
        '<defs><clipPath id="pane"><path d="M6 8h29v36h-29z"/></clipPath></defs>'
        f'<g transform="translate(0 {BAR}) scale({SCALE})" shape-rendering="crispEdges"><g class="show">'
        + still_back + sky + g("room") + notes + g("body")
        + '<g class="nod">' + g("head") + g("lids", cls="lids") + "</g>"
        + g("desk", "laptop", "flask") + bubbles + glow
        + g("cat") + g("tail", cls="t1") + g("tail_up", cls="t2") + zeds
        + "</g></g>")
    label = ("Pixel art: Dias Issabek in headphones at a desk with a laptop, a flask that glows green and a sleeping cat, "
             + ("at night" if when == "night" else "by day"))
    title = "~/desk: night shift" if when == "night" else "~/desk: day shift"
    return window(W * SCALE, H * SCALE + BAR, theme, title, lambda pen: body, label, css=CSS)
