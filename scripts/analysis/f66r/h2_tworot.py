"""
H2 of the note docs/pozorovani/kolo_pouziti_2026-11-04.md (agent's hypothesis): the column of f66r turns ring 1 against
the row; the blocks whose word stands on ring 1 (saly: lines 12, 13; saiin: lines 25, 26) describe the drawn position.
Wheel 1|2|34q of two_turns.py: pair 1 = ring 1 against the row, as drawn or a quarter either way; pair 2 = the inner
disc, 204 aims. f66r (his reading from paper) read line by line: every line a section of the straightener, one setting
per line, one key for the page.

Measure   per program, over the lines whose reading reads at least MIN_WORDS words (the others undetermined): h2 = how
          many of the four H2 lines chose pair 1 as drawn; p against four lines drawn at random among the determined
          ones (DRAWS). Beside: zero = share of determined lines as drawn; colops.statistic over the value of pair 1
          (rel: same sign, same step of pair 1; o: o-lines, same pair 1; abs: same sign, same pair 1) against the column
          dealt among the lines (colops.NULL_DEALS).
Programs  one quarter, up to two steps through another ring, outputs item, sign, unit, before, after, whose book follows
          pair 1 (two_turns.angles_of: pair 1 or two); the TOP of them by the share of f66r's words their book can
          write at all under some position (coverage), so that the reading has something to choose by.
Control   two plants per --control-seeds over the best program: Latin written line by line with pair 1 as drawn on the
          H2 lines and a quarter on the others (pair 2 drawn per line), and with pair 1 drawn per line; the first must
          give h2 4 and a low p, the second not.
No registration (a probe of the note, not a family); nothing merges beyond the short programs' reading.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/f66r/h2_tworot.py --top 24 --control-seeds 2
"""

from __future__ import annotations

import time
import random
import argparse

import numpy as np

from box import report
from box.sources import f66r
from vm2 import lattices
from analysis.f66r import colops
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import two_turns as tt

SPACE = "1|2|34q"
H2_LINES = (11, 12, 24, 25)
MIN_WORDS = 3
DRAWS = 5000
OUTPUTS = ("item", "sign", "unit", "before", "after")


def main() -> None:
    args = parse_args()
    sections = [[lattices.chains_of(word, bench_units=True) for word in line] for line in f66r.lines("paper")]
    ctx = tt.Context.of_turned(sections, layouts=(SPACE,))
    page = rd.page_of(ctx.universe, sections)
    pair2 = len(tt.pair_choices(SPACE, 2))
    chosen = choose_programs(ctx, page, args.top)
    progress = report.Progress(report.job_name(), total=len(chosen) + 2 * args.control_seeds, unit="read")
    print(f"space {SPACE}: {len(chosen)} programs, H2 lines {[k + 1 for k in H2_LINES]}, min words {MIN_WORDS}", flush=True)
    for seed in range(1, args.control_seeds + 1):
        for drawn in (False, True):
            control_row(ctx, chosen[0][1], sections, pair2, seed, drawn)
            progress.advance(1, f"control {seed}")
    for coverage, program in chosen:
        started = time.time()
        distinct = ctx.distinct(program)
        got = sg.straighten(ctx.universe, distinct.book, page, 1, **sg.QUICK)
        if got is None:
            print(f"R {program.name} none", flush=True)
        else:
            pairs = pair_one(got, distinct, pair2)
            print(f"R {program.name} coverage={coverage:.2f} words={got.read.words_read:.2f} {measure(pairs)} t={time.time() - started:.0f}", flush=True)
        progress.advance(1, program.name)
    progress.finish()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--top", type=int, default=24)
    parser.add_argument("--control-seeds", type=int, default=2)
    return parser.parse_args()


