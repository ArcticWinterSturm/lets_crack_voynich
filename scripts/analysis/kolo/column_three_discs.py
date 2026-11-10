"""
The column of f66r as the setting of the beak under three discs (zadani_mene_disku 9 Nov 2026, the next round of 19:52,
point 5, with Fable's refinement of 19:55; built of the components of zadani_sloupec_zobacek: the greedy reader, the
hold of a setting, both addenda and point 7, "the thread moves").

Question  Under a grouping of three discs (12|3|4 first: rings 1 and 2 are one disc, the row sits on the stock; then
          1|23|4 and 1|2|34), does the setting the column of f66r gives at the start of a line hold into the line?
          Only pointers whose two discs differ under the grouping (moves.Pointer.binds; under 12|3|4 pointer 1 drops,
          under 1|23|4 pointer 2).
Measures  strict: the bound discs stand (moves.hold under the grouping); variant, the thread moves (point 7): the pair
          may turn together between words and only the mutual angle binds (moves.hold_moving): (i) without the column,
          do the words of a line that take both discs share one mutual angle from its start (nulls: words shuffled in
          the line, words dealt across the page), with the share of words that bind it; (ii) with the column, the rank
          of the column's target among the targets of its level as in (a) (four_discs.column_test). Under 12|3|4 every
          pointer binds the stock (ring 1 and the row), so the variant is primary there and the strict measure runs
          under ties lazy only, beside it (under row every single letter of the row would have to come from one cell;
          Fable 19:55). Elsewhere the strict measure under both rules of ties, the variant beside it.
Null      The column's targets shuffled among the lines a pointer concerns, COLUMN_DRAWS draws (power: POWER_DRAWS).
Plants    In the word lengths of his lines with a target (box.sources.page('f66r')), under the grouping, cuts wlr,
          pieces per word as on f66r, 4 % slips, no filler; the scribe writes for the greedy reader under the grouping
          and the rule of ties (a word is kept only when the reader from the left returns its cuts; rejection).
          P-hold: the pointer on the cell of the line's first sign, the pair stands, every other disc drawn anew before
          every word. P-free: the pair drawn with no relation to the column. P-hold thread: the pair turns together by a
          drawn angle before every word (moves.moving_step). P-free thread: the same from a start with no relation.
Gates     (fixed before the run) strict: P-hold p < 0.01 from the left, the mirror the same way, the reader returns
          the planted cuts for >= 0.9 of the words, whole lines in P-free <= 0.7 (resolution); P-free p > 0.05 is
          printed as a check of the null. Variant: P-hold thread passes the variant and fails the strict measure
          (p >= 0.01), P-hold passes the variant too, whole lines in P-free thread under the variant <= 0.7.
Power     (point 5 as in (a)'s second addendum) the combinations that pass: POWER_SEEDS seeds of the plant, POWER_DRAWS
          draws; power = share of seeds that pass; a negative result on the manuscript is 'no' at >= 0.8, 'weak' at
          0.5-0.8, 'without power' below 0.5; positive only at p < 0.01 with the mirror the same way.

Manuscript `f66r`: his reading, every pointer, measure and rule under the grouping, (i) first, the verdicts by the
          plant's power (--verdict), the cracks with their reason (a sign off the wheel, no composition, A3), line by
          line where the column aims, how far it holds and what breaks it.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/column_three_discs.py plant --grouping '12|3|4' > results/2026-11-09_fewer_discs/plant_column_12_3_4_run.txt
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/column_three_discs.py power --grouping '12|3|4' --combo 5:lazy:moving > results/2026-11-09_fewer_discs/power_column_12_3_4_run.txt
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/column_three_discs.py f66r --grouping '12|3|4' --verdict 5:lazy:moving=0.9 > results/2026-11-09_fewer_discs/f66r_column_12_3_4_run.txt
"""

from __future__ import annotations

import time
import argparse
import resource
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from box.wheel import moves
from box.wheel import thread
from box.wheel import readers
from box.wheel import envelope
from analysis.kolo import four_discs as fd

