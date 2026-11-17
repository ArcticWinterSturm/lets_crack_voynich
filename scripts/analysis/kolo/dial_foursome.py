"""
Is the copy of the row a letter is set on given by the place of the letter in a foursome?

RemoteFox 17 Nov 2026: "co kdyz se to sifruje tak ze se z kazdy abecedy na kole 2 vezme jedno pismeno, takze budeme
delat 4 pismena najednou kazdy ve svym kvadrantu". dial_sweep.py lets a letter stand on any of the four copies of its
sign, and a word then has tens of readings; dial_quarters.py holds the quarter until a bench. Here the letters are
counted in fours and the k-th letter of a foursome is set in the k-th quarter of the turn: the scribe has no choice of
the copy and a reader who counts knows it.

Program   a procedure of dial_sweep.py by its key (the wheel 12|3|4, a dial per turning disc, the discs in turn, one
          piece copied after a letter). A turn is four quarters, one per place in the foursome: `1234` goes round the
          row, `1432` round it the other way, `1324` crosses it, `1111` holds one quarter. The count runs on from
          word to word (`on`: a foursome is not a word), or begins anew with every word (`word`: the first letter of
          a word is always set in the first quarter of the turn). A bench is read as a flag on its gallows, the
          gallows as the sign of the row it is (dial_quarters.py).
Measure   as dial_sweep.scored, with the benches counted: the words written in a row from the standing and the place
          in the foursome the word before ended on, both free at the start of a line and after a word not written;
          and the words written only from a free standing.
Null      the other turns: the same count, the same freedom, the quarters in another order. With `on` a turn is the
          same as its rotations (the place in the foursome is free at the start of a line), so the turns of four
          different quarters are six, two of them round the row; with `word` they are twenty-four, eight of them
          round. Beside them every letter on any copy (the ceiling, dial_sweep.py) and the turns that hold a quarter.
Layout    `--layout`: the wheel 12|3|4 of the family, or one where ring 1 turns against the row: 1|2|34 (rings 3 and
          4 turn as one disc) and 1|23|4 (ring 3 stands with the row). RemoteFox 17 Nov 2026, of `qokar` standing
          over one quarter only: "nebo s rotacema". Those wheels have no seeds; `sample` draws procedures and keeps
          the ones that write at least a share of the words with a letter on any copy (the agent's choice).
Control   `plant`: a text written by a procedure under one turn, clean (RemoteFox 13 Nov 2026: "zadny 4% chyb
          pisare"), a letter with no piece in its quarter left out and counted. The procedure must write all of it
          under the true turn and less under every other; other procedures must write less under any turn.
Text      his readings (box.sources), every word with its spellings in the signs of the wheel.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py plant --key 1.4.110.35+60 --turn 1234 > results/<dir>/dial_foursome_plant_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py run --keys 5.3.19.86,15.4.183.66 > results/<dir>/dial_foursome_keys_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py run --seeds ../scripts/dial_sweep_seeds.json --part 0 --parts 2 --out results/<dir>/dial_foursome_part0.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py summary results/<dir>/dial_foursome_part*.json > results/<dir>/dial_foursome_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py sample --layout '1|2|34' --draws 4000 --out results/<dir>/dial_foursome_sample_1_2_34.json
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import itertools
import statistics
import dataclasses
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import sources
from box.wheel import knife
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo.line_ways import SEED
from analysis.kolo import dial_plant as planted
from analysis.kolo import dial_sweep as sweep
from analysis.kolo.knife_sieve import Text
from analysis.kolo import dial_quarters as quarters

PAGES = "f66r,f58r,f49v,f85r1"
FOURSOME = sweep.COPIES
ROUND = ((0, 1, 2, 3), (0, 3, 2, 1))
ON = "on"
WORD = "word"
COUNTS = (ON, WORD)
BENCH = "gallows"
FORMAT = "dial_foursome/1"
SAMPLE = "dial_foursome_sample/1"
LEAST = 0.3
DRAWS = 4000
WORDS = 1100
OTHERS = 40
SHOWN = 12
Turn = tuple[int, ...]
Cut = tuple[sweep.Pieces, ...]
Standings = list[np.ndarray | None]


def main() -> None:
    args = parse_args()
    if args.command == "summary":
        print(describe_all([row for name in args.files for row in kept(Path(name))]))
        return
    if args.layout != ds.LAYOUT:
        sweep.lay_out(args.layout)
    if args.command == "plant":
        print(describe_plant(args))
        return
    if args.command == "sample":
        sample(args)
        return

    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    print(f"the wheel {ds.LAYOUT}; the count of the letters: {args.count}; the turns: {args.turns}")
    rows = []
    for key in keys_of(args):
        rows.append(judged(key, text, args.count, turns_of(args.turns, args.count)))
        print(rows[-1].shown(), flush=True)
    print(describe_all(rows))
    if args.out:
        kept_as = {"format": FORMAT, "layout": ds.LAYOUT, "count": args.count, "pages": args.pages, "rows": [dataclasses.asdict(row) for row in rows]}
        Path(args.out).write_text(json.dumps(kept_as, separators=(",", ":")))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="per procedure the words written under every turn of the quarters")
    run.add_argument("--keys", default="", help="procedures by their keys (dial_sweep.py), comma separated")
    run.add_argument("--seeds", default="", help="a file of keys (dial_sweep.py seeds)")
    run.add_argument("--part", type=int, default=0)
    run.add_argument("--parts", type=int, default=1)
    run.add_argument("--limit", type=int, default=0, help="at most so many procedures (0: all)")
    run.add_argument("--pages", default=PAGES)
    run.add_argument("--count", choices=COUNTS, default=ON, help="the count of the letters runs on from word to word, or begins anew with every word")
    run.add_argument(
        "--turns", choices=("different", "all"), default="different", help="the turns of four different quarters and those that hold one, or every turn"
    )
    run.add_argument("--out", default="", help="keep the rows here (json) for `summary`")
    run.add_argument("--layout", default=ds.LAYOUT, help="the wheel: 12|3|4, 1|2|34 or 1|23|4")
    summary = commands.add_parser("summary", help="the rows of finished runs (--out) read together")
    summary.add_argument("files", nargs="+")
    plant = commands.add_parser("plant", help="write a text with a procedure under one turn and read it under every turn")
    plant.add_argument("--key", required=True, help="the procedure that writes (a key of dial_sweep.py)")
    plant.add_argument("--turn", default="1234", help="the quarters of the four letters of a foursome, counted from 1")
    plant.add_argument("--count", choices=COUNTS, default=ON)
    plant.add_argument("--turns", choices=("different", "all"), default="different")
    plant.add_argument("--words", type=int, default=WORDS)
    plant.add_argument("--others", type=int, default=OTHERS, help="so many other procedures of the seeds beside the true one")
    plant.add_argument("--seeds", default=planted.SEEDS)
    plant.add_argument("--draw", type=int, default=0)
    plant.add_argument("--layout", default=ds.LAYOUT)
    drawn = commands.add_parser("sample", help="draw procedures of a wheel and keep those that write enough words with a letter on any copy")
    drawn.add_argument("--layout", default=ds.LAYOUT)
    drawn.add_argument("--draws", type=int, default=DRAWS)
    drawn.add_argument("--least", type=float, default=LEAST, help="the least share of the words written in rows with a letter on any copy")
    drawn.add_argument("--pages", default=PAGES)
    drawn.add_argument("--out", required=True, help="the kept keys (json), read by --seeds")
    return parser.parse_args()


def keys_of(args: argparse.Namespace) -> list[str]:
    keys = [key.strip() for key in args.keys.split(",") if key.strip()]
    if args.seeds:
        keys += json.loads(Path(args.seeds).read_bytes())["seeds"]
    keys = keys[args.part :: args.parts]
    if not keys:
        raise ValueError("no procedure: give --keys or --seeds")

    return keys[: args.limit] if args.limit else keys


def sample(args: argparse.Namespace) -> None:
    """Procedures of the wheel drawn evenly (a pair of dials, the disc a word begins with, one part of each disc), those that write enough kept."""
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    rng = streams.rng(SEED, "dial_foursome", "sample", ds.LAYOUT)
    counts = [len(ds.dial_pairs()), len(ds.DISCS), len(ds.parts_of(ds.DISCS[0])), len(ds.parts_of(ds.DISCS[1]))]
    kept_keys, shares = [], []
    for _ in range(args.draws):
        dials, first, of_first, of_second = (rng.randrange(count) for count in counts)
        key = f"{dials}.{ds.DISCS[first]}.{of_first}.{of_second}"
        share = written_freely(key, text)
        shares.append(share)
        if share >= args.least and key not in kept_keys:
            kept_keys.append(key)
    print(f"the wheel {ds.LAYOUT}: {int(np.prod(counts))} procedures, {args.draws} drawn, {len(kept_keys)} write at least {args.least} of the words in rows")
    print(f"  the share written, of the drawn: median {statistics.median(shares):.3f}, the most {max(shares):.3f}")
    Path(args.out).write_text(json.dumps({"format": SAMPLE, "layout": ds.LAYOUT, "seeds": kept_keys}, separators=(",", ":")))


def written_freely(key: str, text: Text) -> float:
    """The share of the words a procedure writes in rows with a letter on any copy of its sign."""
    procedure = sweep.grown_of(key)
    pieces = sweep.pieces_of(procedure, ds.SIGN)
    words = spelt_words(text, procedure.first, pieces)
    if not any(words):
        return 0.0

    found = written(procedure.first, (pieces,) * FOURSOME, text, words, ON)
    return found.in_rows / found.open


def turns_of(which: str, count: str) -> list[Turn]:
    """The turns to try: with the count running on one of every set of rotations, with the count anew at a word every one."""
    every = [turn for turn in itertools.product(range(FOURSOME), repeat=FOURSOME) if which == "all" or len(set(turn)) in (1, FOURSOME)]
    if count == WORD:
        return every

    return sorted({min(turn[at:] + turn[:at] for at in range(FOURSOME)) for turn in every})


def judged(key: str, text: Text, count: str, turns: list[Turn]) -> Row:
    """A procedure over the text: the words it writes with a letter on any copy, and under every turn."""
    procedure = sweep.grown_of(key)
    pieces = sweep.pieces_of(procedure, ds.SIGN)
    words = spelt_words(text, procedure.first, pieces)
    inside = in_quarters(pieces)
    free = written(procedure.first, (pieces,) * FOURSOME, text, words, count)
    under = {name_of(turn): written(procedure.first, tuple(inside[quarter] for quarter in turn), text, words, count) for turn in turns}
    return Row(key, free.open, free.in_rows, {name: found.in_rows for name, found in under.items()}, {name: found.alone for name, found in under.items()})


def spelt_words(text: Text, first: int, pieces: sweep.Pieces) -> list[sweep.Word]:
    """Per type of word its spellings with a bench read as its gallows; none for a word the pieces cannot spell with the standings aside."""
    out = []
    for spellings in text.types:
        spelt = quarters.unbenched(spellings, BENCH)
        out.append(spelt if spelt and sweep.spelled_by(spelt, first, pieces) else ())
    return out


def in_quarters(pieces: sweep.Pieces) -> Cut:
    """Per quarter the pieces a letter set in that quarter copies: the standings with the dial of the letter's own disc inside the quarter."""
    out = []
    for quarter in range(sweep.COPIES):
        inside = np.zeros(sweep.PLACES, dtype=bool)
        inside[quarter * sweep.SIGNS : (quarter + 1) * sweep.SIGNS] = True
        own = dict(zip(ds.DISCS, (inside[:, None], inside[None, :])))
        out.append({ring: [(piece, where & own[ring]) for piece, where in found if (where & own[ring]).any()] for ring, found in pieces.items()})
    return tuple(out)


