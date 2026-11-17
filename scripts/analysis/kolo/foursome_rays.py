"""
Four letters, one in each copy of the row, and what lies above and below them while the wheel stands.

RemoteFox 17 Nov 2026: "co kdyz se to sifruje tak ze se z kazdy abecedy na kole 2 vezme jedno pismeno, takze budeme
delat 4 pismena najednou kazdy ve svym kvadrantu"; "napad byl spis ze proste priradis pismeno, ne ze na nej jedes
zobackem, proste pri nejaky rotaci kol se podivas co je pod / nad tema pismenama a to pak opisujes". The letters do
not turn anything (dial_foursome.py turns a disc at every letter): the rings stand at some turn, a letter is a sign
of the row, and what is copied is what the ray through that sign crosses on the rings above and below it.

Program   the row stands; two of the rings 1, 3, 4 are turned (`--turning`), the third stands as drawn. A setting is
          a turn of each turning ring that puts its bare beak `v` on the middle of a sign of the row (68 turns a
          ring; RemoteFox 10 Nov 2026: "určitě se nenastavují na uhel, ale na znak"; which mark is set is the
          agent's choice). The k-th letter of a foursome is a sign of the k-th quarter of the turn (1234 round the
          row), whichever of its 17 signs; it writes one piece the ray through the middle of the sign cuts on one of
          the three rings. The pieces (`--pieces`): `whole` the whole item; `cut` also the part before or after the
          ray, the sign under it on its side, left out, or where more of it lies; `any` also that sign by itself.
          A word is letters in a row; the count runs on from word to word (`on`) or a word is a foursome and
          its first letter is set in the first quarter of the turn (`word`). A bench is read as a flag on its
          gallows (dial_quarters.py).
Step      RemoteFox 17 Nov 2026: "jo, a pak proste otocis necim"; 10 Nov 2026: "po každém slově otočím tenhle disk
          o písmeno a tenhle o dva, nebo tak něco (jasný pattern, co se bude opakovat na celou řádku)". After
          every word each turning ring moves on by a fixed number of signs of the row, 0, 1 or 2 either way: one
          rule for all the pages, the setting a line begins with free. That the step comes after a word and
          not after a foursome inside one is the agent's narrowing; with the count `word` the two are the same.
Measure   the words written in a row from the place in the foursome the word before ended on, free at the start of
          a line and after a word not written. `line`: every line held at its best setting (RemoteFox 11 Nov 2026 of
          f66r: "asi meni nastaveni po kazdym radku"); `page`: every page held at its best setting; `step`: every line from its
          best first setting under the best rule of the step.
Null      the other turns of four different quarters: the same search, the same freedom, the quarters in another
          order (two of the six go round the row); and the turns that hold one quarter.
Control   `plant`: lines written under a setting drawn per line with the turn 1234, clean, a letter whose ray cuts
          no piece left out and counted. The true turn must write all of it and the others less.
Text      his readings (box.sources), every word with its spellings in the signs of the wheel.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py plant --pieces cut > results/<dir>/foursome_rays_plant_cut_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py run --pieces cut --turning 3,4 > results/<dir>/foursome_rays_cut_34_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
import functools
import collections

import numpy as np

from box import sources
from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo.line_ways import SEED
from analysis.kolo.knife_sieve import Text
from analysis.kolo import dial_foursome as foursome
from analysis.kolo import dial_quarters as quarters

PAGES = "f66r,f58r,f49v,f85r1"
RINGS = (1, 3, 4)
BEAKS = {1: 0, 3: 30, 4: 1}
PIECES = {
    "whole": ((cut.WHOLE, cut.SKIP),),
    "cut": tuple(one for one in ds.PIECES if one[0] != cut.ON),
    "any": ds.PIECES,
}
PLACES = dialing.PLACES
SETTINGS = PLACES * PLACES
# The two rings that turn, for the whole run (set once in main; the kept pieces of a ring depend on it).
TURNING: tuple[int, int] = (3, 4)
QUARTERS = foursome.FOURSOME
SIGNS = dialing.QUARTER
FREE = (1 << QUARTERS) - 1
LETTERS = (2, 2, 3, 3, 4)
LINES = 120
LINE = 9
STEPS = tuple((first, second) for first in range(-2, 3) for second in range(-2, 3) if (first, second) != (0, 0))
HELD = (0, 0)
Word = tuple[str, ...]
Offer = tuple[frozenset[Word], ...]


def main() -> None:
    args = parse_args()
    turning = tuple(int(ring) for ring in args.turning.split(","))
    if len(turning) != 2 or not set(turning) <= set(RINGS):
        raise ValueError(f"two of the rings {RINGS} turn, not {args.turning!r}")

    global TURNING
    TURNING = turning
    turns = foursome.turns_of("different", args.count)
    if args.command == "plant":
        rng = streams.rng(SEED, "foursome_rays", "plant", args.pieces, args.turning, args.draw)
        step = tuple(int(one) for one in args.step.split(","))
        lines, lost = write(turning, args.pieces, rng, args.lines, args.count, step)
        letters = sum(len(word) for line in lines for word in line)
        print(
            f"a text of {len(lines)} lines written with the turn 1234, a setting drawn per line, the step after a word {step}; the count: {args.count}; the pieces: {args.pieces}; rings {turning} turn"
        )
        print(f"  {sum(len(line) for line in lines)} words, {letters} signs, {lost} letters left out with no piece on their ray")
        print(f"  it begins: {' '.join(''.join(word) for word in lines[0])}")
        print(describe([[(word,) for word in line] for line in lines], [0] * len(lines), turning, args.pieces, turns, args.count))
        return

    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    print(f"the count: {args.count}; the pieces: {args.pieces}; rings {turning} turn, ring {standing(turning)} stands as drawn")
    lines = [[quarters.unbenched(text.types[text.type_of[token]], foursome.BENCH) for token in line] for line in text.lines]
    page_of = [pages.index(name.split(".")[0]) for name in text.names]
    print(describe(lines, page_of, turning, args.pieces, turns, args.count))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="the words of the pages written under the best setting of a line and of a page, per turn of the quarters")
    run.add_argument("--pages", default=PAGES)
    plant = commands.add_parser("plant", help="write lines under drawn settings with the turn 1234 and read them under every turn")
    plant.add_argument("--lines", type=int, default=LINES)
    plant.add_argument("--draw", type=int, default=0)
    plant.add_argument("--step", default="0,0", help="the signs of the row each turning ring moves on by after a word")
    for command in (run, plant):
        command.add_argument("--pieces", choices=tuple(PIECES), default="cut")
        command.add_argument("--count", choices=foursome.COUNTS, default=foursome.ON)
        command.add_argument("--turning", default="3,4", help="the two rings that turn, of 1, 3, 4; the third stands as drawn")
    return parser.parse_args()


def describe(lines: list[list[tuple[Word, ...]]], page_of: list[int], turning: tuple[int, int], pieces: str, turns: list[foursome.Turn], count: str) -> str:
    """Per turn of the quarters: the words written in rows with every line held at its best setting, every page at its best, and every line under the best rule of the step."""
    known: dict[tuple[Word, ...], dict[foursome.Turn, np.ndarray]] = {}
    for line in lines:
        for spellings in line:
            if spellings not in known:
                known[spellings] = moves(spellings, turning, pieces, turns)
    words = sum(len(line) for line in lines)
    out = [
        f"  {len(lines)} lines, {words} words, {len(known)} different; {SETTINGS} settings, {len(STEPS)} rules of the step",
        "  turn | held, by the line | held, by the page | the best step, by the line (the rule) | never written",
    ]
    for turn in turns:
        moved_lines = [[known[spellings][turn] for spellings in line] for line in lines]
        by_line = [in_rows(moved, HELD, count) for moved in moved_lines]
        by_page = collections.defaultdict(lambda: np.zeros((PLACES, PLACES), dtype=int))
        for page, found in zip(page_of, by_line):
            by_page[page] += found
        stepped = {step: sum(int(in_rows(moved, step, count).max()) for moved in moved_lines) for step in STEPS}
        best = max(stepped, key=stepped.get)
        never = sum(1 for line in lines for spellings in line if not known[spellings][turn].any())
        name = foursome.name_of(turn)
        out.append(
            f"  {name}{' *' if foursome.is_round(name) else '  '} | {sum(int(found.max()) for found in by_line):5d} | {sum(int(found.max()) for found in by_page.values()):5d} "
            f"| {stepped[best]:5d} ({best[0]:+d},{best[1]:+d}) | {never:5d}"
        )
    return "\n".join(out)


def in_rows(moved: list[np.ndarray], step: tuple[int, int], count: str) -> np.ndarray:
    """[setting of the first turning ring][of the second] after the last word: the words of a line written in a row (module, Measure) when every word is followed by the step."""
    free = FREE if count == foursome.ON else 1
    places = np.full((PLACES, PLACES), free, dtype=np.uint16)
    written = np.zeros((PLACES, PLACES), dtype=int)
    for move in moved:
        after = follow(move, places)
        if count == foursome.WORD:
            after = (after != 0).astype(np.uint16)
        written += after != 0
        places = np.where(after != 0, after, free).astype(np.uint16)
        if step != HELD:
            places = np.roll(places, step, axis=(0, 1))
            written = np.roll(written, step, axis=(0, 1))
    return written


def follow(move: np.ndarray, places: np.ndarray) -> np.ndarray:
    """The places in the foursome the next word begins at, as bits, from those this word may begin at; 0 where it is not written."""
    out = np.zeros_like(places)
    for place in range(QUARTERS):
        begun = (places >> place) & 1
        out |= np.where(begun == 1, (move >> (QUARTERS * place)) & FREE, 0).astype(np.uint16)
    return out


def moves(spellings: tuple[Word, ...], turning: tuple[int, int], pieces: str, turns: list[foursome.Turn]) -> dict[foursome.Turn, np.ndarray]:
    """
    Per turn of the quarters, [setting of the first turning ring][of the second]: bit 4 * k + m is set when the word
    (any of its spellings), its first letter the k-th of a foursome, is written with the next letter the m-th.
    """
    out = {turn: np.zeros((PLACES, PLACES), dtype=np.uint16) for turn in turns}
    still = standing(turning)
    for word in spellings:
        spans = {ring: spans_of(word, ring, pieces) for ring in RINGS}
        kinds = {ring: sorted(set(spans[ring].values()), key=repr) for ring in turning}
        index = {ring: np.array([kinds[ring].index(spans[ring][at]) for at in range(PLACES)]) for ring in turning}
        drawn = spans[still][0]
        for turn in turns:
            table = np.zeros((len(kinds[turning[0]]), len(kinds[turning[1]])), dtype=np.uint16)
            for at, first in enumerate(kinds[turning[0]]):
                for beside, second in enumerate(kinds[turning[1]]):
                    joined = tuple(tuple(a | b | c for a, b, c in zip(first[quarter], second[quarter], drawn[quarter])) for quarter in range(QUARTERS))
                    table[at, beside] = moved(len(word), joined, turn)
            out[turn] |= table[index[turning[0]][:, None], index[turning[1]][None, :]]
    return out


def moved(length: int, ends: tuple[tuple[int, ...], ...], turn: foursome.Turn) -> int:
    """The bits of moves() for one setting: `ends[quarter][start]` are the ends, as bits, of the pieces a letter of that quarter writes from `start`."""
    out = 0
    for first in range(QUARTERS):
        reach = [0] * QUARTERS
        reach[first] = 1
        for start in range(length):
            for place in range(QUARTERS):
                if reach[place] >> start & 1:
                    reach[(place + 1) % QUARTERS] |= ends[turn[place]][start]
        for place in range(QUARTERS):
            if reach[place] >> length & 1:
                out |= 1 << (QUARTERS * first + place)
    return out


@functools.cache
def spans_of(word: Word, ring: int, pieces: str) -> dict[int, tuple[tuple[int, ...], ...]]:
    """Per setting of the ring (0 alone is the ring as drawn when it stands): per quarter and start in the word, the ends (as bits) of the pieces the ring offers there."""
    out = {}
    for at in range(PLACES):
        offer = offered(ring, at, pieces)
        out[at] = tuple(
            tuple(sum(1 << end for end in range(start + 1, len(word) + 1) if word[start:end] in offer[quarter]) for start in range(len(word)))
            for quarter in range(QUARTERS)
        )
    return out


@functools.cache
def offered(ring: int, setting: int, pieces: str) -> Offer:
    """Per quarter of the row the pieces the rays through its 17 signs cut on the ring, the ring's beak on the sign `setting` of the row (setting 0 of a standing ring: as drawn)."""
    return tuple(frozenset(piece for sign in range(SIGNS) for piece in on_ray(ring, setting, pieces)[quarter * SIGNS + sign]) for quarter in range(QUARTERS))