PRIMARY = "12|3|4"
COLUMN_DRAWS = 1000
ANGLE_DRAWS = 200
POWER_SEEDS = 10
POWER_DRAWS = 10_000
SEED = 909
POWER_SEED = 3000
P_GATE = 0.01
FREE_P = 0.05
RESOLUTION = 0.7
READER_GATE = 0.9
STRICT, MOVING = "strict", "moving"
P_HOLD, P_FREE, P_HOLD_THREAD, P_FREE_THREAD = "P-hold", "P-free", "P-hold thread", "P-free thread"
PREDICTION = (
    "predictions (before the run): Opus 19:52: under 12|3|4 the plant passes for pointers 2, 3, 5 and 6 with resolution, "
    "on the manuscript p > 0.1. Fable 19:55: P-hold passes for the beaks of r3 and r4 at the row and the beaks at the marks "
    "of ring 1, with better resolution than in (a) (whole lines in P-free < 0.6); on the manuscript the strict measure "
    "under lazy p > 0.1, breaking by the third word; the variant (i) not above the null, (ii) p > 0.1; line 5 under "
    "r4 -> row gives s to 171 of quarter 4, a place beside y. Opus 19:55: agrees."
)


def main() -> None:
    args = parse_args()
    started = time.time()
    if args.command == "plant":
        plant(args)
    elif args.command == "power":
        power(args)
    else:
        manuscript(args)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"\n# time {time.time() - started:.0f} s (one process), peak memory {peak:.0f} MB")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    plant_parser = commands.add_parser("plant", help="the plants of every pointer under a grouping")
    plant_parser.add_argument("--grouping", default=PRIMARY, choices=thread.TWO_TURN_GROUPINGS)
    plant_parser.add_argument("--pointer", type=int, action="append", help="pointers 1-6 (repeatable; default every one that binds)")
    plant_parser.add_argument("--draws", type=int, default=COLUMN_DRAWS)
    plant_parser.add_argument("--seed", type=int, default=SEED)
    power_parser = commands.add_parser("power", help="the power of the combinations that passed: seeds of the plant")
    power_parser.add_argument("--grouping", default=PRIMARY, choices=thread.TWO_TURN_GROUPINGS)
    power_parser.add_argument("--combo", action="append", required=True, help="pointer:ties:measure, e.g. 5:lazy:moving (repeatable)")
    power_parser.add_argument("--first-seed", type=int, default=0)
    power_parser.add_argument("--seeds", type=int, default=POWER_SEEDS)
    power_parser.add_argument("--draws", type=int, default=POWER_DRAWS)
    page_parser = commands.add_parser("f66r", help="the manuscript: every pointer and measure under a grouping, line by line")
    page_parser.add_argument("--grouping", default=PRIMARY, choices=thread.TWO_TURN_GROUPINGS)
    page_parser.add_argument("--verdict", default="", help="pointer:ties:measure=power of the combinations whose plant gate passed, comma separated (e.g. 5:lazy:moving=0.9)")
    page_parser.add_argument("--draws", type=int, default=POWER_DRAWS)
    page_parser.add_argument("--seed", type=int, default=SEED)
    return parser.parse_args()


class Reader:
    """The greedy reader under a grouping with a cache: compositions of written words, only the cuts of drawn texts."""

    def __init__(self, grouping: str) -> None:
        self.grouping = grouping
        self.cache: dict[tuple[str, str, str], list[thread.Composition]] = {}
        self.cut_cache: dict[tuple[str, str], frozenset[tuple[str, ...]]] = {}

    def found(self, variants: tuple[envelope.Variant, ...], side: str, ties: str) -> list[thread.Composition]:
        return readers.greedy(variants, side, grouping=self.grouping, ties=ties)

    def of_text(self, text: str, side: str, ties: str) -> list[thread.Composition]:
        key = (text, side, ties)
        if key not in self.cache:
            if ties == readers.ROW_SINGLES:
                self.cache[key] = [c for c in self.of_text(text, side, readers.LAZY) if readers.singles_from_row(c)]
            else:
                self.cache[key] = self.found(envelope.decompose_spellings((text,), rings=thread.RINGS), side, ties)
        return self.cache[key]

    def splits(self, text: str, ties: str) -> frozenset[tuple[str, ...]]:
        key = (text, ties)
        if key not in self.cut_cache:
            found = self.found(envelope.decompose_spellings((text,), rings=thread.RINGS), thread.LEFT, ties)
            self.cut_cache[key] = frozenset(tuple(envelope.render(s.letters) for s in c.spots) for c in found)
        return self.cut_cache[key]

    def of_word(self, word: sources.Word, side: str, ties: str) -> list[thread.Composition]:
        key = (f"@{word.locus}:{word.written}", side, ties)
        if key not in self.cache:
            if ties == readers.ROW_SINGLES:
                self.cache[key] = [c for c in self.of_word(word, side, readers.LAZY) if readers.singles_from_row(c)]
            else:
                self.cache[key] = self.found(envelope.decompose(word).variants, side, ties)
        return self.cache[key]


