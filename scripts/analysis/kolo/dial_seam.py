"""
One setting of the wheel gives the end of a word and the start of the next: is that where the seam of the text is?

RemoteFox 20 Oct 2026 (axiom): the cipher does not wipe the seam out, it makes it: the seam is the print of the state
the wheel was left in at the end of the word before. In dial_sweep.py every piece has a letter of its own, and without
a key a letter is free, so no shape there holds the text above its own words dealt anew over the lines (I314, I319).
The agent's hypothesis of 13 Nov 2026: the border between two words lies inside what one setting gives. At one
standing of the two turning discs one part (a knife, a kind of piece) copies the piece a word ends with, and another
part the piece the next word begins with; nothing is set between the two.

Wheel     12|3|4 as dial_sieve.py; a standing is the place of each disc's dial among the 68 places of the row. The
          parts are those of dial_sieve.parts_of (576 different). The dials only name the standings; one pair of
          them is run at a time (--dials).
Measure   per pair of parts (end, start): the neighbours in a line, both words without a bench, where the first
          word ends with a piece of the end part and the second begins with a piece of the start part ("have the
          pieces"); of them the share where the two pieces are copied at one standing ("at one setting"). The share
          in the text less the share in the text dealt anew over its lines (line_ways.dealt), as z. Pairs whose
          every two pieces meet at some standing say nothing and are left out.
Null      dealt lines are inside the measure. For the wheel: the same pair with the standings of the start part
          turned against those of the end part by a drawn step on each disc, which keeps the pieces and the
          pattern of their standings and changes only what lies with what. The pairs of the wheel are read beside
          the turned pairs (how many stand above a z, the best), not one by one: 332 thousand pairs are tried.
          Pairs whose two parts lie under one knife (the two sides of one mark on one ring) are counted apart:
          there the wheel differs from its turnings by construction, the pieces are the two halves of one item.
          --marks-draw N moves every mark to a drawn angle (dial_sieve.move_marks).
Text      his readings (box.sources), the signs of the wheel (knife_sieve.Text), f66r, f58r, f49v, f85r1.
The seam table itself (I90, I145) is not counted again; the text's neighbours are counted against the wheel.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_seam.py run --dials 0 > results/<dir>/dial_seam_run.txt
"""

from __future__ import annotations

import time
import argparse
import dataclasses

import numpy as np

from box import sources
from box.wheel import knife
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo import dial_sweep as sweep
from analysis.kolo.line_ways import SEED
from analysis.kolo.line_ways import dealt
from analysis.kolo.knife_sieve import Text

JOB = "dial_seam"
DEALS = 20
AGAIN = 200
LEAST = 40
TURNS = 3
SHOWN = 12
Z_STEPS = (2.0, 3.0, 4.0, 5.0, 6.0)
Word = tuple[knife.Letters, ...]


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    if args.marks_draw:
        ds.move_marks(streams.rng(SEED, "dial_sweep", "marks", args.marks_draw))
    print(describe_run(text, args))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="every pair of parts under one pair of dials, beside the turned pairs")
    runner.add_argument("--dials", type=int, default=0, help="which pair of dials names the standings (dial_sieve.dial_pairs)")
    runner.add_argument("--on", default=ds.SIGN, choices=(ds.SIGN, ds.MIDDLE), help="where a dial lies on a sign")
    runner.add_argument("--deals", type=int, default=DEALS)
    runner.add_argument("--again", type=int, default=AGAIN, help="deals the pairs shown are counted on again, apart from those they were chosen by")
    runner.add_argument("--turns", type=int, default=TURNS, help="how many times the start part of every pair is turned against its end part")
    runner.add_argument("--least", type=int, default=LEAST, help="a pair is counted when so many neighbours of the text have its pieces")
    runner.add_argument("--show", type=int, default=SHOWN)
    runner.add_argument("--limit", type=int, default=0, help="only the first parts (a probe of the time)")
    runner.add_argument("--marks-draw", type=int, default=0, help="a null: every mark at a drawn angle, the draw of this number")
    runner.add_argument("--pages", default=ds.PAGES)
    return parser.parse_args()


