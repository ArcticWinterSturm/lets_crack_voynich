"""
Step 0 of the thread's point (item 10 of the wheel thread; RemoteFox 7 Nov 2026 through Fable: the point of the thread
inside the sign of the row "není žádná nepřesnost", it carries text, "jo, má se rozšířit VM"; 6 Nov: "neuvažuj
nejlevnější, víc rozkladů ti umožňuje narvat do stejného slova víc cleartextu"): with the point the scribe's choice at
every letter (steps.Wheel(points=POINTS): the start, middle or end of the sign's arc), how much more of f58r and f66r
does the wheel write without filler, and what does it cost the reader?

Programs  the code books of 10a (any+find3+opposite+thread1+sign / +unit, the best fixed quarter q1+next2+above+thread3
          +sign) and the piece between two threads (span books, the chain: a letter's piece runs to the next letter's
          thread): the thread from the row onto ring 1, 3 or 4 (`threadK`), the shorter way, the last letter's tail to
          the end of its item or one sign (arc_item, arc_one), in one quarter (q1) or any (`any`); and the ring chosen
          per piece (Composer.ring_span_book) under the rules free (per piece), word (one ring a word), section (one a
          paragraph). No gap rule ("none"): every setting.
Sieves    per page (his reading, box.sources), the setting per paragraph the one that writes most words:
            coverage   the share of the page's words the program writes (Coverage.paths / spans.chain_paths > 0)
            readings   per written word the letter sequences the reader is left with, key and setting known
                       (Coverage.readings, spans.chain_readings): the median and the share with exactly one; and the
                       scribe's paths (sequences of letters and choices) for scale
            shape      Latin written by the program (sieves.py) against the manuscript and the kllmt null
          each with the point on the middle (today) and with the three points.
Null      the dealt wheel (box.wheel.angle_rings.dealt: the items of rings 1, 3, 4 dealt among the arcs), the same
          programs with the same points, DRAWS draws: coverage (mean, sd, max).
Control   `known`: with the point on the middle the code reproduces the known answers: Fable's any_spans.py /
          any_spans_rings.py (f66r / f58r, `any`, tail item: r1 0.077 / 0.131, r3 0.108 / 0.174, r4 0.049 / 0.131,
          ring per piece 0.509 / 0.528) and 10a (any+find3+opposite+thread1+sign 0.969 / 0.938).
Merges    the wheel's units (sh and ch signs of the wheel, the a family by glyphs as the wheel draws it); r and s apart.

Prediction (written before the run). The point adds choices, not a new kind of piece: coverage rises a little (fixed
quarter 0.65 to about 0.75, `any` sign already 0.94 / 0.97 to about 0.97, one-ring spans 0.05-0.17 to 0.1-0.3, ring per
piece 0.5 to 0.6-0.7), the readings per word grow (any: median above 24, fixed quarter from 1-2 to 2-4), the dealt
wheel with the same three points rises as much, and the shape stays where it was (kllmt for sign outputs).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/thread_point.py known > results/2026-11-07_thread_point/known_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/thread_point.py measure [--draws 10] > results/2026-11-07_thread_point/thread_point_run.txt
"""

from __future__ import annotations

import sys
import json
import argparse
from dataclasses import dataclass

import numpy as np

from box.wheel import angle_rings
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import sieves as sv
from bruteforcers.short_programs import reading as rd

PAGES = ("f66r", "f58r")
CODEBOOKS = (
    "any+find3+opposite+thread1+sign",
    "any+find3+opposite+thread1+unit",
    "q1+next2+above+thread3+sign",
)
SPAN_RINGS = (1, 3, 4)
SPAN_INPUTS = ("q1", "any")
SPAN_TAILS = ("arc_item", "arc_one")
POINT_MODES = {"middle": None, "three": st.POINTS}
DRAWS = 10
NULL_SEED = 7000


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("known", help="the known answers with the point on the middle")
    measure = commands.add_parser(
        "measure", help="the three sieves with and without the points, the dealt null"
    )
    measure.add_argument("--draws", type=int, default=DRAWS)
    null = commands.add_parser("null", help="the dealt wheel alone, both point modes")
    null.add_argument("--draws", type=int, default=DRAWS)
    null.add_argument(
        "--first",
        type=int,
        default=0,
        help="the first draw (more draws after earlier ones)",
    )
    null.add_argument(
        "--points", choices=tuple(POINT_MODES), default=None, help="one point mode only"
    )
    null.add_argument(
        "--rings-only",
        action="store_true",
        help="only the ring chosen per piece, `any`, rule free",
    )
    commands.add_parser(
        "structure",
        help="per paragraph the points the words are written with; f66r line 4 word by word",
    )
    args = parser.parse_args()
    print(
        __doc__.split("Prediction (written before the run).")[1]
        .split("Run from")[0]
        .strip(),
        flush=True,
    )
    if args.command == "known":
        known()
        return
    if args.command == "null":
        for mode, points in POINT_MODES.items():
            if args.points in (None, mode):
                null_rows(mode, points, args.draws, args.first, args.rings_only)
        return
    if args.command == "structure":
        structure()
        return
    measure_all(args.draws)


