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
          (every letter stands alone on the wheel somewhere).

hold: a wheel of three discs, one of them carries the words (RemoteFox 10 Nov 2026: "ta ilustrace dole na 66
naznacuje ze disky jsou 3; jeden staticky, a dva na tom"; "urcite se nenastavuji na uhel, ale na znak"; "samozrejme ze
pokud si u kazdeho slova otocis vsechny disky jak chces, tak ti vzdycky vyjde neco"; "co kdyz proste nastavis neco ...
na pismeno co chces zasifrovat ... pak nejake dalsi zobacky a rotace dalsich disku rikaji co mas uriznout z ktereho
slova, proste to jen opises z tech prstencu").

Question  Three discs (1|2|34, 1|23|4, 12|3|4). A program is two parts between different pairs of discs. Two free
          turns meet the two conditions of nearly every word, so the count of words says nothing; and moving a mark
          along its disc only turns the whole picture, so which sign the mark is says nothing either
          (box.wheel.knife, Markers): what a setting is called depends on the mark, what is written does not. What
          is left to ask: with two discs set once for a line and the third alone turning from word to word, how many
          words of the line are written? Which rings are cut, by a mark of which disc, and which disc carries?
Measure   per program (the disc of the mark, the ring cut and the kind of piece, twice) and carrying disc: per line
          the most words written at one setting of the two other discs (knife.most_held, exact by arcs). held: the
          sum of it over the lines where it is two or more; lines: the lines where it is three or more; most: the
          best line. The best are read line by line: the setting as what lies under the cut that stands, every word
          with what lies under both cuts.
Nulls     places: the same code with every item of every ring moved to an angle drawn evenly (the same items, so the
          same words written; only what lies under what changes): does it come from the wheel as drawn?
          order: the words of the pages in a drawn order, lines of the same lengths: does it come from which words
          share a line? Each program beside its own null.
Limits    when the knife that stands lies between the two standing discs, the words of a line share a setting
          exactly when they share that piece, whatever the wheel looks like (the places null then changes nothing);
          only the order null speaks there. The program and the carrier are chosen after the count: a best of
          several hundred is compared with the best of each draw, not with its own null alone.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/knife_sieve.py sieve --pages f66r,f58r > results/2026-11-10_knife_sieve/sieve_f66r_f58r_run.txt
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/knife_sieve.py hold --pages f66r,f58r,f49v,f85r1 > results/2026-11-10_knife_hold/hold_four_pages_run.txt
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
from box.wheel import disc
from box.wheel import knife
from box.control import streams

SEED = 20261110
STEP = 0.05
BINS = round(360 / STEP)
LAYOUTS = ("1|234", "12|34", "123|4")
THREE_DISCS = ("1|2|34", "1|23|4", "12|3|4")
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

    started = time.perf_counter()
    if args.command == "sieve":
        sieve(args, text)
    if args.command == "hold":
        hold(args, text)
    print(f"\n{time.perf_counter() - started:.0f} s")


def sieve(args: argparse.Namespace, text: Text) -> None:
    print(f"pieces of at least {args.min_piece} sign(s); grid {STEP} degrees; null: {args.draws} draws of the marks' angles")
    layouts = [name.strip() for name in (args.layouts or ",".join(LAYOUTS)).split(",")]
    unders = [name.strip() for name in args.unders.split(",")]
    progress = report.Progress(report.job_name(), total=len(layouts) * len(unders) * (1 + args.draws), part="knife_sieve", unit="wheel")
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


def hold(args: argparse.Namespace, text: Text) -> None:
    carriers = tuple(int(one) for one in args.carriers.split(","))
    print(f"pieces of at least {args.min_piece} sign(s); the disc that carries: one of {', '.join(map(str, carriers))}; nulls: {args.draws} draws of the items' places, {args.draws} of the words' order")
    layouts = [name.strip() for name in (args.layouts or ",".join(THREE_DISCS)).split(",")]
    unders = [name.strip() for name in args.unders.split(",")]
    lines = [[text.type_of[word] for word in members] for members in text.lines]
    progress = report.Progress(report.job_name(), total=len(layouts) * len(unders) * (1 + 2 * args.draws), part="knife_hold", unit="wheel")
    for layout, under in itertools.product(layouts, unders):
        rule = cut.Rule(cut.SIGN, under)
        wheel = ThreeDiscs(layout, rule, args.min_piece)
        found = wheel.stands(text)
        real = settings(found, lines, carriers)
        progress.advance()
        places, order = [], []
        for draw in range(args.draws):
            rng = streams.rng(SEED, "knife_hold", "places", layout, under, draw)
            moved = {ring: tuple(rng.uniform(0, 360) for _ in cut.ring_atoms(ring, cut.SIGN)) for ring in cut.ROUND_RINGS}
            places.append(settings(ThreeDiscs(layout, rule, args.min_piece, moved).stands(text), lines, carriers))
            progress.advance()
            rng = streams.rng(SEED, "knife_hold", "order", layout, under, draw)
            drawn = list(text.type_of)
            rng.shuffle(drawn)
            order.append(settings(found, [[drawn[word] for word in members] for members in text.lines], carriers))
            progress.advance()
        print()
        print(describe_hold(layout, rule, wheel, real, places, order))
        for program, carrier in sorted(real, key=lambda key: real[key].rank(), reverse=True)[: args.read]:
            print()
            print(describe_settings(wheel, program, carrier, found[program], text))
    progress.finish()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("command", choices=("sieve", "hold"))
    parser.add_argument("--pages", default="f66r,f58r", help="pages in his reading (box.sources), comma-separated")
    parser.add_argument("--layouts", default="", help=f"the discs: {','.join(LAYOUTS)} for sieve, {','.join(THREE_DISCS)} for hold")
    parser.add_argument("--carriers", default="1,2", help="hold: the discs tried as the one that turns from word to word")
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


def describe_hold(layout: str, rule: cut.Rule, wheel: ThreeDiscs, real: dict[Carried, Row], places: list[dict[Carried, Row]], order: list[dict[Carried, Row]]) -> str:
    out = [f"== discs {layout}, the sign under the mark: {rule.under}; {len(wheel.parts)} parts, {len(wheel.programs)} programs between different pairs of discs, {len({program for program, _ in real})} write a word"]
    for name, pick in (("held", lambda row: row.held), ("lines", lambda row: row.lines), ("most", lambda row: row.most)):
        best = lambda scores, pick=pick: max((pick(row) for row in scores.values()), default=0)
        line = f"   best {name} of a program: {best(real)}"
        for null, draws in (("places", places), ("order", order)):
            if draws:
                tops = [best(scores) for scores in draws]
                line += f"; {null} null {min(tops)} to {max(tops)}, {sum(top >= best(real) for top in tops)} of {len(tops)} draws reach it"
        out.append(line)
    out.append(f"   {'held':>5} {'places':>9} {'order':>9}  {'lines':>5} {'places':>9} {'order':>9}  {'most':>4} {'written':>7}   program (own nulls: median, highest)")
    for key in sorted(real, key=lambda key: real[key].rank(), reverse=True)[:TOP]:
        row = real[key]
        own = lambda draws, pick, key=key: f"{int(np.median([pick(scores.get(key, NOTHING)) for scores in draws])):>4},{max(pick(scores.get(key, NOTHING)) for scores in draws):>4}" if draws else f"{'-':>9}"
        held = f"{row.held:5d} {own(places, lambda row: row.held)} {own(order, lambda row: row.held)}"
        lines = f"{row.lines:5d} {own(places, lambda row: row.lines)} {own(order, lambda row: row.lines)}"
        out.append(f"   {held}  {lines}  {row.most:4d} {row.written:7d}   {wheel.describe(key[0])};  disc {key[1]} carries")
    return "\n".join(out)


def describe_settings(wheel: ThreeDiscs, program: Program, carrier: int, by_type: dict[int, tuple[knife.Stand, ...]], text: Text) -> str:
    """
    The program read line by line with one disc carrying: the lines where one setting of the two other discs writes
    three words or more. Every written word with what lies under its two cuts (the sign and its item; behind / the
    sign of the row on the same ray when ring 2 shares the disc of the cut ring), `~word` not written at the setting.
    """
    out = [f"-- {wheel.describe(program)};  disc {carrier} carries   (discs {wheel.layout}, {wheel.rule.under})"]
    parts = [wheel.parts[index] for index in program]
    for line, members in enumerate(text.lines):
        found = [by_type.get(text.type_of[word], ()) for word in members]
        lead, written = knife.most_held(found, carrier)
        if sum(written) < 3:
            continue

        shown = []
        for word, stands, here in zip(members, found, written):
            if not here:
                shown.append(f"~{text.words[word]}")
                continue

            stand = next(stand for stand in stands if any(arcs.holds(one, lead) for one in knife.shadow(stand, carrier)))
            stood = disc.Wheel(wheel.layout, turns=knife.stood(stand, carrier, lead))
            shown.append(f"{text.words[word]}({' | '.join(under_cut(wheel, stood, part) for part in parts)})")
        out.append(f"   {text.names[line]:9s} {sum(written)} of {len(members)}:  " + "  ".join(shown))
    return "\n".join(out)


def under_cut(wheel: ThreeDiscs, stood: disc.Wheel, part: knife.Part) -> str:
    """What lies under the part's cut as the wheel stands: the sign and its item, and the sign of the row on that ray."""
    crossing = knife.under(stood, part.knife, cut.SIGN)
    said = "gap" if crossing.item is None else f"{''.join(atom.text for atom in crossing.through) or '-'} of {crossing.item.text}"
    if part.knife.ring == ROW or wheel.of[part.knife.ring] != wheel.of[ROW]:
        return said

    (row,) = cut.cross(ROW, stood.frame(ROW, knife.line(stood, part.knife.marker)), cut.SIGN)
    return said + (" / gap" if row.item is None else f" / {row.item.text} q{row.place // ROW_SIGNS + 1}")


def settings(found: dict[Program, dict[int, tuple[knife.Stand, ...]]], lines: list[list[int]], carriers: tuple[int, ...]) -> dict[Carried, Row]:
    """Per program and carrying disc what the lines (each a list of word types) give at one setting of the two other discs."""
    out = {}
    for program, by_type in found.items():
        shared = [[by_type.get(kind, ()) for kind in types] for types in lines if sum(kind in by_type for kind in types) > 1]
        written = sum(kind in by_type for types in lines for kind in types)
        for carrier in carriers:
            counts = [sum(knife.most_held(row, carrier)[1]) for row in shared]
            out[(program, carrier)] = Row(written, sum(count for count in counts if count > 1), sum(count > 2 for count in counts), max(counts, default=0))
    return out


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


class ThreeDiscs:
    """
    The programs of two parts of a wheel of three discs whose parts lie between different pairs of discs. One mark
    stands for every mark of its disc (its place on the disc changes no row). `moved`: per ring the items each moved
    by so many degrees (knife.reach), the places null.
    """

    def __init__(self, layout: str, rule: cut.Rule, min_piece: int = 1, moved: dict[int, tuple[float, ...]] | None = None) -> None:
        self.layout = layout
        self.rule = rule
        self.of = knife.disc_of(layout)
        marks = {self.of[mark.ring]: mark for mark in reversed(knife.markers())}
        self.parts = [knife.Part(knife.Knife(marks[marked], ring), kind) for marked in sorted(marks) for ring in cut.ROUND_RINGS if self.of[ring] != marked for kind in knife.KINDS]
        self.tables = []
        for part in self.parts:
            shifts = moved[part.knife.ring] if moved else ()
            pieces = [letters for letters, kind in knife.reach(part.knife, rule, shifts) if kind == part.kind and len(letters) >= min_piece]
            self.tables.append({letters: knife.stand_of(layout, part, letters, rule, shifts) for letters in pieces})
        pair = [frozenset((self.of[part.knife.marker.ring], self.of[part.knife.ring])) for part in self.parts]
        self.programs = [(first, second) for first in range(len(self.parts)) for second in range(len(self.parts)) if pair[first] != pair[second]]
        self.holders: dict[knife.Letters, list[int]] = collections.defaultdict(list)
        for index, table in enumerate(self.tables):
            for letters in table:
                self.holders[letters].append(index)

    def stands(self, text: Text) -> dict[Program, dict[int, tuple[knife.Stand, ...]]]:
        """Per program and word type of the text the standings of the wheel that write it (only what is written)."""
        allowed = set(self.programs)
        out: dict[Program, dict[int, list[knife.Stand]]] = collections.defaultdict(lambda: collections.defaultdict(list))
        for kind, spellings in enumerate(text.types):
            for spelling in spellings:
                for head, tail in knife.split(spelling, 2):
                    for first in self.holders.get(head, ()):
                        for second in self.holders.get(tail, ()):
                            if (first, second) in allowed:
                                out[(first, second)][kind].append(knife.met(self.tables[first][head], self.tables[second][tail]))
        return {program: {kind: tuple(found) for kind, found in by_type.items()} for program, by_type in out.items()}

    def describe(self, program: Program) -> str:
        said = [f"{part.kind} of ring {part.knife.ring} under a mark of disc {self.of[part.knife.marker.ring]}" for part in (self.parts[program[0]], self.parts[program[1]])]
        return "  +  ".join(said)


@dataclass(frozen=True)
class Row:
    """
    What a program writes with one disc carrying: the words it writes at all, the words that share a setting with
    another word of their line (held), the lines with three or more such words, the most in one line.
    """

    written: int
    held: int
    lines: int
    most: int

    def rank(self) -> tuple[int, int, int]:
        return (self.held, self.lines, self.most)


Program = tuple[int, int]
Carried = tuple[Program, int]
NOTHING = Row(0, 0, 0, 0)
ROW = 2
ROW_SIGNS = 17
BENCHES = ("ckh", "cth", "cph", "cfh")


@dataclass
class Text:
    """
    The words of some pages by line: the words as written, the name of every line and its words, and per word its
    type: the spellings of the word in the signs of the wheel (empty when a sign of it stands nowhere on the wheel).
    With benches=True a bench with a gallows (BENCHES), which the wheel does not have, is kept in the spellings.
    """

    words: list[str]
    names: list[str]
    lines: list[list[int]]
    types: list[tuple[knife.Letters, ...]]
    type_of: list[int]

    @classmethod
    def of(cls, pages: list[str], benches: bool = False) -> Text:
        lay = segments.layout(pages, segments.Spec("line"))
        on_wheel = {atom.text for ring in cut.ROUND_RINGS for atoms in cut.ring_atoms(ring, cut.SIGN) for atom in atoms} | (set(BENCHES) if benches else set())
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
