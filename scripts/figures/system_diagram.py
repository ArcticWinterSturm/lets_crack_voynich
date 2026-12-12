"""
The diagram of the measuring system as an SVG with links (RemoteFox, 4 Oct 2026; redrawn 5 Oct 2026)

Four columns: the sources of text (pieces of the manuscript, machines, texts of languages as they are and
damaged), the forms every source goes through (the corpora of metrics.STACKS, so a new corpus appears in the
picture by itself; under them, dashed, the forms that did not earn their place), the one set of measures, and
the comparison of any two sources. Every box is a link to the page that describes it; the links are written as
paths from the root of the project and scripts/build_site.py rewrites them when it puts the picture into a
page. The colours are the variables of the site, with the light values as a fallback for the file opened on
its own.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/system_diagram.py
"""

from __future__ import annotations

import html
import unicodedata
from pathlib import Path
from metrics import STACKS
from metrics import STUDIED
from metrics import CZECH_STACKS

OUT = Path("../docs/distributed/korpusy/system.svg")
PAGES = "docs/distributed/korpusy"
WIDTH = 1000
TOP = 64
ROW = 66
BOX = 50
LONGEST = 26
COLUMNS = {"sources": (12, 214), "corpora": (270, 226), "measures": (540, 184), "comparison": (768, 220)}
TITLES = {"sources": "1. Zdroje textu", "corpora": "2. Podoby textu", "measures": "3. Míry", "comparison": "4. Srovnání"}
SOURCES = (
    ("kusy rukopisu: A, B, ruce", f"{PAGES}/tabulky.md#how-to-read-the-tables"),
    ("souvislý a přerušený text", f"{PAGES}/korpusy.md#radky-prerusene-kresbou"),
    ("stroje a šifry", f"{PAGES}/stroje.md"),
    ("texty jazyků", f"{PAGES}/jazyky.md"),
    ("jazyky slepené a rozdělené", f"{PAGES}/jazyky.md#jazyk-poskozeny-stejne-jako-rukopis"),
)
REFUSED = (
    ("nalezené mezery: neprošly", f"{PAGES}/korpusy.md#co-se-korpusem-nestalo"),
)
MEASURES = (
    ("jedna sada 38 měr", ""),
    ("znaky a slovo", "znaky-a-slovo"),
    ("slovník", "slovnik"),
    ("šev mezi slovy", "sev-mezi-slovy"),
    ("pořadí slov", "poradi-slov"),
    ("stránka a arch", "stranka-a-arch"),
    ("které míry kde platí", "ktere-miry-plati-ve-ktere-podobe"),
)
COMPARISON = (
    ("srovnání dvou zdrojů", ""),
    ("rozsah z celku a půlek", "jak-se-dela-rozsah"),
    ("oběma směry", "proc-obema-smery"),
    ("tři reference škály", "tri-reference-skaly"),
    ("pravítko mezi jazyky", "pravitko-mezi-jazyky"),
    ("tabulky rukopisu", ""),
    ("výsledky strojů", ""),
    ("výsledky jazyků", ""),
)
COMPARISON_PAGES = {"tabulky rukopisu": f"{PAGES}/tabulky.md", "výsledky strojů": f"{PAGES}/vysledky_stroju.md", "výsledky jazyků": f"{PAGES}/vysledky_jazyku.md"}
STYLE = """
.box { fill: var(--panel, #f2efe7); stroke: var(--line, #ddd7c9); stroke-width: 1.5; }
a:hover .box { stroke: var(--accent, #8a4b12); }
text { fill: var(--text, #22201c); font: 14px system-ui, sans-serif; }
.title { font-weight: 600; font-size: 15px; }
.link { fill: var(--accent, #8a4b12); }
.note { fill: var(--muted, #6d675c); font-size: 13px; }
.arrow { stroke: var(--muted, #6d675c); stroke-width: 1.5; fill: none; marker-end: url(#head); }
.back { stroke-dasharray: 5 4; }
.refused { stroke-dasharray: 5 4; fill: none; }
#head path { fill: var(--muted, #6d675c); }
"""


