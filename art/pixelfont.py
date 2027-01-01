"""Small pixel text."""
import io
import pathlib

from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).parent / "fonts"


def tiny(text):
    """Rows of a five-pixel-high text, the font of the name plates in Rens Office."""
    from PIL import Image, ImageDraw, ImageFont
    face = TTFont(HERE / "tiny5-latin-400-normal.woff2")
    face.flavor = None
    data = io.BytesIO()
    face.save(data)
    data.seek(0)
    font = ImageFont.truetype(data, 8)
    im = Image.new("1", (300, 16))
    draw = ImageDraw.Draw(im)
    draw.fontmode = "1"
    draw.text((1, 1), text, 1, font=font)
    x0, y0, x1, y1 = im.getbbox()
    return ["".join("X" if im.getpixel((x, y)) else "." for x in range(x0, x1)) for y in range(1, 13)]