def known() -> None:
    lab = Lab(None)
    for name in PAGES:
        page = lab.page(name)
        for program in (
            st.Program("any", (f"thread{k}",), "arc_item") for k in SPAN_RINGS
        ):
            emit(
                {
                    "page": name,
                    "program": program.name,
                    **lab.span_row(page, program, readings=False),
                }
            )
        emit(
            {
                "page": name,
                "program": "any+thread1|3|4+arc_item",
                "rule": "free",
                **lab.rings_row(page, "any", "arc_item", "free", readings=False),
            }
        )
        emit(
            {
                "page": name,
                "program": CODEBOOKS[0],
                **lab.codebook_row(page, program_named(CODEBOOKS[0]), readings=False),
            }
        )


def measure_all(draws: int) -> None:
    reference = sv.Reference.manuscript()
    plain = sv.latin()
    for mode, points in POINT_MODES.items():
        lab = Lab(points)
        for name in PAGES:
            page = lab.page(name)
            if mode == "middle":
                emit(
                    {
                        "page": name,
                        "reference": "manuscript",
                        **sv.shape(
                            [sv.glyphs_of(w) for w in page.written], reference, 0.0
                        ),
                    }
                )
                emit(
                    {
                        "page": name,
                        "null": "kllmt",
                        **sv.mean_shape(
                            lambda seed: sv.kllmt_plant(
                                reference, page.lengths, plain, seed
                            ),
                            reference,
                        ),
                    }
                )
            for spec, row in lab.rows(page, reference, plain):
                emit({"page": name, "points": mode, "program": spec, **row})
    for mode, points in POINT_MODES.items():
        null_rows(mode, points, draws)


@dataclass
class Page:
    """A page read for the sieves: the coverage of its word types, the glyph lengths and the words as written."""

    name: str
    coverage: rd.Coverage
    lengths: list[list[int]]
    written: list[str]