def line_holds(compositions: list[list[thread.Composition]], pointer: moves.Pointer, grouping: str, measure: str) -> fd.LineHolds:
    """One line under one pointer and grouping: per target of the level its best copy's hold (strict or the thread moving)."""
    best, first = [], []
    for copies in fd.level(pointer)[1]:
        if measure == MOVING:
            found = [moves.hold_moving(compositions, pointer, moves.cell(ring, place), grouping) for ring, place in copies]
        else:
            found = [moves.hold(compositions, pointer, moves.cell(ring, place), grouping) for ring, place in copies]
        best.append(max(found, key=lambda h: h.words))
        first.append(any(h.bind is None or h.words > h.bind for h in found))
    return fd.LineHolds(len(compositions), best, np.array(first))


def measures_of(pointer: moves.Pointer, grouping: str) -> dict[str, tuple[str, ...]]:
    """Measure -> its rules of ties (fixed before the run): under 12|3|4 the strict measure under lazy only (Fable 19:55)."""
    out = {STRICT: (readers.LAZY,) if grouping == PRIMARY else readers.TIE_RULES}
    if pointer.beak is not None:
        out[MOVING] = readers.TIE_RULES
    return out


def common_angle(line_words: list[list[list[thread.Composition]]], pointer: moves.Pointer, grouping: str, draws: int, rng: np.random.Generator) -> dict:
    """
    (i) of the variant, no column (Fable 19:05): the share of words that bind the mutual angle (every composition takes
    both discs), and the mean share of a line the common angle holds from its start, against the words shuffled in
    their line and the words of the page dealt into lines of the same lengths (the same code).
    """
    b, e = pointer.discs_in(grouping)

    def held(lines: list[list[list[thread.Composition]]]) -> float:
        return float(np.mean([moves.hold_moving(words, pointer, None, grouping).words / len(words) for words in lines if words]))

    every = [boxes for words in line_words for boxes in (moves.bound_boxes(found, grouping) for found in words) if boxes]
    binding = float(np.mean([all(x[b] is not None and x[e] is not None for x in boxes) for boxes in every]))
    score = held(line_words)
    inside = np.array([held([[words[k] for k in rng.permutation(len(words))] for words in line_words]) for _ in range(draws)])
    pool = [found for words in line_words for found in words]
    edges = np.cumsum([0] + [len(words) for words in line_words])
    across = []
    for _ in range(draws):
        dealt = [pool[k] for k in rng.permutation(len(pool))]
        across.append(held([dealt[edges[i] : edges[i + 1]] for i in range(len(line_words))]))
    across = np.array(across)
    return {
        "binding": binding,
        "held": score,
        "inside": float(inside.mean()),
        "p_inside": float((1 + (inside >= score - 1e-12).sum()) / (1 + draws)),
        "across": float(across.mean()),
        "p_across": float((1 + (across >= score - 1e-12).sum()) / (1 + draws)),
    }


def angle_text(r: dict) -> str:
    return f"binding words {r['binding']:.2f}; the common mutual angle holds {r['held']:.3f} of a line, shuffled in the line {r['inside']:.3f} (p {r['p_inside']:.4f}), dealt across the page {r['across']:.3f} (p {r['p_across']:.4f})"


@dataclass
class Plant:
    lines: dict[int, list[str]]
    kept: set[str]
    tries: int
    accepted: int

    def returned(self) -> float:
        words = [w for ws in self.lines.values() for w in ws]
        return sum(w in self.kept for w in words) / len(words)

    def said(self) -> str:
        words = sum(len(w) for w in self.lines.values())
        note = " !! under 10 %: the reader fails, not the wheel" if self.accepted < 0.1 * self.tries else ""
        return f"{words} words; the reader kept {self.accepted} of {self.tries} drawn words ({self.accepted / max(1, self.tries):.2f}), returns the planted cuts for {self.returned():.2f} of the written words (slips included){note}"


