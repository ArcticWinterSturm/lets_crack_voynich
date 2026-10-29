"""
{fakta}, view `tabulka`: rows of docs/fakta/fakta.toml as the table of FAKTA.md (code and state, claim, numbers,
check). Arguments: `kody` (list, in this order), or the filters `sekce`, `stav`, `stazeno`.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import load
from tools.site.directives.rows import FACTS
from tools.site.directives.rows import rooted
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
    lines = ["| # | fakt | čísla | kontrola / skript |", "|---|---|---|---|"]
    for row in rows:
        code = f"{row['kod']} {row['stav']}" if row.get("stav") else row["kod"]
        claim = rooted_links(cell(row["fakt"]), FACTS_PAGE)
        if row.get("odkaz"):
            claim += f" ([odkaz]({rooted(row['odkaz'], FACTS_PAGE)}))"
        lines.append(f"| {code} | {claim} | {cell(row.get('cisla', ''))} | {cell(row.get('kontrola', ''))} |")

    return "\n".join(lines) + "\n"
