"""
Can the wheel device be broken from its own output? (RemoteFox, 6 Oct 2026)

The plan is to turn the device round: take the manuscript, undo the device, and see relations between words
come back. Before that the breaker has to break a device whose answer is known. Here the wheel device with
step 2 (wheel_device_step2.py) writes Latin, and the breaker gets the written lines only.

What the breaker knows: what is seen on the page (the first glyph of a line, the last glyph of every word),
how the start of a word comes off (word_parts.split) and how the state turns the wheel (the place of the
glyph in the row of f57v; the quarter of the page, or not). What it does not know: where the words stand on
the wheel, which is the key.

How it works. A word without its start (a rest) standing at place p of the wheel, written under a turn s,
is the unit p - s. For every rest the breaker has the turns it was written under; it puts the rests on the
wheel one by one, each at the free place where the units of the text so far come out most unevenly (the
likelihood of the model: the sum of n log n over the units), and goes round again until nothing moves. Only
rests written at least LEAST times are placed. The order of words is never used in the search; it is measured
afterwards, on the units read with the wheel found, as the information of neighbouring units over the same
units paired at random (lines.excess_information, millibits). Next to the entropy the breaker reaches stands
the entropy the same text has when read with the true wheel, and that of the plain units themselves: if the
breaker reaches less than the true wheel gives, the fault is in what it maximises, not in the search.

Controls: the same text with the rests dealt anew among the places of the text (the breaker must find no
order there), and a breaker with a wrong rule of turning (the row read backwards).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_device_solver.py > wheel_device_solver_run.txt
"""

from __future__ import annotations

import math
import numpy
import lines
import random
import corpus
import metrics
import wheel_device_trial as trial
import wheel_device_step2 as device
from collections import Counter
from dataclasses import dataclass

SIZE = 12000
LEAST = 4
SWEEPS = 12
SPAN = len(trial.ROW) * trial.QUARTERS

Word = tuple[str, ...]
Seen = list[list[tuple[Word, int]]]


@dataclass(frozen=True)
class Case:
    name: str
    language: str
    variant: device.Variant
    quarters: bool = True
    row: tuple[str, ...] = trial.ROW


FULL = device.Variant("syllable, step 2 dealt", "syllable", "full", "dealt")
SMALL = device.Variant("syllable, small turns, dealt", "syllable", "small", "dealt")
WORDS = device.Variant("word, step 2 dealt", "word", "full", "dealt")
CASES = (
    Case("syllable, full turns", "latin", FULL),
    Case("syllable, full turns, the quarter of the page not known", "latin", FULL, quarters=False),
    Case("syllable, full turns, the row read backwards (wrong rule)", "latin", FULL, row=trial.ROW[::-1]),
    Case("syllable, small turns", "latin", SMALL),
    Case("word, full turns", "latin", WORDS),
    Case("syllable, full turns", "italian", FULL),
)


def main() -> None:
    text = corpus.paragraphs(metrics.LAYERS["written"], language="B")
    words = [word for paragraph in text for line in paragraph for word in line]
    ring = [rest for rest, _ in Counter(device.rest_of(word) for word in words if device.rest_of(word)).most_common()]
    elsewhere = Counter(device.rest_of(word) for paragraph in corpus.paragraphs(metrics.LAYERS["written"]) for line in paragraph for word in line if device.rest_of(word))
    ring += [rest for rest, _ in elsewhere.most_common() if rest not in set(ring)]
    table = device.start_table(text)

    for case in CASES:
        units = trial.units_of(trial.PLAIN[case.language].read_text().split(), case.variant.unit)[:SIZE]
        written, _ = device.write(units, case.variant, ring, table)
        rank = {unit: place for place, (unit, _) in enumerate(Counter(units).most_common())}
        truth = [[rank[unit] for unit in units[start : start + trial.LINE]] for start in range(0, len(units), trial.LINE)]
        seen = observed(written, case)
        print(f"\n##### {case.language}: {case.name}")
        print(f"  {len(units)} units, {len(rank)} different; {len({rest for line in seen for rest, _ in line})} different rests")
        print(f"  order of the plain units {order(truth):7.1f} mbit, of the written words {order(written):7.1f}, of the rests {order([[rest for rest, _ in line] for line in seen]):7.1f}")
        report("the breaker", seen, truth, {rest: cell for cell, rest in enumerate(ring)})
        report("control: rests dealt anew", dealt_anew(seen), truth, None)


