"""
Is the gallows in a bench a letter the reader is shown: is the piece written after it the piece that letter writes?

RemoteFox 14 Nov 2026: "porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi
kvadrant, neco takovyho. chce to evalnout a pocitat s tim". dial_quarters.py tried the quarter and the disc; this is
the setting. In the family of dial_sweep.py a letter sets the dial of its disc on its sign of the row and a piece is
copied; the letter itself is not written. A bench shows a gallows that is a sign of the row (`k` place 7, `t` place
11, `f`/`p` place 9): if it is the letter, the signs after the bench in its word begin with a piece its disc copies
with the dial on that sign.

Program   a procedure of dial_sweep.py by its key; for each turning disc the pieces copied after a letter of the disc
          while its dial lies on a copy of a sign of the row (the other disc anywhere).
Measure   the benches whose rest of the word begins with such a piece of the sign in the bench (`--whole`: is such a
          piece).
Null      the gallows of the benches read as other signs of the row: every way to give `k`, `t` and `f`/`p` three
          different signs of the 17 (4 080 ways); the share of the ways that write at least as many benches. A sign
          whose places copy many pieces writes many rests whatever the bench: the share says whether the signs in the
          benches are the right ones, not whether the count is high.
Control   over many procedures the least share is a pick: the shares of all the procedures and discs are read as a
          whole against the even spread of a wrong reading, and against the same with the rests dealt anew among the
          benches (the gallows no longer goes with its rest). No planted text: a look through a necessary condition.
Text      his readings (box.sources); `p` and `f` are one place of the row, any copy of it.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_letter.py run --seeds ../scripts/dial_sweep_seeds.json > results/<dir>/bench_letter_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_letter.py run --keys 5.3.19.86,5.4.9.65 --whole
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import functools
import statistics
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import sources
from box.wheel import knife
from box.wheel import dialing
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo.line_ways import SEED
from analysis.kolo import dial_sweep as sweep
from analysis.kolo.knife_sieve import Text
from analysis.kolo.knife_sieve import BENCHES

PAGES = "f66r,f58r,f49v,f85r1"
GALLOWS = ("k", "t", "f")
SAME_PLACE = {"p": "f"}
DEALS = 1
SHOWN = 8
STEPS = (0.001, 0.01, 0.05, 0.2, 0.5)


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    benches = benches_of(text)
    rngs = [streams.rng(SEED, "bench_letter", "dealt", args.pages, deal) for deal in range(args.deals)]
    print(describe_benches(benches, args.whole))
    rows = []
    for key in keys_of(args):
        procedure = sweep.grown_of(key)
        pieces = sweep.pieces_of(procedure, ds.SIGN)
        for disc in ds.DISCS:
            rows.append(judged(key, disc, copied(pieces, disc), benches, args.whole, rngs))
            print(rows[-1].shown(), flush=True)
    print(describe_all(rows))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser(
        "run", help="per procedure and disc the benches whose rest is a piece of the sign in the bench, against the gallows read as other signs"
    )
    run.add_argument("--keys", default="", help="procedures by their keys (dial_sweep.py), comma separated")
    run.add_argument("--seeds", default="", help="a file of keys (dial_sweep.py seeds)")
    run.add_argument("--part", type=int, default=0)
    run.add_argument("--parts", type=int, default=1)
    run.add_argument("--limit", type=int, default=0, help="at most so many procedures (0: all)")
    run.add_argument("--pages", default=PAGES)
    run.add_argument("--deals", type=int, default=DEALS)
    run.add_argument("--whole", action="store_true", help="the piece is all the rest of the word, not only its start")
    return parser.parse_args()


def keys_of(args: argparse.Namespace) -> list[str]:
    keys = [key.strip() for key in args.keys.split(",") if key.strip()]
    if args.seeds:
        keys += json.loads(Path(args.seeds).read_bytes())["seeds"]
    keys = keys[args.part :: args.parts]
    if not keys:
        raise ValueError("no procedure: give --keys or --seeds")

    return keys[: args.limit] if args.limit else keys


def benches_of(text: Text) -> list[Bench]:
    """Every bench of the text that has signs after it in its word: its gallows, as the sign of the row it is, and those signs."""
    found = []
    for token, kind in enumerate(text.type_of):
        for spelling in text.types[kind]:
            at = next((at for at, sign in enumerate(spelling) if sign in BENCHES), None)
            if at is None or at + 1 == len(spelling):
                continue

            gallows = SAME_PLACE.get(spelling[at][1], spelling[at][1])
            found.append(Bench(text.words[token], gallows, spelling[at + 1 :]))
            break
    return found


def copied(pieces: sweep.Pieces, disc: int) -> list[set[knife.Letters]]:
    """Per sign of the row the pieces copied after a letter of the disc while its dial lies on some copy of the sign."""
    by_sign: list[set[knife.Letters]] = [set() for _ in range(dialing.QUARTER)]
    for piece, where in pieces[disc]:
        lies = where.any(axis=1) if disc == ds.DISCS[0] else where.any(axis=0)
        for sign in np.flatnonzero(lies.reshape(-1, dialing.QUARTER).any(axis=0)):
            by_sign[sign].add(piece)
    return by_sign


def judged(key: str, disc: int, by_sign: list[set[knife.Letters]], benches: list[Bench], whole: bool, rngs: list[random.Random]) -> Row:
    """A procedure and a disc: the benches written when the gallows is its own sign, the share of the other readings as good, the same with the rests dealt anew."""
    written = fits(benches, by_sign, whole)
    own, best, share = against_readings(written, [bench.gallows for bench in benches])
    dealt = []
    for rng in rngs:
        gallows = [bench.gallows for bench in benches]
        rng.shuffle(gallows)
        dealt.append(against_readings(written, gallows)[2])
    pieces = collections.Counter(
        f"{bench.gallows}: {''.join(piece)}" for bench in benches for piece in [first_piece(bench, by_sign[own_sign(bench.gallows)], whole)] if piece
    )
    return Row(
        key,
        disc,
        len(benches),
        own,
        best,
        share,
        dealt[0] if dealt else 1.0,
        ", ".join(f"{name} {times}" for name, times in pieces.most_common(6)),
    )


def fits(benches: list[Bench], by_sign: list[set[knife.Letters]], whole: bool) -> np.ndarray:
    """[bench][sign of the row]: the rest of the bench's word begins with (is, when `whole`) a piece of that sign."""
    return np.array([[first_piece(bench, pieces, whole) is not None for pieces in by_sign] for bench in benches], dtype=bool)