def describe_run(text: Text, args: argparse.Namespace) -> str:
    started = time.time()
    words = open_words(text)
    table = Neighbours.of(text, [dealt(text, streams.rng(SEED, JOB, "dealt", draw)) for draw in range(args.deals)], words)
    dials = ds.dial_pairs()[args.dials]
    parts = list(dict.fromkeys([*ds.parts_of(3), *ds.parts_of(4)]))
    cuts = [Cut.of(part, dials, args.on, words) for part in (parts[: args.limit] if args.limit else parts)]
    rng = streams.rng(SEED, JOB, "turned", args.dials, args.marks_draw)

    wheel: list[tuple[float, int, int]] = []
    turned: list[list[float]] = []
    one_knife: list[bool] = []
    tried = thin = idle = 0
    for at, end in enumerate(cuts):
        for beside, start in enumerate(cuts):
            tried += 1
            have = table.have(end, start)
            if table.counts[have, 0].sum() < args.least:
                thin += 1
                continue

            together = met(end.where, start.where)
            if together.all():
                idle += 1
                continue

            wheel.append((z_of(*table.shares(end, start, have, together)), at, beside))
            one_knife.append(end.part.blade == start.part.blade)
            steps = [(rng.randrange(1, sweep.PLACES), rng.randrange(1, sweep.PLACES)) for _ in range(args.turns)]
            turned.append([z_of(*table.shares(end, start, have, met(end.where, np.roll(start.where, step, axis=(1, 2))))) for step in steps])

    out = [
        f"dials {dials[0].describe()} and {dials[1].describe()}, anywhere on the {args.on}"
        + (f"; marks at drawn angles, draw {args.marks_draw}" if args.marks_draw else "; the wheel as it is"),
        f"{len(cuts)} parts, {tried} pairs (end, start); the pieces of {thin} stand at fewer than {args.least} neighbours of the text; every two pieces of {idle} meet at some standing; counted {len(wheel)}",
        f"neighbours in the text {int(table.counts[:, 0].sum())}, beside {args.deals} deals; {time.time() - started:.0f} s",
    ]
    if not wheel:
        return "\n".join(out)

    here = np.array([one[0] for one in wheel])
    there = np.array(turned)
    same = np.array(one_knife)
    out.append("\nthe share at one setting, the text less its deals, as z; pairs at least so far above, and so far under:")
    for title, chosen in (("all the pairs", np.ones(len(here), dtype=bool)), ("both parts under one knife", same), ("the parts under two knives", ~same)):
        out.append(f"\n  {title} ({int(chosen.sum())}):")
        out.append("                  " + "".join(f"{step:8.0f}" for step in Z_STEPS) + "     " + "".join(f"{-step:8.0f}" for step in Z_STEPS))
        for name, found in [("the wheel", here[chosen]), *[(f"turned {turn + 1}", there[chosen, turn]) for turn in range(args.turns)]]:
            out.append(
                f"  {name:15s} "
                + "".join(f"{int((found >= step).sum()):8d}" for step in Z_STEPS)
                + "     "
                + "".join(f"{int((found <= -step).sum()):8d}" for step in Z_STEPS)
            )
    out.append("")
    out.append(
        f"  the wheel: median {np.median(here):+.2f}, most {here.max():+.2f}, least {here.min():+.2f}; turned: median {np.median(there):+.2f}, most {there.max():+.2f}, least {there.min():+.2f}"
    )

    fresh = Neighbours.of(text, [dealt(text, streams.rng(SEED, JOB, "again", draw)) for draw in range(args.again)], words)
    out.append(f"\nthe {args.show} pairs of the wheel with the text most above its deals (again: {args.again} deals they were not chosen by):")
    for z, at, beside in sorted(wheel, reverse=True)[: args.show]:
        end, start = cuts[at], cuts[beside]
        together = met(end.where, start.where)
        got, of, got_dealt, of_dealt = table.shares(end, start, table.have(end, start), together)
        out.append(f"\n  z {z:+.2f}: at one setting {got} of {of} neighbours with the pieces ({got / of:.3f}); dealt {got_dealt / max(1, of_dealt):.3f}")
        again = fresh.shares_by_deal(end, start, together)
        out.append(
            f"    again: dealt mean {again.mean():.3f}, {again.min():.3f} to {again.max():.3f}; deals with as large a share as the text or larger: {int((again >= got / of).sum())} of {len(again)}"
        )
        out.append(f"    a word ends with: {end.part.describe()}")
        out.append(f"    the next begins with: {start.part.describe()}")
        out.append("    " + ", ".join(table.shown(end, start, together, words)))
    return "\n".join(out)


def open_words(text: Text) -> list[Word]:
    """The different words without a bench, in the order of the text's types."""
    return [spellings for spellings in text.types if spellings and not ds.benched(spellings)]


def met(ends: np.ndarray, starts: np.ndarray) -> np.ndarray:
    """[piece of the end part][piece of the start part] the two are copied at some one standing."""
    return (ends.reshape(len(ends), -1).astype(np.float32) @ starts.reshape(len(starts), -1).astype(np.float32).T) > 0


