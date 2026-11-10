"""
Two marks as knives, no thread: is there a pair of signs of the wheel that cuts the words of a page, word after word?
Built on box.wheel.knife (what a mark on one disc cuts out of a ring on another, at which turn) and box.wheel.cut.

RemoteFox 10 Nov 2026: "mozna zadna nit neni ... mozna jak rotujes tak mas na necem zobacek a uriznes nejakou cast
podle toho kde je zobacek?"; "to nemusi byt zobacek ... zadani neni jestli tam sedi zobacek, ale jestli tam sedi
neco"; "jsem si relativne jisty, ze kolo ma minimalne jeden disk co rotuje, mozna 2"; "no tak to zkus na vic radcich".

Question  A wheel of two discs (one turns: 1|234, 12|34, 123|4). A program is two parts: a mark and the ring it
          cuts, and the kind of piece taken (whole, before the mark, after it); a word is the first part's piece and
          then the second's, both cut at one turn of the inner disc. The same two parts for every word. Which
          programs write many words of the pages, and do the special signs of the wheel (the beaks v, x, 169v, 170,
          171, 171', 172: 36 marks) do it better than marks standing anywhere?
Measure   sieve: per program the words (tokens) it writes at some turn of a grid of 0.05 degrees, the turn free
          for every word. The best programs are then read line by line with exact arcs (read): the words written,
          the longest run of them in a line, and of the neighbouring written words how many share a turn (the disc
          did not have to move between them).
Null      the same code with every mark moved to an angle drawn evenly on its own ring (box.control.streams): the
          same discs, the same number of marks, the same wheel under them. NULL_DRAWS draws; the best program of
          the real marks beside the best of every draw.
Rules     the sign under the mark goes with the piece before it, after it, or is left out (box.wheel.cut BEFORE,
          AFTER, SKIP), one rule for a run.
Limits    a count with a free turn for every word is a necessary condition, not a reading: a word of two pieces
          gives one free number two conditions, so chance alone writes some. --min-piece 2 drops pieces of one sign
          (every letter stands alone on the wheel somewhere). A wheel of three discs is not solved here.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/knife_sieve.py sieve --pages f66r,f58r > results/2026-11-10_knife_sieve/sieve_f66r_f58r_run.txt
"""

from __future__ import annotations

import sys
import time
import argparse
import itertools
import collections
from dataclasses import replace
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from vm2 import lattices
from vm2 import segments
from box.wheel import cut
from box.wheel import arcs
from box.wheel import knife
from box.control import streams

SEED = 20261110
STEP = 0.05
BINS = round(360 / STEP)
LAYOUTS = ("1|234", "12|34", "123|4")
UNDERS = (cut.BEFORE, cut.AFTER, cut.SKIP)
NULL_DRAWS = 20
SPELLINGS = 16
TOP = 8


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages)
    print(sources.banner(*[sources.page(name) for name in pages]))
    print(f"{len(text.words)} words in {len(text.lines)} lines on {', '.join(pages)}; {len(text.types)} word types, {sum(1 for kind in text.types if not kind)} with a sign off the wheel")
    print(f"pieces of at least {args.min_piece} sign(s); grid {STEP} degrees; null: {args.draws} draws of the marks' angles")

    layouts = [name.strip() for name in args.layouts.split(",")]
    unders = [name.strip() for name in args.unders.split(",")]
    progress = report.Progress(report.job_name(), total=len(layouts) * len(unders) * (1 + args.draws), part="knife_sieve", unit="wheel")
    started = time.perf_counter()
    for layout, under in itertools.product(layouts, unders):
        rule = cut.Rule(cut.SIGN, under)
        marks = knife.markers()
        real = Sieve(layout, rule, marks, args.min_piece).counts(text)
        progress.advance()
        tops = []
        for draw in range(args.draws):
            rng = streams.rng(SEED, "knife_sieve", layout, under, draw)
            moved = tuple(replace(mark, angle=rng.uniform(0, 360)) for mark in marks)
            tops.append(int(Sieve(layout, rule, moved, args.min_piece).counts(text).max()))
            progress.advance()
        print()
        print(describe_sieve(layout, rule, marks, real, tops, text, args.min_piece))
        if args.read:
            for program in best_programs(layout, marks, real, args.read):
                print()
                print(describe_reading(layout, rule, program, text, args.min_piece))
    progress.finish()
    print(f"\n{time.perf_counter() - started:.0f} s")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("command", choices=("sieve",))
    parser.add_argument("--pages", default="f66r,f58r", help="pages in his reading (box.sources), comma-separated")
    parser.add_argument("--layouts", default=",".join(LAYOUTS), help="wheels of two discs")
    parser.add_argument("--unders", default=",".join(UNDERS), help="where the sign under the mark goes (box.wheel.cut)")
    parser.add_argument("--min-piece", type=int, default=1, help="the fewest signs a piece may have")
    parser.add_argument("--draws", type=int, default=NULL_DRAWS, help="draws of the null")
    parser.add_argument("--read", type=int, default=2, help="how many of the best programs are read line by line")
    return parser.parse_args()


