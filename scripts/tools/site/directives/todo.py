"""
{todo}, view `seznam`: items of docs/todo/todo.toml as the lists of TODO.md: priority and name in bold, what is to be
done, then the date it was last looked at and its state. An item with `cislo` is a numbered one, `uvod` is the
paragraph that stands before it. Arguments: `id` (one or a list, in this order), or the filters `priorita`, `oddil`,
`remotefox`.
"""

from __future__ import annotations

from pathlib import Path

from tools.site.directives.rows import load
from tools.site.directives.rows import TASKS
from tools.site.directives.rows import select_rows
from tools.site.directives.rows import rooted_links
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"id", "priorita", "oddil", "remotefox"}
FILTERS = {"priorita": "priorita", "oddil": "oddil", "remotefox": "remotefox"}
TASKS_PAGE = "TODO.md"
CLINGING = tuple(":;,.)")


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    return [TASKS]


def render(args: dict, data: dict[Path, str]) -> str:
    lines = []
    for task in select_rows(load(data, TASKS, "ukol"), "id", args, "id", FILTERS, TASKS):
        if task.get("uvod"):
            lines += ["", rooted_links(task["uvod"], TASKS_PAGE), ""]
        lines.append(rooted_links(item(task), TASKS_PAGE))

    return "\n".join(lines).lstrip("\n") + "\n"


def item(task: dict) -> str:
    marker = f"{task['cislo']}. " if "cislo" in task else "- "
    name = " · ".join(part for part in (task.get("priorita"), task["nazev"]) if part)
    what = task.get("co", "")
    if what and not what.startswith(CLINGING):
        what = " " + what
    state = f" · {task['pohled']}: {task['stav']}" if task.get("stav") else ""
    return f"{marker}**{name}**{what}{state}"