def z_of(got: int, of: int, got_dealt: int, of_dealt: int) -> float:
    """The share in the text less the share in the deals, in standard errors of two shares with one chance."""
    if not of or not of_dealt:
        return 0.0

    chance = (got + got_dealt) / (of + of_dealt)
    if chance in (0.0, 1.0):
        return 0.0
    return float((got / of - got_dealt / of_dealt) / np.sqrt(chance * (1 - chance) * (1 / of + 1 / of_dealt)))


@dataclasses.dataclass(frozen=True)
class Cut:
    """What one part copies: its pieces, the standings of each, and the words that end and begin with each."""

    part: ds.Part
    pieces: tuple[knife.Letters, ...]
    where: np.ndarray
    ends: np.ndarray
    starts: np.ndarray

    @classmethod
    def of(cls, part: ds.Part, dials: tuple[knife.Marker, knife.Marker], lies_on: str, words: list[Word]) -> Cut:
        found = sweep.matrices(part, dials, lies_on)
        pieces = tuple(piece for piece, _ in found)
        where = np.stack([standings for _, standings in found]) if found else np.zeros((0, sweep.PLACES, sweep.PLACES), dtype=bool)
        ends = np.array([[any(spelling[-len(piece) :] == piece for spelling in word) for piece in pieces] for word in words], dtype=bool).reshape(
            len(words), len(pieces)
        )
        starts = np.array([[any(spelling[: len(piece)] == piece for spelling in word) for piece in pieces] for word in words], dtype=bool).reshape(
            len(words), len(pieces)
        )
        return cls(part, pieces, where, ends, starts)


@dataclasses.dataclass(frozen=True)
class Neighbours:
    """The different neighbours (a word, the word after it in the line) of a text and of its deals: [neighbour] the two words, [neighbour][0] how often in the text, [neighbour][1 + deal] in a deal."""

    first: np.ndarray
    second: np.ndarray
    counts: np.ndarray

    @classmethod
    def of(cls, text: Text, mixed: list[Text], words: list[Word]) -> Neighbours:
        index = {spellings: at for at, spellings in enumerate(words)}
        seen: dict[tuple[int, int], np.ndarray] = {}
        for column, one in enumerate([text, *mixed]):
            for line in one.lines:
                row = [one.types[one.type_of[token]] for token in line]
                for before, after in zip(row, row[1:]):
                    if before in index and after in index:
                        seen.setdefault((index[before], index[after]), np.zeros(1 + len(mixed), dtype=np.int32))[column] += 1
        pairs = list(seen)
        return cls(np.array([pair[0] for pair in pairs]), np.array([pair[1] for pair in pairs]), np.stack([seen[pair] for pair in pairs]))

    def have(self, end: Cut, start: Cut) -> np.ndarray:
        """[neighbour] the first word ends with a piece of the end part and the second begins with a piece of the start part."""
        return end.ends.any(axis=1)[self.first] & start.starts.any(axis=1)[self.second]

    def at_one(self, end: Cut, start: Cut, have: np.ndarray, together: np.ndarray) -> np.ndarray:
        """Of the neighbours that have the pieces (their places in the table): those with two such pieces copied at one standing."""
        places = np.nonzero(have)[0]
        follows = (end.ends.astype(np.float32) @ together.astype(np.float32)) > 0
        return places[(follows[self.first[places]] & start.starts[self.second[places]]).any(axis=1)]

    def shares(self, end: Cut, start: Cut, have: np.ndarray, together: np.ndarray) -> tuple[int, int, int, int]:
        """At one setting and with the pieces: in the text, and in all the deals together."""
        of = self.counts[have].sum(axis=0)
        got = self.counts[self.at_one(end, start, have, together)].sum(axis=0)
        return int(got[0]), int(of[0]), int(got[1:].sum()), int(of[1:].sum())

    def shares_by_deal(self, end: Cut, start: Cut, together: np.ndarray) -> np.ndarray:
        """Per deal the share of its neighbours with the pieces that are at one setting."""
        have = self.have(end, start)
        of = self.counts[have].sum(axis=0)[1:]
        got = self.counts[self.at_one(end, start, have, together)].sum(axis=0)[1:]
        return got / np.maximum(1, of)

    def shown(self, end: Cut, start: Cut, together: np.ndarray, words: list[Word], most: int = 10) -> list[str]:
        """The neighbours of the text at one setting, the most frequent first."""
        places = self.at_one(end, start, self.have(end, start), together)
        places = [place for place in places[np.argsort(-self.counts[places, 0], kind="stable")] if self.counts[place, 0]]
        return [f"{''.join(words[self.first[place]][0])} | {''.join(words[self.second[place]][0])} ×{self.counts[place, 0]}" for place in places[:most]]


if __name__ == "__main__":
    main()