def write_plant(pointer: moves.Pointer, grouping: str, ties: str, mode: str, lines: list[list[sources.Word]], targets: dict[int, tuple[int, ...]], concerned: list[int], rng: np.random.Generator, reader: Reader) -> Plant:
    """The lines of one plant (P_HOLD, P_FREE, P_HOLD_THREAD, P_FREE_THREAD) under a grouping, the scribe writing for the reader."""
    cells = fd.level(pointer)[1]
    plant = Plant({}, set(), 0, 0)

    def accept(text: str, chosen: tuple) -> bool:
        plant.tries += 1
        ok = reader.splits(text, ties) == {tuple(envelope.render(spot.letters) for spot in chosen)}
        if ties == readers.ROW_SINGLES:
            ok = ok and all((len(s.letters) == 1) == (s.ring == 2) for s in chosen)
        plant.accepted += ok
        if ok:
            plant.kept.add(text)
        return ok

    progress = report.Progress(report.job_name(), total=len(concerned), part="column_plant", unit="line")
    for line in concerned:
        if mode in (P_FREE, P_FREE_THREAD):
            target = None
        else:
            ring, place = cells[targets[line][0]][int(rng.integers(len(cells[targets[line][0]])))]
            target = moves.cell(ring, place)
        start = moves.pinned_start(rng, pointer, target, grouping=grouping)
        step = moves.moving_step(pointer, rng, grouping=grouping) if mode in (P_HOLD_THREAD, P_FREE_THREAD) else moves.held_step(pointer, grouping=grouping)
        plant.lines[line], _ = moves.plant_line(rng, [len(w.written) for w in lines[line - 1]], grouping, step, start, accept=accept)
        progress.advance()
    progress.finish()
    return plant


def tests_of(plant: Plant, pointer: moves.Pointer, grouping: str, ties: str, measure: str, targets: dict, concerned: list[int], draws: int, rng: np.random.Generator, reader: Reader) -> dict[str, dict]:
    out = {}
    for side in readers.GREEDY_SIDES:
        table = {line: line_holds([reader.of_text(w, side, ties) for w in plant.lines[line]], pointer, grouping, measure) for line in concerned}
        out[side] = fd.column_test(table, targets, draws, rng)
    return out


def passes(r: dict[str, dict]) -> bool:
    return r[thread.LEFT]["p"] < P_GATE and r[thread.RIGHT]["score"] < r[thread.RIGHT]["null"]