def written(first: int, cut: Cut, text: Text, words: list[sweep.Word], count: str) -> Written:
    """The words written in a row and only from a free standing (module, Measure); `cut` is the pieces of each place in the foursome."""
    free: Standings = [sweep.ANYWHERE] * FOURSOME if count == ON else [sweep.ANYWHERE] + [None] * (FOURSOME - 1)
    anew: dict[sweep.Word, Standings | None] = {}
    open_words = in_rows = alone = longest = 0
    for line in text.lines:
        standings = free
        run_length = 0
        for token in line:
            types = text.types[text.type_of[token]]
            if not types:
                standings, run_length = free, 0
                continue

            open_words += 1
            spelt = words[text.type_of[token]]
            got = begun(ends(spelt, first, cut, standings), count) if spelt and standings is not free else None
            if got is not None:
                in_rows += 1
                run_length += 1
            else:
                if spelt not in anew:
                    anew[spelt] = begun(ends(spelt, first, cut, free), count) if spelt else None
                got = anew[spelt]
                in_rows += got is not None and standings is free
                alone += got is not None and standings is not free
                run_length = int(got is not None)
            standings = free if got is None else got
            longest = max(longest, run_length)
    return Written(open_words, in_rows, alone, longest)


def ends(spellings: sweep.Word, first: int, cut: Cut, standings: Standings) -> Standings:
    """
    Per place in the foursome the next letter would have: the standings [place of ring 3's dial][place of ring 4's
    dial] a word (any of its spellings) can end on, from the standings per place in the foursome its first letter has.
    """
    out: Standings = [None] * FOURSOME
    for word in spellings:
        reach = {(0, first, place): got for place, got in enumerate(standings) if got is not None}
        for at in range(len(word)):
            for ring in ds.DISCS:
                for place in range(FOURSOME):
                    got = reach.get((at, ring, place))
                    if got is None:
                        continue

                    came = got.any(axis=0)[None, :] if ring == ds.DISCS[0] else got.any(axis=1)[:, None]
                    after = (place + 1) % FOURSOME
                    for piece, where in cut[place][ring]:
                        if word[at : at + len(piece)] != piece:
                            continue

                        here = where & came
                        if not here.any():
                            continue
                        if at + len(piece) == len(word):
                            out[after] = here if out[after] is None else out[after] | here
                            continue

                        key = (at + len(piece), sweep.other(ring), after)
                        reach[key] = reach[key] | here if key in reach else here
    return out


