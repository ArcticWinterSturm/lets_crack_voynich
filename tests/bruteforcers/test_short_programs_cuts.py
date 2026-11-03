import pytest
import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc

QOKAIIN = ("q", "o", "k", "a", "i", "i", "n")


@pytest.fixture(scope="module")
def ctx():
    return sc.Context.of(rd.manuscript_sections(), lines=rd.manuscript_lines(), all_cuts=True)


def test_the_a_family_is_one_unit_of_an_item():
    assert st.item_units(QOKAIIN) == [(0, 1), (1, 2), (2, 3), (3, 7)]
    assert st.item_units(("a", "s")) == [(0, 1), (1, 2)]
    assert st.item_units(("d", "a", "i", "r")) == [(0, 1), (1, 4)]


def test_a_cut_by_the_thread_gives_one_sign_or_almost_the_whole_item():
    assert st.fixed_cut(QOKAIIN, 0, "after") == QOKAIIN
    assert st.fixed_cut(QOKAIIN, 6, "after") == ("n",)
    assert st.fixed_cut(QOKAIIN, 1, "afterx") == ("k", "a", "i", "i", "n")
    assert st.fixed_cut(QOKAIIN, 4, "unit") == ("a", "i", "i", "n")
    assert st.fixed_cut(QOKAIIN, 1, "unit") == ("o",)
    assert st.fixed_cut(QOKAIIN, 4, "unitbefore") == QOKAIIN
    assert st.fixed_cut(QOKAIIN, 0, "beforex") == ()
    assert st.cuts_at(QOKAIIN, 0, "beforex") == []


def test_a_cut_by_the_edge_ignores_the_thread():
    assert st.fixed_cut(QOKAIIN, 0, "first2") == st.fixed_cut(QOKAIIN, 5, "first2") == ("q", "o")
    assert st.fixed_cut(("o",), 0, "last3") == ("o",)
    assert st.fixed_cut(("o",), 0, "dropfirst1") == ()
    assert st.fixed_cut(QOKAIIN, 3, "wprev2") == ("k", "a")


def test_a_fixed_cut_is_an_output_with_one_piece_a_cell(ctx):
    program = st.Program("q1", ("next2", "thread4"), "unit")
    book = ctx.composer.codebook(program)
    assert book.shape == (len(ctx.wheel.settings), st.NP, 1)
    assert (book == ctx.composer.cut_book(st.Program("q1", ("next2", "thread4"), "item"), "unit")).all()
    assert program.name == "q1+next2+thread4+unit"
    assert "jednotka pod nití" in program.describe()


def test_a_fixed_cut_needs_its_table_before_the_universe():
    with pytest.raises(ValueError, match="no table"):
        st.Composer(st.Wheel()).codebook(st.Program("q1", ("thread4",), "unit"))


def test_a_plant_of_a_fixed_cut_reads_back_whole(ctx):
    program = st.Program("q1", ("next2", "thread4"), "afterx")
    book = ctx.composer.codebook(program)
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()[:3]
    made = pl.write(ctx.universe, book, alive, pl.lengths_of(ctx.sections), pl.latin_letters(4000), 9, lines=ctx.lines)
    plant_ctx = ctx.with_page(made.sections)
    for k, setting in enumerate(alive):
        got = rd.read(plant_ctx.universe, book[setting : setting + 1], plant_ctx.paragraph_pages()[k])
        assert got.words_read == 1.0
