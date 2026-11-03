import pytest
import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import short_programs as lamac

FAMILIES = (
    "para",
    "next.letter",
    "prev.letter",
    "opp.letter",
    "next.word",
    "opp.word",
    "next.line",
    "p123.letter",
    "p12.word",
    "p1234.letter.word",
    "p31.letter.line",
    "p24.word.line",
    "place.driven",
    "placeset.driven",
    "gallowsplace.driven",
    "len.driven",
    "gallows.driven",
)


@pytest.fixture(scope="module")
def ctx():
    return sc.Context.of(rd.manuscript_sections(), lines=rd.manuscript_lines(), all_cuts=True)


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(4000)


def written(ctx, plain, name, base="find4+item", seed=7):
    program = lamac.walk_program(name, base)
    book = ctx.composer.codebook(program)
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
    settings = alive[:3]
    permutation = np.random.default_rng(seed).permutation(17)
    made = pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        plain,
        seed,
        permutation=permutation,
        walk=program.walk,
        lines=ctx.lines,
    )
    return program, book, made, ctx.with_page(made.sections)


@pytest.mark.parametrize("name", FAMILIES)
def test_the_reading_goes_where_the_scribe_went(ctx, plain, name):
    """Written forward by the plant, read back by the machine under the true setting: every word, the letters allowed."""
    program, book, made, plant_ctx = written(ctx, plain, name)
    pages = plant_ctx.paragraph_pages()
    for k, setting in enumerate(made.settings):
        got = rd.read(plant_ctx.universe, book[setting : setting + 1], pages[k], walk=program.walk)
        assert got.words_read == 1.0, f"paragraph {k}: {got.words_read}"
        pieces = [piece for word in got.pieces[0] for piece in word]
        assert sum(len(p) for p in pieces) == sum(
            len(unit[0][0]) for word in made.sections[k] for unit in word[0]
        ), "the units of the words are all read"


@pytest.mark.parametrize("name", ("next.letter", "p1234.letter.word", "next.word"))
def test_a_wrong_walk_cannot_write_the_text(ctx, plain, name):
    """The point of a state: another walk under the same setting does not read a walking text."""
    program, book, made, plant_ctx = written(ctx, plain, name)
    page = plant_ctx.paragraph_pages()[0]
    setting = made.settings[0]
    other = lamac.walk_program("prev.letter" if name != "prev.letter" else "next.letter", "find4+item")
    wrong = rd.read(plant_ctx.universe, book[setting : setting + 1], page, walk=other.walk)
    assert wrong.words_read < 0.85


def test_a_slip_does_not_lose_the_words_after_it(ctx, plain):
    """A word not read hides its letters; a clock of letters picks up again instead of losing the paragraph."""
    program, book, made, plant_ctx = written(ctx, plain, "next.letter")
    words = [list(word) for word in made.sections[0]]
    words[5] = [pl.lattices.chain_of_units(("@", "@"))]
    page = rd.page_of(plant_ctx.universe, [words], lines=[ctx.lines[0]])
    got = rd.read(plant_ctx.universe, book[made.settings[0] : made.settings[0] + 1], page, walk=program.walk)
    assert got.reading.sections[0][5] is None
    assert got.words_read > 0.95


def test_coverage_bounds_every_walk_of_its_steps(ctx, plain):
    program, book, made, plant_ctx = written(ctx, plain, "next.letter")
    coverage = rd.Coverage(plant_ctx.universe, plant_ctx.page)
    bound = coverage.per_setting(book)
    for k, setting in enumerate(made.settings):
        assert bound[setting, k] == len(made.sections[k])


def test_the_walks_are_counted_as_they_are_listed():
    for period in (2, 3, 4):
        counts = st.walk_counts(period)
        assert sum(counts.values()) == len(st.walks(period))
    names = [walk.name for walk in st.walks(3)]
    assert len(names) == len(set(names))
    assert {"next.letter", "prev.word", "opp.line", "para", "len.driven"} <= set(names)
    assert st.walk_named("p1234.letter").path == (0, 1, 2, 3)


