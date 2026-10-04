"""
Two keys at once: does the extra glyph of a line mean something inside its page? (RemoteFox, 4 Oct 2026)

Over the whole manuscript the extra glyph in front of a line says next to nothing about its line (FAKTA A23).
If the glyph is one key and the page another, the same glyph means different things on different pages and the
whole-manuscript count washes it out. Asked directly: inside one unit (a page, a sheet, a hand), are two lines
with the same extra glyph more alike than two lines with different ones?

Lines: the text of paragraphs without noise, free variants merged, at least LEAST words. Two readings of the
key: the extra glyph in front of the line (only the lines that have one, the glyph taken off), and the first
glyph of every line as written (pages and sheets only; among the eight commonest first glyphs), once with and
once without the first lines of paragraphs, which begin with a tall glyph and have words of their own. How alike two lines are, in four views: the endings of the words
after the first, their cores, the words themselves (cosine of the counts), and whether the first words begin
with the same glyph. The number is the mean over the pairs with the same glyph minus the mean over the pairs
with different glyphs, inside the units; in brackets its distance from the same lines with the glyphs
shuffled inside the unit, in standard deviations.

Planted: in every unit every glyph gets an ending of its own and a share of the words of its lines take that
ending (SHARES). The test has to see it in the view of the endings; the weaker shares show from what strength
on a key of this kind would be seen.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/marks_page.py > marks_page_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import statistics
from lines import GLYPHS
from word_parts import parts
from collections import Counter
from pages import voynich_pages

LAYERS = ("noise", "letters", "merged")
UNITS = ("page", "sheet", "hand")
VIEWS = ("endings", "cores", "words", "first word")
LEAST = 4
SHUFFLES = 300
COMMON = 8
SHARES = (0.5, 0.2, 0.1)


def main() -> None:
    rng = random.Random(4)
    readings = (("the extra glyph", False, True), ("the first glyph of every line", True, True), ("the first glyph of every line but the first of a paragraph", True, False))
    for label, every, openings in readings:
        lines = [line for line in marked_lines(every) if openings or not line["opens"]]
        print(f"\n{label}: {len(lines)} lines of at least {LEAST} words; glyphs " + ", ".join(f"{g} {n}" for g, n in Counter(line["glyph"] for line in lines).most_common()))
        measure(lines, UNITS[:2] if every else UNITS, rng)


def measure(lines: list[dict], units: tuple[str, ...], rng: random.Random) -> None:
    for unit in units:
        groups: dict[str, list[dict]] = {}
        for line in lines:
            groups.setdefault(line[unit], []).append(line)
        groups = {key: group for key, group in groups.items() if len(group) >= 3}
        same = sum(1 for group in groups.values() for k, a in enumerate(group) for b in group[k + 1 :] if a["glyph"] == b["glyph"])
        print(f"\nunit: {unit}; {len(groups)} units with three lines and more, {sum(map(len, groups.values()))} lines, {same} pairs with the same glyph")
        print(f"  {'':<30}" + "".join(f"{view:>20}" for view in VIEWS))
        print(told("manuscript", groups, rng))
        for share in SHARES:
            print(told(f"planted, {share:.0%} of the words", {key: planted(group, rng, share) for key, group in groups.items()}, rng))


def marked_lines(every: bool) -> list[dict]:
    sheets = {page.name: f"{page.quire}.{page.sheet}" for page in voynich_pages()}
    found: dict[tuple[str, str], dict] = {}
    for token in corpus.tokens():
        if token.kind != "P" or token.hand not in "123":
            continue

        line = found.setdefault((token.page, token.locus), {"page": token.page, "sheet": sheets.get(token.page, token.page), "hand": token.hand, "glyph": None, "words": [], "opens": bool(token.opens)})
        if token.place == 1 and token.letter.startswith("L:"):
            line["glyph"] = token.letter[2:]
        line["words"] += corpus.words_of(token, LAYERS[:1] + LAYERS[2:] if every else LAYERS)

    common = {glyph for glyph, _ in Counter(line["words"][0][0] for line in found.values() if line["words"]).most_common(COMMON)}
    out = []
    for line in found.values():
        if every and line["words"]:
            line["glyph"] = line["words"][0][0] if line["words"][0][0] in common else None
        if line["glyph"] is None or len(line["words"]) < LEAST:
            continue

        rest = [parts(w) for w in line["words"][1:]]
        line["endings"] = Counter("".join(p[2]) for p in rest)
        line["cores"] = Counter("".join(p[1]) for p in rest)
        line["rest"] = Counter(line["words"][1:])
        line["start"] = line["words"][0][0]
        out.append(line)
    return out


def told(label: str, groups: dict[str, list[dict]], rng: random.Random) -> str:
    cells = []
    for view in VIEWS:
        tables = [(likeness(group, view), [line["glyph"] for line in group]) for group in groups.values()]
        real = difference(tables)
        mixed = [difference([(table, rng.sample(glyphs, len(glyphs))) for table, glyphs in tables]) for _ in range(SHUFFLES)]
        cells.append(f"{real:>+10.4f} ({(real - statistics.fmean(mixed)) / (statistics.pstdev(mixed) or 1e-9):>+5.1f})")
    return f"  {label:<30}" + "".join(f"{cell:>20}" for cell in cells)


def likeness(group: list[dict], view: str) -> list[list[float]]:
    if view == "first word":
        return [[float(a["start"] == b["start"]) for b in group] for a in group]

    key = {"endings": "endings", "cores": "cores", "words": "rest"}[view]
    return [[cosine(a[key], b[key]) for b in group] for a in group]


def cosine(a: Counter, b: Counter) -> float:
    shared = sum(n * b[key] for key, n in a.items())
    return shared / math.sqrt(sum(n * n for n in a.values()) * sum(n * n for n in b.values())) if shared else 0.0


def difference(tables: list[tuple[list[list[float]], list[str]]]) -> float:
    same, other = [], []
    for table, glyphs in tables:
        for i in range(len(glyphs)):
            for j in range(i + 1, len(glyphs)):
                (same if glyphs[i] == glyphs[j] else other).append(table[i][j])
    return statistics.fmean(same) - statistics.fmean(other) if same and other else 0.0


def planted(group: list[dict], rng: random.Random, share: float) -> list[dict]:
    endings = sorted({ending for line in group for ending in line["endings"]})
    own = {glyph: rng.choice(endings) for glyph in {line["glyph"] for line in group}}
    out = []
    for line in group:
        taken = [own[line["glyph"]] if rng.random() < share else ending for ending in line["endings"].elements()]
        out.append({**line, "endings": Counter(taken)})
    return out


if __name__ == "__main__":
    main()
