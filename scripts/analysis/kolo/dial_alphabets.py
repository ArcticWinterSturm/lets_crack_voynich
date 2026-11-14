"""
Is there, in the family of two turning discs, a cipher its reader can read: a piece of its own for every letter while
the dials keep to their quarters?

dial_plant.py (14 Nov 2026) wrote texts with procedures of dial_sweep.py: with a letter on any of the four copies of
its sign no true procedure is read in one way; with the quarter of a dial as a state the reader knows it can be, and
then up to half of the letters copy no piece. RemoteFox 22 Oct 2026: five scribes wrote and read the book; 2 Nov 2026:
"pokud je pod tím mezera, můžeme to celé zahodit". So a cipher of this family needs, in the quarters it works in,
every letter to copy a piece and no two letters the same piece. That is a condition on the wheel alone, no text.

Measure   for a part of a disc and a pair of dials (dial_sieve.parts_of, dial_pairs), the dials on the middles of the
          signs: at every standing of the other disc within one quarter, of the 17 letters of the disc in one quarter,
          the share that copy a piece (`written`) and the share that copy a piece no other letter copies there
          (`own`), per pair of quarters. The two discs do not touch in this, so the whole shape of dial_sweep.py
          (20 pairs of dials, 320 parts of ring 3, 328 of ring 4) is the pairs of parts: a procedure is given its best
          pair of quarters, where the lesser `own` of its two discs is greatest.
Null      `--marks-draw N`: every special sign as a mark at a drawn angle (dial_sieve.move_marks): what a wheel with
          these inscriptions and marks anywhere gives.
Control   tests/analysis/test_dial_alphabets.py; nothing planted, the count is of the wheel.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_alphabets.py run > results/<dir>/dial_alphabets_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_alphabets.py run --marks-draw 1 > results/<dir>/dial_alphabets_marks1_run.txt
"""

from __future__ import annotations

import sys
import json
import argparse
from pathlib import Path

import numpy as np

from box.wheel import knife
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo.line_ways import SEED
from analysis.kolo import dial_sweep as sweep

STEPS = (1.0, 0.95, 0.9, 0.8, 0.7, 0.5)
SHOWN = 6
FALLBACK = "fallback"
JOINS = (FALLBACK, "both")
BASE = 1_000_000
EDGE = 1e-9
Dials = tuple[knife.Marker, knife.Marker]


def main() -> None:
    args = parse_args()
    if args.command == "whole":
        print(describe_whole(Path(args.file)))
        return

    if args.marks_draw:
        ds.move_marks(streams.rng(SEED, "dial_alphabets", "marks", args.marks_draw))
    print(f"the dials on the {args.on} of a sign; the marks {'as drawn on the wheel' if not args.marks_draw else f'at drawn angles, draw {args.marks_draw}'}")
    if args.command == "pairs":
        print(describe_pairs(args.on, args.join, args.out))
        return

    found = {dials: {ring: [shares(part, dials, ring, args.on) for part in ds.parts_of(ring)] for ring in ds.DISCS} for dials in ds.dial_pairs()}
    print(describe_discs(found))
    print(describe_procedures(found))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="per part of a disc and per procedure the letters with a piece of their own while the dials keep to their quarters")
    pairs = commands.add_parser(
        "pairs", help="two parts a disc: the second is copied when the first copies nothing (or both are copied); the letters with an output of their own"
    )
    pairs.add_argument("--join", choices=JOINS, default=FALLBACK)
    pairs.add_argument("--out", default="", help="keep here (json) the pairs that give every letter an output of its own")
    whole = commands.add_parser("whole", help="the pairs kept by `pairs --out`: of what kind they are and the procedures they make")
    whole.add_argument("file")
    for command in (run, pairs):
        command.add_argument("--on", choices=(ds.MIDDLE, ds.SIGN), default=ds.MIDDLE)
        command.add_argument("--marks-draw", type=int, default=0, help="the null: the marks at drawn angles, this draw")
    return parser.parse_args()


