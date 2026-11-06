"""
Can signs and benches as instructions write the manuscript's words at all (step 0 of items 4 and 5 of the wheel
thread's plan)?

Question  instructions.py: a numbered sign or `v` under the thread switches the output ring (for the letter, or as a
          state) or is written as a bench (item 4); a bench is the row's sign copied instead of the piece, or switches
          the output ring as a state (item 5). Without filler the true program writes nearly every word. What share of
          the words of f58r and f66r can the short programs under each operation write at all, and how much does the
          operation add to the same program without it?
Measure   StateCoverage (reading.Coverage over a two-state machine): per program its best setting per paragraph; a
          word is written when some segmentation runs through the states from a state the paragraph can be in; the
          state carries over to the next word, a word not written frees it. Without state this is reading.Coverage
          exactly (tests). Gap rule "none" (a setting that writes any letter) and "letter" (at least steps.MIN_LETTERS
          letters). Programs: q1..q4, 1 to MAX_STEPS steps, P-A, bench2 among the steps as in the waves, outputs item,
          sign and the fixed cuts, programs that write the plain text left out (as the waves); per operation the books
          told apart by fingerprint.
Null      none: without filler coverage is a necessary condition and needs no null (I283, I285). loose_rings and
          ceiling are no hypothesis but the size of the freedom: what every letter from any ring writes.
Control   per operation the program best on each page writes a plant of that page's shape (Latin in 17 classes, a
          favourable draw, 4 % slips, no filler) through its own machine; the same StateCoverage on it must give 0.95
          to 1.00. Every piece of the universe as one stock must write nearly every word.
Merges    nothing beyond the wheel's units; a word with several spellings counts when one of them is written.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/instructions_coverage.py > results/<dir>/instructions_coverage_run.txt
"""

from __future__ import annotations

import json
import hashlib
import argparse
import collections
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import spans_check as chk
from bruteforcers.short_programs import instructions as ins

PAGES = ("f58r", "f66r")
OUTPUTS = ("item", "sign", *st.FIXED_CUTS)
BATCH = 64
SHOWN = 5
PLANT_ERRORS = 0.04
PLANT_SEED = 6110
PLANT_LETTERS = 8000
POSITION_FIELDS = ("ring", "cell", "item", "sign", "bench", "alive")


def main() -> None:
    args = parse_args()
    wheel = st.Wheel(fixed_cuts=True)
    composer = st.Composer(wheel)
    universe = rd.Universe.of(wheel)
    pages = [PageCoverage.of(universe, name) for name in args.pages]
    if args.summarise:
        summarise(composer, universe, pages, args.summarise)
        return

    for page in pages:
        print(sources.banner(sources.page(page.name)), flush=True)
        stock = np.arange(len(universe.pieces))[None, None, :]
        row = {"page": page.name, "words": page.words, "babble": chk.babble_of(page.sections)}
        row["every_piece"] = round(float(page.state.free(stock).max(0).sum() / page.words), 4)
        print(json.dumps(row), flush=True)
    measure(composer, pages, args.part, args.parts, args.rows)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--pages", type=lambda s: s.split(","), default=list(PAGES))
    p.add_argument("--part", type=int, default=0, help="this part of the positions (every parts-th from it)")
    p.add_argument("--parts", type=int, default=1)
    p.add_argument("--rows", help="jsonl the measured machines go to (one row per program's machine, deduplicated)")
    p.add_argument("--summarise", type=lambda s: s.split(","), help="rows files: the summary and the plants")
    args = p.parse_args()
    if not args.summarise and not args.rows:
        p.error("--rows (measure) or --summarise (summary)")
    return args


