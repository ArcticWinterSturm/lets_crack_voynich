"""
{fakta}, view `seznam`: rows of docs/fakta/fakta.toml as a list, one claim per line. Arguments as the table.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import load
from tools.site.directives.rows import FACTS
from tools.site.directives.rows import FACTS_PAGE
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import rooted_links
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"kody", "sekce", "stav", "stazeno"}
FILTERS = {"sekce": "sekce", "stav": "stav", "stazeno": "stazeno"}


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    return [FACTS]


def render(args: dict, data: dict[Path, str]) -> str:
    rows = select_rows(load(data, FACTS, "fakt"), "kod", args, "kody", FILTERS, FACTS)
    lines = []
    for row in rows:
        state = f" {row['stav']}" if row.get("stav") else ""
        numbers = f" ({cell(row['cisla'])})" if row.get("cisla") else ""
        lines.append(f"- **FAKTA {row['kod']}**{state} {rooted_links(cell(row['fakt']), FACTS_PAGE)}{numbers}")

    return "\n".join(lines) + "\n"
