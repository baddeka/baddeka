"""Text as shapes. Safari paints a picture before the font inside it is ready and may leave the text out, so there is no font inside."""
import pathlib

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).parent / "fonts"
STEP = 600  # JetBrains Mono: every letter is as wide as this, the size of the font is 1000
FILES = {"r": "latin-400-normal", "b": "latin-700-normal", "i": "latin-700-italic", "c": "cyrillic-400-normal"}
# This font has no Kazakh letters. Қ is К with a tail, so that is how they are made: the same letter, the tail of Ц.
TAILS = {"Қ": ("К", "M485 0H560V-140H485Z"), "қ": ("к", "M472 0H547V-140H472Z")}


class Lettering:
    """Writes with JetBrains Mono and remembers the letters it needed."""
    fonts = {}

    def __init__(self):
        self.used = {}

    def letter(self, ch, style):
        style = "c" if ch > "\u03ff" and ch < "\u0530" else style
        if style not in self.fonts:
            font = TTFont(HERE / f"jetbrains-mono-{FILES[style]}.woff2")
            self.fonts[style] = font.getGlyphSet(), font.getBestCmap()
        glyphs, codes = self.fonts[style]
        key = style + f"{ord(ch):x}"
        if key not in self.used:
            base, tail = TAILS.get(ch, (ch, ""))
            pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
            glyphs[codes[ord(base)]].draw(pen)
            self.used[key] = pen.getCommands() + tail
        return key

    def write(self, x, y, size, text, fill, bold=False, italic=False, anchor="start", halo=None):
        style = "i" if italic else "b" if bold else "r"
        shift = {"start": 0, "middle": .5, "end": 1}[anchor] * len(text) * STEP
        k = size / 1000
        uses = "".join(f'<use href="#{self.letter(ch, style)}" x="{i * STEP}"/>' for i, ch in enumerate(text) if ch != " ")
        place = f'transform="translate({x - shift * k:.2f} {y:.2f}) scale({k:g} {-k:g})"'
        edge = f'<g {place} fill="{halo}" stroke="{halo}" stroke-width="{5 / k:.0f}" stroke-linejoin="round">{uses}</g>' if halo else ""
        return f'{edge}<g {place} fill="{fill}">{uses}</g>'

    def defs(self):
        return "".join(f'<path id="{key}" d="{d}"/>' for key, d in sorted(self.used.items()))
