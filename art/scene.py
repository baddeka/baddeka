"""The desk: a person in headphones, a laptop, a flask that glows, a sleeping cat. Night for the dark theme, day for the light one."""
import numpy as np

from look import GENES
from pixelfont import tiny
from pixels import Layer, rgb, shade
from projects import arcs

W, H = 110, 133
INK = {"night": "#0b0a14", "day": "#2b2433"}


def layers(when):
    night = when == "night"
    ink = INK[when]
    out = {}

    # ---------- the room ----------
    wall = Layer(W, H)
    wall.fill(wall.box(0, 0, W, H), "#5a6596" if night else "#c7d1e0")
    wall.fill(wall.box(0, 76, W, 40), "#454f7d" if night else "#8794b8")
    wall.fill(wall.box(0, 75, W, 1), "#6d79ad" if night else "#e2e8f2")
    for x in range(8, W, 17):
        wall.tint(wall.box(x, 79, 1, 40), "#3b4470" if night else "#7885aa")
    out["wall"] = wall

    # ---------- the window ----------
    sky = Layer(W, H)
    x0, y0, ww, wh = 6, 8, 29, 36
    if night:
        for i, c in enumerate(["#141a3c", "#1a2250", "#232c63", "#313a78", "#454a8a"]):
            sky.fill(sky.box(x0, y0 + i * 7, ww, 9), c, lit=0)
        sky.fill(sky.oval(26.5, 15.5, 4.6, 4.6), "#f6efcf", lit=0)
        sky.fill(sky.oval(24.6, 14.4, 3.8, 3.8), "#1a2250", lit=0)
        sky.fill(sky.oval(24.6, 14.4, 3.8, 3.8) & sky.box(0, 0, W, 15), "#141a3c", lit=0)
        roofs = [(6, 34, 5), (11, 30, 4), (15, 36, 4), (19, 32, 6), (25, 27, 4), (29, 34, 6)]
        for x, y, w in roofs:
            sky.fill(sky.box(x, y, w, 44 - y), "#0f1330", lit=0)
        for x, y in [(7, 37), (9, 40), (12, 33), (12, 37), (14, 41), (16, 39), (20, 35), (23, 35), (21, 39), (26, 30), (26, 34), (27, 38), (31, 37), (33, 40)]:
            sky.fill(sky.box(x, y, 1, 1), "#ffd977", lit=0)
    else:
        for i, c in enumerate(["#6fbbf0", "#83c7f4", "#99d3f7", "#b2dff9", "#cbeafb"]):
            sky.fill(sky.box(x0, y0 + i * 7, ww, 9), c, lit=0)
        sky.fill(sky.oval(13.5, 15.5, 4.4, 4.4), "#ffe27a", lit=0)
        sky.fill(sky.oval(12.6, 14.6, 2.6, 2.6), "#fff3bd", lit=0)
        sky.fill(sky.oval(10, 47, 13, 9) & sky.box(x0, y0, ww, wh), "#7cc47a", lit=0)
        sky.fill(sky.oval(29, 49, 14, 13) & sky.box(x0, y0, ww, wh), "#5fae68", lit=0)
    out["sky"] = sky

    room = Layer(W, H)
    wood, wood_light = ("#8a5a4a", "#a87058") if night else ("#a8683c", "#c98a58")
    for box in [(4, 6, 33, 2), (4, 44, 33, 2), (4, 6, 2, 40), (35, 6, 2, 40), (20, 8, 1, 36), (6, 25, 29, 1)]:
        room.fill(room.box(*box), wood)
    room.tint(room.box(4, 6, 33, 1), wood_light)
    room.fill(room.box(2, 46, 37, 3), wood_light, normal=(0, -1, 0.6))
    room.tint(room.box(2, 48, 37, 1), wood)
    # a cactus on the sill
    room.fill(room.box(27, 41, 6, 5), "#b5603a")
    room.tint(room.box(27, 41, 6, 1), "#d17a50")
    room.fill(room.box(29, 33, 3, 8), "#3f9a4a")
    room.tint(room.box(29, 33, 1, 8), "#66c06a")
    room.fill(room.box(27, 36, 1, 3), "#3f9a4a")
    room.fill(room.box(28, 38, 1, 1), "#3f9a4a")
    room.fill(room.box(33, 34, 1, 3), "#3f9a4a")
    room.fill(room.box(32, 36, 1, 1), "#3f9a4a")
    room.tint(room.box(30, 32, 1, 1), "#f59fb8")
    room.fill(room.box(30, 32, 1, 1), "#f59fb8")

    # a poster with a plasmid
    room.fill(room.box(79, 8, 25, 31), "#e9e2cf" if night else "#fffaf0")
    room.tint(room.box(79, 38, 25, 1), "#c9c0a8")
    cx, cy = 91.0, 21.0
    ring = room.oval(cx, cy, 8.6, 8.6) & ~room.oval(cx, cy, 6.1, 6.1)
    ang = (np.degrees(np.arctan2(room.x - cx, -(room.y - cy))) + 360) % 360
    room.fill(ring, "#a8a294", lit=0.8)
    for gene in arcs():
        room.fill(ring & (ang >= gene["from"]) & (ang < gene["to"]), GENES[gene["color"]], lit=0.5)
    room.tint(room.box(84, 33, 15, 1), "#8d8674")
    room.tint(room.box(87, 35, 9, 1), "#b3ab96")
    for x, y in [(80, 9), (102, 9)]:
        room.tint(room.box(x, y, 1, 1), "#d04848")

    # a shelf: books and two little jars
    room.fill(room.box(76, 60, 33, 2), wood_light, normal=(0, -1, 0.6))
    room.fill(room.box(76, 62, 33, 1), wood)
    for x, h, c in [(78, 12, "#d1495b"), (81, 14, "#3b7bd9"), (85, 11, "#f2cd4b"), (88, 13, "#8b55d6")]:
        w = 4 if c == "#3b7bd9" else 3
        room.fill(room.box(x, 60 - h, w, h), c)
        room.tint(room.box(x, 60 - h + 2, w, 1), "#f4f1ea")
        room.tint(room.box(x + w - 1, 60 - h, 1, h), tuple(rgb(c) * 0.75))
    for x, c, cl in [(94, "#e8743b", "#ffb08a"), (101, "#7dcfff", "#c8ecff")]:
        room.fill(room.box(x, 53, 5, 7), "#cfe6ea")
        room.tint(room.box(x, 55, 5, 5), c)
        room.tint(room.box(x, 55, 5, 1), cl)
        room.fill(room.box(x, 51, 5, 2), "#8a5a4a")
    room.outline(ink)
    out["room"] = room

    # ---------- the person ----------
    body = Layer(W, H)
    hood = "#46548a" if night else "#3f5fae"
    hood_dark = "#36406d" if night else "#314b8c"
    shape = body.poly([(46, 77), (64, 77), (75, 81), (82, 88), (86, 98), (88, 112), (22, 112), (24, 98), (28, 88), (35, 81)])
    body.fill(shape, hood, round_=(55, 104, 36, 30))
    # sleeves
    for side in (-1, 1):
        c = 55 + side * 27.5
        arm = body.poly([(c - 5, 93), (c + 5, 93), (c + 6, 113), (c - 6, 113)]) & shape
        body.tint(arm & body.box(int(c - side * 6) - (1 if side > 0 else 0), 92, 2, 22), hood_dark)
    # the hood lying around the neck
    ring = body.oval(54.5, 80, 15.5, 6.5)
    body.fill(ring, hood, round_=(54.5, 82, 18, 9))
    body.tint(ring & ~body.oval(54.5, 79.2, 14.2, 5.2) & body.box(0, 80, W, 10), hood_dark)
    body.fill(body.oval(54.5, 78.4, 9.6, 3.6), "#232843" if night else "#24386b")
    # neck
    neck = body.box(50, 70, 10, 10) | body.box(51, 80, 8, 1)
    body.fill(neck, "#c98a63", round_=(54.5, 78, 9, 14))
    body.tint(body.box(50, 72, 10, 3) & neck, "#a96f4e")
    for x in (50, 59):
        body.fill(body.box(x, 84, 1, 11), "#f4f1ea")
        body.fill(body.box(x, 95, 1, 2), "#e8743b")
    body.outline(ink)
    out["body"] = body

    head = Layer(W, H)
    skin, skin_dark = "#e9b48c", "#cf9169"
    hair, hair_light = "#2a2233", "#4a3d5c"
    ball = (54.5, 58, 14, 19)
    # hair behind the face
    head.fill(head.oval(54.5, 50, 15.3, 14.6) & head.box(0, 0, W, 60), hair, round_=(54.5, 50, 17, 16))
    # the face
    face = head.box(44, 44, 22, 22) | head.poly([(44, 66), (66, 66), (65, 69), (62, 72), (59, 74), (51, 74), (48, 72), (45, 69)])
    head.fill(face, skin, round_=ball)
    head.tint(head.box(44, 50, 1, 17) | head.box(65, 50, 1, 17), skin_dark)
    # hair in front: a fringe swept to one side
    fringe = head.poly([(42, 52), (42, 40), (48, 34), (58, 33), (66, 38), (68, 46), (68, 55), (66, 55), (65, 50), (62, 53),
                        (60, 49), (56, 54), (54, 50), (50, 55), (48, 51), (45, 56), (43, 57)])
    head.fill(fringe, hair, round_=(54.5, 48, 17, 17))
    for x, y, w, h in [(48, 40, 5, 1), (46, 41, 3, 1), (45, 43, 2, 2), (54, 39, 4, 1), (57, 44, 1, 4), (51, 45, 1, 4)]:
        head.tint(head.box(x, y, w, h), hair_light)
    # little tufts on top
    for x, y, w, h in [(52, 34, 4, 2), (49, 35, 3, 1), (57, 34, 3, 1)]:
        head.fill(head.box(x, y, w, h), hair, round_=(54.5, 48, 17, 17))
    # eyebrows, eyes, nose, mouth
    for x in (48, 58):
        head.tint(head.box(x, 57, 4, 1), "#3a2c38")
        head.fill(head.box(x, 60, 4, 4), "#fdf8f0", lit=0.75)
        head.fill(head.box(x + 1, 60, 2, 4), "#2b1c22", lit=0.6)
        head.fill(head.box(x + 1, 60, 1, 1), "#dffcff" if night else "#ffffff", lit=0)
        head.tint(head.box(x, 60, 4, 1) & ~head.box(x + 1, 60, 2, 1), "#8d5f4b")
    head.tint(head.box(54, 65, 2, 1), skin_dark)
    head.tint(head.box(55, 63, 1, 2), skin_dark)
    head.tint(head.box(52, 69, 6, 1), "#8f4a3f")
    head.tint(head.box(51, 68, 1, 1) | head.box(58, 68, 1, 1), "#8f4a3f")
    head.tint(head.box(53, 70, 4, 1), skin_dark)
    for x in (46, 61):
        head.tint(head.box(x, 66, 3, 1), "#e4987a")
    # headphones
    band = head.oval(54.5, 50, 17.6, 18.4) & ~head.oval(54.5, 50.6, 15.6, 16.4) & head.box(0, 0, W, 52)
    head.fill(band, "#5a6078", round_=(54.5, 50, 20, 20))
    for x in (37, 67):
        head.fill(head.box(x, 53, 6, 13) | head.box(x + 1, 52, 4, 15), "#e8743b", round_=(54.5, 58, 22, 22))
        head.tint(head.box(x + 2, 55, 2, 9), "#c25a26")
        head.tint(head.box(x + 1, 53, 1, 3), "#ffab7a")
    head.outline(ink)
    out["head"] = head

    lids = Layer(W, H)
    for x in (48, 58):
        lids.fill(lids.box(x, 60, 4, 4), skin, round_=ball)
        lids.tint(lids.box(x, 63, 4, 1), "#7a4d3c")
    out["lids"] = lids

    # ---------- the desk ----------
    desk = Layer(W, H)
    desk.fill(desk.box(0, 105, W, 9), "#b98250" if night else "#f1dcae", normal=(0, -0.9, 0.5))
    desk.fill(desk.box(0, 114, W, 20), "#8a5a3a" if night else "#d4b27e")
    desk.tint(desk.box(0, 114, W, 1), "#6e4530" if night else "#a9844f")
    desk.tint(desk.box(0, 105, W, 1), "#dba877" if night else "#fbecc8")
    for x in range(12, W, 22):
        desk.tint(desk.box(x, 115, 1, 18), "#6e4530" if night else "#bf9a68")
        desk.tint(desk.box(x + 1, 115, 1, 18), "#9a6845" if night else "#e2c594")
    desk.fill(desk.box(0, 104, W, 1), ink, lit=0)
    rows = tiny("dias issabek")
    wide = max(len(r) for r in rows)
    px = round(55 - (wide + 8) / 2)
    desk.fill(desk.box(px - 1, 117, wide + 10, 11), "#120f17", lit=0)
    desk.fill(desk.box(px, 118, wide + 8, 9), "#2b2433", lit=0)
    desk.fill(desk.art(rows, px + 4, 118, "X"), "#f4f1ea", lit=0)
    out["desk"] = desk

    laptop = Layer(W, H)
    lid = laptop.box(33, 84, 44, 25) & ~(laptop.box(33, 84, 1, 1) | laptop.box(76, 84, 1, 1))
    laptop.fill(lid, "#7a839f" if night else "#c3c9d8", normal=(0, -0.2, 1))
    laptop.tint(laptop.box(34, 84, 42, 1), "#a9b2cc" if night else "#eef1f7")
    laptop.tint(laptop.box(33, 107, 44, 2), "#565d75" if night else "#9aa2b6")
    laptop.fill(laptop.box(30, 109, 50, 2), "#565d75" if night else "#aab1c4", normal=(0, -0.6, 0.8))
    # stickers: the office's face and a small plasmid
    laptop.fill(laptop.box(50, 90, 5, 11), "#3b7bd9", lit=0.55)
    laptop.fill(laptop.box(55, 90, 5, 11), "#e0508a", lit=0.55)
    laptop.fill(laptop.box(52, 94, 1, 2) | laptop.box(57, 94, 1, 2) | laptop.box(52, 98, 6, 1), "#1b1626", lit=0)
    laptop.fill(laptop.oval(67, 101, 3.2, 3.2) & ~laptop.oval(67, 101, 1.8, 1.8), "#39d07a", lit=0.55)
    laptop.fill(laptop.box(38, 88, 7, 4), "#f2cd4b", lit=0.6)
    laptop.fill(laptop.box(39, 90, 5, 1), "#7a5a10", lit=0.6)
    laptop.outline(ink)
    out["laptop"] = laptop

    # ---------- the flask ----------
    flask = Layer(W, H)
    glass = flask.box(90, 84, 7, 9) | flask.poly([(90, 92), (97, 92), (105, 109), (105, 111), (82, 111), (82, 109)])
    flask.fill(glass, "#5f8a9c" if night else "#d5eef2", lit=0.35 if night else 1)
    flask.fill(flask.box(88, 82, 11, 2), "#9fd8d8" if night else "#eafafa", lit=0.6)
    liquid = flask.poly([(87.4, 98), (99.6, 98), (104.5, 109), (104.5, 111), (82.5, 111), (82.5, 109)])
    for r, c in [(99, "#1fbf62"), (9, "#33e07c"), (6, "#7bf7a6"), (3.2, "#d2ffdd")] if night else [(99, "#2fbf6b"), (9, "#45d480"), (5, "#86efac")]:
        flask.fill(liquid & flask.oval(93.5, 106, r * 1.25, r * 0.8), c, lit=0)
    flask.fill(flask.box(87, 98, 13, 1) & glass, "#e2ffe9", lit=0)
    flask.fill(flask.box(91, 85, 1, 8), "#ffffff", lit=0.3 if night else 1)
    for x, y in [(89, 95), (88, 97)]:
        flask.fill(flask.box(x, y, 1, 2), "#d9fff0" if night else "#ffffff", lit=0)
    flask.outline(ink)
    out["flask"] = flask

    # ---------- the cat ----------
    cat = Layer(W, H)
    fur, fur_dark, fur_light = "#e8a052", "#c67c33", "#ffd9a3"
    cat.fill(cat.oval(16.5, 105.5, 11.6, 7.4) & cat.box(0, 0, W, 112), fur, round_=(16.5, 106, 13, 9))
    cat.fill(cat.oval(8.6, 104.5, 6.3, 5.4), fur, round_=(8.6, 104.5, 8, 7))
    cat.fill(cat.poly([(3, 101), (4, 96.5), (8, 100)]) | cat.poly([(9, 100), (13, 96.5), (14, 101)]), fur, round_=(8.6, 104.5, 8, 7))
    cat.tint(cat.box(4, 99, 1, 2) | cat.box(12, 99, 1, 2), "#f59fb8")
    for x in (14, 18, 22):
        cat.tint(cat.box(x, 98, 2, 4) & cat.on, fur_dark)
    cat.tint(cat.box(8, 100, 1, 2), fur_dark)
    cat.tint(cat.box(5, 104, 3, 1) | cat.box(10, 104, 3, 1), "#5a3518")
    cat.tint(cat.box(8, 106, 2, 1), "#d9707f")
    cat.tint(cat.box(6, 107, 6, 2), fur_light)
    cat.tint(cat.box(8, 107, 2, 1), "#8a5a34")
    cat.outline(ink)
    out["cat"] = cat

    for name, shape in [("tail", [(20, 108), (27, 104), (30, 105), (30, 110), (26, 112), (14, 112), (14, 109)]),
                        ("tail_up", [(20, 108), (27, 104), (30, 105), (30, 110), (26, 112), (18, 112), (13, 110), (11, 107), (13, 106), (16, 109)])]:
        tail = Layer(W, H)
        tail.fill(tail.poly(shape), fur, round_=(22, 108, 10, 6))
        tail.tint(tail.box(0, 0, 17, H), fur_light)
        tail.tint(tail.box(20, 107, 2, 5) | tail.box(25, 104, 2, 8), fur_dark)
        tail.outline(ink)
        out[name] = tail
    return out