def measure(composer: st.Composer, pages: list[PageCoverage], part: int, parts: int, rows_path: str) -> None:
    """Every machine of this part's positions scored; per (output, op) of a position one row with its program."""
    positions = list(unique_positions(composer).values())
    mine = positions[part::parts]
    print(json.dumps({"positions": len(positions), "part": part, "parts": parts, "positions_here": len(mine)}))
    scores: dict[str, dict] = {}
    plain_text = 0
    progress = report.Progress(report.job_name(), total=len(mine), unit="position")
    with open(rows_path, "w") as rows:
        for programs in mine:
            inp, steps = programs[0]
            progress.advance(1, st.Program(inp, steps, "item").name)
            ops = ins.Operations(composer, inp, steps)
            machines = {}
            for output in OUTPUTS:
                bare = ops.machine(output, "none")
                if st.identity(composer.wheel, bare.stay[0]):
                    plain_text += len(programs)
                    continue
                for op in ins.OPS:
                    machine = bare if op == "none" else ops.machine(output, op)
                    if machine.writes:
                        machines[(output, op)] = (machine, machine.fingerprint())
            pending = {mark: machine for machine, mark in machines.values() if mark not in scores}
            score_machines(pages, pending, scores)
            for (output, op), (_, mark) in machines.items():
                bare_mark = machines[(output, "none")][1] if (output, "none") in machines else None
                row = {
                    "group": group_of(output),
                    "op": op,
                    "program": st.Program(inp, steps, output).name,
                    "programs": len(programs),
                    "mark": mark[:32],
                    "scores": scores[mark],
                    "bare": {page: v[0] for page, v in scores[bare_mark].items()} if bare_mark else {},
                }
                rows.write(json.dumps(row) + "\n")
    progress.finish()
    print(json.dumps({"dropped_plain_text_programs": plain_text}), flush=True)


def summarise(composer: st.Composer, universe: rd.Universe, pages: list[PageCoverage], paths: list[str]) -> None:
    """The families over every part's rows, their best programs, and the plants of the best."""
    families: dict[tuple[str, str], Family] = collections.defaultdict(Family)
    for path in paths:
        with open(path) as rows:
            for line in rows:
                row = json.loads(line)
                families[(row["group"], row["op"])].add(row)
    names = [page.name for page in pages]
    order = sorted(families, key=lambda key: (key[0], ins.OPS.index(key[1])))
    for key in order:
        print(json.dumps(families[key].summary(*key, names)), flush=True)
    print(flush=True)
    for key in order:
        for page in names:
            for row in families[key].top(page):
                print("  " + json.dumps({"group": key[0], "op": key[1], "page": page, **row}), flush=True)
    print(flush=True)
    plant_checks(composer, universe, pages, families)


def unique_positions(composer: st.Composer) -> dict[str, list[tuple[str, tuple[str, ...]]]]:
    """The fixed-quarter inputs and steps of every program, grouped by the position they end on (dead ones left out)."""
    sequences = sorted({(p.input, p.steps) for p in st.programs(outputs=("item",)) if p.input != "any"})
    out: dict[str, list] = collections.defaultdict(list)
    for inp, steps in sequences:
        pos = composer.position(inp, steps)
        if not pos.alive.any():
            continue
        mark = hashlib.sha256(b"".join(np.ascontiguousarray(getattr(pos, f)).tobytes() for f in POSITION_FIELDS))
        out[mark.hexdigest()].append((inp, steps))
    return out


def group_of(output: str) -> str:
    return output if output in ("item", "sign") else "cut"


def score_machines(pages: list[PageCoverage], pending: dict[str, ins.Machine], scores: dict[str, dict]) -> None:
    """Coverage of the new machines, BATCH at a time along the settings' axis, stateless and stateful apart."""
    for stateful in (False, True):
        chunk_all = [(mark, m) for mark, m in pending.items() if m.stateful == stateful]
        for at in range(0, len(chunk_all), BATCH):
            chunk = chunk_all[at : at + BATCH]
            books = [stacked([m.stay[0] for _, m in chunk])]
            if stateful:
                books += [
                    stacked([getattr(m, role)[s] for _, m in chunk])
                    for role, s in (("stay", 1), ("move", 0), ("move", 1))
                ]
            written = np.zeros(books[0].shape[:3], dtype=bool)
            for book in books:
                written |= (book >= 0).any(3)
            letters = written.sum(2)
            flat = [book.reshape(-1, st.NP, book.shape[3]) for book in books]
            for page in pages:
                per = (
                    page.state.free(flat[0]) if not stateful else page.state.machine(flat[0], flat[1], flat[2], flat[3])
                )
                per = per.reshape(len(chunk), books[0].shape[1], -1)
                free = per.max(1).sum(1) / page.words
                strict = np.where((letters >= st.MIN_LETTERS)[:, :, None], per, 0).max(1).sum(1) / page.words
                for k, (mark, _) in enumerate(chunk):
                    scores.setdefault(mark, {})[page.name] = (round(float(free[k]), 4), round(float(strict[k]), 4))


