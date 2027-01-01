"""The projects. `lines` is every non-empty line of code in the repository, without libraries and built pages."""

COUNTED = "31 December 2026"
PROJECTS = [
    dict(name="Rens Office", about="software", color="blue", lines=17884),
    dict(name="Will it glow?", about="biology", color="green", lines=9612),
    dict(name="Studio", about="software", color="orange", lines=6146),
]
TOTAL = sum(p["lines"] for p in PROJECTS)
START, GAP, END = 7, 5, 24  # degrees of plain backbone: after the top, between the genes, before the top


def share(about):
    """How much of the code is about this, from 0 to 1."""
    return sum(p["lines"] for p in PROJECTS if p["about"] == about) / TOTAL


def arcs():
    """Where every project sits on the plasmid that hangs on the wall, in degrees clockwise from the top."""
    room = 360 - START - END - GAP * (len(PROJECTS) - 1)
    at, out = START, []
    for p in PROJECTS:
        size = room * p["lines"] / TOTAL
        out.append(dict(p, **{"from": at, "to": at + size}))
        at += size + GAP
    return out