def choose_programs(ctx: tt.Context, page: rd.Page, top: int) -> list[tuple[float, tt.TwoTurnProgram]]:
    """The TOP programs following pair 1 by the share of f66r's words their book can write under some position."""
    cov = rd.Coverage(ctx.universe, page)
    sizes = np.array([len(section) for section in page.words], dtype=float)
    found = []
    for base in st.programs(max_steps=2, outputs=OUTPUTS):
        if base.input == "any" or not st.goes_through_another_ring(base.steps):
            continue

        program = tt.TwoTurnProgram(base, SPACE)
        full = ctx.full_book(program)
        if tt.angles_of(full, SPACE) not in ("pair 1", "two"):
            continue

        written = cov.per_setting(ctx.distinct(program).book).max(axis=0)
        found.append((float(written.sum() / sizes.sum()), program))
    found.sort(key=lambda row: -row[0])
    return found[:top]


def pair_one(got: sg.Straightened, distinct: tt.Distinct, pair2: int) -> list[int]:
    """Per line the choice of pair 1 (0 as drawn, 1 a quarter on, 2 a quarter back), -1 where under MIN_WORDS read."""
    out = []
    for setting, words in zip(got.settings, got.read.reading.sections):
        read = sum(word is not None for word in words)
        out.append(-1 if setting < 0 or read < MIN_WORDS else int(distinct.first[setting]) // pair2)
    return out


def measure(pairs: list[int]) -> str:
    rng = random.Random(7)
    known = [k for k, value in enumerate(pairs) if value >= 0]
    h2 = sum(pairs[k] == 0 for k in H2_LINES)
    h2_known = sum(pairs[k] >= 0 for k in H2_LINES)
    zero = sum(pairs[k] == 0 for k in known) / max(1, len(known))
    if h2_known:
        null = [sum(pairs[k] == 0 for k in rng.sample(known, h2_known)) for _ in range(DRAWS)]
        p = (1 + sum(x >= h2 for x in null)) / (1 + DRAWS)
    else:
        p = float("nan")
    coordinates = [(SPACE, None, value) for value in range(3)]
    settings = [value if value >= 0 else -1 for value in pairs]
    rel, opairs, absolute = colops.statistic(settings, colops.COLUMN, coordinates)
    dealt = []
    for _ in range(colops.NULL_DEALS):
        column = list(colops.COLUMN)
        rng.shuffle(column)
        dealt.append(colops.statistic(settings, column, coordinates))
    p_abs = (1 + sum(d[2] >= absolute for d in dealt)) / (1 + len(dealt))
    p_relo = (1 + sum(d[0] + d[1] >= rel + opairs for d in dealt)) / (1 + len(dealt))
    return (f"determined={len(known)} h2={h2}/{h2_known} p_h2={p:.4f} zero={zero:.2f} abs={absolute} p_abs={p_abs:.4f} "
            f"rel+o={rel + opairs} p_relo={p_relo:.4f} pair1={pairs}")


def control_row(ctx: tt.Context, program: tt.TwoTurnProgram, sections: list, pair2: int, seed: int, drawn: bool) -> None:
    """A plant written with pair 1 as drawn on the H2 lines and a quarter elsewhere (or drawn per line), read back."""
    rng = random.Random(seed)
    full = ctx.full_book(program)
    distinct = ctx.distinct(program)
    alive = [k for k in range(len(full)) if (full[k] >= 0).any()]
    settings = []
    for line in range(len(sections)):
        wanted = rng.choice((0, 1, 2)) if drawn else 0 if line in H2_LINES else rng.choice((1, 2))
        options = [k for k in alive if k // pair2 == wanted]
        settings.append(rng.choice(options))
    plain = pl.latin_letters(pl.PAGE_LETTERS)
    made = pl.write(ctx.universe, full, settings, pl.lengths_of(sections), plain, seed)
    page = rd.page_of(ctx.universe, made.sections)
    got = sg.straighten(ctx.universe, distinct.book, page, seed, **sg.QUICK)
    pairs = pair_one(got, distinct, pair2)
    truth = [k // pair2 for k in settings]
    right = sum(a == b for a, b in zip(pairs, truth))
    kind = "drawn" if drawn else "h2"
    print(f"C {kind} seed {seed} {program.name}: pair 1 right {right}/{len(truth)} words={got.read.words_read:.2f} {measure(pairs)}", flush=True)


if __name__ == "__main__":
    main()
