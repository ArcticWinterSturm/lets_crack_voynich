import pytest
import numpy as np

from box.wheel import angle_rings
from box.wheel import geometry_vm as geo
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import two_turns as tt

LAYOUT = "1|2|34"


@pytest.fixture(scope="module")
def ctx():
    return tt.Context.of_turned(rd.manuscript_sections(), lines=rd.manuscript_lines())


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(4000)


def test_the_three_layouts_of_two_turns():
    assert tt.LAYOUTS == ("1|2|34", "1|23|4", "12|3|4")
    assert [len(tt.positions(layout)) for layout in tt.LAYOUTS] == [204 * 204, 306 * 68, 136 * 31]


def test_one_turn_settings_keep_their_shifts():
    """Rounding each pair once gives the settings of steps.py the same cells as rounding against ring 1 (rings 1 to 4)."""
    scale = angle_rings.CELLS / 360
    turn = np.array(
        [[round(s.rotation.relative(k, 1) * scale) if k else 0 for k in range(5)] for s in st.settings()],
        dtype=np.int64,
    )
    old = turn[:, :, None] - turn[:, None, :]
    assert np.array_equal(old[:, 1:, 1:], st.shifts_of(st.settings())[:, 1:, 1:])


@pytest.mark.parametrize("layout", tt.LAYOUTS)
@pytest.mark.parametrize("ring", (1, 3, 4))
def test_the_thread_crosses_what_the_geometry_crosses(ctx, layout, ring):
    """The composer's thread from the row against geometry_vm.thread through the same two turns (cell edges aside)."""
    composer = ctx.turned[layout]
    book = composer.codebook(st.Program("q1", (f"thread{ring}",), "item"), gap="letter")
    composer.cache.clear()
    items = composer.wheel.item_id[ring]
    rng = np.random.default_rng(3)
    agree = total = 0
    for s in rng.choice(len(tt.positions(layout)), 40, replace=False).tolist():
        rotation = tt.positions(layout)[s].rotation
        for letter in range(st.NP):
            crossing = geo.thread(rotation, (st.ROW_RING, letter), ring)
            want = -1 if crossing.is_gap else int(items[crossing.item])
            got = int(book[s, letter, 0])
            if got < 0 and (book[s] < 0).all():
                continue
            total += 1
            agree += got == want
    assert total > 100
    assert agree / total >= 0.98


@pytest.mark.parametrize(
    "layout, name, angles",
    (
        ("1|2|34", "q1+below+item", "pair 2"),
        ("1|2|34", "q1+thread1+item", "pair 1"),
        ("1|2|34", "q1+thread1+thread4+item", "pair 2"),
        ("1|2|34", "q1+find1+thread4+item", "two"),
        ("12|3|4", "q1+below+below+item", "sum"),
        ("12|3|4", "q1+find3+thread4+item", "two"),
    ),
)
def test_a_table_follows_the_angles_it_crosses(ctx, layout, name, angles):
    """A thread keeps its angle across rings (only the last ring's turn counts); a search on a ring between adds one."""
    composer = ctx.turned[layout]
    book = composer.codebook(st.Program(*tt.parts_of(name)))
    composer.cache.clear()
    assert tt.angles_of(book, layout) == angles


def test_a_thread_across_ring_1_lands_where_a_direct_one_does(ctx):
    shift = ctx.turned[LAYOUT].wheel.shift
    assert np.array_equal(shift[:, 1, 2] + shift[:, 4, 1], shift[:, 4, 2])


def test_a_book_read_in_batches_reads_as_in_one(ctx, monkeypatch):
    """The setting is chosen once per paragraph: the best of the batches is the best of the whole book."""
    book = ctx.book(tt.program_named("q1+thread1+thread4+item^12.3.4"))
    whole = rd.read(ctx.universe, book, ctx.page)
    monkeypatch.setattr(rd, "SETTINGS_AT_ONCE", 37)
    batched = rd.read(ctx.universe, book, ctx.page)
    assert np.allclose(whole.values, batched.values)
    assert whole.settings == batched.settings
    assert whole.reading.sections == batched.reading.sections


def test_names_go_both_ways():
    for name in ("q1+thread1+thread4+item^1.2.34", "q2+find4+thread1+unit^12.3.4%gallows.driven"):
        assert tt.program_named(name).name == name


def twin_of(distinct: tt.Distinct, table: np.ndarray) -> int:
    return int(np.flatnonzero((distinct.book == table[None]).all((1, 2)))[0])


