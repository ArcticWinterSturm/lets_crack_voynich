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
          benches: every bench with a gallows of the pages, with the ways left in front of it and behind it.
          misses: every member no way writes, with what would make it written: one piece more, one sign of it left
          out (the first, the last, one inside), two neighbouring signs changed over. Counted by what helps.
Bench     a bench with a gallows (ckh, cth, cph, cfh) is not on the wheel. RemoteFox 10 Nov 2026: "mozna je to
          oznaceni skoku na jiny kvadrant v prstenci 2, mozna je to skok na jiny prstence, mozna je to nastaveni
          prstencu nekam jinam". It is taken as an order, not as a piece: the word is written by what stands in front
          of the bench and what stands behind it, each at its own standing, and the wheel is set anew at the bench
          (`[cth]` in the reading). --no-benches reads the old way: a word with a bench has no way.
Null      none here: this is a reading, not a verdict. The count of ways depends on --most and on the rule.
Limits    the fewest pieces are not preferred: a word of two pieces is also tried as three. A word the wheel does not
          write breaks the row and unbinds its neighbours. The ways are by ring and kind of piece; a piece that
          stands at several places of a ring is one way with several standings.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py wirings --pages f66r > results/2026-11-10_line_ways/wirings_f66r_run.txt
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py read --pages f66r --wiring 1,2,2,0 --lines f66r.53,f66r.54,f66r.55
                PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py benches --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0 > results/2026-11-10_line_ways/benches_four_pages_run.txt
