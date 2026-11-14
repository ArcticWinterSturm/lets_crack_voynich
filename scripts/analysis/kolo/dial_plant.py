"""
A text written by a procedure of dial_sweep.py, and what the sieves of 13 and 14 Nov 2026 make of it.

RemoteFox 13 Nov 2026: "chci mit potvrzene ze to budeme schopni najit kdyz to najdeme, tzn ze tooly fakt funguji a k
necemu jsou". The family of two turning discs went to the pool and through dial_quarters.py and bench_letter.py without
a planted text, so every "no" it gave is weak. Here a text is written by one procedure of the family and the same
sieves are run on it: do they find the procedure that wrote it, and would its own reader read it?

Plant     letters are signs of the row drawn with unequal weights (no language: the sieves have no key), two to four
          a word (RemoteFox 10 Nov 2026: "cekal bych spis 2-4"), the discs in turn from the procedure's first; a letter
          sets the dial of its disc on a copy of its sign and one piece the disc copies at that standing is written.
          The copy: `free`, any copy that copies a piece (the scribe's choice, as dial_sweep.py reads it), or `state`,
          the copy of the quarter the disc stands in, and the quarter of ring 3's dial moves on by one at every
          `--every`-th word (the flag a bench would be). A letter with no piece is left out and counted. Lines of
          nine words, one page.
Sieves    (1) dial_sweep.scored: the words the true procedure writes in rows, and its place among `--others`
          procedures of the seeds by that count; (2) dial_sweep.describe_readings: in how many ways its own reader
          reads a word; (3) dial_quarters.judged: the words written while the quarters change at the flagged words,
          against as many changes at drawn words; (4) bench_letter.judged: letters on `k`, `t`, `f` of the row shown
          as a bench would show them, the rest of the word against the other readings of the three signs.
Control   this is the control; the plants are clean (RemoteFox 13 Nov 2026: "zadny 4% chyb pisare").

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_plant.py run --key 1.4.110.35+60 --copies state > results/<dir>/dial_plant_state_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_plant.py run --key 1.4.110.35+60 --copies free > results/<dir>/dial_plant_free_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import random
import argparse
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box.wheel import knife
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo.line_ways import SEED
from analysis.kolo import dial_sweep as sweep
from analysis.kolo import bench_letter as letter
from analysis.kolo.knife_sieve import Text
from analysis.kolo import dial_quarters as quarters

WORDS = 1100
LETTERS = (2, 2, 3, 3, 4)
LINE = 9
PARAGRAPH = 7
EVERY = 20
OTHERS = 100
DRAWS = 200
SHOWN = 53
WRONG = 12
SIEVE_WORDS = 0.7
SIEVE_APART = 0.5
SEEDS = "../scripts/dial_sweep_seeds.json"


def main() -> None:
    args = parse_args()
    if args.command == "table":
        print(describe_table([Path(name) for name in args.files]))
        return

    procedure = sweep.grown_of(args.key)
    plant = write(procedure, streams.rng(SEED, "dial_plant", args.key, args.copies, args.draw), args.words, args.copies, args.every, args.on)
    print(f"the dials are set and read on the {args.on} of a sign")
    print(f"a text written by {args.key}, the copy of a sign: {args.copies}; draw {args.draw}")
    print(procedure.describe())
    print(plant.describe())
    print("\n(1) the sieve of dial_sweep")
    print(describe_sieve(plant, args.key, procedure, others_of(args)))
    print("\n(2) the readings of a word for the reader of the true procedure")
    print(sweep.describe_readings(plant.text, [(args.key, procedure)], args.on, False))
    print(describe_state_readings(plant, procedure, args.on))
    print("\n(3) the quarters as a state that changes at the flagged words (dial_quarters)")
    print(describe_quarters(plant, args.key, procedure, args))
    print("\n(4) a letter shown as a bench shows its gallows (bench_letter)")
    print(describe_letters(plant, args.key, procedure, args))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="write a text with a procedure and run the sieves on it")
    run.add_argument("--key", required=True, help="the procedure that writes (a key of dial_sweep.py)")
    run.add_argument("--copies", choices=("free", "state"), default="state")
    run.add_argument("--words", type=int, default=WORDS)
    run.add_argument("--every", type=int, default=EVERY, help="with --copies state: the quarter of ring 3's dial moves on at every so many words")
    run.add_argument("--others", type=int, default=OTHERS, help="so many other procedures of the seeds beside the true one in the sieve")
    run.add_argument("--seeds", default=SEEDS)
    run.add_argument("--draw", type=int, default=0)
    run.add_argument("--draws", type=int, default=DRAWS)
    table = commands.add_parser("table", help="finished runs read together, a few lines each")
    table.add_argument("files", nargs="+")
    run.add_argument(
        "--on", choices=(ds.SIGN, ds.MIDDLE), default=ds.SIGN, help="the scribe sets a dial anywhere on a sign, or on its middle; his reader reads the same way"
    )
    return parser.parse_args()


def describe_table(files: list[Path]) -> str:
    """The runs kept in files, a few lines each: what the true procedure and the others write, the readings, the quarters, the letters."""
    lines = []
    for path in sorted(files):
        text = path.read_text()
        own = re.search(r"true procedure writes (\d+) of (\d+)", text)
        if own is None:
            lines.append(f"{path.name}: no finished run")
            continue

        head = re.search(r"a text written by (\S+), the copy of a sign: (\w+)", text)
        lies = re.search(r"set and read on the (\w+) of a sign", text)
        lost = re.search(r"left out with no piece \(([\d.]+)\)", text)
        others = re.search(r"other procedures of the seeds: (\d+) write at least as many; the most (\d+), median (\d+)", text)
        free = re.search(r"readings a word: one \d+ \(([\d.]+)\).*?median (\d+)", text)
        known = re.search(r"quarters known: one \d+ \(([\d.]+)\).*?median (\d+)", text)
        lines.append(f"{head.group(1)}, copies {head.group(2)}, dials on the {lies.group(1)}: letters left out {lost.group(1)}")
        lines.append(
            f"    writes {own.group(1)} of {own.group(2)}; of the others {others.group(1)} write as many, the most {others.group(2)}, median {others.group(3)}"
        )
        apart = re.search(r"([\d.]+) copy a piece, ([\d.]+) are told apart", text)
        sieve = re.search(r"the true procedure (passes|does not pass); of the (\d+) others (\d+) pass", text)
        if apart and sieve:
            lines.append(
                f"    letters told apart {apart.group(2)}; the sieve of 13 Nov: the true procedure {sieve.group(1)}, of the {sieve.group(2)} others {sieve.group(3)} pass"
            )
        lines.append(
            f"    one reading {free.group(1)} of the words, median {free.group(2)}"
            + (f"; with the quarters known {known.group(1)}, median {known.group(2)}" if known else "")
        )
        true = re.findall(r"(next|set)\s+still.*?z ([+-][\d.]+)", text)
        wrong = re.findall(r"other procedures on this text, `(next|set)`: z from ([+-][\d.]+) to ([+-][\d.]+), median ([+-][\d.]+); (\d+) with", text)
        if true:
            lines.append("    quarters, the true procedure: " + ", ".join(f"{name} z {value}" for name, value in true))
            lines.append(
                "    quarters, other procedures: "
                + "; ".join(f"{name} from {low} to {high}, median {middle}, {count} with z at least 3" for name, low, high, middle, count in wrong)
            )
        shares = re.findall(r"letters of ring (\d), the piece (the start of the rest|all the rest):.*?share ([\d.]+)", text)
        lines.append(
            "    the letter shown, share: " + ", ".join(f"ring {ring} {'start' if kind.startswith('the') else 'whole'} {share}" for ring, kind, share in shares)
        )
    return "\n".join(lines)


def others_of(args: argparse.Namespace) -> list[str]:
    keys = [key for key in json.loads(Path(args.seeds).read_bytes())["seeds"] if key != args.key]
    return keys[:: max(1, len(keys) // args.others)][: args.others] if args.others else []


def write(procedure: sweep.Grown, rng: random.Random, words: int, copies: str, every: int, lies_on: str = ds.SIGN) -> Plant:
    """A text of so many words written by the procedure (module, Plant)."""
    pieces = sweep.pieces_of(procedure, lies_on)
    weights = dict(zip(rng.sample(range(sweep.SIGNS), sweep.SIGNS), [1 / (rank + 1) for rank in range(sweep.SIGNS)]))
    place = {disc: rng.randrange(sweep.PLACES) for disc in ds.DISCS}
    quarter = {disc: rng.randrange(sweep.COPIES) for disc in ds.DISCS}
    spelt, flags, truth, states = [], [], [], []
    lost = 0
    moved_at = -1
    while len(spelt) < words:
        flagged = copies == "state" and len(spelt) % every == every - 1
        if flagged and moved_at != len(spelt):
            quarter[ds.DISCS[0]] = (quarter[ds.DISCS[0]] + 1) % sweep.COPIES
            moved_at = len(spelt)
        disc = procedure.first
        written: list[knife.Letters] = []
        letters = []
        for _ in range(rng.choice(LETTERS)):
            sign = rng.choices(list(weights), weights=list(weights.values()))[0]
            order = [quarter[disc]] if copies == "state" else rng.sample(range(sweep.COPIES), sweep.COPIES)
            piece = set_and_copy(pieces[disc], place, disc, sign, order, rng)
            if piece is None:
                lost += 1
                continue

            written.append(piece)
            letters.append((disc, sign, sum(len(one) for one in written[:-1])))
            disc = sweep.other(disc)
        if not written:
            continue

        spelt.append(tuple(sign for piece in written for sign in piece))
        flags.append(flagged)
        truth.append(tuple(letters))
        states.append((quarter[ds.DISCS[0]], quarter[ds.DISCS[1]]) if copies == "state" else None)
    return Plant.of(spelt, flags, truth, states, lost)


def set_and_copy(
    found: list[tuple[knife.Letters, np.ndarray]], place: dict[int, int], disc: int, sign: int, order: list[int], rng: random.Random
) -> knife.Letters | None:
    """Set the dial of the disc on the first copy of the sign (in the order given) at which the disc copies a piece, and take one of the pieces; None and nothing moved when no copy copies."""
    for copy in order:
        there = dict(place) | {disc: sign + sweep.SIGNS * copy}
        copied = sorted(piece for piece, where in found if where[there[ds.DISCS[0]], there[ds.DISCS[1]]])
        if copied:
            place[disc] = there[disc]
            return rng.choice(copied)
    return None


def describe_sieve(plant: Plant, key: str, procedure: sweep.Grown, others: list[str]) -> str:
    """The words the true procedure writes in rows on its own text, and where that puts it among other procedures."""
    own = sweep.scored(procedure, plant.text)
    rest = [sweep.scored(sweep.grown_of(other), plant.text) for other in others]
    counts = [score.in_rows for score in rest]
    lines = [
        f"  the true procedure writes {own.in_rows} of {own.open} words in rows ({own.in_rows / own.open:.3f}), {own.alone} more only from a new standing; longest row {own.longest}",
        f"  its letters, the dials on the middles and a letter on any copy of its sign: {own.written:.2f} copy a piece, {own.apart:.2f} are told apart",
        (
            f"  the sieve of 13 Nov (words in rows at least {SIEVE_WORDS}, letters told apart at least {SIEVE_APART}): the true procedure {'passes' if passes(own) else 'does not pass'}; "
            f"of the {len(rest)} others {sum(passes(score) for score in rest)} pass"
        ),
    ]
    if counts:
        lines.append(
            f"  {len(counts)} other procedures of the seeds: {sum(count >= own.in_rows for count in counts)} write at least as many; the most {max(counts)}, median {int(np.median(counts))}"
        )
    return "\n".join(lines)


def passes(score: ds.Score) -> bool:
    """The condition no procedure met on the manuscript on 13 Nov: enough words in rows and enough letters told apart."""
    return score.in_rows / score.open >= SIEVE_WORDS and score.apart >= SIEVE_APART


def describe_quarters(plant: Plant, key: str, procedure: sweep.Grown, args: argparse.Namespace) -> str:
    """dial_quarters on the plant: the flagged words as the changes, against as many changes at drawn words."""
    kinds = np.array(plant.text.type_of, dtype=int)
    starts = np.array([at % LINE == 0 for at in range(len(kinds))], dtype=bool)
    opens = np.array([at % (LINE * PARAGRAPH) == 0 for at in range(len(kinds))], dtype=bool)
    lay = quarters.Layout(("plant",), (kinds,), (np.array(plant.flags, dtype=bool),), (starts,), (opens,))
    if not lay.benches[0].any():
        return "  no flagged word in this text (the copies are free): nothing to follow"

    drawn = [lay.drawn(streams.rng(SEED, "dial_plant", "drawn", draw)) for draw in range(args.draws)]
    tables = quarters.written_in_quarters(procedure, plant.text, "gallows")
    lines = ["  " + quarters.judged(key, tables, lay, drawn, quarters.RULES).shown().replace("\n", "\n  ")]
    rows = [
        quarters.judged(other, quarters.written_in_quarters(sweep.grown_of(other), plant.text, "gallows"), lay, drawn, quarters.RULES)
        for other in others_of(args)[:WRONG]
    ]
    for reading in quarters.READINGS:
        found = sorted(row.under(reading).z for row in rows)
        if found:
            lines.append(
                f"  {len(found)} other procedures on this text, `{reading}`: z from {found[0]:+.2f} to {found[-1]:+.2f}, median {found[len(found) // 2]:+.2f}; {sum(z >= 3 for z in found)} with z at least 3"
            )
    return "\n".join(lines)


def describe_state_readings(plant: Plant, procedure: sweep.Grown, lies_on: str) -> str:
    """In how many ways a reader reads a word when he also knows the quarters the dials stood in (the state of the text)."""
    if plant.states[0] is None:
        return "  the copies are free in this text: there is no state to know"

    pieces = sweep.pieces_of(procedure, lies_on)
    blocks = {state: quarters.block_of(pieces, *state) for state in set(plant.states)}
    counts = np.array([len(sweep.readings((word,), (procedure.first,), blocks[state])) for word, state in zip(plant.spelt, plant.states)])
    return (
        f"  readings a word with the quarters known: one {int((counts == 1).sum())} ({(counts == 1).mean():.3f}), two to four {int(((counts > 1) & (counts <= 4)).sum())}, "
        f"five to twenty {int(((counts > 4) & (counts <= 20)).sum())}, more {int((counts > 20).sum())}; median {int(np.median(counts))}"
    )


def describe_letters(plant: Plant, key: str, procedure: sweep.Grown, args: argparse.Namespace) -> str:
    """bench_letter on the plant: the letters on `k`, `t`, `f` of the row shown, their rest of the word against the other readings."""
    pieces = sweep.pieces_of(procedure, ds.SIGN)
    shown = {letter.own_sign(name): name for name in letter.GALLOWS}
    lines = []
    for disc in ds.DISCS:
        benches = [
            letter.Bench("".join(word), shown[sign], word[at:])
            for word, letters in zip(plant.spelt, plant.truth)
            for of_disc, sign, at in letters
            if of_disc == disc and sign in shown
        ][:SHOWN]
        if not benches:
            lines.append(f"  ring {disc}: no letter on k, t or f written")
            continue

        rngs = [streams.rng(SEED, "dial_plant", "dealt", disc)]
        for whole in (False, True):
            row = letter.judged(key, disc, letter.copied(pieces, disc), benches, whole, rngs)
            lines.append(f"  letters of ring {disc}, the piece {'all the rest' if whole else 'the start of the rest'}: " + row.shown())
    return "\n".join(lines)


@dataclass(frozen=True)
class Plant:
    """A written text as the sieves read one, and what wrote it: per word its signs, whether the quarter moved on at it, its letters (disc, sign of the row, where its piece begins) and the letters left out."""

    text: Text
    spelt: tuple[knife.Letters, ...]
    flags: tuple[bool, ...]
    truth: tuple[tuple[tuple[int, int, int], ...], ...]
    states: tuple[tuple[int, int] | None, ...]
    lost: int

    @classmethod
    def of(cls, spelt: list[knife.Letters], flags: list[bool], truth: list[tuple], states: list[tuple[int, int] | None], lost: int) -> Plant:
        types: dict[tuple[knife.Letters, ...], int] = {}
        type_of = [types.setdefault((word,), len(types)) for word in spelt]
        lines = [list(range(start, min(start + LINE, len(spelt)))) for start in range(0, len(spelt), LINE)]
        text = Text(["".join(word) for word in spelt], [f"plant.{at + 1}" for at in range(len(lines))], lines, list(types), type_of)
        return cls(text, tuple(spelt), tuple(flags), tuple(truth), tuple(states), lost)

    def describe(self) -> str:
        letters = sum(len(word) for word in self.truth)
        signs = sum(len(word) for word in self.spelt)
        return (
            f"{len(self.spelt)} words, {len(self.text.types)} different, {letters} letters written ({letters / len(self.spelt):.2f} a word), {self.lost} left out with no piece "
            f"({self.lost / (letters + self.lost):.3f}); {signs / letters:.2f} signs a letter; {sum(self.flags)} flagged words\n"
            f"  it begins: {' '.join(self.text.words[: 2 * LINE])}"
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
