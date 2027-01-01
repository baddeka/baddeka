"""Shared look of the windows: colors of GitHub's light and dark themes, and the frame."""
from lettering import Lettering

BAR = 32
THEMES = {
    "dark": dict(bg="#0d1117", bar="#161b22", line="#30363d", text="#e6edf3", dim="#9198a1", faint="#656c76",
                 green="#3fb950", yellow="#d29922", purple="#ab7df8"),
    "light": dict(bg="#ffffff", bar="#f6f8fa", line="#d1d9e0", text="#1f2328", dim="#59636e", faint="#818b98",
                  green="#1a7f37", yellow="#9a6700", purple="#8250df"),
}
# The projects on the poster in the room.
GENES = {"blue": "#2f6fe0", "green": "#1a8748", "orange": "#c9551f"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def window(w, h, theme, title, draw, label, css=""):
    """A terminal window. `draw(pen)` returns what is inside."""
    t, pen = THEMES[theme], Lettering()
    body = draw(pen)
    dots = "".join(f'<circle cx="{x}" cy="16" r="5.5" fill="{c}"/>' for x, c in ((18, "#ff5f57"), (37, "#febc2e"), (56, "#28c840")))
    head = pen.write(w / 2, 20.5, 12, title, t["dim"], anchor="middle")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
        f"<title>{esc(label)}</title><style>{css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        f'<defs><clipPath id="w"><rect width="{w}" height="{h}" rx="10"/></clipPath>{pen.defs()}</defs>'
        f'<g clip-path="url(#w)"><rect width="{w}" height="{h}" fill="{t["bg"]}"/>{body}'
        f'<rect width="{w}" height="{BAR}" fill="{t["bar"]}"/><path d="M0 {BAR - .5}h{w}" stroke="{t["line"]}"/>{dots}{head}</g>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="9.5" fill="none" stroke="{t["line"]}"/></svg>\n')
