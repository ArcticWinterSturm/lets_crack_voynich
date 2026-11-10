"""
The lines of a page as rows of ways: every way the wheel of three discs writes each word, and what is left of them
once neighbouring words must be written with at most one disc turned between them. Built on box.wheel.ways.

RemoteFox 10 Nov 2026: "idealne bych chtel nejaky constrain solver nebo napady jak eliminovat moznosti az ti zbydou jen
ty co je videt ze se v textu pouzivaji"; "r 5 nebude nahoda, je to specificke chovani ... naopak to chce najit nastaveni
rotaci takove, kdy ti to bude vychazet i u dalsich radku".

Question  No program is chosen. A word is one to --most pieces of the rings, all cut at one standing of the wheel;
          between two words at most one of the --turning discs turns. Which ways are left, which words have a single
          way (they say where the wheel stood), where does a row break?
Measure   wirings: per wiring (the disc whose mark cuts each of rings 1 to 4) the ways before and after, the words no
          way writes, the words with one way, the breaks. read: one wiring line by line: every word with its ways
          before and after, `//` where the row breaks in front of it, `~word` no way writes; the ways left of a word
          with at most --show of them, each with what lies under its cuts at one standing left.
Null      none here: this is a reading, not a verdict. The count of ways depends on --most and on the rule.
Limits    the fewest pieces are not preferred: a word of two pieces is also tried as three. A word the wheel does not
          write breaks the row and unbinds its neighbours. The ways are by ring and kind of piece; a piece that
          stands at several places of a ring is one way with several standings.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py wirings --pages f66r > results/2026-11-10_line_ways/wirings_f66r_run.txt
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py read --pages f66r --wiring 1,2,2,0 --lines f66r.53,f66r.54,f66r.55
"""

from __future__ import annotations

import sys
import argparse
from dataclasses import dataclass

from box import sources
from box.wheel import cut
from box.wheel import ways
from box.wheel import knife
from analysis.kolo.knife_sieve import Text

LAYOUT = "12|3|4"
SHOW = 3


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages)
    names = [name.strip() for name in args.lines.split(",") if name.strip()] or text.names
    turning = tuple(int(one) for one in args.turning.split(","))
    rule = cut.Rule(cut.SIGN, args.under)
    print(sources.banner(*[sources.page(name) for name in pages]))
    print(f"discs {args.layout}, the sign under the mark: {args.under}; a word of at most {args.most} pieces of at least {args.min_piece} sign(s); discs that turn: {', '.join(map(str, turning))}; {len(names)} lines")

    if args.command == "wirings":
        for wiring in ways.wirings(args.layout):
            print(describe_wiring(wiring, [read(ways.Wired(args.layout, wiring, rule, args.min_piece), text, name, args.most, turning) for name in names]))
    if args.command == "read":
        wiring = tuple(int(one) for one in args.wiring.split(","))
        wired = ways.Wired(args.layout, wiring, rule, args.min_piece)
        found = [read(wired, text, name, args.most, turning) for name in names]
        print(describe_wiring(wiring, found))
        for line in found:
            print()
            print(describe_line(wired, line, args.show))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("command", choices=("wirings", "read"))
    parser.add_argument("--pages", default="f66r", help="pages in his reading (box.sources), comma-separated")
    parser.add_argument("--lines", default="", help="lines to read (f66r.54,f66r.55); all of the pages when empty")
    parser.add_argument("--layout", default=LAYOUT, help="a wheel of three discs")
    parser.add_argument("--wiring", default="1,2,2,0", help="read: the disc whose mark cuts rings 1, 2, 3, 4")
    parser.add_argument("--under", default=cut.SKIP, help="where the sign under the mark goes (box.wheel.cut)")
    parser.add_argument("--most", type=int, default=3, help="the most pieces a word may have")
    parser.add_argument("--min-piece", type=int, default=1, help="the fewest signs a piece may have")
    parser.add_argument("--turning", default=",".join(map(str, knife.TURNING)), help="the discs that may turn between two words")
    parser.add_argument("--show", type=int, default=SHOW, help="read: the ways left of a word are shown when there are at most so many")
    return parser.parse_args()


def read(wired: ways.Wired, text: Text, name: str, most: int, turning: tuple[int, ...]) -> Line:
    """
    One line of the text as a row of ways with what is left of them.

    Raises:
        ValueError: A line the text does not have.
    """
    if name not in text.names:
        raise ValueError(f"no line {name}: the text has {text.names[0]} to {text.names[-1]}")

    tokens = text.lines[text.names.index(name)]
    rows = [[way for spelling in text.types[text.type_of[token]] for way in wired.ways(spelling, most)] for token in tokens]
    kept, breaks = ways.left(rows, turning)
    return Line(name, [text.words[token] for token in tokens], rows, kept, breaks)


def describe_wiring(wiring: ways.Wiring, lines: list[Line]) -> str:
    words = sum(len(line.words) for line in lines)
    before = sum(len(row) for line in lines for row in line.rows)
    after = sum(one is not None for line in lines for kept in line.kept for one in kept)
    none = sum(not row for line in lines for row in line.rows)
    single = sum(len(row) == 1 for line in lines for row in line.rows)
    pinned = sum(sum(one is not None for one in kept) == 1 for line in lines for kept in line.kept)
    broken = sum(sum(line.breaks[1:]) for line in lines)
    return f"wiring {','.join(map(str, wiring))}: {words} words, {none} no way writes; ways {before} -> {after}; words with one way {single} -> {pinned}; breaks inside lines {broken}"


def describe_line(wired: ways.Wired, line: Line, show: int) -> str:
    out = []
    head = []
    for at, (word, row, kept, broken) in enumerate(zip(line.words, line.rows, line.kept, line.breaks)):
        alive = [(way, stand) for way, stand in zip(row, kept) if stand is not None]
        mark = "// " if broken and at else ""
        if not row:
            head.append(f"{mark}~{word}")
            continue

        head.append(f"{mark}{word} {len(row)}>{len(alive)}")
        if len(alive) <= show:
            out += [f"      {word:10s} {wired.describe(way, stand)}" for way, stand in alive]
    return "\n".join([f"{line.name}  " + "  ".join(head), *out])


@dataclass
class Line:
    """A line as a row of ways: its words, the ways of each, what is left of each way (None when struck), the breaks."""

    name: str
    words: list[str]
    rows: list[list[ways.Way]]
    kept: list[list[knife.Stand | None]]
    breaks: list[bool]


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