def test_a_book_turned_by_a_quarter_is_one_base(ctx):
    plain_book = ctx.composer.codebook(st.Program("any", ("thread4",), "item"))
    jumped = ctx.composer.codebook(st.Program("any", ("next2", "thread4"), "item"))
    assert lamac.rotations_fingerprint(plain_book) == lamac.rotations_fingerprint(jumped)


def test_cuts_go_through_the_thread():
    signs = ("q", "o", "k", "a", "r")
    assert st.cuts_at(signs, 1, "before") == [("q", "o")]
    assert st.cuts_at(signs, 1, "after") == [("o", "k", "a", "r")]
    assert st.cuts_at(signs, 1, "thread")[0] == signs
    assert ("q", "o", "k") in st.cuts_at(signs, 1, "thread")
    assert ("k", "a") not in st.cuts_at(signs, 1, "thread")
    assert ("k", "a") in st.cuts_at(signs, 1, "free")
    assert len(st.cuts_at(signs, 1, "free")) == 15


def test_a_book_of_cuts_holds_the_whole_item_first(ctx):
    program = st.Program("q1", ("thread4",), "item")
    whole = ctx.composer.codebook(program)
    cuts = ctx.composer.cut_book(program, "thread")
    assert cuts.shape[:2] == whole.shape[:2]
    written_whole = whole[..., 0] >= 0
    assert (cuts[..., 0][written_whole] == whole[..., 0][written_whole]).all()


def test_a_cut_plant_reads_through_the_book_of_cuts(ctx, plain):
    program = st.Program("q1", ("next2", "thread4"), "item")
    write_book = ctx.composer.cut_book(program, "before")
    read_book = ctx.composer.cut_book(program, "thread")
    alive = np.flatnonzero((write_book >= 0).any((1, 2))).tolist()[:3]
    made = pl.write(ctx.universe, write_book, alive, pl.lengths_of(ctx.sections), plain, 9, lines=ctx.lines)
    plant_ctx = ctx.with_page(made.sections, "thread")
    for k, setting in enumerate(alive):
        got = rd.read(plant_ctx.universe, read_book[setting : setting + 1], plant_ctx.paragraph_pages()[k], packed=True)
        assert got.words_read == 1.0


def test_the_aim_of_the_thread_is_an_axis():
    middle = st.Wheel("middle")
    assert (middle.row_cells == st.Wheel().row_cells).all()
    start, end = st.Wheel("start").row_cells, st.Wheel("end").row_cells
    assert (start != middle.row_cells).any() and (end != middle.row_cells).any()
    program = st.Program("q1", ("thread4",), "item")
    gaps = (st.Composer(middle).codebook(program) < 0).mean()
    nearest = st.Composer(st.Wheel("nearest")).codebook(program)
    assert (nearest >= 0).all() and gaps > 0


def test_qo_counts_the_words_on_q_whatever_is_read(ctx):
    empty = rd.Read(rd.decrypt.Reading([[None] * len(s) for s in ctx.sections]), [], [], [])
    qo = sc.qo_repeats(ctx.sections, empty)
    assert qo["words"] > 0 and qo["read"] == 0


def test_a_program_must_leave_the_row():
    assert not st.goes_through_another_ring(("next2",))
    assert not st.goes_through_another_ring(("opposite", "prev2"))
    assert not st.goes_through_another_ring(("thread2",))
    assert st.goes_through_another_ring(("next2", "thread4"))
    assert st.goes_through_another_ring(("find4",))
    assert st.goes_through_another_ring(("below", "above"))
    assert st.finds_the_same_sign(("find4", "above")) and not st.finds_the_same_sign(("thread4",))
    assert all(st.goes_through_another_ring(p.steps) for p in st.programs(2))
