"""
The same word written many times: for every part of a word, what does the part go with?

Unit      A 'writing' is one word in its place. Two writings are 'the same word except the part X' when they are
          equal once X alone is set aside (the start for X = start; the class E, D, Y, K, P, B, A or the family
          of the tall sign for the other parts; everything else, the start too, must be equal as written).
Parts     start   qo o q d y s or nothing (word_parts)
          e       the number of e in each run of e
          d       d between e and the last y (edy against ey)
          dy      d straight before the last y after anything (dy against y)
          kt      k or t (ckh or cth)
          pf      p or f (cph or cfh)
          bench   ch or sh
          n       aiin, ain, aiiin, air, aiir, ar
          tall    which family of tall sign, k t against p f (not a class of the task; kept beside because the
                  first line of a paragraph is known to write p f for k t)
What it   1 glue     the last glyph of the word before it in the line ('|' at the start of a line)
goes with   glue+    the first glyph of the word after it ('|' at the end of a line), the seam read backwards
          2 setting  the hand; the sheet inside the hand; the page inside the sheet
          3 place    first, inner or last word of its line; first line of a paragraph or another line
Measured  Bits the context tells about the part once the rest of the word is known, I(part; context | word
          except the part), as counted minus the mean of PERMUTATIONS deals of the context among the writings
          of the same word (the bias of small groups); the standard deviation of the deals beside it.
          And as pairs of writings: of all pairs of writings of the same word except the part, in how many the
          part agrees, when the context is the same and when it differs (every writing weighs the same: its
          share of agreeing partners, averaged over the writings that have partners of both kinds).
Text      forms clean and bucket; every hand and every kind of locus; the wheel as the project reads it.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_parts_run.txt
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass

import dvoji_base as base

PERMUTATIONS = 20
SEED = 20261012
TALL_FAMILY = {"k": "k", "t": "k", "p": "p", "f": "p"}


@dataclass
class Writing:
    unit: base.Unit
    before: str | None
    after: str | None
    place: str
    first_line: bool


def main() -> None:
    rng = random.Random(SEED)
    for form in ("clean", "bucket"):
        writings = writings_of(base.read(form))
        print(f"\n########## form {form}: {len(writings)} writings")
        for part, cut_out in PARTS.items():
            rows = [(writing, found) for writing in writings if (found := cut_out(writing.unit.text)) is not None]
            groups = Counter(word for _, (word, _) in rows)
            kept = [(writing, word, value) for writing, (word, value) in rows if groups[word] > 1]
            values = Counter(value for _, _, value in kept)
            varied = sum(1 for word in {word for _, word, _ in kept} if len({value for _, other, value in kept if other == word}) > 1) if len(kept) < 4000 else None
            print(f"\n  part {part}: {len(rows)} writings have it, {len(kept)} stand in a word written at least twice ({sum(1 for size in groups.values() if size > 1)} such words)")
            print(f"     values: " + ", ".join(f"{value} {times}" for value, times in values.most_common(8)))
            base_entropy = conditional_entropy([(word, value) for _, word, value in kept])
            print(f"     the part is uncertain by {base_entropy:.3f} bit once the rest of the word is known; any two writings of the same word agree in it in {agreement(kept):.1%}")
            for name, group_of, context_of in CONTEXTS:
                told(name, kept, group_of, context_of, rng)


def writings_of(lines: list[base.Line]) -> list[Writing]:
    out = []
    for line in lines:
        words = [at for at, unit in enumerate(line) if unit is not None and not unit.mark]
        for at, unit in enumerate(line):
            if unit is None or unit.mark:
                continue

            before = "|" if at == 0 else None if line[at - 1] is None else base.glyphs(line[at - 1].text)[-1]
            after = "|" if at == len(line) - 1 else None if line[at + 1] is None or line[at + 1].mark else base.glyphs(line[at + 1].text)[0]
            place = "first" if at == words[0] else "last" if at == words[-1] else "inner"
            out.append(Writing(unit, before, after, place, unit.kind == "P" and unit.line_in_paragraph == 0))
    return out


def start_part(word: str) -> tuple[str, str]:
    start, rest = base.cut(word)
    return "".join(rest), start or "-"


def class_part(name: str, classes: str):
    def cut_out(word: str) -> tuple[str, str] | None:
        value = base.anatomy(word)[name]
        if value == "-":
            return None

        start, rest = base.cut(word)
        return start + "+" + "".join(base.classed(rest, classes)), value

    return cut_out


def d_part(word: str) -> tuple[str, str] | None:
    start, rest = base.cut(word)
    if rest[-3:] == ("e", "d", "y") or rest[-2:] == ("e", "y"):
        return start + "+" + "".join(base.classed(rest, "D")), "edy" if rest[-2] == "d" else "ey"

    return None


def dy_part(word: str) -> tuple[str, str] | None:
    start, rest = base.cut(word)
    if len(rest) >= 2 and rest[-1] == "y" and (rest[-2] != "d" or len(rest) >= 3):
        return start + "+" + "".join(base.classed(rest, "Y")), "dy" if rest[-2] == "d" else "y"

    return None


def tall_part(word: str) -> tuple[str, str] | None:
    start, rest = base.cut(word)
    family = [TALL_FAMILY[glyph] for glyph in rest if glyph in TALL_FAMILY]
    if not family:
        return None

    return start + "+" + "".join("K" if glyph in TALL_FAMILY else glyph for glyph in rest), ".".join(family)


PARTS = {
    "start": start_part,
    "e": class_part("e", "E"),
    "d": d_part,
    "dy": dy_part,
    "kt": class_part("kt", "K"),
    "pf": class_part("pf", "P"),
    "bench": class_part("bench", "B"),
    "n": class_part("n", "A"),
    "tall": tall_part,
}
CONTEXTS = (
    ("1 glue: end of the word before", lambda w, word: word, lambda w: w.before),
    ("1 glue, inside one hand", lambda w, word: (word, w.unit.hand), lambda w: w.before),
    ("  seam backwards: first glyph of the word after", lambda w, word: word, lambda w: w.after),
    ("2 setting: hand", lambda w, word: word, lambda w: w.unit.hand),
    ("2 setting: hand, the end before being the same", lambda w, word: (word, w.before), lambda w: w.unit.hand),
    ("2 setting: sheet inside the hand", lambda w, word: (word, w.unit.hand), lambda w: w.unit.sheet),
    ("2 setting: page inside the sheet", lambda w, word: (word, w.unit.hand, w.unit.sheet), lambda w: w.unit.page),
    ("3 place in the line, inside one hand", lambda w, word: (word, w.unit.hand), lambda w: w.place),
    ("3 first line of a paragraph, inside one hand", lambda w, word: (word, w.unit.hand), lambda w: w.first_line),
)


def told(name: str, kept: list[tuple[Writing, str, str]], group_of, context_of, rng: random.Random) -> None:
    rows = [(group_of(writing, word), context_of(writing), value) for writing, word, value in kept if context_of(writing) is not None]
    sizes = Counter(group for group, _, _ in rows)
    rows = [row for row in rows if sizes[row[0]] > 1]
    if not rows:
        return

    counted = information(rows)
    by_group = defaultdict(list)
    for at, (group, _, _) in enumerate(rows):
        by_group[group].append(at)
    deals = []
    for _ in range(PERMUTATIONS):
        contexts = [context for _, context, _ in rows]
        for places in by_group.values():
            mixed = [contexts[at] for at in places]
            rng.shuffle(mixed)
            for at, context in zip(places, mixed):
                contexts[at] = context
        deals.append(information([(group, context, value) for (group, _, value), context in zip(rows, contexts)]))
    mean, spread = statistics.fmean(deals), statistics.pstdev(deals)
    same, other, used, pairs_same, pairs_other = paired(rows)
    print(f"     {name:48} {counted - mean:+.4f} bit (dealt ± {spread:.4f}) | agree: same context {same:6.1%} of {pairs_same:8d} pairs, other context {other:6.1%} of {pairs_other:8d} pairs ({used} writings with both)")


def conditional_entropy(rows: list[tuple]) -> float:
    """
    H(last | the rest of the row), in bits; rows are tuples whose last item is the value.
    """
    groups, joint = Counter(row[:-1] for row in rows), Counter(rows)
    total = len(rows)
    return -sum(times / total * math.log2(times / groups[row[:-1]]) for row, times in joint.items()) if total else 0.0


def information(rows: list[tuple]) -> float:
    return conditional_entropy([(group, value) for group, _, value in rows]) - conditional_entropy(rows)


def agreement(kept: list[tuple[Writing, str, str]]) -> float:
    groups, joint = Counter(word for _, word, _ in kept), Counter((word, value) for _, word, value in kept)
    shares = [(joint[word, value] - 1) / (groups[word] - 1) for _, word, value in kept]
    return statistics.fmean(shares) if shares else float("nan")


def paired(rows: list[tuple]) -> tuple[float, float, int, int, int]:
    """
    For every writing its share of agreeing partners among the writings of the same word with the same context
    and among those with another context; means over the writings that have both kinds of partner. And the
    number of pairs of each kind.
    """
    groups = Counter(group for group, _, _ in rows)
    in_context = Counter((group, context) for group, context, _ in rows)
    valued = Counter((group, value) for group, _, value in rows)
    both = Counter(rows)
    same, other = [], []
    pairs_same = pairs_other = 0
    for group, context, value in rows:
        near = in_context[group, context] - 1
        far = groups[group] - in_context[group, context]
        pairs_same += near
        pairs_other += far
        if near and far:
            same.append((both[group, context, value] - 1) / near)
            other.append((valued[group, value] - both[group, context, value]) / far)
    if not same:
        return float("nan"), float("nan"), 0, pairs_same // 2, pairs_other // 2

    return statistics.fmean(same), statistics.fmean(other), len(same), pairs_same // 2, pairs_other // 2


if __name__ == "__main__":
    main()