class Lab:
    """A wheel (the drawn one or a dealt one) with its composer, universe and pages."""

    def __init__(
        self, points: tuple[str, ...] | None, rings: dict | None = None
    ) -> None:
        self.wheel = st.Wheel(fixed_cuts=True, points=points, rings=rings)
        self.wheel.add_spans()
        self.composer = st.Composer(self.wheel)
        self.universe = rd.Universe.of(self.wheel)

    def page(self, name: str) -> Page:
        sections = rd.manuscript_sections(name)
        built = rd.page_of(self.universe, sections, lines=rd.manuscript_lines(name))
        written = [
            w.written for paragraph in rd.manuscript_words(name) for w in paragraph
        ]
        return Page(
            name, rd.Coverage(self.universe, built), sv.page_lengths(name), written
        )

    def rows(self, page: Page, reference: sv.Reference, plain: list[int]):
        """Every program of the module on the page: coverage, readings, shape."""
        for spec in CODEBOOKS:
            program = program_named(spec)
            row = self.codebook_row(page, program)
            book = self.composer.codebook(program, "none")
            settings = row.pop("_settings")
            row["shape"] = sv.mean_shape(
                lambda seed: sv.codebook_plant(
                    self.universe, book, settings, page.lengths, plain, seed
                ),
                reference,
            )
            yield spec, row
        for inp in SPAN_INPUTS:
            for tail in SPAN_TAILS:
                for k in SPAN_RINGS:
                    program = st.Program(inp, (f"thread{k}",), tail)
                    row = self.span_row(page, program)
                    book = self.composer.span_book(program, "none")
                    copies = self.wheel.choices(program)
                    settings = row.pop("_settings")
                    row["shape"] = sv.mean_shape(
                        lambda seed: sv.span_plant(
                            self.universe,
                            book,
                            tail,
                            copies,
                            settings,
                            page.lengths,
                            plain,
                            seed,
                        ),
                        reference,
                    )
                    yield program.name, row
                for rule in sp.RING_RULES:
                    row = self.rings_row(page, inp, tail, rule)
                    settings = row.pop("_settings")
                    if rule == "free":
                        programs = tuple(
                            st.Program(inp, (f"thread{k}",), tail) for k in SPAN_RINGS
                        )
                        book = self.composer.ring_span_book(programs, "none")
                        copies = self.wheel.choices(programs[0])
                        row["shape"] = sv.mean_shape(
                            lambda seed: sv.span_plant(
                                self.universe,
                                book,
                                tail,
                                copies,
                                settings,
                                page.lengths,
                                plain,
                                seed,
                            ),
                            reference,
                        )
                    yield f"{inp}+thread1|3|4+{tail}", {"rule": rule, **row}

    def codebook_row(
        self, page: Page, program: st.Program, readings: bool = True
    ) -> dict:
        book = self.composer.codebook(program, "none")
        paths = page.coverage.paths(book)
        return summary(
            page,
            paths,
            lambda s, ty: page.coverage.readings(book[s], ty) if readings else 0,
        )

    def span_row(self, page: Page, program: st.Program, readings: bool = True) -> dict:
        book = self.composer.span_book(program, "none")
        copies = self.wheel.choices(program)
        paths = sp.chain_paths(page.coverage, book)
        return summary(
            page,
            paths,
            lambda s, ty: (
                sp.chain_readings(page.coverage, book[s], ty, copies) if readings else 0
            ),
        )

    def rings_row(
        self, page: Page, inp: str, tail: str, rule: str, readings: bool = True
    ) -> dict:
        programs = tuple(st.Program(inp, (f"thread{k}",), tail) for k in SPAN_RINGS)
        book = self.composer.ring_span_book(programs, "none")
        copies = self.wheel.choices(programs[0])
        rings = len(SPAN_RINGS)
        paths = sp.chain_paths(page.coverage, book, rings, rule)
        block = book.shape[1] + 1

        def count(s: int, ty: int) -> int:
            if not readings:
                return 0
            if rule == "section":
                ring, setting = divmod(s, book.shape[0])
                return sp.chain_readings(
                    page.coverage,
                    book[setting][:, ring * block : (ring + 1) * block],
                    ty,
                    copies,
                )
            return sp.chain_readings(page.coverage, book[s], ty, copies, rings, rule)

        return summary(page, paths, count)


def summary(page: Page, paths: np.ndarray, readings_of) -> dict:
    """Coverage with the best setting per paragraph, the readings and the paths of the written words."""
    coverage = page.coverage
    written = paths[:, coverage.word_type] > 0
    settings, readings, ways = [], [], []
    for a, b in zip(coverage.bounds, coverage.bounds[1:]):
        best = int(written[:, a:b].sum(1).argmax())
        settings.append(best)
        for w in range(a, b):
            ty = int(coverage.word_type[w])
            if paths[best, ty] > 0:
                ways.append(float(paths[best, ty]))
                readings.append(readings_of(best, ty))
    n = len(coverage.word_type)
    out = {"coverage": round(len(ways) / n, 3), "_settings": settings}
    if ways:
        out["paths_median"] = float(np.median(ways))
        if any(readings):
            out["readings_median"] = float(np.median(readings))
            out["readings_one"] = round(
                sum(r == 1 for r in readings) / len(readings), 3
            )
            out["readings_le2"] = round(
                sum(r <= 2 for r in readings) / len(readings), 3
            )
    return out


