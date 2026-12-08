"""
The step that leaves the `o` of the inner piece out, shown on words (skip_common; the shape "b row cut", the dial
"drawn", the spoke true to half a place of the row: skip_common mode "slack"): what the standings that write `qokeody` write with the step; the lines
f66r.50-55 and f57r.3-6 word by word with what lies on the spoke; and whether a word has its `o` or not goes with
what lies on the spoke.

Question  none of its own: it shows what skip_describe.py counts.
Measure   standing  per turn of the inner disc that writes `qokeody` or `qokeeody`: which of the words of the
                    family (TARGETS) the table writes as it copies and which with every `o` of the inner piece
                    left out; how often the text has each
          lines     the stretch takes ONE turn (the best under `o section`: with either setting of the step);
                    per word every spoke of that turn that writes it as it copies ("o kept") or with the `o`
                    left out ("o out"): the place and sign of the row, the items the spoke lies on in rings 1,
                    3 and 4 (`-` = a gap), the two pieces. What a rule by the state of the wheel says there is
                    read off those items.
          state     over a unit, the words on `-edy` and `-eody` that the turn of their stretch writes one way
                    or the other: per ring, the spoke lies on an item / in a gap, by `o` kept / `o` out. A rule
                    by the state of the wheel predicts the `o` only if a row of the table is one-sided.
          excess    the step taken always (`o always`): per word of the text on `-edy`, how many of its tokens the
                    best turn of their stretch writes, on the drawn wheel and on the mean of wheels of the nulls
                    matched and slip; and which turns the stretches take
Null      state: the same table on the wheels of the null `slip` (skip_common), summed.
Control   none of its own.
Merged    nothing.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_show.py standing
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_show.py lines
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_show.py state
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_show.py excess
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass

import numpy as np

import skip_common as common
from box.wheel import two_discs

SHAPE = "b row cut"
DIAL = "drawn"
MODE = "slack"
STATE_DRAWS = 5
QOKEODY_TURN = 65
RULE = common.Rule(SHAPE, "o", common.SECTION)
KEPT = "o kept"
OUT = "o out"
TARGETS = (
    "qokeody",
    "qokeeody",
    "qokedy",
    "qokeedy",
    "chedy",
    "shedy",
    "okedy",
    "otedy",
    "cheody",
    "sheody",
    "okeody",
    "oteody",
)
SHOWN = ("f66r.50", "f66r.51", "f66r.52", "f66r.53", "f66r.54", "f66r.55", "f57r.3", "f57r.4", "f57r.5", "f57r.6")
RINGS = (two_discs.OUTER_RING, *two_discs.INNER_RINGS)


@dataclass(frozen=True)
class Way:
    """One spoke that writes a word: the place, how (o kept / o out), the pieces and what the spoke lies on."""

    word: str
    place: int
    how: str
    pieces: str
    lies: tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("standing", "lines", "state", "excess"))
    parser.add_argument("--draws", type=int, default=STATE_DRAWS)
    args = parser.parse_args()
    where = common.layout()
    if args.what == "standing":
        standing(where)
    elif args.what == "lines":
        lines(where)
    elif args.what == "state":
        state(where, args.draws)
    else:
        excess(where, args.draws)


def standing(where: common.Layout) -> None:
    discs = two_discs.Discs.drawn()
    shape = common.SHAPES[SHAPE]
    print(f"== the family in the text: tokens per unit ({', '.join(where.units)}) ==")
    for word in TARGETS:
        counts = [
            sum(word in token.readings for s in span for token in where.text.stretches[s].tokens)
            for span in where.units.values()
        ]
        print(f"  {word:9} " + " ".join(f"{count:4d}" for count in counts))

    print(f"\n== the turns that write qokeody or qokeeody ({SHAPE}: {shape}, dial {DIAL}, mode {MODE}) ==")
    print("per turn: the words of the family the table writes as it copies | with every o of the inner piece left out")
    for turn in range(two_discs.PLACES):
        stood = discs.standing(turn, DIAL, **common.MODES[MODE])
        plain = stood.table(shape).vocabulary()
        if not plain & {"qokeody", "qokeeody"}:
            continue
        skipped = stood.table(shape, two_discs.Skip("o")).vocabulary()
        print(
            f"turn {turn:2d} (dial on {stood.row[turn]} q{turn // 17 + 1}): "
            + " ".join(word for word in TARGETS if word in plain)
            + " | "
            + " ".join(word for word in TARGETS if word in skipped)
        )
        for word in ("qokeody", "qokeeody", "qokedy", "qokeedy"):
            for way in ways(stood, {word}):
                print(f"      {way.word:9} {described(stood, way)}")

    print(
        "\n== every turn: the words of the family written with every o left out (the copy without the step in brackets) =="
    )
    for turn in range(two_discs.PLACES):
        stood = discs.standing(turn, DIAL, **common.MODES[MODE])
        plain = stood.table(shape).vocabulary()
        skipped = stood.table(shape, two_discs.Skip("o")).vocabulary()
        print(
            f"turn {turn:2d}: "
            + " ".join(word for word in TARGETS if word in skipped)
            + "  ("
            + " ".join(word for word in TARGETS if word in plain)
            + ")"
        )


def ways(stood: two_discs.Standing, wanted: set[str]) -> list[Way]:
    """Every spoke of a standing that writes one of the wanted words, as it copies or with the o left out."""
    shape = common.SHAPES[SHAPE]
    out = []
    for place in range(two_discs.PLACES):
        on_spoke = stood.on_spoke(place)
        lies = tuple("-" if on_spoke[ring] is None else "".join(on_spoke[ring].signs) for ring in RINGS)
        for how, skip in ((KEPT, None), (OUT, two_discs.Skip("o"))):
            for word, above, below in stood.ways_at(place, shape, skip):
                if word not in wanted:
                    continue
                inner = below.piece(shape.inner)
                if how == OUT and "o" not in inner:
                    continue
                pieces = (
                    f"{above.piece(shape.outer)}<{''.join(above.signs)} + {inner}<{''.join(below.signs)} r{below.ring}"
                )
                out.append(Way(word, place, how, pieces, lies))
    return list(dict.fromkeys(out))


def described(stood: two_discs.Standing, way: Way) -> str:
    lies = " ".join(f"r{ring}:{item}" for ring, item in zip(RINGS, way.lies))
    return f"@{way.place:2d} {stood.row[way.place]:>6} q{way.place // 17 + 1} | {lies:36} | {way.pieces:38} | {way.how}"


def section_turns(where: common.Layout) -> np.ndarray:
    """Per stretch its best turn under `o section` on the drawn wheel (the first of them)."""
    counts = common.counted_wheel(two_discs.Discs.drawn(), where, DIAL)
    ruled = common.by_rule(counts)[common.ALL, :, list(common.MODES).index(MODE), common.rules().index(RULE), :]
    return ruled.argmax(axis=0)


def lines(where: common.Layout) -> None:
    discs = two_discs.Discs.drawn()
    turns = section_turns(where)
    print(f"== {RULE}, dial {DIAL}, mode {MODE}: every spoke that writes the word ==")
    print(
        "word | place, sign of the row, quarter | what the spoke lies on in rings 1, 3, 4 | piece<item + piece<item | how"
    )
    print("\n==== A. every stretch at its own best turn ====")
    for s in where.units["tutorial"]:
        print_lines(where, discs, s, int(turns[s]))
    print(f"\n==== B. every stretch at the turn that writes qokeody ({QOKEODY_TURN}) ====")
    for s in where.units["tutorial"]:
        print_lines(where, discs, s, QOKEODY_TURN)


def print_lines(where: common.Layout, discs: two_discs.Discs, s: int, turn: int) -> None:
    stretch = where.text.stretches[s]
    if not any(line_of(token.locus) in SHOWN for token in stretch.tokens):
        return
    stood = discs.standing(turn, DIAL, **common.MODES[MODE])
    print(f"\n-- {stretch.name}: turn {turn} (dial on {stood.row[turn]} q{turn // 17 + 1}, {stood.degrees:.1f} deg) --")
    line = None
    for token in stretch.tokens:
        here = line_of(token.locus)
        if here not in SHOWN:
            continue
        if here != line:
            line = here
            print(f"  {line}")
        found = ways(stood, set(token.readings))
        tail = "has o" if is_class(token, "eody") else "no o" if is_class(token, "edy") else ""
        if not found:
            print(f"    {token.written:12} [-] {tail}")
        for way in found:
            print(f"    {token.written:12} {described(stood, way)} {tail}")


def line_of(locus: str) -> str:
    return ".".join(locus.split(".")[:2])


def is_class(token, ending: str) -> bool:
    return any(reading.endswith(ending) for reading in token.readings)


def state(where: common.Layout, draws: int) -> None:
    turns = section_turns(where)
    print(f"== does what the spoke lies on go with the o? {RULE}, dial {DIAL}, mode {MODE} ==")
    print(
        "the words on -edy / -eody that the turn of their stretch writes; a word counts once per (how, lies on ring) it is written with"
    )
    drawn = tally(two_discs.Discs.drawn(), where, turns)
    null: collections.Counter = collections.Counter()
    for draw in range(draws):
        discs = common.wheel("slip", draw)
        counts = common.counted_wheel(discs, where, DIAL)
        ruled = common.by_rule(counts)[common.ALL, :, list(common.MODES).index(MODE), common.rules().index(RULE), :]
        null += tally(discs, where, ruled.argmax(axis=0))
    for unit in where.units:
        print(f"\n-- {unit} --")
        print(
            f"{'ring':5} {'spoke':8} {'o kept (-eody)':>15} {'o out (-edy)':>13} | slip, mean of {draws}: o kept, o out"
        )
        for ring in RINGS:
            for lies in ("on item", "in a gap"):
                kept, out = drawn[(unit, ring, lies, KEPT)], drawn[(unit, ring, lies, OUT)]
                print(
                    f"r{ring:<4} {lies:8} {kept:15d} {out:13d} | {null[(unit, ring, lies, KEPT)] / draws:8.1f} {null[(unit, ring, lies, OUT)] / draws:8.1f}"
                )


def written_at_best(discs: two_discs.Discs, where: common.Layout, rule: common.Rule) -> tuple[np.ndarray, np.ndarray]:
    """Per stretch its best turn under a rule, and per word whether that turn writes it."""
    view, m = common.view_of(rule), list(common.MODES).index(MODE)
    best = np.full(len(where.text.stretches), -1)
    most = np.full(len(where.text.stretches), -1)
    written = np.zeros(len(where.text.tokens), dtype=bool)
    for turn in range(two_discs.PLACES):
        here = common.written_by_turn(discs, where.text, DIAL, turn)[m, view]
        counts = np.add.reduceat(here, where.starts, dtype=np.int32)
        for s in np.flatnonzero(counts > most):
            most[s], best[s] = counts[s], turn
            written[where.text.stretch_of == s] = here[where.text.stretch_of == s]
    return best, written


def excess(where: common.Layout, draws: int) -> None:
    rule = common.Rule(SHAPE, "o", two_discs.ALWAYS)
    turns, drawn = written_at_best(two_discs.Discs.drawn(), where, rule)
    nulls = {
        kind: [written_at_best(common.wheel(kind, draw), where, rule)[1] for draw in range(draws)]
        for kind in ("matched", "slip")
    }
    edy = where.masks[1]
    print(f"== {rule}, dial {DIAL}, mode {MODE}: tokens on -edy written by the best turn of their stretch ==")
    for unit, span in where.units.items():
        mine = np.isin(where.text.stretch_of, list(span)) & edy
        words = collections.Counter(token.written for token, here in zip(where.text.tokens, mine) if here)
        took = collections.Counter(int(turns[s]) for s in span)
        print(
            f"\n-- {unit}: {int(mine.sum())} tokens on -edy; turns the stretches take (turn x stretches): "
            + ", ".join(f"{turn}x{count}" for turn, count in took.most_common(8))
        )
        print(f"{'word':12} {'in text':>7} {'drawn':>6} | " + " | ".join(f"{kind} mean of {draws}" for kind in nulls))
        rows = []
        for word, count in words.most_common():
            which = np.array([here and token.written == word for token, here in zip(where.text.tokens, mine)])
            wrote = int(drawn[which].sum())
            means = [np.mean([found[which].sum() for found in nulls[kind]]) for kind in nulls]
            if wrote or max(means) >= 1:
                rows.append((word, count, wrote, means))
        for word, count, wrote, means in rows[:25]:
            print(f"{word:12} {count:7d} {wrote:6d} | " + " | ".join(f"{mean:8.1f}" for mean in means))
        total = [np.mean([found[mine].sum() for found in nulls[kind]]) for kind in nulls]
        print(
            f"{'all on -edy':12} {int(mine.sum()):7d} {int(drawn[mine].sum()):6d} | "
            + " | ".join(f"{mean:8.1f}" for mean in total)
        )


def tally(discs: two_discs.Discs, where: common.Layout, turns: np.ndarray) -> collections.Counter:
    """(unit, ring, lies, how) -> words on -edy / -eody written that way at the turn of their stretch."""
    out: collections.Counter = collections.Counter()
    for unit, span in where.units.items():
        for s in span:
            tokens = [
                token for token in where.text.stretches[s].tokens if is_class(token, "edy") or is_class(token, "eody")
            ]
            wanted = {reading for token in tokens for reading in token.readings}
            if not wanted:
                continue
            by_word = collections.defaultdict(set)
            for way in ways(discs.standing(int(turns[s]), DIAL, **common.MODES[MODE]), wanted):
                for ring, item in zip(RINGS, way.lies):
                    by_word[way.word].add((ring, "in a gap" if item == "-" else "on item", way.how))
            for token in tokens:
                for ring, lies, how in set().union(*(by_word.get(reading, set()) for reading in token.readings)):
                    out[(unit, ring, lies, how)] += 1
    return out


if __name__ == "__main__":
    main()
