"""A tiny pixel-art renderer: shapes with a color and a surface direction, a few lights, and an SVG at the end."""
import numpy as np


def rgb(h):
    if not isinstance(h, str):
        return np.array(h)
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


class Layer:
    """One group of the picture. Every pixel has a color, a normal (which way it faces) and its own light."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.color = np.zeros((h, w, 3))
        self.normal = np.zeros((h, w, 3))
        self.normal[..., 2] = 1
        self.glow = np.zeros((h, w, 3))
        self.lit = np.ones((h, w))  # 0: the pixel keeps its color whatever the light
        self.on = np.zeros((h, w), bool)
        self.y, self.x = np.mgrid[0:h, 0:w].astype(float)

    # masks ------------------------------------------------------------
    def box(self, x, y, w, h):
        return (self.x >= x) & (self.x < x + w) & (self.y >= y) & (self.y < y + h)

    def oval(self, cx, cy, rx, ry):
        return ((self.x - cx) / rx) ** 2 + ((self.y - cy) / ry) ** 2 <= 1

    def poly(self, points):
        inside = np.zeros((self.h, self.w), bool)
        px, py = self.x + 0.5, self.y + 0.5
        n = len(points)
        for i in range(n):
            (x0, y0), (x1, y1) = points[i], points[(i + 1) % n]
            if y0 == y1:
                continue
            cross = (py >= min(y0, y1)) & (py < max(y0, y1))
            inside ^= cross & (px < x0 + (py - y0) * (x1 - x0) / (y1 - y0))
        return inside

    def art(self, rows, x, y, letters):
        """A mask from a drawing made of letters."""
        m = np.zeros((self.h, self.w), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in letters and 0 <= y + j < self.h and 0 <= x + i < self.w:
                    m[y + j, x + i] = True
        return m

    # paint --------------------------------------------------------------
    def fill(self, mask, color, normal=None, round_=None, lit=1, glow=None):
        self.color[mask] = rgb(color)
        self.on |= mask
        self.lit[mask] = lit
        self.glow[mask] = 0 if glow is None else rgb(glow)
        n = np.zeros((self.h, self.w, 3))
        if round_:
            cx, cy, rx, ry = round_
            n[..., 0], n[..., 1] = (self.x - cx) / rx, (self.y - cy) / ry
            n[..., 2] = np.sqrt(np.clip(1.15 - n[..., 0] ** 2 - n[..., 1] ** 2, 0.03, None))
        else:
            n[...] = normal or (0, 0, 1)
        n /= np.linalg.norm(n, axis=2, keepdims=True)
        self.normal[mask] = n[mask]
        return self

    def tint(self, mask, color):
        """Only the color changes, the shape stays."""
        mask = mask & self.on
        self.color[mask] = rgb(color)
        return self

    def outline(self, color, inside=False):
        """A one-pixel line around everything drawn so far."""
        on = self.on
        near = np.zeros_like(on)
        near[1:] |= on[:-1]
        near[:-1] |= on[1:]
        near[:, 1:] |= on[:, :-1]
        near[:, :-1] |= on[:, 1:]
        self.fill(near & ~on, color, lit=0)
        return self


def shade(layer, ambient, lights, steps=5):
    """Color of every pixel under the lights, in a few flat steps, the way pixel art is shaded."""
    total = np.ones((layer.h, layer.w, 3)) * np.array(ambient)
    for light in lights:
        lx, ly, lz = light["at"]
        d = np.stack([lx - layer.x, ly - layer.y, np.full_like(layer.x, lz)], axis=2)
        dist = np.linalg.norm(d, axis=2)
        facing = np.clip((d / dist[..., None] * layer.normal).sum(axis=2), 0, 1)
        fade = np.clip(1 - dist / light["reach"], 0, 1) ** light.get("soft", 1.4) if light.get("reach") else 1
        power = np.round(facing * fade * light.get("steps", steps)) / light.get("steps", steps)
        total += power[..., None] * np.array(light["color"])
    lit = layer.lit[..., None]
    out = layer.color * (total * lit + (1 - lit)) + layer.glow
    return np.clip(out, 0, 1)


def paths(image, mask, levels=52):
    """The picture as SVG paths, one per color; equal rows are joined into rectangles."""
    q = np.round(np.clip(image, 0, 1) * (levels - 1)) / (levels - 1)
    q = np.round(q * 255).astype(int)
    code = q[..., 0] * 65536 + q[..., 1] * 256 + q[..., 2]
    code = np.where(mask, code, -1)
    h, w = code.shape
    open_, done = {}, {}
    for y in range(h + 1):
        runs = {}
        if y < h:
            x = 0
            while x < w:
                c = code[y, x]
                x0 = x
                while x < w and code[y, x] == c:
                    x += 1
                if c >= 0:
                    runs[(x0, x - x0, int(c))] = y
        still = {}
        for key, y0 in open_.items():
            if key in runs:
                still[key] = y0
                del runs[key]
            else:
                done.setdefault(key[2], []).append((key[0], y0, key[1], y - y0))
        still.update(runs)
        open_ = still
    parts = []
    for c, rects in sorted(done.items(), key=lambda kv: -sum(r[2] * r[3] for r in kv[1])):
        d = "".join(f"M{x} {y}h{rw}v{rh}h-{rw}z" for x, y, rw, rh in rects)
        parts.append(f'<path fill="#{c:06x}" d="{d}"/>')
    return "".join(parts)