def main() -> None:
    refused = [(f"{CZECH_STACKS[stack].lower().split(' (')[0]}: neprošel", f"{PAGES}/korpusy.md#{slug(CZECH_STACKS[stack])}") for stack in STUDIED] + list(REFUSED)
    rows = max(len(STACKS) + len(refused), len(SOURCES))
    bottom = TOP + rows * ROW - (ROW - BOX)
    height = bottom + 74
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="Schéma měření" style="max-width:100%;height:auto">',
        f"<style>{STYLE}</style>",
        '<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z"/></marker></defs>',
    ]
    parts += [f'<text class="title" x="{x + width / 2}" y="34" text-anchor="middle">{TITLES[name]}</text>' for name, (x, width) in COLUMNS.items()]

    for k, (label, href) in enumerate(SOURCES):
        parts.append(box("sources", TOP + k * ROW, BOX, [(label, "")], href))
    for k, stack in enumerate(STACKS):
        label, anchor = CZECH_STACKS[stack].lower(), slug(CZECH_STACKS[stack])
        parts.append(box("corpora", TOP + k * ROW, BOX, [(label if len(label) <= LONGEST else label.split(" ", 1)[1], "")], f"{PAGES}/korpusy.md#{anchor}"))
    for k, (label, href) in enumerate(refused, len(STACKS)):
        parts.append(box("corpora", TOP + k * ROW, BOX, [(label, "")], href).replace('class="box"', 'class="box refused"'))

    parts.append(stack_box("measures", bottom, MEASURES, f"{PAGES}/miry.md", {}))
    parts.append(stack_box("comparison", bottom, COMPARISON, f"{PAGES}/srovnani.md", COMPARISON_PAGES))
    middle = TOP + (bottom - TOP) / 2
    for before, after in zip(COLUMNS, list(COLUMNS)[1:]):
        parts.append(arrow(right(before), middle, left(after), middle))

    x_from, x_to = COLUMNS["comparison"][0] + COLUMNS["comparison"][1] / 2, COLUMNS["sources"][0] + COLUMNS["sources"][1] / 2
    low = bottom + 34
    parts.append(f'<path class="arrow back" d="M{x_from} {bottom} V{low} H{x_to} V{bottom + 2}"/>')
    parts.append(f'<a href="{PAGES}/srovnani.md"><text class="note link" x="{(x_from + x_to) / 2}" y="{low + 20}" text-anchor="middle">srovnávají se vždy dva zdroje v téže podobě: jeden dává rozsah, druhý se do něj má vejít</text></a>')
    parts.append("</svg>")
    OUT.write_text("\n".join(parts) + "\n")
    print(f"{OUT}: {len(SOURCES)} sources, {len(STACKS)} corpora, {len(refused)} refused")


def box(column: str, y: float, height: float, lines: tuple | list, href: str) -> str:
    x, width = COLUMNS[column]
    label = html.escape(lines[0][0])
    return f'<a href="{href}"><rect class="box" x="{x}" y="{y}" width="{width}" height="{height}" rx="8"/><text class="link" x="{x + width / 2}" y="{y + height / 2 + 5}" text-anchor="middle">{label}</text></a>'


def stack_box(column: str, bottom: float, lines: tuple, page: str, pages: dict[str, str]) -> str:
    x, width = COLUMNS[column]
    step = (bottom - TOP) / len(lines)
    out = [f'<a href="{page}"><rect class="box" x="{x}" y="{TOP}" width="{width}" height="{bottom - TOP}" rx="8"/></a>']
    for k, (label, anchor) in enumerate(lines):
        y = TOP + step * (k + 0.5) + 5
        kind = "title link" if k == 0 else "link"
        href = pages.get(label, f'{page}{"#" + anchor if anchor else ""}')
        out.append(f'<a href="{href}"><text class="{kind}" x="{x + width / 2}" y="{y}" text-anchor="middle">{html.escape(label)}</text></a>')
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