LIGHT = {
    "night": dict(
        ambient=(0.44, 0.44, 0.60),
        lights=[
            dict(at=(55, 90, 26), color=(0.96, 1.04, 1.10), reach=92, soft=0.9, steps=6),   # the laptop's screen
            dict(at=(94, 100, 18), color=(0.16, 1.15, 0.44), reach=62, soft=1.3, steps=7),  # the flask
            dict(at=(22, 22, 26), color=(0.22, 0.28, 0.50), reach=60, soft=1.2),            # the moon
        ]),
    "day": dict(
        ambient=(0.80, 0.80, 0.84),
        lights=[dict(at=(-30, -60, 110), color=(0.30, 0.27, 0.20), reach=None, steps=4)]),
}
# What the laptop lights: only what it looks at.
NO_LAPTOP = {"wall", "room", "desk", "laptop", "flask", "cat", "tail", "tail_up"}


def render(when):
    done = {}
    for name, layer in layers(when).items():
        setup = LIGHT[when]
        lights = setup["lights"]
        if when == "night" and name in NO_LAPTOP:
            lights = lights[1:]
        pic = shade(layer, setup["ambient"], lights)
        if when == "night" and name == "body":
            solid = layer.on & (layer.lit > 0)
            edge = solid & ~np.roll(solid, 1, axis=0) & ~layer.box(44, 0, 22, 90)
            pic[edge & (layer.x < 50)] = rgb("#7f90d6")
            pic[edge & (layer.x >= 60)] = rgb("#4fd28a")
            side = solid & ~np.roll(solid, -1, axis=1) & layer.box(80, 88, 12, 20)
            pic[side] = rgb("#4fd28a")
        done[name] = (pic, layer.on)
    return done


def flat(done, hide=("lids", "tail_up")):
    img = np.zeros((H, W, 3))
    for name, (pic, on) in done.items():
        if name not in hide:
            img[on] = pic[on]
    return img