def begun(found: Standings, count: str) -> Standings | None:
    """The standings the next word begins from, None when the word is not written; with the count anew at a word its first letter is the first of a foursome again."""
    reached = [got for got in found if got is not None]
    if not reached:
        return None
    if count == ON:
        return found

    return [np.logical_or.reduce(reached)] + [None] * (FOURSOME - 1)


def describe_all(rows: list[Row]) -> str:
    """Over the procedures: per turn the words written, and how often a turn round the row writes the most."""
    if not rows:
        return "no procedure"

    names = list(rows[0].in_rows)
    round_names = [name for name in names if is_round(name)]
    lines = [f"\n{len(rows)} procedures, {rows[0].open} words; a turn round the row: {', '.join(round_names)}"]
    lines.append("  turn | median written in rows | most | procedures where it writes the most of the turns (ties shared)")
    top = {name: 0.0 for name in names}
    for row in rows:
        best = max(row.in_rows.values())
        first = [name for name in names if row.in_rows[name] == best]
        for name in first:
            top[name] += 1 / len(first)
    for name in names:
        got = [row.in_rows[name] for row in rows]
        lines.append(f"  {name}{' *' if is_round(name) else '  '} | {statistics.median(got):7.1f} | {max(got):5d} | {top[name]:7.1f}")
    free = [row.free for row in rows]
    lines.append(f"  a letter on any copy | {statistics.median(free):7.1f} | {max(free):5d}")
    different = [name for name in names if len(set(name)) == FOURSOME]
    share = sum(top[name] for name in round_names) / max(sum(top[name] for name in different), 1e-9)
    lines.append(
        f"  of the turns of four different quarters {len(round_names)} of {len(different)} go round the row; "
        f"a turn round the row writes the most of them at {share:.3f} of the procedures (by chance {len(round_names) / len(different):.3f})"
    )
    across = [name for name in different if name not in round_names]
    above = [statistics.mean(row.in_rows[name] for name in round_names) - statistics.mean(row.in_rows[name] for name in across) for row in rows]
    lines.append(
        f"  the turns round the row above the other turns of four different quarters (mean of each), per procedure: median {statistics.median(above):+.1f} words; "
        f"above at {sum(one > 0 for one in above)} of {len(above)} procedures"
    )
    return "\n".join(lines)


