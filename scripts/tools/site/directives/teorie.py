"""
{teorie}, view `tabulka`: rows of docs/teorie/teorie.toml as a table of theory, whose it is, state, verdict and FAKTA
codes. Arguments: `id` (one or a list, in this order), or the filters `stav`, `kdo`.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import load
from tools.site.directives.rows import THEORIES
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"id", "stav", "kdo"}
FILTERS = {"stav": "stav", "kdo": "kdo"}


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    return [THEORIES]


def render(args: dict, data: dict[Path, str]) -> str:
    lines = ["| theory | who | state | verdict | FAKTA |", "|---|---|---|---|---|"]
    for theory in select_rows(load(data, THEORIES, "teorie"), "id", args, "id", FILTERS, THEORIES):
        lines.append(
            f"| `{theory['id']}` | {theory['kdo']} | {theory['stav']} | {cell(theory.get('verdikt', ''))} "
            f"| {cell(theory.get('fakta', ''))} |"
        )

    return "\n".join(lines) + "\n"