@pytest.mark.parametrize(
    "name", ("q1+find1+thread4+item^1.2.34", "q1+find1+thread4+item^1.23.4", "q1+find3+thread4+item^12.3.4")
)
def test_written_forward_read_back_under_the_true_turns(ctx, plain, name):
    """The plant writes with the full book at positions of both turns; VM2 reads the merged book under their twins."""
    program = tt.program_named(name)
    full = ctx.full_book(program)
    distinct = ctx.distinct(program)
    best = np.argsort(-(full >= 0).any(2).sum(1), kind="stable")[:30]
    picked = np.random.default_rng(5).choice(best, 3, replace=False).tolist()
    made = pl.write(
        ctx.universe,
        full,
        picked,
        pl.lengths_of(ctx.sections),
        plain,
        7,
        permutation=np.random.default_rng(7).permutation(17),
        lines=ctx.lines,
    )
    pages = ctx.with_page(made.sections).paragraph_pages()
    for k, s in enumerate(picked):
        t = twin_of(distinct, full[s])
        got = rd.read(ctx.universe, distinct.book[t : t + 1], pages[k])
        assert got.words_read == 1.0, f"paragraph {k}: {got.words_read}"
        inverse = np.argsort(made.permutation)
        read = [int(inverse[x]) for w in got.reading.sections[0] for x in w]
        allowed = [set(may) for w in made.allowed[k] for may in w]
        assert pl.common_subsequence(read, allowed) >= 0.95 * len(allowed)


@pytest.mark.parametrize("drive", ("next.word", "next.line", "gallows.driven", "next.letter"))
def test_a_driven_turn_is_read_back(ctx, plain, drive):
    """The row-aimed beak stepping by quarters on a mark: written as a walk over the turn's quarters, read back so."""
    program = tt.program_named(f"q1+find1+thread4+item^1.2.34%{drive}")
    book = ctx.book(program)
    alive = np.flatnonzero((book >= 0).reshape(len(book), st.NP, st.QUARTERS, -1).any(3).all(2).sum(1) >= st.NP - 2)
    settings = alive[:: max(1, len(alive) // 3)][:3].tolist()
    made = pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        plain,
        11,
        permutation=np.random.default_rng(11).permutation(17),
        walk=program.walk,
        lines=ctx.lines,
    )
    pages = ctx.with_page(made.sections).paragraph_pages()
    for k, setting in enumerate(made.settings):
        got = rd.read(ctx.universe, book[setting : setting + 1], pages[k], walk=program.walk)
        assert got.words_read == 1.0, f"paragraph {k}: {got.words_read}"


def test_the_driven_book_holds_the_beak_on_every_quarter(ctx):
    program = tt.program_named("q1+thread1+thread4+item^1.2.34")
    full = ctx.full_book(program)
    driven = tt.driven_book(full, LAYOUT)
    one, two = len(tt.pair_aims(LAYOUT, 1)), len(tt.pair_aims(LAYOUT, 2))
    assert driven.shape == (one * (two // st.PLACES) * st.QUARTER, st.NP, st.QUARTERS)
    other, anchor, place, quarter = 5, 1, 9, 2
    base = (other * (two // st.PLACES) + anchor) * st.QUARTER + place
    position = other * two + anchor * st.PLACES + quarter * st.QUARTER + place
    assert np.array_equal(driven[base, :, quarter], full[position, :, 0])


def test_the_floor_names_the_family_of_the_job():
    from bruteforcers.short_programs import short_programs_tworot_floor as floor4

    cut = tt.program_named("q1+find1+thread4+unit^1.2.34q")
    driven = tt.program_named("q1+find4+above+opposite+item^12.3.4%next.letter")
    assert floor4.family_of(cut, "cut") == "quarter · unit · cut 1|2|34q"
    assert floor4.family_of(driven, "hid") == "quarter · hidden 12|3|4"
    assert floor4.family_of(driven, None) == "quarter · hidden 12|3|4"
    assert floor4.family_of(tt.program_named("q1+find1+thread4+item^1.23.4"), None) == "quarter · two turns 1|23|4"


def test_a_program_that_writes_nothing_under_its_turns_drops_at_the_cheap_stage(ctx):
    """A fixed cut can empty every item hit under two turns (cut:1-23-4q:beforex): one dead setting, no VM error."""
    from bruteforcers.short_programs import scoring as sc

    dead = np.full((len(tt.positions(LAYOUT)), st.NP, 1), -1, dtype=np.int64)
    distinct = tt.Distinct.of(dead)
    assert distinct.book.shape == (1, st.NP, 1) and (distinct.book < 0).all()
    record, _ = sc.score_program(ctx, tt.program_named("q2+find4+thread1+beforex^1.2.34"), book=distinct.book)
    assert record["dropped"] == "reads_too_little"
    assert record["shape"]["letters"] == 0
