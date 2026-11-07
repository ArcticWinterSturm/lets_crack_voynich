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
                    row.pop("_settings")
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


def null_rows(mode: str, points: tuple[str, ...] | None, draws: int) -> None:
    """The dealt wheel: coverage of every program over the draws."""
    shares: dict[tuple[str, str, str], list[float]] = {}
    for draw in range(draws):
        lab = Lab(points, angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        for name in PAGES:
            page = lab.page(name)
            for spec in CODEBOOKS:
                shares.setdefault((name, spec, ""), []).append(
                    lab.codebook_row(page, program_named(spec), readings=False)[
                        "coverage"
                    ]
                )
            for inp in SPAN_INPUTS:
                for tail in SPAN_TAILS:
                    for k in SPAN_RINGS:
                        program = st.Program(inp, (f"thread{k}",), tail)
                        shares.setdefault((name, program.name, ""), []).append(
                            lab.span_row(page, program, readings=False)["coverage"]
                        )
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
            }
        )


def program_named(spec: str) -> st.Program:
    parts = spec.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def emit(row: dict) -> None:
    row.pop("_settings", None)
    print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