def describe_sieve(layout: str, rule: cut.Rule, marks: tuple[knife.Marker, ...], counts: np.ndarray, null_tops: list[int], text: Text, min_piece: int) -> str:
    parts = parts_of(layout, marks)
    total = len(text.words)
    out = [f"== discs {layout}, the sign under the mark: {rule.under}; {len(parts)} parts, {len(parts) ** 2} programs"]
    out.append(f"   words written by a program: median {int(np.median(counts))}, 99th percentile {int(np.percentile(counts, 99))}, best {int(counts.max())} of {total}")
    if null_tops:
        beaten = sum(top >= counts.max() for top in null_tops)
        out.append(f"   null (marks anywhere): best program of a draw {min(null_tops)} to {max(null_tops)}, median {int(np.median(null_tops))}; {beaten} of {len(null_tops)} draws reach the real best")
    order = np.argsort(counts, axis=None)[::-1][:TOP]
    for flat in order:
        first, second = divmod(int(flat), len(parts))
        out.append(f"   {int(counts[first, second]):4d}  {parts[first].describe()}  +  {parts[second].describe()}")
    return "\n".join(out)


def best_programs(layout: str, marks: tuple[knife.Marker, ...], counts: np.ndarray, how_many: int) -> list[tuple[knife.Part, knife.Part]]:
    parts = parts_of(layout, marks)
    order = np.argsort(counts, axis=None)[::-1][:how_many]
    return [(parts[int(flat) // len(parts)], parts[int(flat) % len(parts)]) for flat in order]


def describe_reading(layout: str, rule: cut.Rule, program: tuple[knife.Part, knife.Part], text: Text, min_piece: int = 1) -> str:
    """
    The program read line by line with exact arcs: every word with the turn of the inner disc that writes it (the
    middle of its first arc), `~word` where no turn does, `=` in front of a word that shares a turn with the written
    word before it.
    """
    out = [f"-- {program[0].describe()}  +  {program[1].describe()}   (discs {layout}, {rule.under}, pieces of at least {min_piece})"]
    written = still = pairs = longest = 0
    for line, members in enumerate(text.lines):
        shown = []
        before: tuple[arcs.Arc, ...] = ()
        run = 0
        for word in members:
            here = arcs.merged([one for spelling in text.types[text.type_of[word]] for one in knife.writes(layout, program, spelling, rule, min_piece)])
            if not here:
                shown.append(f"~{text.words[word]}")
                before, run = (), 0
                continue

            held = any(arcs.meet(one, other) is not None for one in before for other in here)
            written += 1
            run += 1
            longest = max(longest, run)
            pairs += bool(before)
            still += held
            shown.append(f"{'=' if held else ''}{text.words[word]}({arcs.middle(here[0]):.1f})")
            before = here
        if any(not item.startswith("~") for item in shown):
            out.append(f"   {text.names[line]:9s} " + " ".join(shown))
    out.append(f"   written {written} of {len(text.words)} words; longest run in a line {longest}; of {pairs} neighbouring written pairs {still} share a turn")
    return "\n".join(out)


def parts_of(layout: str, marks: tuple[knife.Marker, ...]) -> list[knife.Part]:
    return [knife.Part(blade, kind) for blade in knife.knives(layout, marks) for kind in knife.KINDS]


def raster(found: tuple[arcs.Arc, ...]) -> np.ndarray:
    """The bins of the grid whose middle lies in one of the arcs."""
    out = np.zeros(BINS, dtype=bool)
    for low, high in found:
        first = int(np.ceil(low / STEP - 0.5))
        last = int(np.ceil(high / STEP - 0.5))
        out[np.arange(first, last) % BINS] = True
    return out


class Sieve:
    """The parts of a wheel of two discs under a rule, every piece each can cut as bins of the turn of the inner disc."""

    def __init__(self, layout: str, rule: cut.Rule, marks: tuple[knife.Marker, ...], min_piece: int = 1) -> None:
        self.parts = parts_of(layout, marks)
        by_piece: dict[knife.Letters, list[tuple[int, np.ndarray]]] = collections.defaultdict(list)
        for index, part in enumerate(self.parts):
            for letters, kind in knife.reach(part.knife, rule):
                if kind == part.kind and len(letters) >= min_piece:
                    by_piece[letters].append((index, raster(knife.turns(layout, part, letters, rule))))
        self.rows = {letters: np.array([index for index, _ in found]) for letters, found in by_piece.items()}
        self.bins = {letters: np.stack([bins for _, bins in found]) for letters, found in by_piece.items()}

    def counts(self, text: Text) -> np.ndarray:
        """[first part, second part]: the tokens of the text the program writes at some turn of the grid."""
        size = len(self.parts)
        out = np.zeros((size, size), dtype=np.int32)
        tokens = collections.Counter(text.type_of)
        for kind, spellings in enumerate(text.types):
            written = np.zeros((size, size), dtype=bool)
            for spelling in spellings:
                for at in range(1, len(spelling)):
                    head, tail = spelling[:at], spelling[at:]
                    if head not in self.rows or tail not in self.rows:
                        continue
                    used = self.bins[head].any(axis=0) & self.bins[tail].any(axis=0)
                    if not used.any():
                        continue
                    meets = self.bins[head][:, used].astype(np.float32) @ self.bins[tail][:, used].astype(np.float32).T > 0
                    written[np.ix_(self.rows[head], self.rows[tail])] |= meets
            out += written * tokens[kind]
        return out


@dataclass
class Text:
    """
    The words of some pages by line: the words as written, the name of every line and its words, and per word its
    type: the spellings of the word in the signs of the wheel (empty when a sign of it stands nowhere on the wheel).
    """

    words: list[str]
    names: list[str]
    lines: list[list[int]]
    types: list[tuple[knife.Letters, ...]]
    type_of: list[int]

    @classmethod
    def of(cls, pages: list[str]) -> Text:
        lay = segments.layout(pages, segments.Spec("line"))
        on_wheel = {atom.text for ring in cut.ROUND_RINGS for atoms in cut.ring_atoms(ring, cut.SIGN) for atom in atoms}
        types: dict[tuple[knife.Letters, ...], int] = {}
        type_of = []
        lines: list[list[int]] = [[] for _ in lay.lines]
        for index, word in enumerate(lay.words):
            found = tuple(spelling for spelling in spellings_of(lattices.chains_of(word)) if set(spelling) <= on_wheel)
            type_of.append(types.setdefault(found, len(types)))
            lines[int(lay.line[index])].append(index)
        return cls([word.written for word in lay.words], list(lay.lines), lines, list(types), type_of)


def spellings_of(chains: list) -> list[knife.Letters]:
    """Every reading of a word as signs in a row (the options of its units multiplied out, at most SPELLINGS a chain)."""
    out: dict[knife.Letters, None] = {}
    for chain in chains:
        options = [[letters for letters, _ in unit] for unit in chain]
        for chosen in itertools.islice(itertools.product(*options), SPELLINGS):
            out[tuple(sign for letters in chosen for sign in letters)] = None
    return list(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
