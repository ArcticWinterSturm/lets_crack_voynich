import multiprocessing

import numpy as np
import pytest

from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import tolerance as tl

GATE_PROGRAM = st.Program("q1", ("next2", "thread4"), "item")


@pytest.fixture(scope="module")
def ctx():
    return sc.Context.of(rd.manuscript_sections(), lines=rd.manuscript_lines())


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(8000)


def test_the_edits_say_what_the_scribe_did_to_what_the_program_wrote():
    assert tl.edits_between(("a", "l"), ("o", "l")) == ("a>o",)
    assert tl.edits_between(("o", "t"), ("o", "t", "r")) == ("+r",)
    assert tl.edits_between(("o", "t", "y"), ("o", "y")) == ("-t",)
    assert tl.edits_between(("sh", "o"), ("sh", "o")) == ()


def test_the_second_stage_keeps_every_exact_word_and_reads_slips_under_the_true_key(ctx, plain):
    book = ctx.composer.codebook(GATE_PROGRAM)
    settings, permutation = pl.favourable_draw(book, plain, 1)
    made = pl.write(
        ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain, 1, 0.3, 0.0, pl.UnitsOfPage.of(ctx.sections), permutation
    )
    plant = ctx.with_page(made.sections)
    key = pl.true_key(made)
    latin = models.latin()
    stage = tl.second_stage(plant.universe, book, plant.page, key, settings, latin, "language")

    for row_exact, row_second in zip(stage.exact.reading.sections, stage.merged.reading.sections):
        for e, m in zip(row_exact, row_second):
            assert e is None or m == e
    assert stage.taken and all(len(r.edits) <= tl.MAX_EDITS for r in stage.taken)
    assert stage.merged.words_read > stage.exact.words_read
    assert stage.loose.words_read >= stage.merged.words_read
    exact = pl.up_to_duplicates(key, stage.exact, made)
    second = pl.up_to_duplicates(key, stage.merged, made)
    assert second["up_to_duplicates"] > exact["up_to_duplicates"] and second["exact"] > exact["exact"]
    numbers = stage.numbers(key, latin)
    assert numbers["rescued"] == len(stage.taken) and numbers["V_exact"] == pytest.approx(stage.exact.value, abs=0.01)


def test_a_clean_plant_loses_nothing_in_the_second_stage(ctx, plain):
    book = ctx.composer.codebook(GATE_PROGRAM)
    settings, permutation = pl.favourable_draw(book, plain, 2)
    made = pl.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain, 2, permutation=permutation)
    plant = ctx.with_page(made.sections)
    key = pl.true_key(made)
    stage = tl.second_stage(plant.universe, book, plant.page, key, settings, models.latin(), "language")
    exact = pl.up_to_duplicates(key, stage.exact, made)
    second = pl.up_to_duplicates(key, stage.merged, made)
    assert second["exact"] >= exact["exact"] and second["up_to_duplicates"] >= exact["up_to_duplicates"]


def test_a_plant_whose_text_runs_out_raises_a_value_error(ctx, plain):
    book = ctx.composer.codebook(GATE_PROGRAM)
    settings, permutation = pl.favourable_draw(book, plain, 1)
    with pytest.raises(ValueError, match="ran out"):
        pl.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain[:200], 1, permutation=permutation)


def test_an_e_i_plant_whose_text_runs_out_raises_a_value_error(plain):
    ctx = ei.context(rd.manuscript_sections(), rd.manuscript_lines())
    program, step = GATE_PROGRAM, ei.step_named("e+1@letter:01")
    book = ei.book_of(ctx.wheel, ctx.composer, program, step)
    settings = np.flatnonzero((book >= 0).any((1, 2))).tolist()[:3]
    with pytest.raises(ValueError, match="ran out"):
        ei.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain[:200], 7, None, step, ctx.lines)


def run_out(_: int) -> int:
    return pl.next_letter(iter(()), 0)


def test_a_text_run_out_in_a_worker_ends_the_pool_loudly():
    """A StopIteration out of a worker ends imap as if the jobs were done; the ValueError comes through."""
    with multiprocessing.Pool(1) as pool:
        with pytest.raises(ValueError, match="ran out"):
            list(pool.imap(run_out, [1, 2]))