def describe_pairs(lies_on: str, join: str, out: str) -> str:
    """
    Two parts a disc (RemoteFox 8 Nov 2026: "pokud je tady v tomhle kruhu u zobacku neco, tak ... pokud ne, tak ..."):
    per ordered pair of parts and pair of dials, the greatest share over the pairs of quarters of letters whose output
    no other letter has at the same standing of the other disc. `fallback`: the piece of the first part, and where
    it copies nothing the piece of the second; `both`: the two pieces one after the other, where both are copied.
    """
    lines = [f"two parts a disc, joined as `{join}`; the letters with an output of their own in the best pair of quarters"]
    whole: list[tuple[int, int, int, int, list[int]]] = []
    for ring in ds.DISCS:
        names: dict[knife.Letters, int] = {}
        counts = dict.fromkeys(STEPS, 0)
        alone = dict.fromkeys(STEPS, 0)
        total = 0
        best: list[tuple[float, int, int, int]] = []
        for at, dials in enumerate(ds.dial_pairs()):
            tables = numbered(ring, dials, lies_on, names)
            for first in range(len(tables)):
                by_quarters = own_by_quarters(tables[first], tables, join)
                got = by_quarters.max(axis=1)
                whole += [
                    (ring, at, first, int(second), np.flatnonzero(by_quarters[second] >= 1 - EDGE).tolist()) for second in np.flatnonzero(got >= 1 - EDGE)
                ]
                total += len(got)
                for step in STEPS:
                    counts[step] += int((got >= step - EDGE).sum())
                    alone[step] += int(got[first] >= step - EDGE)
                best.append((float(got.max()), at, first, int(got.argmax())))
        lines.append(
            f"\nring {ring}: {total} ordered pairs of parts and dials; a part by itself for comparison ({total // len(ds.parts_of(ring))} parts and dials)"
        )
        lines.append("  pairs:  " + ", ".join(f"at least {step:.2f}: {counts[step]}" for step in STEPS))
        lines.append("  alone:  " + ", ".join(f"at least {step:.2f}: {alone[step]}" for step in STEPS))
        for share, at, first, second in sorted(best, reverse=True)[:SHOWN]:
            dials = ds.dial_pairs()[at]
            parts = ds.parts_of(ring)
            lines.append(f"  {share:.3f}  dials {dials[0].describe()} and {dials[1].describe()}: {parts[first].describe()}; then {parts[second].describe()}")
    if out:
        Path(out).write_text(json.dumps({"join": join, "on": lies_on, "whole": whole}, separators=(",", ":")))
        lines.append(
            f"\n{len(whole)} pairs with every letter an output of its own kept in {out}: ring, pair of dials, first part, second part, the pairs of quarters (4 x quarter of ring 3's dial + quarter of ring 4's)"
        )
    return "\n".join(lines)


def describe_whole(path: Path) -> str:
    """
    The pairs of parts that give every letter an output of its own (kept by `pairs --out`): how many have a part
    cut between the two turning discs (the only parts whose piece depends on both discs; the others are a fixed
    table from letter to piece), and the procedures they make: a pair for each disc under the same dials, whole in
    the same pair of quarters.
    """
    whole = json.loads(path.read_bytes())["whole"]
    turning = set(ds.DISCS)
    kinds: dict[tuple[int, bool], int] = {}
    together: dict[tuple[int, int], dict[int, int]] = {}
    for ring, dials, first, second, quarters in whole:
        parts = ds.parts_of(ring)
        between = any({part.blade.marker.ring, part.blade.ring} == turning for part in (parts[first], parts[second]))
        kinds[ring, between] = kinds.get((ring, between), 0) + 1
        for quarter in quarters:
            together.setdefault((dials, quarter), dict.fromkeys(ds.DISCS, 0))[ring] += 1
    lines = [f"{len(whole)} pairs of parts with every letter an output of its own"]
    for ring in ds.DISCS:
        lines.append(f"  ring {ring}: {kinds.get((ring, False), 0)} with no part cut between the two turning discs, {kinds.get((ring, True), 0)} with one")
        cut_between = sum({part.blade.marker.ring, part.blade.ring} == turning for part in ds.parts_of(ring))
        lines.append(f"    of the {len(ds.parts_of(ring))} parts of ring {ring}, {cut_between} are cut between the two turning discs")
    both = {key: counts for key, counts in together.items() if all(counts.values())}
    lines.append(
        f"  dials and pairs of quarters where each disc has one: {len(both)}; procedures (a pair for each disc): {sum(counts[3] * counts[4] for counts in both.values())}"
    )
    return "\n".join(lines)


def numbered(ring: int, dials: Dials, lies_on: str, names: dict[knife.Letters, int]) -> np.ndarray:
    """[part of the disc][pair of quarters and standing of the other disc in its quarter][letter of the disc]: the number of the piece the part copies there, 0 where it copies none; a piece has one number over all the parts (`names`)."""
    parts = ds.parts_of(ring)
    out = np.zeros((len(parts), sweep.PLACES, sweep.PLACES), dtype=np.int64)
    for at, part in enumerate(parts):
        for piece, where in sweep.matrices(part, dials, lies_on):
            out[at][where] = names.setdefault(piece, len(names) + 1)
    cells = out.reshape(len(parts), sweep.COPIES, sweep.SIGNS, sweep.COPIES, sweep.SIGNS)
    letters_last = (0, 1, 3, 4, 2) if ring == ds.DISCS[0] else (0, 1, 3, 2, 4)
    return cells.transpose(letters_last).reshape(len(parts), -1, sweep.SIGNS)


