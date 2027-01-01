"""The window that answers "whoami"."""
from look import BAR, THEMES, window
from projects import share

W, H = 490, 431
NAME = "Dias Issabek Badrenov"
WHAT = "I write code. Some of it glows."
NOTE = "by lines of code in my public repositories"
SECTIONS = [
    ("software", ["AI agents that check each other's work", "contributor to Dreamshift",
                  "tested on Windows, macOS and Linux", "Python  JavaScript  NumPy  Claude Code"]),
    ("biology", ["models of glowing biosensors, iGEM 2026", "constants from papers, nothing fitted"]),
    ("speaks", ["Kazakh  Russian  English"]),
]
BARS = {"dark": {"software": "#3b82f6", "biology": "#2ea043"}, "light": {"software": "#2f6fe0", "biology": "#1a8748"}}
# On a phone the same card is half as wide, so there it shows the same lines in a bigger size.
CSS = """
.in{animation:in .35s ease-out backwards}
@keyframes in{from{opacity:0;transform:translateX(-6px)}}
.grow{animation:grow 1.1s .35s cubic-bezier(.3,0,.2,1) backwards}
@keyframes grow{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0)}}
.glow{animation:glow 2.6s ease-in-out infinite alternate}
@keyframes glow{from{opacity:.15}to{opacity:.8}}
.cur{animation:cur 1.1s steps(1) infinite}
@keyframes cur{50%{opacity:0}}
.phone{display:none}
@media (max-width:430px){.wide{display:none}.phone{display:inline}}
""".replace("\n", "")


def bar(theme, x, y, w, h):
    """Two shares of one bar, with a gap between them. The second one glows."""
    colors, gap, r = BARS[theme], 3, 4
    left = round((w - gap) * share("software"), 1)
    a, b = x + left, x + left + gap
    end = x + w
    halo = "".join(f'<rect x="{b - g}" y="{y - g}" width="{end - b + 2 * g:.1f}" height="{h + 2 * g}" rx="{r + g}" opacity="{o}"/>' for g, o in ((7, .10), (4.5, .16), (2, .30)))
    return (f'<g class="glow" fill="#2bd576">{halo}</g><g class="grow">'
            f'<path fill="{colors["software"]}" d="M{x + r} {y}H{a:.1f}v{h}H{x + r}a{r} {r} 0 0 1-{r}-{r}v-{h - 2 * r}a{r} {r} 0 0 1 {r}-{r}z"/>'
            f'<path fill="{colors["biology"]}" d="M{b:.1f} {y}H{end - r}a{r} {r} 0 0 1 {r} {r}v{h - 2 * r}a{r} {r} 0 0 1-{r} {r}H{b:.1f}z"/></g>')


def lines(pen, theme, size, name_size, pitch, start, x):
    """All lines of the card in one size."""
    t, out, y, char = THEMES[theme], [], start, size * .6

    def row(parts, step):
        nonlocal y
        out.append(f'<g class="in" style="animation-delay:{.12 + len(out) * .07:.2f}s">{"".join(parts)}</g>')
        y += step

    row([pen.write(x, y, size, "$", t["faint"]), pen.write(x + char * 2, y, size, "whoami", t["text"])], name_size * 1.42)
    row([pen.write(x, y, name_size, NAME, t["green"], bold=True)], pitch)
    row([pen.write(x, y, size, WHAT, t["text"]), f'<rect class="cur" x="{x + (len(WHAT) + .6) * char:.1f}" y="{y - size * .88:.1f}" width="{char:.1f}" height="{size * 1.1:.1f}" fill="{t["green"]}"/>'], 11)
    out.append(bar(theme, x, round(y), W - 2 * x, 11))
    y += 11 + size * 1.2
    row([pen.write(x, y, size * .82, NOTE, t["dim"])], pitch * .18)
    for title, items in SECTIONS:
        y += pitch * .28
        part = BARS[theme].get(title)
        head, at = [], x
        if part:
            side = round(size * .72)
            head.append(f'<rect x="{x}" y="{y + pitch - side:.1f}" width="{side}" height="{side}" rx="2.5" fill="{part}"/>')
            at += char * 2
        y += pitch
        head.append(pen.write(at, y, size, title, t["text"], bold=True))
        at += (len(title) + 1) * char
        if part:
            number = f"{share(title):.0%}"
            head.append(pen.write(at, y, size, number, t["text"]))
            at += (len(number) + 1) * char
        row(head + [f'<path d="M{at:.1f} {y - size * .33:.1f}H{W - x}" stroke="{t["line"]}"/>'], 0)
        for text in items:
            y += pitch
            row([pen.write(x, y, size, "›", t["green"]), pen.write(x + char * 2, y, size, text, t["dim"])], 0)
    return "".join(out)


def card(theme):
    label = (f"whoami: {NAME}. {WHAT} By lines of code in the public repositories, {share('software'):.0%} is software and {share('biology'):.0%} is biology. "
             + " ".join(f"{title}: {', '.join(', '.join(i.split('  ')) for i in items)}." for title, items in SECTIONS))
    return window(W, H, theme, "baddeka@github: ~", lambda pen: (
        f'<g class="wide">{lines(pen, theme, 14, 23, 22.5, BAR + 32, 24)}</g>'
        f'<g class="phone">{lines(pen, theme, 16.3, 25, 22.4, BAR + 29, 18)}</g>'), label, css=CSS)
