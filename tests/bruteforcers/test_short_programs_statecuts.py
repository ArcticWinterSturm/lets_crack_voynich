import pytest
import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import state_cuts as sx

PROGRAMS = (
    "q1+next2+thread4+first:before:unit",
    "q1+next2+thread4+first:before:sign",
    "q1+next2+thread4+first:wprev2:afterx",
    "q1+next2+thread4+turns:unit:afterx",
    "q1+next2+thread4+turns:item:wnext2",
)


@pytest.fixture(scope="module")
def ctx():
    return sx.context()


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(4000)


def written(ctx, plain, name, seed=7):
    program = sx.program_named(name)
    book = ctx.book(program)
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
    settings = alive[:: max(1, len(alive) // 3)][:3]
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


@pytest.mark.parametrize("name", PROGRAMS)
def test_the_reading_cuts_where_the_scribe_cut(ctx, plain, name):
    """Written forward by the plant, read back by the machine under the true setting: every word, every unit."""
    program, book, made, plant_ctx = written(ctx, plain, name)
    pages = plant_ctx.paragraph_pages()
    for k, setting in enumerate(made.settings):
        got = rd.read(plant_ctx.universe, book[setting : setting + 1], pages[k], walk=program.walk)
        assert got.words_read == 1.0, f"paragraph {k}: {got.words_read}"
        units = sum(len(p) for word in got.pieces[0] for p in word)
        assert units == sum(len(unit[0][0]) for word in made.sections[k] for unit in word[0])


def test_the_first_piece_is_cut_by_a_and_the_rest_by_b(ctx, plain):
    program, book, made, plant_ctx = written(ctx, plain, "q1+next2+thread4+first:before:unit")
    setting = made.settings[0]
    got = rd.read(plant_ctx.universe, book[setting : setting + 1], plant_ctx.paragraph_pages()[0], walk=program.walk)
    for turns in got.turns[0]:
        assert turns[0][0] == 0 and all(now == 1 for now, _ in turns[1:])


def test_a_wrong_state_cannot_write_the_text(ctx, plain):
    """
    The point of the state: the other kind over the same two cuts reads fewer words of the same paragraph (where the two
    cuts differ: on ring 4 before and unit are mostly the same piece, and either kind reads the other's text).
    """
    program, book, made, plant_ctx = written(ctx, plain, "q1+next2+thread4+first:after:beforex")
    other = sx.program_named("q1+next2+thread4+turns:after:beforex")
    setting = made.settings[0]
    page = plant_ctx.paragraph_pages()[0]
    right = rd.read(plant_ctx.universe, book[setting : setting + 1], page, walk=program.walk)
    wrong = rd.read(plant_ctx.universe, plant_ctx.book(other)[setting : setting + 1], page, walk=other.walk)
    assert right.words_read == 1.0 and wrong.words_read < 0.9


def test_the_book_holds_a_then_b(ctx):
    program = sx.program_named("q2+find4+first:item:sign")
    book = ctx.book(program)
    a = ctx.composer.codebook(st.Program("q2", ("find4",), "item"))
    b = ctx.composer.codebook(st.Program("q2", ("find4",), "sign"))
    live = (book >= 0).any((1, 2))
    assert book.shape == (len(ctx.wheel.settings), 17, 4)
    assert (book[live][:, :, 0] == a[live][:, :, 0]).all() and (book[live][:, :, 1] == b[live][:, :, 0]).all()
    assert (book[:, :, 2:] < 0).all()


def test_rule_books_are_the_codebooks_of_each_quarter(ctx):
    steps = ("next2", "thread4")
    books = sx.rule_books(ctx.composer, steps)
    for q, inp in enumerate(sx.QUARTER_INPUTS):
        for rule in ("item", "sign", "unit", "waround3"):
            assert (books[rule][:, :, q : q + 1] == ctx.composer.codebook(st.Program(inp, steps, rule))).all()


def test_names_go_both_ways():
    for name in PROGRAMS:
        assert sx.program_named(name).name == name
    assert isinstance(sx.program_named("q1+find4+unit"), st.Program)
    with pytest.raises(ValueError):
        sx.program_named("any+find4+first:before:unit")
    assert len(sx.pairs("first")) == 132 and len(sx.pairs("turns")) == 66
    assert len(sx.RULES) == 12


def test_the_screen_bounds_the_true_reading(ctx, plain):
    """The state coverage writes every word of the plant under the true setting, with no more pieces than were written."""
    program, book, made, plant_ctx = written(ctx, plain, "q1+next2+thread4+first:before:unit")
    cover = sx.StateCoverage(plant_ctx.universe, plant_ctx.page)
    one = np.full_like(book, -1)
    setting = made.settings[0]
    one[setting] = book[setting]
    has_a, has_b = sx.piece_sets(one, cover.size)
    words, pieces = cover.per_section(has_a, has_b, "first")
    assert words[0, 0] == len(made.sections[0])
    assert pieces[0, 0] <= sum(len(w) for w in made.truth[0])


def test_the_list_holds_every_family_and_the_plants():
    data = sx.bundled()
    assert len(data["families"]) == 198 and data["rules"] == list(sx.RULES)
    for family in ("first:before:unit", "turns:after:wprev2", "first:before:sign"):
        assert data["bases"].index("q1+find4+thread1") in data["families"][family]
    assert all(p.output == "first:before:sign" for p in sx.family_programs("first:before:sign")[:5])


def test_job_names_and_families():
    from bruteforcers.short_programs import short_programs_statecut as wave
    from bruteforcers.short_programs import short_programs_statecut_floor as floor

    assert wave.job_prefix("first:before:sign") == "w3cutfirst_before-sign"
    assert wave.job_prefix("turns:after:wprev2") == "w3cutturns_after-wprev2"
    assert floor.family_of(sx.program_named("q1+find4+first:before:sign")) == "first · before > sign"
    assert floor.family_of(sx.program_named("q1+find4+turns:after:wprev2")) == "turns · after / wprev2"