def plant(args: argparse.Namespace) -> None:
    grouping = args.grouping
    lines = fd.his_lines()
    signs = fd.column_signs()
    pointers = [p for k, p in enumerate(moves.POINTERS, 1) if p.binds(grouping) and (not args.pointer or k in args.pointer)]
    names = moves.disc_names(grouping)
    print(f"# the column of f66r under three discs (zadani_mene_disku 9 Nov 19:52, point 5; Fable 19:55): grouping {grouping} (discs {', '.join(names)}), pointers {', '.join(f'{moves.POINTERS.index(p) + 1} {p.name}' for p in pointers)}")
    print(f"# plants in the word lengths of his lines with a target ({lines[0][0].source.name}, box.sources.page), cuts wlr, pieces per word {moves.PLANT_PIECES}, slips {moves.SLIP}, no filler; the greedy reader under {grouping}; seed {args.seed}, {args.draws} draws of the null, {ANGLE_DRAWS} for (i)")
    print(f"# measures per pointer (fixed before the run): {'; '.join(f'{k} {p.name}: ' + ', '.join(f'{m} {'/'.join(r)}' for m, r in measures_of(p, grouping).items()) for k, p in enumerate(moves.POINTERS, 1) if p in pointers)}")
    print(f"# gates (fixed before the run): strict: {P_HOLD} p < {P_GATE} from the left, mirror the same way, reader >= {READER_GATE}, whole lines in {P_FREE} <= {RESOLUTION}; {P_FREE} p > {FREE_P} as a check of the null.")
    print(f"#   variant: {P_HOLD_THREAD} passes the variant and fails the strict measure, {P_HOLD} passes the variant, whole lines in {P_FREE_THREAD} under the variant <= {RESOLUTION}, reader >= {READER_GATE}.")
    print(f"# {PREDICTION}")
    print("# columns: score = mean rank share of the column among the targets of its level (0 best), null = its mean under the shuffle, p one-sided; column/best = mean words held by the column / the best target; reach = targets holding as long; whole = share of (line, target) holding the whole line; first = lines whose column setting writes the first binding word / any target")
    verdicts = []
    for pointer in pointers:
        k = moves.POINTERS.index(pointer) + 1
        targets = fd.column_targets(pointer, signs, len(lines), union=False)
        concerned = [line for line, own in targets.items() if own]
        chosen = measures_of(pointer, grouping)
        modes = (P_HOLD, P_FREE, P_HOLD_THREAD, P_FREE_THREAD) if pointer.beak is not None else (P_HOLD, P_FREE)
        for t, ties in enumerate(readers.TIE_RULES):
            here = [m for m, rules in chosen.items() if ties in rules]
            if not here:
                continue
            reader = Reader(grouping)
            print(f"\n## {k} {pointer.name} under {grouping}, ties {ties}: {len(concerned)} lines with a target; measures {', '.join(here)}")
            print(fd.HEADER)
            results: dict[tuple[str, str], dict] = {}
            read: dict[str, float] = {}
            for m, mode in enumerate(modes):
                if mode in (P_FREE,) and STRICT not in here:
                    continue
                started = time.time()
                rng = np.random.default_rng([args.seed, k, t, m])
                planted = write_plant(pointer, grouping, ties, mode, lines, targets, concerned, rng, reader)
                read[mode] = planted.returned()
                for measure in here:
                    if mode == P_FREE and measure == MOVING or mode == P_FREE_THREAD and measure == STRICT:
                        continue
                    results[mode, measure] = tests_of(planted, pointer, grouping, ties, measure, targets, concerned, args.draws, rng, reader)
                    for side in readers.GREEDY_SIDES:
                        print(fd.test_row(pointer, ties, side, results[mode, measure][side], f"  [{mode}; {measure}]"))
                if MOVING in here and mode != P_FREE:
                    found = common_angle([[reader.of_text(w, thread.LEFT, ties) for w in planted.lines[line]] for line in concerned], pointer, grouping, ANGLE_DRAWS, rng)
                    print(f"   (i) [{mode}] {angle_text(found)}")
                print(f"   [{mode}] {planted.said()}; {time.time() - started:.0f} s", flush=True)
            for measure in here:
                verdict = gate(results, read, measure)
                verdicts.append((f"{k}:{ties}:{measure}", verdict))
                print(f"   gate {k}:{ties}:{measure}: {verdict}")
    print(f"\n## gates under {grouping}: " + "; ".join(f"{name} {verdict}" for name, verdict in verdicts))


def gate(results: dict, read: dict, measure: str) -> str:
    """The gate of one pointer, rule and measure (fixed before the run), as words."""
    if measure == STRICT:
        held, free = results[P_HOLD, STRICT], results[P_FREE, STRICT]
        why = [
            f"P-hold {'passes' if passes(held) else 'fails'} (p {held[thread.LEFT]['p']:.4f})",
            f"reader {read[P_HOLD]:.2f}",
            f"whole in P-free {free[thread.LEFT]['whole']:.2f}",
            f"P-free p {free[thread.LEFT]['p']:.4f}",
        ]
        ok = passes(held) and read[P_HOLD] >= READER_GATE and free[thread.LEFT]["whole"] <= RESOLUTION
        return ("PASSES" if ok else "fails") + " (" + ", ".join(why) + ")" + ("" if free[thread.LEFT]["p"] > FREE_P else " !! P-free p <= 0.05")
    thread_held, stood = results[P_HOLD_THREAD, MOVING], results[P_HOLD, MOVING]
    strict = results.get((P_HOLD_THREAD, STRICT))
    free = results[P_FREE_THREAD, MOVING]
    strict_fails = strict is None or strict[thread.LEFT]["p"] >= P_GATE
    why = [
        f"P-hold thread {'passes' if passes(thread_held) else 'fails'} (p {thread_held[thread.LEFT]['p']:.4f})",
        "strict on it " + ("not run" if strict is None else f"p {strict[thread.LEFT]['p']:.4f}"),
        f"P-hold under the variant {'passes' if passes(stood) else 'fails'}",
        f"reader {read[P_HOLD_THREAD]:.2f}",
        f"whole in P-free thread {free[thread.LEFT]['whole']:.2f}",
        f"P-free thread p {free[thread.LEFT]['p']:.4f}",
    ]
    ok = passes(thread_held) and strict_fails and passes(stood) and read[P_HOLD_THREAD] >= READER_GATE and free[thread.LEFT]["whole"] <= RESOLUTION
    return ("PASSES" if ok else "fails") + " (" + ", ".join(why) + ")"