"""

from __future__ import annotations

import sys
import argparse
import collections
from dataclasses import dataclass

from box import sources
from box.wheel import cut
from box.wheel import ways
from box.wheel import knife
from analysis.kolo.knife_sieve import Text
from analysis.kolo.knife_sieve import BENCHES

LAYOUT = "12|3|4"
SHOW = 3
FIRST = "the first"
LAST = "the last"
INSIDE = "an inner"


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=not args.no_benches)
    names = [name.strip() for name in args.lines.split(",") if name.strip()] or text.names
    turning = tuple(int(one) for one in args.turning.split(","))
    rule = cut.Rule(cut.SIGN, args.under)
    print(sources.banner(*[sources.page(name) for name in pages]))
    print(f"discs {args.layout}, the sign under the mark: {args.under}; a word of at most {args.most} pieces of at least {args.min_piece} sign(s); discs that turn: {', '.join(map(str, turning))}; {len(names)} lines")

    if args.command == "wirings":
        for wiring in ways.wirings(args.layout):
            print(describe_wiring(wiring, [read(ways.Wired(args.layout, wiring, rule, args.min_piece), text, name, args.most, turning) for name in names]))
    if args.command == "misses":
        wired = ways.Wired(args.layout, tuple(int(one) for one in args.wiring.split(",")), rule, args.min_piece)
        print(describe_misses(wired, [read(wired, text, name, args.most, turning) for name in names], args.most))
    if args.command in ("read", "benches"):
        wiring = tuple(int(one) for one in args.wiring.split(","))
        wired = ways.Wired(args.layout, wiring, rule, args.min_piece)
        found = [read(wired, text, name, args.most, turning) for name in names]
        print(describe_wiring(wiring, found))
        for line in found:
            shown = describe_line(wired, line, args.show) if args.command == "read" else describe_benches(wired, line, args.show)
            if shown:
                print()
                print(shown)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("command", choices=("wirings", "read", "benches", "misses"))
    parser.add_argument("--pages", default="f66r", help="pages in his reading (box.sources), comma-separated")
    parser.add_argument("--lines", default="", help="lines to read (f66r.54,f66r.55); all of the pages when empty")
    parser.add_argument("--layout", default=LAYOUT, help="a wheel of three discs")
    parser.add_argument("--wiring", default="1,2,2,0", help="read: the disc whose mark cuts rings 1, 2, 3, 4")
    parser.add_argument("--under", default=cut.SKIP, help="where the sign under the mark goes (box.wheel.cut)")
    parser.add_argument("--most", type=int, default=3, help="the most pieces a word may have")
    parser.add_argument("--min-piece", type=int, default=1, help="the fewest signs a piece may have")
    parser.add_argument("--turning", default=",".join(map(str, knife.TURNING)), help="the discs that may turn between two words")
    parser.add_argument("--show", type=int, default=SHOW, help="read: the ways left of a word are shown when there are at most so many")
    parser.add_argument("--no-benches", action="store_true", help="a word with a bench has no way (the reading before benches were orders)")
    return parser.parse_args()


def read(wired: ways.Wired, text: Text, name: str, most: int, turning: tuple[int, ...]) -> Line:
    """
    One line of the text as a row of ways with what is left of them. A word with benches is as many members of the
    row as it has stretches between them, the wheel set anew at every bench.

    Raises:
        ValueError: A line the text does not have, or spellings of a word that disagree on its benches.
    """
    if name not in text.names:
        raise ValueError(f"no line {name}: the text has {text.names[0]} to {text.names[-1]}")

    shown, rows, benches, spelled = [], [], [], []
    for token in text.lines[text.names.index(name)]:
        spellings = text.types[text.type_of[token]]
        if not spellings:
            shown.append(text.words[token])
            rows.append([])
            benches.append("")
            spelled.append(())
            continue

        cut_up = {tuple(sign for sign in spelling if sign in BENCHES) for spelling in spellings}
        if len(cut_up) != 1:
            raise ValueError(f"{name} {text.words[token]}: its spellings disagree on the benches")
        stretches = [stretched(spelling) for spelling in spellings]
        waiting = ""
        for at in range(len(stretches[0])):
            if at:
                waiting = next(iter(cut_up))[at - 1]
            if not stretches[0][at]:
                continue
            shown.append(text.words[token] if len(stretches[0]) == 1 else f"{text.words[token]}:{''.join(stretches[0][at])}")
            rows.append([way for found in stretches for way in wired.ways(found[at], most)])
            benches.append(waiting)
            spelled.append(tuple(found[at] for found in stretches))
            waiting = ""
        if waiting:
            shown.append(f"{text.words[token]}:")
            rows.append([])
            benches.append(waiting)
            spelled.append(())
    kept, breaks = ways.left(rows, turning, frozenset(index for index, bench in enumerate(benches) if bench))
    return Line(name, shown, rows, kept, breaks, benches, spelled)


def stretched(spelling: knife.Letters) -> list[knife.Letters]:
    """A spelling as its stretches between benches (an empty one where a bench stands at an end or beside another)."""
    out: list[list[str]] = [[]]
    for sign in spelling:
        if sign in BENCHES:
            out.append([])
            continue
        out[-1].append(sign)
    return [tuple(one) for one in out]


def describe_wiring(wiring: ways.Wiring, lines: list[Line]) -> str:
    words = sum(len(line.words) for line in lines)
    before = sum(len(row) for line in lines for row in line.rows)
    after = sum(one is not None for line in lines for kept in line.kept for one in kept)
    none = sum(not row for line in lines for row in line.rows)
    single = sum(len(row) == 1 for line in lines for row in line.rows)
    pinned = sum(sum(one is not None for one in kept) == 1 for line in lines for kept in line.kept)
    broken = sum(broke and not bench for line in lines for broke, bench in list(zip(line.breaks, line.benches))[1:])
    benches = sum(bool(bench) for line in lines for bench in line.benches)
    return f"wiring {','.join(map(str, wiring))}: {words} members of the rows, {none} no way writes; ways {before} -> {after}; with one way {single} -> {pinned}; breaks inside lines {broken}; benches {benches}"


def describe_line(wired: ways.Wired, line: Line, show: int) -> str:
    out = []
    head = []
    for at, (word, row, kept, broken, bench) in enumerate(zip(line.words, line.rows, line.kept, line.breaks, line.benches)):
        alive = [(way, stand) for way, stand in zip(row, kept) if stand is not None]
        mark = f"[{bench}] " if bench else "// " if broken and at else ""
        if not row:
            head.append(f"{mark}~{word}")
            continue

        head.append(f"{mark}{word} {len(row)}>{len(alive)}")
        if len(alive) <= show:
            out += [f"      {word:10s} {wired.describe(way, stand)}" for way, stand in alive]
    return "\n".join([f"{line.name}  " + "  ".join(head), *out])


def describe_benches(wired: ways.Wired, line: Line, show: int) -> str:
    """Every bench of the line with the members of the row in front of it and behind it and the ways left of each."""
    out = []
    for at, bench in enumerate(line.benches):
        if not bench:
            continue

        out.append(f"{line.name}  [{bench}]  " + "   |   ".join(member(line, index) for index in (at - 1, at) if 0 <= index))
        for index in (at - 1, at):
            alive = [(way, stand) for way, stand in zip(line.rows[index], line.kept[index]) if stand is not None] if index >= 0 else []
            if 0 < len(alive) <= show:
                out += [f"      {'before' if index < at else 'behind'} {line.words[index]:14s} {wired.describe(way, stand)}" for way, stand in alive]
    return "\n".join(out)


def describe_misses(wired: ways.Wired, lines: list[Line], most: int) -> str:
    """Every member of the rows that no way writes with what would make it written, and the count of each help."""
    known: dict[tuple[knife.Letters, int], bool] = {}

    def written(letters: knife.Letters, pieces: int = most) -> bool:
        if (letters, pieces) not in known:
            known[(letters, pieces)] = bool(letters) and bool(wired.ways(letters, pieces))
        return known[(letters, pieces)]

    out = []
    helps: collections.Counter = collections.Counter()
    left_out: collections.Counter = collections.Counter()
    missed = 0
    for line in lines:
        for word, row, spellings in zip(line.words, line.rows, line.spelled):
            if row or not spellings:
                continue

            missed += 1
            found = []
            if any(written(spelling, most + 1) for spelling in spellings):
                found.append("one piece more")
            for spelling in spellings:
                for at, sign in enumerate(spelling):
                    if written(spelling[:at] + spelling[at + 1 :]):
                        where = FIRST if at == 0 else LAST if at + 1 == len(spelling) else INSIDE
                        found.append(f"without {where} {sign}")
                        left_out[(where, sign)] += 1
                for at in range(len(spelling) - 1):
                    if spelling[at] != spelling[at + 1] and written(spelling[:at] + (spelling[at + 1], spelling[at]) + spelling[at + 2 :]):
                        found.append(f"{spelling[at]} and {spelling[at + 1]} changed over")
            found = list(dict.fromkeys(found))
            kinds = {"one piece more" if one == "one piece more" else "changed over" if one.endswith("changed over") else " ".join(one.split(" ")[:3]) for one in found}
            helps.update(kinds or {"nothing"})
            out.append(f"   {line.name:9s} {word:16s} {'; '.join(found) or 'nothing of these'}")
    head = [f"{missed} members no way of at most {most} pieces writes; what would write them (a member counts once for each kind of help):"]
    head += [f"   {count:4d}  {kind}" for kind, count in helps.most_common()]
    head.append("   the sign left out: " + ", ".join(f"{where} {sign} {count}x" for (where, sign), count in left_out.most_common(24)))
    return "\n".join([*head, "", *out])


def member(line: Line, index: int) -> str:
    alive = sum(stand is not None for stand in line.kept[index])
    return f"~{line.words[index]}" if not line.rows[index] else f"{line.words[index]} {len(line.rows[index])}>{alive}"


@dataclass
class Line:
    """
    A line as a row of ways: its members (a word, or a stretch of a word between benches as word:stretch), the ways
    of each, what is left of each way (None when struck), the breaks, the bench in front of each ("" when none), the
    spellings of each in the signs of the wheel (none for a word with a sign off the wheel, or nothing beside a bench).
    """

    name: str
    words: list[str]
    rows: list[list[ways.Way]]
    kept: list[list[knife.Stand | None]]
    breaks: list[bool]
    benches: list[str]
    spelled: list[tuple[knife.Letters, ...]]


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