def own_shares(first: np.ndarray, others: np.ndarray, join: str) -> np.ndarray:
    """Per part of `others` joined to the part `first`: the greatest share over the pairs of quarters (own_by_quarters)."""
    return own_by_quarters(first, others, join).max(axis=1)


def own_by_quarters(first: np.ndarray, others: np.ndarray, join: str) -> np.ndarray:
    """[part of `others` joined to the part `first`][pair of quarters]: the share of letters whose output no other letter has at the same standing of the other disc."""
    if join == FALLBACK:
        written = np.where(first[None] != 0, first[None], others)
    else:
        written = np.where((first[None] != 0) & (others != 0), first[None] * BASE + others, 0)
    ordered = np.sort(written, axis=2)
    edge = np.zeros_like(ordered[:, :, :1])
    before = np.concatenate([edge, ordered[:, :, :-1]], axis=2)
    after = np.concatenate([ordered[:, :, 1:], edge], axis=2)
    alone = (ordered != 0) & (ordered != before) & (ordered != after)
    return alone.reshape(len(others), sweep.COPIES * sweep.COPIES, -1).mean(axis=2)


def shares(part: ds.Part, dials: Dials, ring: int, lies_on: str) -> tuple[np.ndarray, np.ndarray]:
    """[quarter of ring 3's dial][quarter of ring 4's dial]: of the letters of the disc of `ring` at the standings of the other disc there, the share that copy a piece and the share that copy a piece of their own."""
    found = sweep.matrices(part, dials, lies_on)
    if not found:
        nothing = np.zeros((sweep.COPIES, sweep.COPIES))
        return nothing, nothing

    copied = np.stack([where for _, where in found]).reshape(len(found), sweep.COPIES, sweep.SIGNS, sweep.COPIES, sweep.SIGNS)
    letters = 2 if ring == ds.DISCS[0] else 4
    alone = copied & (copied.sum(axis=letters, keepdims=True) == 1)
    return copied.any(axis=0).mean(axis=(1, 3)), alone.any(axis=0).mean(axis=(1, 3))


def describe_discs(found: dict[Dials, dict[int, list[tuple[np.ndarray, np.ndarray]]]]) -> str:
    """Per disc: the parts by the greatest share of letters with a piece of their own in some pair of quarters, and the best of them."""
    lines = []
    for ring in ds.DISCS:
        best = [
            (float(own.max()), float(written.flat[own.argmax()]), dials, at)
            for dials, by_ring in found.items()
            for at, (written, own) in enumerate(by_ring[ring])
        ]
        lines.append(f"\nring {ring}: {len(best)} parts and dials; the letters with a piece of their own in the best pair of quarters")
        lines.append("  " + ", ".join(f"at least {step:.2f}: {sum(own >= step for own, _, _, _ in best)}" for step in STEPS))
        for own, written, dials, at in sorted(best, key=lambda one: -one[0])[:SHOWN]:
            lines.append(f"  own {own:.3f}, written {written:.3f}: dials {dials[0].describe()} and {dials[1].describe()}; {ds.parts_of(ring)[at].describe()}")
    return "\n".join(lines)


def describe_procedures(found: dict[Dials, dict[int, list[tuple[np.ndarray, np.ndarray]]]]) -> str:
    """Over the whole shape: the procedures by the lesser share of the two discs in their best pair of quarters."""
    counts = dict.fromkeys(STEPS, 0)
    total = 0
    best: list[tuple[float, str]] = []
    for at, (dials, by_ring) in enumerate(found.items()):
        of_3 = np.stack([own for _, own in by_ring[3]]).reshape(len(by_ring[3]), 1, -1)
        of_4 = np.stack([own for _, own in by_ring[4]]).reshape(1, len(by_ring[4]), -1)
        both = np.minimum(of_3, of_4).max(axis=2)
        total += both.size
        for step in STEPS:
            counts[step] += int((both >= step).sum())
        for part_3, part_4 in zip(*np.unravel_index(np.argsort(both, axis=None)[-SHOWN:], both.shape)):
            best.append((float(both[part_3, part_4]), f"{at}.*.{part_3}.{part_4}"))
    lines = [
        f"\n{total} procedures (pairs of parts, per pair of dials); the lesser share of letters with a piece of their own of the two discs, in the procedure's best pair of quarters"
    ]
    lines.append("  " + ", ".join(f"at least {step:.2f}: {counts[step]}" for step in STEPS))
    lines.append("  the best:")
    for share, key in sorted(best, reverse=True)[:SHOWN]:
        lines.append(f"  {share:.3f}  {key}")
        lines.append("      " + sweep.grown_of(key.replace("*", "3")).describe().replace("\n", "\n      "))
    return "\n".join(lines)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
