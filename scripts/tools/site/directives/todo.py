"""
{todo}, view `seznam`: items of docs/todo/todo.toml as a list: priority and name, what is to be done, state and the
date it was last looked at. Arguments: `id` (one or a list, in this order), or the filters `priorita`, `oddil`,
`remotefox`.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import load
from tools.site.directives.rows import TASKS
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"id", "priorita", "oddil", "remotefox"}
FILTERS = {"priorita": "priorita", "oddil": "oddil", "remotefox": "remotefox"}


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    return [TASKS]


def render(args: dict, data: dict[Path, str]) -> str:
    lines = []
    for task in select_rows(load(data, TASKS, "ukol"), "id", args, "id", FILTERS, TASKS):
        name = " · ".join(part for part in (task.get("priorita"), cell(task["nazev"])) if part)
        state = f" · {task['pohled']}: {cell(task['stav'])}" if task.get("stav") else ""
        facts = f" (FAKTA {', '.join(task['fakta'])})" if task.get("fakta") else ""
        lines.append(f"- **{name}** ({task['id']}) {cell(task['co'])}{state}{facts}")

    return "\n".join(lines) + "\n"