def first_piece(bench: Bench, pieces: set[knife.Letters], whole: bool) -> knife.Letters | None:
    lengths = [len(bench.rest)] if whole else range(len(bench.rest), 0, -1)
    return next((bench.rest[:size] for size in lengths if bench.rest[:size] in pieces), None)


def against_readings(written: np.ndarray, gallows: list[str]) -> tuple[int, int, float]:
    """The benches written with every gallows as its own sign, the most over the readings, and the share of the readings (three different signs for the three gallows) with at least as many."""
    counts = [written[[one == name for one in gallows]].sum(axis=0) for name in GALLOWS]
    own = int(sum(count[own_sign(name)] for count, name in zip(counts, GALLOWS)))
    every = counts[0][:, None, None] + counts[1][None, :, None] + counts[2][None, None, :]
    signs = np.arange(dialing.QUARTER)
    different = (signs[:, None, None] != signs[None, :, None]) & (signs[:, None, None] != signs[None, None, :]) & (signs[None, :, None] != signs[None, None, :])
    return own, int(every[different].max()), float((every[different] >= own).mean())


def own_sign(gallows: str) -> int:
    return row_signs().index(gallows)


@functools.cache
def row_signs() -> tuple[str, ...]:
    """The signs of the first copy of the row in their order."""
    return tuple(item.text for item in sources.wheel.rings()[dialing.ROW][: dialing.QUARTER])


def describe_benches(benches: list[Bench], whole: bool) -> str:
    counts = collections.Counter(bench.gallows for bench in benches)
    places = ", ".join(f"`{name}` place {own_sign(name) + 1} ({counts[name]} benches)" for name in GALLOWS)
    return (
        f"{len(benches)} benches with signs after them in the word; {places}; `p` read as `f`\n"
        f"written: the rest of the word {'is' if whole else 'begins with'} a piece the disc copies with its dial on the sign in the bench\n"
        "share: of the 4 080 readings of the three gallows as three different signs, those with at least as many benches written; dealt: the same share with the gallows dealt anew among the rests (the first deal)"
    )


def describe_all(rows: list[Row]) -> str:
    """Over the procedures and discs: how the shares spread against the even spread of a wrong reading, and the least."""
    lines = [f"\n{len(rows)} procedures and discs; with a wrong reading the share is spread evenly: a share of at most x in x of them"]
    lines.append(f"  {'share at most':>14s} {'benches':>8s} {'expected':>9s} {'dealt':>8s}")
    for step in STEPS:
        lines.append(f"  {step:14.3f} {sum(row.share <= step for row in rows):8d} {step * len(rows):9.1f} {sum(row.dealt <= step for row in rows):8d}")
    lines.append(f"  median share {statistics.median(row.share for row in rows):.3f}, dealt {statistics.median(row.dealt for row in rows):.3f}")
    lines.append(f"  no bench written at all: {sum(row.own == 0 for row in rows)}")
    lines.append(f"\nthe {min(SHOWN, len(rows))} with the least share among those that write a bench")
    for row in sorted((row for row in rows if row.own), key=lambda one: (one.share, -one.own))[:SHOWN]:
        lines.append(row.shown())
        lines.append(f"      {row.pieces}")
        lines.append("      " + sweep.grown_of(row.key).describe().replace("\n", "\n      "))
    return "\n".join(lines)


@dataclass(frozen=True)
class Bench:
    """A bench in its word: the word as written, the gallows as the sign of the row it is, the signs after the bench."""

    word: str
    gallows: str
    rest: knife.Letters


@dataclass(frozen=True)
class Row:
    """A procedure and a disc: the benches written under the own reading, the most under any, the share of readings as good, and with the gallows dealt anew."""

    key: str
    disc: int
    benches: int
    own: int
    best: int
    share: float
    dealt: float
    pieces: str

    def shown(self) -> str:
        return f"{self.key:18s} ring {self.disc}  written {self.own:2d} of {self.benches}  most under any reading {self.best:2d}  share {self.share:.4f}  dealt {self.dealt:.4f}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