def null_rows(
    mode: str,
    points: tuple[str, ...] | None,
    draws: int,
    first: int = 0,
    rings_only: bool = False,
) -> None:
    """
    The dealt wheel: coverage of every program over the draws first .. first + draws - 1 (the values listed, so runs
    of more draws add up); rings_only: only the ring chosen per piece with `any` under the rule free.
    """
    shares: dict[tuple[str, str, str], list[float]] = {}
    for draw in range(first, first + draws):
        lab = Lab(points, angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        for name in PAGES:
            page = lab.page(name)
            if rings_only:
                for tail in SPAN_TAILS:
                    got = lab.rings_row(page, "any", tail, "free", readings=False)[
                        "coverage"
                    ]
                    shares.setdefault(
                        (name, f"any+thread1|3|4+{tail}", "free"), []
                    ).append(got)
                continue
            for spec in CODEBOOKS:
                got = lab.codebook_row(page, program_named(spec), readings=False)[
                    "coverage"
                ]
                shares.setdefault((name, spec, ""), []).append(got)
            for inp in SPAN_INPUTS:
                for tail in SPAN_TAILS:
                    for k in SPAN_RINGS:
                        program = st.Program(inp, (f"thread{k}",), tail)
                        got = lab.span_row(page, program, readings=False)["coverage"]
                        shares.setdefault((name, program.name, ""), []).append(got)
                    for rule in sp.RING_RULES:
                        got = lab.rings_row(page, inp, tail, rule, readings=False)[
                            "coverage"
                        ]
                        shares.setdefault(
                            (name, f"{inp}+thread1|3|4+{tail}", rule), []
                        ).append(got)
        print(
            json.dumps(
                {"null": "dealt wheel", "points": mode, "draw": draw, "done": True}
            ),
            file=sys.stderr,
            flush=True,
        )
    for (name, spec, rule), values in shares.items():
        row = {
            "page": name,
            "points": mode,
            "program": spec,
            "null": "dealt wheel",
            "draws": len(values),
        }
        if rule:
            row["rule"] = rule
        emit(
            row
            | {
                "mean": round(float(np.mean(values)), 3),
                "sd": round(float(np.std(values)), 3),
                "max": round(max(values), 3),
                "values": values,
            }
        )


STRUCTURE_SPANS = (("any", "arc_item", (3,)), ("any", "arc_item", SPAN_RINGS))
EXAMPLE = ("qokeeody", "qokeody", "qokeody", "qokar")
EXAMPLE_PAGE = "f66r"
EXAMPLE_PATHS = 3


def structure() -> None:
    """
    With the three points: per paragraph the best setting and how many of its words one point alone writes (start,
    middle, end), how many only a mix of points within the word, and the best single point for the whole paragraph;
    then f66r line 4 word by word (setting, places, points, pieces of the first paths).
    """
    lab = Lab(st.POINTS)
    for name in PAGES:
        page = lab.page(name)
        for spec in CODEBOOKS:
            program = program_named(spec)
            book = lab.composer.codebook(program, "none")
            per = book.shape[2] // lab.wheel.choices(program)
            point_of = (np.arange(book.shape[2]) // per) % lab.wheel.n_points
            books = [
                np.where(point_of[None, None, :] == k, book, -1)
                for k in range(lab.wheel.n_points)
            ]
            paths = page.coverage.paths(book)
            alone = [page.coverage.paths(b) for b in books]
            for row in paragraph_points(lab, page, paths, alone):
                emit({"page": name, "program": spec, **row})
            example(
                lab,
                page,
                spec,
                lambda s, ty: codebook_paths(
                    page.coverage, book[s], ty, lab.wheel.choices(program), per
                ),
                paths,
            )
        for inp, tail, rings in STRUCTURE_SPANS:
            programs = tuple(st.Program(inp, (f"thread{k}",), tail) for k in rings)
            book = lab.composer.ring_span_book(programs, "none")
            copies = lab.wheel.choices(programs[0])
            rows = book.shape[1]
            point_of_row = (np.arange(rows) % copies) % lab.wheel.n_points
            point_of_col = np.where(
                np.arange(book.shape[2]) % (rows + 1) == rows,
                -1,
                point_of_row[
                    np.minimum(np.arange(book.shape[2]) % (rows + 1), rows - 1)
                ],
            )
            books = []
            for k in range(lab.wheel.n_points):
                keep = (point_of_row[:, None] == k) & (
                    (point_of_col[None, :] == k) | (point_of_col[None, :] == -1)
                )
                books.append(np.where(keep[None], book, -1))
            spec = f"{inp}+thread{'|'.join(map(str, rings))}+{tail}"
            paths = sp.chain_paths(page.coverage, book, len(rings))
            alone = [sp.chain_paths(page.coverage, b, len(rings)) for b in books]
            for row in paragraph_points(lab, page, paths, alone):
                emit({"page": name, "program": spec, **row})
            example(
                lab,
                page,
                spec,
                lambda s, ty: chain_paths_of(page.coverage, book[s], ty, copies),
                paths,
            )


def paragraph_points(
    lab: Lab, page: Page, paths: np.ndarray, alone: list[np.ndarray]
) -> list[dict]:
    coverage = page.coverage
    written = paths[:, coverage.word_type] > 0
    out = []
    for k, (a, b) in enumerate(zip(coverage.bounds, coverage.bounds[1:])):
        best = int(written[:, a:b].sum(1).argmax())
        types = coverage.word_type[a:b]
        here = paths[best, types] > 0
        by_point = [(x[best, types] > 0) for x in alone]
        single = np.any(by_point, axis=0)
        whole = [
            int(x[:, coverage.word_type[a:b]].__gt__(0).sum(1).max()) for x in alone
        ]
        out.append(
            {
                "paragraph": k,
                "words": int(b - a),
                "setting": lab.wheel.settings[best].describe(),
                "written": int(here.sum()),
                "by_one_point": {
                    point: int(x.sum()) for point, x in zip(st.POINTS, by_point)
                },
                "only_a_mix": int((here & ~single).sum()),
                "one_point_for_the_paragraph": {
                    point: n for point, n in zip(st.POINTS, whole)
                },
            }
        )
    return out


def example(lab: Lab, page: Page, spec: str, paths_of, paths: np.ndarray) -> None:
    """f66r line 4 under its paragraph's best setting: per word the first paths (place, point, piece, ring)."""
    if page.name != EXAMPLE_PAGE:
        return
    coverage = page.coverage
    at = next(
        i
        for i in range(len(page.written))
        if tuple(page.written[i : i + len(EXAMPLE)]) == EXAMPLE
    )
    k = next(
        k
        for k, (a, b) in enumerate(zip(coverage.bounds, coverage.bounds[1:]))
        if a <= at < b
    )
    a, b = coverage.bounds[k], coverage.bounds[k + 1]
    best = int((paths[:, coverage.word_type[a:b]] > 0).sum(1).argmax())
    for w in range(at, at + len(EXAMPLE)):
        found = paths_of(best, int(coverage.word_type[w]))
        emit(
            {
                "example": f"{EXAMPLE_PAGE} line 4",
                "program": spec,
                "word": page.written[w],
                "setting": lab.wheel.settings[best].describe(),
                "paths": float(paths[best, coverage.word_type[w]]),
                "first": [" ".join(step) for step in found],
            }
        )


def codebook_paths(
    coverage: rd.Coverage, table: np.ndarray, ty: int, choices: int, per: int
) -> list[tuple[str, ...]]:
    """The first EXAMPLE_PATHS paths of a word type through a code book table [17, columns]: place, point, piece."""
    end, spans = coverage.types[ty]
    quarters = choices // len(st.POINTS)
    found: list[tuple[str, ...]] = []

    def walk(node: int, steps: tuple[str, ...]) -> None:
        if len(found) >= EXAMPLE_PATHS:
            return
        if node == end:
            found.append(steps)
            return
        for a, b, piece in sorted(spans):
            if a != node:
                continue
            for letter, column in zip(*np.nonzero(table == piece)):
                choice = column // per
                quarter, point = divmod(int(choice), len(st.POINTS))
                place = (
                    int(letter) + st.QUARTER * quarter if quarters > 1 else int(letter)
                )
                walk(
                    b,
                    steps
                    + (
                        f"{place}:{st.POINTS[point]}:{''.join(coverage_piece(coverage, piece))}",
                    ),
                )

    walk(0, ())
    return found


def chain_paths_of(
    coverage: rd.Coverage, table: np.ndarray, ty: int, copies: int
) -> list[tuple[str, ...]]:
    """The first EXAMPLE_PATHS paths of a word type through a span table [R, rings x (R + 1)]: place, point, ring, piece."""
    rows = table.shape[0]
    end, spans = coverage.types[ty]
    found: list[tuple[str, ...]] = []

    def label(row: int, column: int, piece: int) -> str:
        letter, copy = divmod(row, copies)
        quarter, point = divmod(copy, len(st.POINTS))
        ring = SPAN_RINGS[column // (rows + 1)] if table.shape[1] > rows + 1 else "-"
        return f"{letter + st.QUARTER * quarter}:{st.POINTS[point]}:r{ring}:{''.join(coverage_piece(coverage, piece))}"

    def walk(node: int, row: int | None, steps: tuple[str, ...]) -> None:
        if len(found) >= EXAMPLE_PATHS:
            return
        for a, b, piece in sorted(spans):
            if a != node:
                continue
            for r, c in zip(*np.nonzero(table == piece)):
                if row is not None and r != row:
                    continue
                target = c % (rows + 1)
                if target == rows:
                    if b == end:
                        found.append(steps + (label(int(r), int(c), piece),))
                    continue
                walk(b, int(target), steps + (label(int(r), int(c), piece),))

    walk(0, None, ())
    return found


def coverage_piece(coverage: rd.Coverage, piece: int) -> tuple[str, ...]:
    return coverage.pieces[piece]


def program_named(spec: str) -> st.Program:
    parts = spec.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def emit(row: dict) -> None:
    row.pop("_settings", None)
    print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
