"""One strip with the logos of the tools. The shapes are from Simple Icons (CC0)."""
import pathlib
import re

TOOLS = [("python", "Python", "#5aa0d8"), ("javascript", "JavaScript", "#f7df1e"), ("html5", "HTML", "#ef6a3c"), ("css", "CSS", "#a77be0"),
         ("numpy", "NumPy", "#4dabcf"), ("scipy", "SciPy", "#8caae6"), ("ffmpeg", "FFmpeg", "#4bb543"), ("git", "Git", "#f05032"),
         ("githubactions", "GitHub Actions", "#4c9bff"), ("claude", "Claude Code", "#d97757")]
SIZE, GAP, ICON = 48, 12, 26


def strip(icons):
    w = len(TOOLS) * (SIZE + GAP) - GAP
    names = ", ".join(n for _, n, _ in TOOLS)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {SIZE}" width="{w}" height="{SIZE}" role="img" aria-label="{names}"><title>{names}</title>']
    for i, (slug, _, color) in enumerate(TOOLS):
        d = re.search(r'<path d="([^"]+)"', (pathlib.Path(icons) / f"{slug}.svg").read_text()).group(1)
        x = i * (SIZE + GAP)
        out.append(f'<rect x="{x + .5}" y=".5" width="{SIZE - 1}" height="{SIZE - 1}" rx="11" fill="#161b22" stroke="#30363d"/>'
                   f'<path transform="translate({x + (SIZE - ICON) / 2:g} {(SIZE - ICON) / 2:g}) scale({ICON / 24:.4f})" fill="{color}" d="{d}"/>')
    return "".join(out) + "</svg>\n"
