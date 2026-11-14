"""
Is the quarter of the row a dial stands in a state the text itself changes, at a bench?

RemoteFox 14 Nov 2026: "porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi
kvadrant, neco takovyho. chce to evalnout a pocitat s tim". dial_sweep.py lets a letter stand on any of the four copies
of its sign and frees the standing at a word with a bench; a word then has tens of readings. Here the quarter each dial
stands in is a state: it holds from word to word and changes only where the text says so. A reader who keeps the
state knows the copy.

Program   a procedure of dial_sweep.py by its key. A bench is read as a flag on its gallows: the word is spelt with the
          gallows as the sign of the row it is (`cth` as `t`); `--bench drop` leaves the gallows out. Both are the
          agent's choice.
Measure   per word the quarters (of ring 3's dial, of ring 4's dial) in which the procedure writes it with both dials
          staying there. The changes are the words with a bench, and a change is read two ways:
            next  ("dalsi kvadrant") one rule for all the pages says which dial moves on by a quarter and which way; a
                  start per page; the word at a change is written before or after it;
            set   ("nastaveni") the quarters are set anew at a change, to any; the stretch between two changes is
                  written in its best quarters; the word at a change opens the new stretch or closes the old one.
          Counted: the words written.
State     `--state first` ("jiny disk nez normalne"): instead of the quarters, which stay free, the state is the disc
          a word begins with; a change turns it over. To the wheel a word with a bench is the word without it, so
          the other disc can show only in what is written after.
Null     as many changes per page at drawn words: the same freedom, other places. Beside it no change at all, a
          change at every paragraph, at every line, and the quarters free at every word (the ceiling).
Control   over many procedures the best z is a pick. `placebo` is the z of the first draw read as if it were the
          text, against the other draws; the two picks are compared. No planted text: a look through a necessary
          condition, not a breaker.
Text      his readings (box.sources), every word with its spellings, the words with a bench counted.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_quarters.py run --keys 5.3.19.86,15.4.183.66
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_quarters.py run --seeds ../scripts/dial_sweep_seeds.json --part 0 --parts 2 > results/<dir>/dial_quarters_part0_run.txt
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import statistics
import dataclasses
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import sources
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo.line_ways import SEED
from analysis.kolo import dial_sweep as sweep
from analysis.kolo.knife_sieve import Text
from analysis.kolo.knife_sieve import BENCHES

PAGES = "f66r,f58r,f49v,f85r1"
QUARTERS = sweep.COPIES
BLOCK = np.ones((sweep.SIGNS, sweep.SIGNS), dtype=bool)
RULES = ((1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1), (1, -1), (-1, 1))
TURNED = ((1, 0),)
READINGS = ("next", "set")
FORMAT = "dial_quarters/1"
GALLOWS = ("k", "t", "p", "f")
DRAWS = 200
SHOWN = 8
Changes = tuple[np.ndarray, ...]


def main() -> None:
    args = parse_args()
    if args.command == "placing":
        print(describe_placing(args))
        return
    if args.command == "summary":
        print(describe_all([row for name in args.files for row in kept(Path(name))]))
        return

    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    lay = Layout.of(text, pages)
    drawn = [lay.drawn(streams.rng(SEED, "dial_quarters", "drawn", args.pages, draw)) for draw in range(args.draws)]
    print(lay.describe(args.bench, args.draws))
    print(f"the state: {args.state}")
    written, rules = STATES[args.state]
    rows = []
    for key in keys_of(args):
        tables = written(sweep.grown_of(key), text, args.bench)
        rows.append(judged(key, tables, lay, drawn, rules))
        print(rows[-1].shown(), flush=True)
    print(describe_all(rows))
    if args.out:
        kept_as = {
            "format": FORMAT,
            "state": args.state,
            "bench": args.bench,
            "pages": args.pages,
            "draws": args.draws,
            "rows": [dataclasses.asdict(row) for row in rows],
        }
        Path(args.out).write_text(json.dumps(kept_as, separators=(",", ":")))


def kept(path: Path) -> list[Row]:
    """The rows a run kept with --out."""
    found = json.loads(path.read_bytes())
    if found.get("format") != FORMAT:
        raise ValueError(f"{path}: not rows of {FORMAT}")

    return [Row(row["key"], row["words"], row["ceiling"], under_of(row["next"]), under_of(row["set"])) for row in found["rows"]]


def under_of(found: dict) -> Under:
    return Under(found["still"], found["paragraphs"], found["lines"], found["benches"], tuple(found["drawn"]))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="per procedure the words written while the quarters change at the benches, against changes at drawn words")
    run.add_argument("--keys", default="", help="procedures by their keys (dial_sweep.py), comma separated")
    run.add_argument("--seeds", default="", help="a file of keys (dial_sweep.py seeds)")
    run.add_argument("--part", type=int, default=0)
    run.add_argument("--parts", type=int, default=1)
    run.add_argument("--limit", type=int, default=0, help="at most so many procedures (0: all)")
    run.add_argument("--pages", default=PAGES)
    run.add_argument("--draws", type=int, default=DRAWS)
    run.add_argument("--bench", choices=("gallows", "drop"), default="gallows")
    run.add_argument(
        "--state",
        choices=("quarters", "first"),
        default="quarters",
        help="what holds between the changes: the quarters of the dials, or the disc a word begins with",
    )
    run.add_argument("--out", default="", help="keep the rows here (json) for `summary`")
    summary = commands.add_parser("summary", help="the rows of finished runs (--out) read together")
    summary.add_argument("files", nargs="+")
    placing = commands.add_parser("placing", help="how the benches lie among the words against the draws, and what that alone does to the z of finished runs")
    placing.add_argument("files", nargs="+")
    placing.add_argument("--pages", default=PAGES)
    placing.add_argument(
        "--every", type=int, default=8, help="of a run with --state first, every so many procedures for the words written from the other disc only"
    )
    return parser.parse_args()


def keys_of(args: argparse.Namespace) -> list[str]:
    keys = [key.strip() for key in args.keys.split(",") if key.strip()]
    if args.seeds:
        keys += json.loads(Path(args.seeds).read_bytes())["seeds"]
    if args.state == "first":
        keys = list({tuple(part for at, part in enumerate(key.split(".")) if at != 1): key for key in keys}.values())
    keys = keys[args.part :: args.parts]
    if not keys:
        raise ValueError("no procedure: give --keys or --seeds")

    return keys[: args.limit] if args.limit else keys


def written_in_quarters(procedure: sweep.Grown, text: Text, bench: str) -> np.ndarray:
    """[type of word][quarter of ring 3's dial][quarter of ring 4's dial]: the procedure writes the word with both dials staying in those quarters."""
    pieces = sweep.pieces_of(procedure, ds.SIGN)
    blocks = {(of_3, of_4): block_of(pieces, of_3, of_4) for of_3 in range(QUARTERS) for of_4 in range(QUARTERS)}
    out = np.zeros((len(text.types), QUARTERS, QUARTERS), dtype=bool)
    for kind, spellings in enumerate(text.types):
        spelt = unbenched(spellings, bench)
        if not spelt or not sweep.spelled_by(spelt, procedure.first, pieces):
            continue

        for (of_3, of_4), inside in blocks.items():
            out[kind, of_3, of_4] = sweep.ends(spelt, procedure.first, inside, BLOCK).any()
    return out


def block_of(pieces: sweep.Pieces, of_3: int, of_4: int) -> sweep.Pieces:
    """The pieces with their standings cut to one quarter of each dial."""
    rows = slice(of_3 * sweep.SIGNS, (of_3 + 1) * sweep.SIGNS)
    columns = slice(of_4 * sweep.SIGNS, (of_4 + 1) * sweep.SIGNS)
    return {ring: [(piece, where[rows, columns]) for piece, where in found if where[rows, columns].any()] for ring, found in pieces.items()}


def unbenched(spellings: sweep.Word, bench: str) -> sweep.Word:
    """The spellings with a bench read as a flag: its gallows as the sign of the row it is ("gallows") or left out ("drop")."""
    return tuple(dict.fromkeys(tuple(sign for sign in (plain(sign, bench) for sign in spelling) if sign) for spelling in spellings))


def plain(sign: str, bench: str) -> str:
    if sign not in BENCHES:
        return sign

    return sign[1] if bench == "gallows" else ""


def judged(key: str, tables: np.ndarray, lay: Layout, drawn: list[Changes], rules: tuple[tuple[int, int], ...]) -> Row:
    """A procedure by its tables: the words written with the changes at the benches, at drawn words, and beside them, under both readings of a change."""
    ceiling = sum(int(tables[kinds].any(axis=(1, 2)).sum()) for kinds in lay.kinds)
    found = {}
    for reading, written in (("next", moved_on), ("set", set_anew)):
        found[reading] = Under(
            written(tables, lay, lay.still, rules),
            written(tables, lay, lay.paragraphs, rules),
            written(tables, lay, lay.lines, rules),
            written(tables, lay, lay.benches, rules),
            tuple(written(tables, lay, changes, rules) for changes in drawn),
        )
    return Row(key, lay.words, ceiling, found["next"], found["set"])


def written_by_first(procedure: sweep.Grown, text: Text, bench: str) -> np.ndarray:
    """[type of word][the disc the word begins with: ring 3, ring 4][0]: the procedure writes the word beginning with that disc, a letter on any copy of its sign."""
    pieces = sweep.pieces_of(procedure, ds.SIGN)
    out = np.zeros((len(text.types), len(ds.DISCS), 1), dtype=bool)
    for kind, spellings in enumerate(text.types):
        spelt = unbenched(spellings, bench)
        if not spelt:
            continue

        for at, first in enumerate(ds.DISCS):
            out[kind, at, 0] = sweep.spelled_by(spelt, first, pieces) and bool(sweep.ends(spelt, first, pieces, sweep.ANYWHERE).any())
    return out


def moved_on(tables: np.ndarray, lay: Layout, changes: Changes, rules: tuple[tuple[int, int], ...]) -> int:
    """The most words written over the pages when a change moves the state on, under the best one rule."""
    return max(sum(follow(tables, kinds, here, rule) for kinds, here in zip(lay.kinds, changes)) for rule in rules)


def follow(tables: np.ndarray, kinds: np.ndarray, changes: np.ndarray, rule: tuple[int, int]) -> int:
    """The most words of a page written while the quarters start somewhere and move on by the rule at every change; the word at a change before or after it."""
    count = np.cumsum(changes)
    rows, columns = tables.shape[1:]
    written = np.zeros((rows, columns, len(kinds)), dtype=bool)
    for moved in (count, count - changes):
        row = (np.arange(rows)[:, None, None] + rule[0] * moved[None, None, :]) % rows
        column = (np.arange(columns)[None, :, None] + rule[1] * moved[None, None, :]) % columns
        written |= tables[kinds[None, None, :], row, column]
    return int(written.sum(axis=2).max())


def set_anew(tables: np.ndarray, lay: Layout, changes: Changes, rules: tuple[tuple[int, int], ...]) -> int:
    """The most words written over the pages when a change sets the quarters anew: every stretch in its best quarters; the word at a change opens the new stretch or closes the old one, whichever writes more over the pages."""
    return max(sum(stretches(tables, kinds, here, shift) for kinds, here in zip(lay.kinds, changes)) for shift in (0, 1))


def stretches(tables: np.ndarray, kinds: np.ndarray, changes: np.ndarray, shift: int) -> int:
    """The words of a page written when each stretch between two changes keeps its best quarters; a stretch begins `shift` words after a change."""
    summed = np.concatenate([np.zeros((1, *tables.shape[1:]), dtype=int), np.cumsum(tables[kinds], axis=0)])
    cuts = np.unique(np.concatenate([[0], np.minimum(np.flatnonzero(changes) + shift, len(kinds)), [len(kinds)]]))
    return int((summed[cuts[1:]] - summed[cuts[:-1]]).max(axis=(1, 2)).sum())


def describe_all(rows: list[Row]) -> str:
    """Over the procedures and per reading of a change: the z of the benches against the z of a draw read as the text, and the best by z."""
    lines = [
        f"\n{len(rows)} procedures; z of the changes at the benches against changes at drawn words, and of the first draw against the other draws (placebo)"
    ]
    for reading in READINGS:
        found = [(row, row.under(reading)) for row in rows]
        lines.append(f"\na change read as `{reading}`")
        lines.append(f"  {'z at least':>10s} {'benches':>8s} {'placebo':>8s}        {'z at most':>10s} {'benches':>8s} {'placebo':>8s}")
        for least in (1.0, 2.0, 3.0, 4.0):
            above = f"  {least:10.1f} {sum(under.z >= least for _, under in found):8d} {sum(under.placebo >= least for _, under in found):8d}"
            below = f"        {-least:10.1f} {sum(under.z <= -least for _, under in found):8d} {sum(under.placebo <= -least for _, under in found):8d}"
            lines.append(above + below)
        middle = statistics.median(under.z for _, under in found)
        others = medians_by_draw([under for _, under in found])
        lines.append(f"  median z {middle:+.2f}, placebo {statistics.median(under.placebo for _, under in found):+.2f}")
        lines.append(
            f"  one placing of the changes moves all the procedures at once: every draw read as the text has its median z from {min(others):+.2f} to {max(others):+.2f}; "
            f"{sum(other <= middle for other in others)} of {len(others)} at or below the benches' {middle:+.2f}, {sum(other >= middle for other in others)} at or above"
        )
        lines.append(f"  the {min(SHOWN, len(rows))} best by z")
        for row, under in sorted(found, key=lambda one: -one[1].z)[:SHOWN]:
            lines.append(f"  {row.key:18s} ceiling {row.ceiling:4d} " + under.shown())
            lines.append("      " + sweep.grown_of(row.key).describe().replace("\n", "\n      "))
    return "\n".join(lines)


def describe_placing(args: argparse.Namespace) -> str:
    """How the benches lie among the words against the draws, and how much of the z of a run that alone gives."""
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    lay = Layout.of(text, pages)
    state = json.loads(Path(args.files[0]).read_bytes())["state"]
    rows = [row for name in args.files for row in kept(Path(name))]
    reading, lying, label = PLACINGS[state]
    found = [row.under(reading) for row in rows]
    medians = medians_by_draw(found)
    drawn = [lay.drawn(streams.rng(SEED, "dial_quarters", "drawn", args.pages, draw)) for draw in range(len(medians))]
    lain = [lying(changes) for changes in drawn]
    own = lying(lay.benches)
    slope, intercept = np.polyfit(lain, medians, 1)
    lines = [
        f"{len(rows)} procedures, the state: {state}, a change read as `{reading}`; {label}",
        f"  the benches {own:.3f}; the draws {statistics.fmean(lain):.3f}, from {min(lain):.3f} to {max(lain):.3f}; {sum(one >= own for one in lain)} of {len(lain)} draws at least as much",
        f"  over the draws it goes with the median z of the draw read as the text: correlation {float(np.corrcoef(lain, medians)[0, 1]):+.3f}",
        f"  a draw lying as the benches would have a median z of {slope * own + intercept:+.2f} by that line; the benches have {statistics.median(under.z for under in found):+.2f}",
    ]
    if state == "first":
        lines.append(describe_other_disc(text, lay, [row.key for row in rows][:: args.every]))
    return "\n".join(lines)


def uneven(changes: Changes) -> float:
    """The squared lengths of the stretches between the changes over the squared words of the pages: 1 with no change, small with even stretches."""
    squares = sum(int((np.diff(np.concatenate([[0], np.flatnonzero(here), [len(here)]])) ** 2).sum()) for here in changes)
    return squares / sum(len(here) ** 2 for here in changes)


def in_majority(changes: Changes) -> float:
    """The share of the words in the state most words of their page stand in, when every change turns the state over."""
    held = 0
    for here in changes:
        turned = int((np.cumsum(here) % 2).sum())
        held += max(turned, len(here) - turned)
    return held / sum(len(here) for here in changes)


def describe_other_disc(text: Text, lay: Layout, keys: list[str]) -> str:
    """Are the words with a bench the ones written from the other disc only? The usual disc of a page is the one most of its words begin with."""
    benched = np.array([ds.benched(spellings) for spellings in text.types])
    bare = np.array([any(sign in GALLOWS for spelling in spellings for sign in spelling) for spellings in text.types]) & ~benched
    groups = {"with a bench": benched, "with a bare gallows": bare, "all the words": np.ones(len(text.types), dtype=bool)}
    counts = {name: np.zeros(4, dtype=int) for name in groups}
    for key in keys:
        tables = written_by_first(sweep.grown_of(key), text, "gallows")[:, :, 0]
        for kinds in lay.kinds:
            usual = int(np.argmax(tables[kinds].sum(axis=0)))
            for name, of_group in groups.items():
                here = kinds[of_group[kinds]]
                only_other = tables[here, 1 - usual] & ~tables[here, usual]
                counts[name] += (len(here), int(tables[here, usual].sum()), int(only_other.sum()), int((~tables[here].any(axis=1)).sum()))
    lines = [f"  the words written from the other disc only, over {len(keys)} procedures; the usual disc of a page is the one most of its words begin with"]
    lines.append(f"  {'words':>20s} {'usual disc':>11s} {'other disc only':>16s} {'neither':>8s}")
    for name, (size, usual, other, neither) in counts.items():
        lines.append(f"  {name:>20s} {usual / size:11.3f} {other / size:16.3f} {neither / size:8.3f}")
    return "\n".join(lines)


def medians_by_draw(found: list[Under]) -> list[float]:
    """Per draw the median over the procedures of its z against the other draws."""
    drawn = np.array([under.drawn for under in found], dtype=float)
    rest = drawn.shape[1] - 1
    mean = (drawn.sum(axis=1, keepdims=True) - drawn) / rest
    spread = np.sqrt(np.maximum(((drawn**2).sum(axis=1, keepdims=True) - drawn**2) / rest - mean**2, 0.0))
    z = np.divide(drawn - mean, spread, out=np.zeros_like(drawn), where=spread > 0)
    return np.median(z, axis=0).tolist()


def z_of(got: int, others: tuple[int, ...]) -> float:
    spread = statistics.pstdev(others)
    return (got - statistics.fmean(others)) / spread if spread else 0.0


@dataclass(frozen=True)
class Layout:
    """Per page the types of its words in the order they are read, and the words at which the quarters could change: bool per word."""

    names: tuple[str, ...]
    kinds: tuple[np.ndarray, ...]
    benches: Changes
    lines: Changes
    paragraphs: Changes

    @classmethod
    def of(cls, text: Text, pages: list[str]) -> Layout:
        opening = {paragraph[0][0].locus for name in pages for page in sources.page(name) for paragraph in page.paragraphs}
        benched = [ds.benched(spellings) for spellings in text.types]
        kinds, benches, lines, paragraphs = [], [], [], []
        for name in pages:
            own = [(line_name, tokens) for line_name, tokens in zip(text.names, text.lines) if line_name.split(".")[0] == name and tokens]
            found = [text.type_of[token] for _, tokens in own for token in tokens]
            kinds.append(np.array(found, dtype=int))
            benches.append(np.array([benched[kind] for kind in found], dtype=bool))
            lines.append(np.array([at == 0 for _, tokens in own for at in range(len(tokens))], dtype=bool))
            paragraphs.append(np.array([at == 0 and line_name in opening for line_name, tokens in own for at in range(len(tokens))], dtype=bool))
        return cls(tuple(pages), tuple(kinds), tuple(benches), tuple(lines), tuple(paragraphs))

    @property
    def words(self) -> int:
        return sum(len(kinds) for kinds in self.kinds)

    @property
    def still(self) -> Changes:
        return tuple(np.zeros(len(kinds), dtype=bool) for kinds in self.kinds)

    def drawn(self, rng: random.Random) -> Changes:
        """As many changes per page as it has benches, at drawn words."""
        out = []
        for kinds, benches in zip(self.kinds, self.benches):
            changes = np.zeros(len(kinds), dtype=bool)
            changes[rng.sample(range(len(kinds)), int(benches.sum()))] = True
            out.append(changes)
        return tuple(out)

    def describe(self, bench: str, draws: int) -> str:
        counts = []
        for at, name in enumerate(self.names):
            marks = (self.benches[at], self.lines[at], self.paragraphs[at])
            counts.append(f"{name} {len(self.kinds[at])} words, {int(marks[0].sum())} benches, {int(marks[1].sum())} lines, {int(marks[2].sum())} paragraphs")
        return (
            f"{'; '.join(counts)}\na bench read as: {bench}; {draws} draws of as many changes per page at drawn words\n"
            "words written: ceiling (quarters free at every word); per reading of a change: still (no change), a change at every paragraph, "
            "at every line, at the benches; drawn: mean ± deviation (most)"
        )


@dataclass(frozen=True)
class Under:
    """The words a procedure writes under one reading of a change, by where the changes are."""

    still: int
    paragraphs: int
    lines: int
    benches: int
    drawn: tuple[int, ...]

    @property
    def z(self) -> float:
        return z_of(self.benches, self.drawn)

    @property
    def placebo(self) -> float:
        return z_of(self.drawn[0], self.drawn[1:])

    def shown(self) -> str:
        return (
            f"still {self.still:4d} paragraphs {self.paragraphs:4d} lines {self.lines:4d} benches {self.benches:4d} "
            f"drawn {statistics.fmean(self.drawn):6.1f} ± {statistics.pstdev(self.drawn):4.1f} ({max(self.drawn):4d}) z {self.z:+5.2f} placebo {self.placebo:+5.2f}"
        )


@dataclass(frozen=True)
class Row:
    """A procedure: its ceiling and what it writes under each reading of a change."""

    key: str
    words: int
    ceiling: int
    next: Under
    set: Under

    def under(self, reading: str) -> Under:
        return self.next if reading == "next" else self.set

    def shown(self) -> str:
        return f"{self.key:18s} ceiling {self.ceiling:4d} of {self.words}\n    next  {self.next.shown()}\n    set   {self.set.shown()}"


STATES = {"quarters": (written_in_quarters, RULES), "first": (written_by_first, TURNED)}
PLACINGS = {
    "quarters": ("set", uneven, "how uneven the stretches between the changes are"),
    "first": ("next", in_majority, "the share of the words in the state most words of their page stand in"),
}


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
