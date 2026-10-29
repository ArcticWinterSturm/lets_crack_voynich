"""
Could docs/FAKTA.md and TODO.md be generated from their TOML registers by the directives of the site, without losing
anything? Renders every row and item with the renderers of {fakta} and {todo} and compares them with the hand-written
markdown, field by field.

Per fact: code only in the markdown, only in the TOML, repeated; then for state, section, claim, numbers and check:
equal, equal after normalising (links to their text, backticks, final full stop, spaces), the TOML a shortened form
(every word of it in the markdown cell), other words with numbers of the same row, or other numbers (a number of the
TOML that no cell of the row in the markdown has). Rows of tables with other columns than the four of the
register and prose outside the tables are listed too: the register has no place for them. Per task: name only in
the markdown or only in the TOML, other priority or section, and how much of the text of the item the one-sentence
`co` keeps. Every difference is listed below the summary.

Run from the project root: PYTHONPATH=scripts python3 -m tools.refaktor.directive_parity > data/directive_parity_run.txt
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from collections import Counter

from tools.site.directives import todo
from tools.site.directives import fakta

ROOT = Path(__file__).resolve().parents[3]

FACTS_PAGE = "docs/FAKTA.md"
TASKS_PAGE = "TODO.md"
FACT_ROW = re.compile(r"^\| ([A-P]\d{1,3}|O/[^|]+?)(?: ([^|]*?))? *\|")
SECTION = re.compile(r"^## ([A-Z])\. ")
TASK = re.compile(r"^(?:- |\d+\. )\*\*(.+?)\*\*")
PRIORITY = re.compile(r"^(P[0-2]) · ")
MARKDOWN_LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
NUMBER = re.compile(r"\d+(?:[,.]\d+)*")
FIELDS = ("stav", "sekce", "fakt", "cisla", "kontrola")


def main() -> None:
    facts_equal = compare_facts()
    tasks_equal = compare_tasks()
    print()
    print(
        f"VERDICT: parity of FAKTA.md: {'yes' if facts_equal else 'no'}; parity of TODO.md: {'yes' if tasks_equal else 'no'}"
    )


def compare_facts() -> bool:
    data = {path: (ROOT / path).read_text(encoding="utf-8") for path in fakta.depends({})}
    register = {row["kod"]: row for row in tomllib.loads(next(iter(data.values())))["fakt"]}
    rows, other_tables, prose = read_fact_tables()
    codes = [code for code, _, _ in rows]

    print("== FAKTA.md against docs/fakta/fakta.toml through {fakta}")
    print(f"rows in the markdown (four columns): {len(rows)}, in the TOML: {len(register)}")
    print(f"codes repeated in the markdown: {sorted(code for code, count in Counter(codes).items() if count > 1)}")
    print(f"codes only in the markdown: {sorted(set(codes) - set(register))}")
    print(f"codes only in the TOML: {sorted(set(register) - set(codes))}")
    print(f"rows of tables with other columns (the register has no place for their columns): {len(other_tables)}")
    print(f"lines of prose outside the tables and headings: {len(prose)}")

    verdicts: dict[str, Counter] = {field: Counter() for field in FIELDS}
    differences = []
    lost_numbers = []
    rendered_rows = render_facts([code for code in codes if code in register], register, data)
    for code, section, cells in rows:
        if code not in register:
            continue

        rendered = rendered_rows[code]
        row_numbers = set(NUMBER.findall(" ".join(cells)))
        missing = sorted(row_numbers - set(NUMBER.findall(" ".join(rendered))))
        if missing:
            lost_numbers.append(f"{code}: {' · '.join(missing)}")
        for field, written, generated in zip(FIELDS, [cells[0], section, *cells[1:]], rendered):
            verdict = judge(written, generated, row_numbers)
            verdicts[field][verdict] += 1
            if verdict != "equal":
                differences.append((code, field, verdict, written, generated))

    for field in FIELDS:
        print(f"{field}: " + ", ".join(f"{verdict} {count}" for verdict, count in sorted(verdicts[field].items())))
    print(f"rows whose numbers the TOML does not carry (some or all): {len(lost_numbers)} of {len(rows)}")

    print()
    print("-- every difference of a field (code, field, verdict; md = FAKTA.md, toml = rendered from the register)")
    for code, field, verdict, written, generated in differences:
        print(f"{code} {field} {verdict}\n   md:   {written}\n   toml: {generated}")

    print()
    print("-- numbers of the markdown row missing in the rendered row")
    print("\n".join(lost_numbers))

    print()
    print("-- rows of tables with other columns")
    for section, line in other_tables:
        print(f"{section}: {line}")

    print()
    print("-- prose outside the tables")
    for number, line in prose:
        print(f"{number}: {line}")

    print()
    return (
        not differences
        and not lost_numbers
        and not other_tables
        and set(codes) == set(register)
        and len(codes) == len(set(codes))
    )


def read_fact_tables() -> tuple[list[tuple[str, str, list[str]]], list[tuple[str, str]], list[tuple[int, str]]]:
    """
    Returns:
        Rows of four columns (code, section letter, cells with the state in the first), rows of other tables, and
        the lines of prose that are neither a table, a heading nor empty.
    """
    rows, other_tables, prose = [], [], []
    section = ""
    for number, line in enumerate((ROOT / FACTS_PAGE).read_text(encoding="utf-8").splitlines(), 1):
        heading = SECTION.match(line)
        if heading:
            section = heading.group(1)

        if not line.startswith("|"):
            if line.strip() and not line.startswith("#"):
                prose.append((number, line))
            continue

        found = FACT_ROW.match(line)
        if found is None:
            continue

        cells = split_cells(line)
        if len(cells) != 4:
            other_tables.append((section, line))
            continue

        cells[0] = (found.group(2) or "").strip()
        rows.append((found.group(1), section, cells))

    return rows, other_tables, prose


def render_facts(codes: list[str], register: dict[str, dict], data: dict[Path, str]) -> dict[str, list[str]]:
    """The fields of every fact as {fakta} writes them: state, section, claim, numbers, check."""
    lines = fakta.render({"kody": codes}, data).splitlines()[2:]
    fields = {}
    for code, line in zip(codes, lines):
        cells = split_cells(line)
        fields[code] = [cells[0][len(code) :].strip(), register[code]["sekce"], *cells[1:]]

    return fields


def compare_tasks() -> bool:
    data = {path: (ROOT / path).read_text(encoding="utf-8") for path in todo.depends({})}
    register = tomllib.loads(next(iter(data.values())))["ukol"]
    items = read_task_items()
    by_name = {normalise(task["nazev"]): task for task in register}
    written_names = {normalise(name) for name, _, _, _ in items}

    print("== TODO.md against docs/todo/todo.toml through {todo}")
    print(f"items in the markdown: {len(items)}, in the TOML: {len(register)}")
    only_md = [name for name, _, _, _ in items if normalise(name) not in by_name]
    only_toml = [task["nazev"] for task in register if normalise(task["nazev"]) not in written_names]
    print(f"names only in the markdown: {len(only_md)}")
    print(f"names only in the TOML: {len(only_toml)}")

    differences, kept, lost_numbers = [], [], []
    for name, priority, section, text in items:
        task = by_name.get(normalise(name))
        if task is None:
            continue

        generated = todo.render({"id": task["id"]}, data).strip()
        kept.append(len(generated) / max(1, len(text)))
        missing = sorted(set(NUMBER.findall(text)) - set(NUMBER.findall(generated)))
        if missing:
            lost_numbers.append(f"{task['id']} {name}: {' · '.join(missing)}")
        if (task.get("priorita") or "") != priority:
            differences.append(
                f"{task['id']} priority: md {priority or '-'}, toml {task.get('priorita') or '-'} ({name})"
            )
        if not section.startswith(task["oddil"]):
            differences.append(f"{task['id']} section: md {section!r}, toml {task['oddil']!r} ({name})")

    kept.sort()
    print(f"other priority or section: {len(differences)}")
    print(f"items whose numbers the TOML does not carry (some or all): {len(lost_numbers)} of {len(items)}")
    if kept:
        print(
            f"length of the rendered item against the written one: median {kept[len(kept) // 2]:.2f}, "
            f"under half in {sum(share < 0.5 for share in kept)} of {len(kept)}"
        )

    print()
    print("-- names only in the markdown")
    print("\n".join(only_md))
    print("-- names only in the TOML")
    print("\n".join(only_toml))
    print("-- other priority or section")
    print("\n".join(differences))
    print("-- numbers of the markdown item missing in the rendered item")
    print("\n".join(lost_numbers))
    return not only_md and not only_toml and not differences and not lost_numbers


def read_task_items() -> list[tuple[str, str, str, str]]:
    """
    Returns:
        Top-level items of the list: name without priority, priority, the heading above, the whole text.
    """
    items = []
    heading = ""
    for line in (ROOT / TASKS_PAGE).read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
            heading = re.sub(r" \(.*$", "", heading)

        found = TASK.match(line)
        if found is None:
            continue

        title = found.group(1)
        priority = PRIORITY.match(title)
        name = title[priority.end() :] if priority else title
        items.append((name, priority.group(1) if priority else "", heading, line))

    return items


def split_cells(line: str) -> list[str]:
    return [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def judge(written: str, generated: str, row_numbers: set[str]) -> str:
    if written == generated:
        return "equal"

    if normalise(written) == normalise(generated):
        return "formatting"

    if set(normalise(generated).split()) <= set(normalise(written).split()):
        return "toml_shorter"

    if set(NUMBER.findall(generated)) <= row_numbers:
        return "other_words_same_numbers"

    return "other_numbers"


def normalise(text: str) -> str:
    text = MARKDOWN_LINK.sub(r"\1", text).replace("`", "")
    text = re.sub(r"\(\s*odkaz\s*\)", "", text)
    return " ".join(text.split()).rstrip(".").strip()


if __name__ == "__main__":
    main()