def stacked(books: list[np.ndarray]) -> np.ndarray:
    """[books, settings, 17, width] padded with -1."""
    width = max(book.shape[2] for book in books)
    out = np.full((len(books), *books[0].shape[:2], width), -1, dtype=np.int64)
    for k, book in enumerate(books):
        out[k, :, :, : book.shape[2]] = book
    return out


def plant_checks(composer: st.Composer, universe: rd.Universe, pages: list[PageCoverage], families: dict) -> None:
    """Per operation the program best on each page writes a plant of that page through its own machine; coverage on it."""
    plain = pl.latin_letters(PLANT_LETTERS)
    for op in ins.OPS:
        for page in pages:
            rows = [row for (_, o), family in families.items() if o == op for row in family.top(page.name)[:1]]
            if not rows:
                continue
            best = max(rows, key=lambda r: r["words_written"])
            parts = best["program"].split("+")
            program = st.Program(parts[0], tuple(parts[1:-1]), parts[-1])
            machine = ins.machine_of(composer, program, op)
            row = {"op": op, "page": page.name, "program": best["program"], "manuscript": best["words_written"]}
            try:
                row |= plant_coverage(universe, machine, page, plain)
            except ValueError as e:
                row["no_plant"] = str(e)
            print(json.dumps(row), flush=True)


def plant_coverage(universe: rd.Universe, machine: ins.Machine, page: PageCoverage, plain: list[int]) -> dict:
    """A plant of the page's shape written through the machine (favourable draw, with and without slips), its coverage."""
    shape = pl.lengths_of(page.sections)
    settings, permutation, draw = plant_draw(machine, plain, PLANT_SEED, len(shape))
    out = {"draw": draw}
    for name, errors in (("clean", 0.0), ("slips", PLANT_ERRORS)):
        units = pl.UnitsOfPage.of(page.sections)
        made = ins.write(universe, machine, settings, shape, plain, PLANT_SEED, permutation, errors, units)
        planted = PageCoverage.of_sections(universe, page.name, made.sections, page.lines)
        flat = [b for b in (*machine.stay, *machine.move)]
        per = planted.state.machine(*flat) if machine.stateful else planted.state.free(flat[0])
        out[f"plant_{name}"] = round(float(per.max(0).sum() / planted.words), 4)
        out[f"left_out_{name}"] = made.left_out
        out[f"switches_{name}"] = made.switches
    out["plant_babble"] = chk.babble_of(made.sections)
    return out


def plant_draw(machine: ins.Machine, plain: list[int], seed: int, paragraphs: int) -> tuple[list[int], np.ndarray, str]:
    """
    A setting per paragraph (three apart, in turn) and the permutation of the classes: plant.favourable_draw, or where
    the book has no three settings that far apart three at random and a random permutation.
    """
    book = machine.union()
    try:
        trio, permutation = pl.favourable_draw(book, plain, seed)
        draw = "favourable"
    except ValueError:
        trio, permutation = pl.random_draw(book, seed), np.random.default_rng(seed).permutation(st.NP)
        draw = "random"
    return [trio[k % len(trio)] for k in range(paragraphs)], permutation, draw


@dataclass
class Family:
    """Per operation and output group the machines seen: their coverage per page and the gain over the program bare."""

    books: int = 0
    programs: int = 0
    rows: dict = field(default_factory=lambda: collections.defaultdict(list))
    counted: set = field(default_factory=set)

    def add(self, row: dict) -> None:
        self.programs += row["programs"]
        if row["mark"] in self.counted:
            return

        self.counted.add(row["mark"])
        self.books += 1
        for page, (free, strict) in row["scores"].items():
            bare = row["bare"].get(page, 0.0)
            self.rows[page].append((free, strict, free - bare, row["program"], bare))

    def summary(self, group: str, op: str, pages: list[str]) -> dict:
        out = {"group": group, "op": op, "programs": self.programs, "books": self.books}
        for page in pages:
            free, strict, gain = (np.array([r[k] for r in self.rows[page]]) for k in range(3))
            out[page] = {
                "median": round(float(np.median(free)), 4),
                "p99": round(float(np.quantile(free, 0.99)), 4),
                "max": round(float(free.max()), 4),
                "letter_rule_max": round(float(strict.max()), 4),
                "gain_median": round(float(np.median(gain)), 4),
                "gain_max": round(float(gain.max()), 4),
            }
        return out

    def top(self, page: str) -> list[dict]:
        rows = sorted(self.rows[page], key=lambda r: -r[0])[:SHOWN]
        return [{"program": r[3], "words_written": r[0], "letter_rule": r[1], "bare": r[4]} for r in rows]


