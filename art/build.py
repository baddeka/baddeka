"""Draws every picture of the page: python art/build.py"""
import pathlib

from bugs import BUGS, bug
from card import card
from desk import desk
from tools import strip

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "assets"

pictures = {"tools.svg": strip(HERE / "icons")}
for theme in ("dark", "light"):
    pictures |= {f"desk-{theme}.svg": desk(theme), f"whoami-{theme}.svg": card(theme)}
    pictures |= {f"bug-{entry[0]}-{theme}.svg": bug(theme, entry) for entry in BUGS}

OUT.mkdir(exist_ok=True)
for name, svg in sorted(pictures.items()):
    (OUT / name).write_text(svg, encoding="utf-8", newline="\n")
    print(f"{len(svg.encode()) / 1000:5.1f} kB  {name}")