def power(args: argparse.Namespace) -> None:
    grouping = args.grouping
    lines = fd.his_lines()
    signs = fd.column_signs()
    seeds = range(args.first_seed, args.first_seed + args.seeds)
    print(f"# power of the plant under {grouping} (point 5; the mapping of (a)'s second addendum): {', '.join(args.combo)}; seeds {POWER_SEED + seeds.start}..{POWER_SEED + seeds.stop - 1}, {args.draws} draws of the null each; word lengths of his lines ({lines[0][0].source.name})")
    print("# fixed before the run: a seed passes at p < 0.01 from the left with the mirror the same way; strict on P-hold, the variant on P-hold thread; power = share of seeds that pass; a negative result on the manuscript is 'no' at >= 0.8, 'weak' at 0.5-0.8, 'without power' below 0.5")
    for combo in args.combo:
        number, ties, measure = combo.split(":")
        pointer = moves.POINTERS[int(number) - 1]
        targets = fd.column_targets(pointer, signs, len(lines), union=False)
        concerned = [line for line, own in targets.items() if own]
        mode = P_HOLD_THREAD if measure == MOVING else P_HOLD
        print(f"\n## {combo} {pointer.name} under {grouping}, ties {ties}, {mode}: {len(concerned)} lines with a target")
        print(fd.HEADER)
        found = []
        for seed in seeds:
            started = time.time()
            reader = Reader(grouping)
            rng = np.random.default_rng(POWER_SEED + seed)
            planted = write_plant(pointer, grouping, ties, mode, lines, targets, concerned, rng, reader)
            r = tests_of(planted, pointer, grouping, ties, measure, targets, concerned, args.draws, rng, reader)
            for side in readers.GREEDY_SIDES:
                print(fd.test_row(pointer, ties, side, r[side], f"  [seed {POWER_SEED + seed}]"))
            found.append((r[thread.LEFT]["p"], passes(r)))
            print(f"   [seed {POWER_SEED + seed}] {planted.said()}; {'passes' if passes(r) else 'fails'}; {time.time() - started:.0f} s", flush=True)
        print(f"   power {combo}: {np.mean([ok for _, ok in found]):.2f} of {len(found)} seeds pass, median p from the left {np.median([p for p, _ in found]):.4f}")


def power_word(power: float) -> str:
    return "no" if power >= 0.8 else "weak" if power >= 0.5 else "without power"


def verdict_of(r: dict[str, dict], power: float | None) -> str:
    """The verdict of one combination on the manuscript (fixed before the run), or why there is none."""
    if power is None:
        return "no verdict (the plant gate failed)"
    left, right = r[thread.LEFT], r[thread.RIGHT]
    if left["whole"] > RESOLUTION:
        return "no verdict (no resolution here, whole > 0.7)"
    if left["p"] < P_GATE and right["score"] < right["null"]:
        return "YES (p < 0.01, the mirror the same way)"
    return f"{power_word(power)} (power {power:.1f})"


def crack_reason(word: sources.Word, grouping: str, ties: str, reader: Reader) -> str:
    variants = envelope.decompose(word).variants
    off = envelope.off_wheel(variants)
    if off:
        return f"a sign off the wheel: {' '.join(off)}"
    if not reader.of_word(word, thread.LEFT, readers.LAZY):
        return f"no composition from one position under {grouping}"
    return "A3: no tie takes its single letters from the row" if ties == readers.ROW_SINGLES else "?"