@dataclass
class PageCoverage:
    name: str
    sections: list
    lines: list
    state: StateCoverage
    words: int

    @classmethod
    def of(cls, universe: rd.Universe, name: str) -> PageCoverage:
        return cls.of_sections(universe, name, rd.manuscript_sections(name), rd.manuscript_lines(name))

    @classmethod
    def of_sections(cls, universe: rd.Universe, name: str, sections: list, lines: list) -> PageCoverage:
        coverage = rd.Coverage(universe, rd.page_of(universe, sections, lines=lines))
        return cls(name, sections, lines, StateCoverage(coverage), len(coverage.word_type))


class StateCoverage:
    """
    reading.Coverage with the settings packed as bits (one batch of books along the settings' axis) and over a
    two-state machine: per state the pieces that keep it and those that move it. A word type's segmentation runs
    through the states; per word the states it may end in from each state it may start in. Along a paragraph the
    state carries over; a word not written frees it (the reader does not know what it hid): an upper bound of any
    reading of the machine, the order of the letters aside.
    """

    def __init__(self, coverage: rd.Coverage) -> None:
        needed = sorted({piece for _, spans in coverage.types for _, _, piece in spans})
        self.lut = np.full(coverage.size, -1, dtype=np.int64)
        self.lut[needed] = np.arange(len(needed))
        self.needed = len(needed)
        self.types = [(end, [(a, b, int(self.lut[p])) for a, b, p in spans]) for end, spans in coverage.types]
        self.word_type = coverage.word_type
        self.bounds = coverage.bounds

    def free(self, book: np.ndarray) -> np.ndarray:
        """[rows, sections] as reading.Coverage.per_setting."""
        has = self.packed(book)
        rows = book.shape[0]
        ends = np.zeros((len(self.types), has.shape[1]), dtype=np.uint8)
        for ty, (end, spans) in enumerate(self.types):
            reach = np.zeros((end + 1, has.shape[1]), dtype=np.uint8)
            reach[0] = 0xFF
            for a, b, piece in spans:
                reach[b] |= reach[a] & has[piece]
            ends[ty] = reach[end]
        written = np.unpackbits(ends, axis=1, count=rows).astype(bool)[self.word_type]
        return np.stack([written[a:b].sum(0) for a, b in zip(self.bounds, self.bounds[1:])], axis=1)

    def machine(self, stay0: np.ndarray, stay1: np.ndarray, move0: np.ndarray, move1: np.ndarray) -> np.ndarray:
        """[rows, sections] the words the machine can write along each paragraph."""
        stay = np.stack([self.packed(stay0), self.packed(stay1)], axis=1)
        move = np.stack([self.packed(move0), self.packed(move1)], axis=1)
        rows, width = stay0.shape[0], stay.shape[2]
        ends = np.zeros((len(self.types), 2, 2, width), dtype=np.uint8)
        for ty, (end, spans) in enumerate(self.types):
            reach = np.zeros((end + 1, 2, 2, width), dtype=np.uint8)
            reach[0, 0, 0] = 0xFF
            reach[0, 1, 1] = 0xFF
            for a, b, piece in spans:
                src = reach[a]
                reach[b] |= src & stay[piece]
                reach[b] |= (src & move[piece])[:, ::-1]
            ends[ty] = reach[end]
        moves = np.unpackbits(ends, axis=3, count=rows).astype(bool)
        out = np.zeros((rows, len(self.bounds) - 1), dtype=np.int64)
        for k, (a, b) in enumerate(zip(self.bounds, self.bounds[1:])):
            state = np.ones((2, rows), dtype=bool)
            for w in range(a, b):
                after = (state[:, None, :] & moves[self.word_type[w]]).any(0)
                ok = after.any(0)
                out[:, k] += ok
                state = np.where(ok[None, :], after, True)
        return out

    def packed(self, book: np.ndarray) -> np.ndarray:
        """[needed pieces, bytes] which rows (settings) have each piece, as bits."""
        has = np.zeros((max(1, self.needed), book.shape[0]), dtype=bool)
        r, letter, c = np.nonzero(book >= 0)
        ids = self.lut[book[r, letter, c]]
        keep = ids >= 0
        has[ids[keep], r[keep]] = True
        return np.packbits(has, axis=1)


if __name__ == "__main__":
    main()