def describe_plant(args: argparse.Namespace) -> str:
    """A text written under one turn, read by its procedure and by others under every turn (module, Control)."""
    turn = turn_of(args.turn)
    procedure = sweep.grown_of(args.key)
    rng = streams.rng(SEED, "dial_foursome", args.key, args.turn, args.count, args.draw)
    plant = write(procedure, rng, args.words, turn, args.count)
    turns = turns_of(args.turns, args.count)
    own = judged(args.key, plant.text, args.count, turns)
    true = name_of(min(turn[at:] + turn[:at] for at in range(FOURSOME)) if args.count == ON else turn)
    lines = [
        f"a text written by {args.key} under the turn {args.turn}, the count of the letters: {args.count}; draw {args.draw}",
        procedure.describe(),
        plant.describe(),
        f"the true procedure: {own.shown()}",
        f"  under the true turn {true}: {own.in_rows[true]} of {own.open} words in rows; the best other turn {max(count for name, count in own.in_rows.items() if name != true)}",
    ]
    keys = [key for key in json.loads(Path(args.seeds).read_bytes())["seeds"] if key != args.key]
    others = [judged(key, plant.text, args.count, turns) for key in keys[:: max(1, len(keys) // args.others)][: args.others]] if args.others else []
    if others:
        best = [max(row.in_rows.values()) for row in others]
        on_true = [row.in_rows[true] for row in others]
        lines.append(
            f"  {len(others)} other procedures: under their best turn the most {max(best)}, median {int(statistics.median(best))}; "
            f"under the true turn the most {max(on_true)}; their best turn is the true one at {sum(row.in_rows[true] == max(row.in_rows.values()) for row in others)}"
        )
        lines += [f"    {row.shown()}" for row in sorted(others, key=lambda row: -max(row.in_rows.values()))[:SHOWN]]
    return "\n".join(lines)


def write(procedure: sweep.Grown, rng: random.Random, words: int, turn: Turn, count: str, lies_on: str = ds.SIGN) -> planted.Plant:
    """A text of so many words written by the procedure, the k-th letter of a foursome set in the k-th quarter of the turn (module, Control)."""
    pieces = sweep.pieces_of(procedure, lies_on)
    weights = dict(zip(rng.sample(range(sweep.SIGNS), sweep.SIGNS), [1 / (rank + 1) for rank in range(sweep.SIGNS)]))
    place = {disc: rng.randrange(sweep.PLACES) for disc in ds.DISCS}
    spelt, truth = [], []
    lost = at = 0
    while len(spelt) < words:
        if count == WORD:
            at = 0
        began = at
        disc = procedure.first
        pieces_written: list[knife.Letters] = []
        letters = []
        for _ in range(rng.choice(planted.LETTERS)):
            sign = rng.choices(list(weights), weights=list(weights.values()))[0]
            piece = planted.set_and_copy(pieces[disc], place, disc, sign, [turn[at % FOURSOME]], rng)
            if piece is None:
                lost += 1
                continue

            letters.append((disc, sign, sum(len(one) for one in pieces_written)))
            pieces_written.append(piece)
            disc = sweep.other(disc)
            at += 1
        if not pieces_written:
            at = began
            continue

        spelt.append(tuple(sign for piece in pieces_written for sign in piece))
        truth.append(tuple(letters))
    return planted.Plant.of(spelt, [False] * len(spelt), truth, [None] * len(spelt), lost)


def turn_of(name: str) -> Turn:
    """
    A turn of its name, the quarters counted from 1.

    Raises:
        ValueError: Not four quarters 1 to 4.
    """
    if len(name) != FOURSOME or not set(name) <= set("1234"):
        raise ValueError(f"a turn is four quarters 1 to 4, as 1234, not {name!r}")

    return tuple(int(quarter) - 1 for quarter in name)


def name_of(turn: Turn) -> str:
    return "".join(str(quarter + 1) for quarter in turn)


def is_round(name: str) -> bool:
    turn = turn_of(name)
    return any(turn[at:] + turn[:at] in ROUND for at in range(FOURSOME))


def kept(path: Path) -> list[Row]:
    """The rows a run kept with --out."""
    found = json.loads(path.read_bytes())
    if found.get("format") != FORMAT:
        raise ValueError(f"{path}: not rows of {FORMAT}")

    return [Row(**row) for row in found["rows"]]


@dataclass(frozen=True)
class Written:
    """What a procedure writes over a text: the words it could, those written in a row, those only from a free standing, the longest row."""

    open: int
    in_rows: int
    alone: int
    longest: int


@dataclass(frozen=True)
class Row:
    """A procedure over a text: the words, those written in rows with a letter on any copy, and per turn those in rows and those only from a free standing."""

    key: str
    open: int
    free: int
    in_rows: dict[str, int]
    alone: dict[str, int]

    def shown(self) -> str:
        return f"{self.key:>16} | any copy {self.free:4d} of {self.open} | " + " ".join(
            f"{name}{'*' if is_round(name) else ''} {count}" for name, count in self.in_rows.items()
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
