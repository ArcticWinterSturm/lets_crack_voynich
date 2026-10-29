"""
Which machines are near the manuscript when only the measures that tell it from wordless texts are counted?
(RemoteFox, 5 Oct 2026)

The machines are ranked by how many of the 36 measures fall inside the range of language B (scripts/metrics.py).
The control of 5 Oct (scripts/extreme_corpora.py earn, FAKTA A46) showed that words drawn glyph by glyph from
a chain of the manuscript's glyphs have 19 to 23 of the 36 in range: most measures measure the shape of the
word, not the text. Here the count is taken again over the telling measures only: those where none of the
four wordless texts (glyphs shuffled inside words, glyphs dealt over the text, chains of order 1 and 2; two
seeds each) falls inside the range of B in that corpus.

For every corpus: the telling measures; then per machine the median over its texts of (telling measures in
range, all measures in range), ordered by the telling ones summed over the corpora. The same for the wordless
texts themselves (they have 0 of the telling ones by the way these were chosen, which shows the floor), for
the manuscript taken through the machine path, and for the stored language texts as written (the corpus
"written" only, since their other forms are stored otherwise).

The telling measures were chosen on B and on eight control texts and then applied to the machines; nothing
was chosen on the machines. Two seeds per control: a measure at the edge may change sides with other seeds.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_rerank.py > machines_rerank_run.txt
"""

from __future__ import annotations

import json
import metrics
import statistics
from pathlib import Path
from collections import defaultdict

EARNED = Path("extreme/earn.jsonl")
MANUSCRIPT = "manuscript as a text"
SHOWN = 80


def main() -> None:
    stacks = list(metrics.STACKS)
    bounds = {stack: metrics.ranges(stack) for stack in stacks}
    controls = [json.loads(line) for line in EARNED.read_text().splitlines()]
    telling = {stack: telling_measures(stack, bounds[stack], controls) for stack in stacks}
    for stack in stacks:
        print(f"{stack}: {len(telling[stack])} telling measures of {len(bounds[stack])}: " + "; ".join(telling[stack]))

    print(f"\n{'':<30}" + "".join(f"{stack:>14}" for stack in stacks) + "   (telling in range / all in range, medians over texts)")
    for text in sorted({row["text"] for row in controls}):
        cells = [counted([row["values"] for row in controls if row["text"] == text and row["stack"] == stack], bounds[stack], telling[stack]) for stack in stacks]
        print(f"{text:<30}" + "".join(f"{cell:>14}" for cell in cells))

    by_machine: dict[str, list[dict]] = defaultdict(list)
    for run in metrics.stored_runs():
        by_machine[run["machine"]].append(run)
    ranked = []
    for machine, runs in by_machine.items():
        cells, total = [], 0.0
        for stack in stacks:
            values = [run[stack] for run in runs if stack in run]
            cells.append(counted(values, bounds[stack], telling[stack]))
            total += statistics.median(len(inside_of(v, bounds[stack], telling[stack])) for v in values) / max(len(telling[stack]), 1)
        ranked.append((total / len(stacks), machine, cells, runs))
    ranked.sort(key=lambda row: -row[0])
    print(f"\nmachines by the mean share of telling measures in range ({len(ranked)} machines; the first {SHOWN})")
    for share, machine, cells, runs in ranked[:SHOWN]:
        print(f"{machine:<24}{share:>6.0%}" + "".join(f"{cell:>14}" for cell in cells))
    print("\nthe telling measures each of the first ten fails, corpus written")
    for share, machine, cells, runs in ranked[:10]:
        fails = defaultdict(int)
        for run in runs:
            for name in telling["written"]:
                if name not in metrics.inside(run["written"], bounds["written"]):
                    fails[name] += 1
        print(f"  {machine:<22}" + "; ".join(f"{name} {n}/{len(runs)}" for name, n in sorted(fails.items(), key=lambda kv: -kv[1])))

    languages = [row["natural"] for row in metrics.stored_languages() if not row.get("null") and "natural" in row]
    print(f"\nlanguage texts as written ({len(languages)}): " + counted(languages, bounds["written"], telling["written"]) + f"; the highest count of telling measures in range {max(len(inside_of(v, bounds['written'], telling['written'])) for v in languages)}")


def telling_measures(stack: str, bounds: dict[str, tuple[float, float]], controls: list[dict]) -> list[str]:
    wordless = [row["values"] for row in controls if row["stack"] == stack and row["text"] != MANUSCRIPT]
    return [name for name in bounds if not any(name in metrics.inside(values, bounds) for values in wordless)]


def inside_of(values: dict[str, float], bounds: dict[str, tuple[float, float]], names: list[str]) -> list[str]:
    within = set(metrics.inside(values, bounds))
    return [name for name in names if name in within]


def counted(rows: list[dict[str, float]], bounds: dict[str, tuple[float, float]], names: list[str]) -> str:
    if not rows:
        return "-"

    told = statistics.median(len(inside_of(values, bounds, names)) for values in rows)
    whole = statistics.median(len(metrics.inside(values, bounds)) for values in rows)
    return f"{told:g}/{len(names)} ({whole:g})"


if __name__ == "__main__":
    main()