@functools.cache
def on_ray(ring: int, setting: int, pieces: str) -> tuple[frozenset[Word], ...]:
    """[place of the row] the pieces the ray through the middle of that sign cuts on the ring at the setting."""
    angles = (dialing.place_angles() - turn_of(ring, setting)) % 360
    out = []
    for crossing in cut.crossings(ring, angles, cut.SIGN):
        found = (dialing.piece_of(crossing, kind, cut.Rule(cut.SIGN, under)) for kind, under in PIECES[pieces])
        out.append(frozenset(piece for piece in found if piece))
    return tuple(out)


def turn_of(ring: int, setting: int) -> float:
    """The turn that puts the ring's beak on the sign `setting` of the row; a standing ring is asked for setting 0 only and stands as drawn."""
    if ring not in TURNING:
        return 0.0

    return float(dialing.place_angles()[setting] - beak(ring).angle)


@functools.cache
def beak(ring: int) -> knife.Marker:
    return next(mark for mark in knife.markers(rings=(ring,)) if mark.place == BEAKS[ring])


def standing(turning: tuple[int, int]) -> int:
    return next(ring for ring in RINGS if ring not in turning)


def write(
    turning: tuple[int, int], pieces: str, rng: random.Random, lines: int, count: str = foursome.ON, step: tuple[int, int] = HELD
) -> tuple[list[list[Word]], int]:
    """Lines of words written under the turn 1234, a setting drawn per line and moved on by the step after every word; the letters left out counted (module, Control)."""
    still = standing(turning)
    out = []
    lost = 0
    for _ in range(lines):
        setting = {turning[0]: rng.randrange(PLACES), turning[1]: rng.randrange(PLACES), still: 0}
        at = 0
        line: list[Word] = []
        while len(line) < LINE:
            if count == foursome.WORD:
                at = 0
            word: list[str] = []
            for _ in range(rng.choice(LETTERS)):
                place = (at % QUARTERS) * SIGNS + rng.randrange(SIGNS)
                found = [piece for ring in RINGS for piece in sorted(on_ray(ring, setting[ring], pieces)[place])]
                if not found:
                    lost += 1
                    continue

                word += rng.choice(found)
                at += 1
            if not word:
                continue

            line.append(tuple(word))
            for ring, by in zip(turning, step):
                setting[ring] = (setting[ring] + by) % PLACES
        out.append(line)
    return out, lost


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