def observed(written: list[list[Word]], case: Case) -> Seen:
    """
    What the breaker reads off the page: for every word its rest and the turn of the wheel it was written under.
    """
    quarter_turn, turns = device.TURNS[case.variant.turning]
    seen: Seen = []
    for number, line in enumerate(written):
        quarter = (number // trial.PAGE) % trial.QUARTERS if case.quarters else 0
        inner = case.row.index(line[0][0])
        row: list[tuple[Word, int]] = []
        for place, word in enumerate(line):
            rest = device.rest_of(word[1:] if place == 0 else word)
            row.append((rest, quarter * quarter_turn + inner % turns))
            if word[-1] in case.row:
                inner = case.row.index(word[-1])
        seen.append(row)
    return seen


def dealt_anew(seen: Seen) -> Seen:
    rng = random.Random(1)
    rests = [rest for line in seen for rest, _ in line]
    rng.shuffle(rests)
    dealt = iter(rests)
    return [[(next(dealt), turn) for _, turn in line] for line in seen]


def report(name: str, seen: Seen, truth: list[list[int]], wheel: dict[Word, int] | None) -> None:
    places, entropy = solve(seen)
    read = [[places[rest] - turn if rest in places else ("?", rest) for rest, turn in line] for line in seen]
    pairs = [(found - true, found) for found_line, true_line in zip(read, truth) for found, true in zip(found_line, true_line) if isinstance(found, int)]
    covered = len(pairs) / sum(len(line) for line in seen)
    shift, right = Counter(difference for difference, _ in pairs).most_common(1)[0]
    true = Counter(true for found_line, true_line in zip(read, truth) for found, true in zip(found_line, true_line) if isinstance(found, int))
    turns = Counter((rest, turn) for line in seen for rest, turn in line if rest in places)
    per_rest = sorted(Counter(rest for rest, _ in turns).values())
    once = sum(1 for times in turns.values() if times == 1) / len(turns)
    by_wheel = entropy_of(Counter(wheel[rest] - turn for line in seen for rest, turn in line if rest in places and rest in wheel)) if wheel else float("nan")
    print(f"  {name}: {len(places)} rests placed, {covered:.0%} of the text; entropy of the units read {entropy:.3f} bits, read with the true wheel {by_wheel:.3f}, of the plain units themselves {entropy_of(true):.3f}; read as the plain unit {right / len(pairs):.0%} of the placed; order of the units read {order(read):7.1f} mbit; turns per rest (median) {per_rest[len(per_rest) // 2]}, pairs of rest and turn seen once {once:.0%}")


def solve(seen: Seen) -> tuple[dict[Word, int], float]:
    """
    The places of the rests on the wheel that make the units of the text most uneven, and the entropy of the
    units read with them.
    """
    turns_of: dict[Word, Counter] = {}
    for line in seen:
        for rest, turn in line:
            turns_of.setdefault(rest, Counter())[turn] += 1
    rests = [rest for rest, turns in sorted(turns_of.items(), key=lambda item: -sum(item[1].values())) if sum(turns.values()) >= LEAST]
    slots = len(rests) + 2 * SPAN
    counts = numpy.zeros(slots + SPAN + 1)
    free = numpy.ones(slots, dtype=bool)
    places: dict[Word, int] = {}

    for sweep in range(SWEEPS):
        moved = 0
        for rest in rests:
            turns = turns_of[rest]
            if rest in places:
                free[places[rest]] = True
                for turn, times in turns.items():
                    counts[places[rest] - turn + SPAN] -= times

            gain = numpy.zeros(slots)
            for turn, times in turns.items():
                under = counts[SPAN - turn : SPAN - turn + slots]
                gain += n_log_n(under + times) - n_log_n(under)
            gain[~free] = -numpy.inf
            best = SPAN if not places else int(numpy.argmax(gain))
            moved += places.get(rest) != best
            places[rest] = best
            free[best] = False
            for turn, times in turns.items():
                counts[best - turn + SPAN] += times

        if not moved:
            break

    total = counts.sum()
    entropy = math.log2(total) - float(n_log_n(counts).sum()) / total / math.log(2)
    return places, entropy


def entropy_of(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(times / total * math.log2(times / total) for times in counts.values())


def n_log_n(values: numpy.ndarray) -> numpy.ndarray:
    return values * numpy.log(numpy.maximum(values, 1))


def order(lines_of_units: list[list]) -> float:
    pairs = [pair for line in lines_of_units for pair in zip(line, line[1:])]
    return lines.excess_information(pairs, random.Random(1))


if __name__ == "__main__":
    main()