def manuscript(args: argparse.Namespace) -> None:
    grouping = args.grouping
    lines = fd.his_lines()
    signs = fd.column_signs()
    reader = Reader(grouping)
    rng = np.random.default_rng(args.seed)
    given = {}
    for item in filter(None, args.verdict.split(",")):
        combo, value = item.split("=")
        given[combo] = float(value)
    pointers = [p for p in moves.POINTERS if p.binds(grouping)]
    print(f"# the column of f66r under {grouping} (zadani_mene_disku 9 Nov 19:52, point 5; Fable 19:55), his reading through box.sources.page('f66r') ({lines[0][0].source.name}), {len(lines)} lines; words with a sign off the wheel (a bench gallows) are cracks and bind nothing; {args.draws} draws of the null")
    print(f"# {PREDICTION}")
    print("# fixed before the run (as (a)): targets are cells; c = e (line 21), @169; = 169v (9), @172; = 172 (22), @195; = 172 (25); sh (4, 13), air (11) not on the row; lines 28, 30 no sign; two signs (18, 24, 26, 29): the first by order")
    print(f"# verdicts: positive only at p < 0.01 from the left with the mirror the same way and whole <= 0.7 here; a negative is 'no' / 'weak' / 'without power' by the power of the plant (>= 0.8 / 0.5-0.8 / < 0.5); combinations whose gate passed, with their power: {', '.join(f'{k}={v:.1f}' for k, v in given.items()) or 'none given'}")
    for ties in readers.TIE_RULES:
        cracks = [f"{k + 1}:{w.written} ({crack_reason(w, grouping, ties, reader)})" for k, line in enumerate(lines) for w in line if not reader.of_word(w, thread.LEFT, ties)]
        print(f"# cracks from the left under {grouping}, ties {ties} ({len(cracks)}): {', '.join(cracks)}")
    tables, angles = {}, []
    progress = report.Progress(report.job_name(), total=len(pointers), part="column", unit="pointer")
    for pointer in pointers:
        for measure, rules in measures_of(pointer, grouping).items():
            for ties in rules:
                for side in readers.GREEDY_SIDES:
                    tables[pointer.name, ties, measure, side] = {k + 1: line_holds([reader.of_word(w, side, ties) for w in line], pointer, grouping, measure) for k, line in enumerate(lines)}
                if measure == MOVING:
                    angles.append((pointer, ties, common_angle([[reader.of_word(w, thread.LEFT, ties) for w in line] for line in lines], pointer, grouping, ANGLE_DRAWS, rng)))
        progress.advance()
    progress.finish()
    print(f"\n## (i) the variant without the column, first (Fable 19:05): when (i) is not above the dealt null, (ii) is not interpreted; the shuffle within the line has no power by construction (a common intersection does not depend on the order)")
    for pointer, ties, found in angles:
        print(f"   {moves.POINTERS.index(pointer) + 1} {pointer.name:16s} {ties:4s} {angle_text(found)}")
    print(f"\n## (ii) and the strict measure: the column against its shuffle")
    print(fd.HEADER + "  verdict")
    for pointer in pointers:
        k = moves.POINTERS.index(pointer) + 1
        targets = fd.column_targets(pointer, signs, len(lines), union=False)
        for measure, rules in measures_of(pointer, grouping).items():
            for ties in rules:
                combo = f"{k}:{ties}:{measure}"
                r = {side: fd.column_test(tables[pointer.name, ties, measure, side], targets, args.draws, rng) for side in readers.GREEDY_SIDES}
                for side in readers.GREEDY_SIDES:
                    print(fd.test_row(pointer, ties, side, r[side], f"  [{measure}]") + (f"  {combo}: {verdict_of(r, given.get(combo))}" if side == thread.LEFT else ""))
    print("\n## line by line (greedy from the left): where the column aims, how many words the setting holds and what breaks it, the longest target beside it")
    for number, line in enumerate(lines, 1):
        own_signs = signs.get(number, [])
        print(f"\nline {number:2d} [{line[0].locus}] sign {'+'.join(own_signs) or '-'}: {' '.join(w.written for w in line)}")
        for pointer in pointers:
            for measure, rules in measures_of(pointer, grouping).items():
                for ties in rules:
                    holds = tables[pointer.name, ties, measure, thread.LEFT][number]
                    best = int(holds.held.argmax())
                    longest = f"longest {fd.target_name(pointer, best).split(' (')[0]} {holds.held[best]}"
                    own = [t for t in (fd.sign_target(pointer, s) for s in own_signs[:1]) if t is not None]
                    head = f"   {pointer.name:16s} {ties:4s} {measure:6s}"
                    if not own:
                        print(f"{head} no target; {longest}")
                        continue
                    got = holds.best[own[0]]
                    print(f"{head} aims {fd.target_name(pointer, own[0])}; holds {got.words}/{len(line)}{breaking(line, got, reader, ties)}; {longest}")


def breaking(line: list[sources.Word], held: moves.Hold, reader: Reader, ties: str) -> str:
    if held.breaker is None:
        return " (the whole line)"
    word = line[held.breaker]
    kept = reader.of_word(word, thread.LEFT, ties)
    more = f" (+{len(kept) - 1} ties)" if len(kept) > 1 else ""
    return f", breaks at {word.written} = {fd.described(word, kept[0])}{more}: {held.disc} {held.places:.1f} places of the row"


if __name__ == "__main__":
    main()
