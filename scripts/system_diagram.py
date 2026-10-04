"""
The diagram of the measuring system as an SVG with links (RemoteFox, 4 Oct 2026)

Four columns: the corpora, the set of measures, a table for each corpus, the machines. The corpora come from
metrics.STACKS, so a new corpus appears in the picture by itself. Every box is a link to the page that
describes it; the links are written as paths from the root of the project and scripts/build_site.py rewrites
them when it puts the picture into a page. The colours are the variables of the site, with the light values
as a fallback for the file opened on its own.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/system_diagram.py
"""

from __future__ import annotations

import html
import unicodedata
from pathlib import Path
from metrics import STACKS
from metrics import CZECH_STACKS

OUT = Path("../docs/system/system.svg")
PAGES = "docs/system"
WIDTH = 1000
TOP = 64
ROW = 78
BOX = 56
COLUMNS = {"corpora": (12, 196), "measures": (272, 184), "tables": (520, 226), "machines": (808, 188)}
TITLES = {"corpora": "1. Korpusy", "measures": "2. Měření", "tables": "3. Tabulky", "machines": "4. Stroje"}
MEASURES = (
    ("jedna sada 38 měr", ""),
    ("znaky a slovo", "znaky-a-slovo"),
    ("slovník", "slovnik"),
    ("šev mezi slovy", "sev-mezi-slovy"),
    ("pořadí slov", "poradi-slov"),
    ("stránka a arch", "stranka-a-arch"),
)
MACHINES = (
    ("stroj napíše text", ""),
    ("projde stejnou úpravou", "stejna-uprava-jako-korpus"),
    ("změří se stejnou sadou", ""),
    ("sedí, když je v rozsahu", "kdy-stroj-sedi"),
)
STYLE = """
.box { fill: var(--panel, #f2efe7); stroke: var(--line, #ddd7c9); stroke-width: 1.5; }
a:hover .box { stroke: var(--accent, #8a4b12); }
text { fill: var(--text, #22201c); font: 14px system-ui, sans-serif; }
.title { font-weight: 600; font-size: 15px; }
.link { fill: var(--accent, #8a4b12); }
.note { fill: var(--muted, #6d675c); font-size: 13px; }
.arrow { stroke: var(--muted, #6d675c); stroke-width: 1.5; fill: none; marker-end: url(#head); }
.back { stroke-dasharray: 5 4; }
#head path { fill: var(--muted, #6d675c); }
"""


def main() -> None:
    rows = len(STACKS)
    bottom = TOP + rows * ROW - (ROW - BOX)
    height = bottom + 74
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="Schéma měření" style="max-width:100%;height:auto">',
        f"<style>{STYLE}</style>",
        '<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z"/></marker></defs>',
    ]
    parts += [f'<text class="title" x="{x + width / 2}" y="34" text-anchor="middle">{TITLES[name]}</text>' for name, (x, width) in COLUMNS.items()]

    for k, stack in enumerate(STACKS):
        y = TOP + k * ROW
        label, anchor = CZECH_STACKS[stack].lower(), slug(CZECH_STACKS[stack])
        parts.append(box("corpora", y, BOX, [(label, "")], f"{PAGES}/korpusy.md#{anchor}"))
        parts.append(box("tables", y, BOX, [(f"tabulka: {label}", "")], f"{PAGES}/tabulky.md#{anchor}"))
        middle = y + BOX / 2
        parts.append(arrow(right("corpora"), middle, left("measures"), middle))
        parts.append(arrow(right("measures"), middle, left("tables"), middle))
        parts.append(arrow(left("machines"), middle, right("tables"), middle))

    parts.append(stack_box("measures", bottom, MEASURES, f"{PAGES}/miry.md"))
    parts.append(stack_box("machines", bottom, MACHINES, f"{PAGES}/stroje.md"))

    x_from, x_to = COLUMNS["machines"][0] + COLUMNS["machines"][1] / 2, COLUMNS["corpora"][0] + COLUMNS["corpora"][1] / 2
    low = bottom + 34
    parts.append(f'<path class="arrow back" d="M{x_from} {bottom} V{low} H{x_to} V{bottom + 2}"/>')
    parts.append(f'<a href="{PAGES}/stroje.md#stejna-uprava-jako-korpus"><text class="note link" x="{(x_from + x_to) / 2}" y="{low + 20}" text-anchor="middle">text stroje projde stejnými vrstvami jako korpus, proti jehož tabulce se měří</text></a>')
    parts.append("</svg>")
    OUT.write_text("\n".join(parts) + "\n")
    print(f"{OUT}: {len(STACKS)} corpora")


def box(column: str, y: float, height: float, lines: tuple | list, href: str) -> str:
    x, width = COLUMNS[column]
    label = html.escape(lines[0][0])
    return f'<a href="{href}"><rect class="box" x="{x}" y="{y}" width="{width}" height="{height}" rx="8"/><text class="link" x="{x + width / 2}" y="{y + height / 2 + 5}" text-anchor="middle">{label}</text></a>'


def stack_box(column: str, bottom: float, lines: tuple, page: str) -> str:
    x, width = COLUMNS[column]
    step = (bottom - TOP) / len(lines)
    out = [f'<a href="{page}"><rect class="box" x="{x}" y="{TOP}" width="{width}" height="{bottom - TOP}" rx="8"/></a>']
    for k, (label, anchor) in enumerate(lines):
        y = TOP + step * (k + 0.5) + 5
        kind = "title link" if k == 0 else "link"
        out.append(f'<a href="{page}{"#" + anchor if anchor else ""}"><text class="{kind}" x="{x + width / 2}" y="{y}" text-anchor="middle">{html.escape(label)}</text></a>')
    return "".join(out)


def arrow(x1: float, y1: float, x2: float, y2: float) -> str:
    gap = 6 if x2 > x1 else -6
    return f'<path class="arrow" d="M{x1 + gap} {y1} L{x2 - gap} {y2}"/>'


def left(column: str) -> float:
    return COLUMNS[column][0]


def right(column: str) -> float:
    return COLUMNS[column][0] + COLUMNS[column][1]


def slug(text: str) -> str:
    plain = "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))
    return "-".join("".join(c if c.isalnum() else " " for c in plain).split())


if __name__ == "__main__":
    main()
