import pytest
import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_wheel
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import short_programs as lamac

ROUND_TRIPS = (
    ("q1+find1+item", "e+1@para:01"),
    ("q1+find1+item", "e-1@letter:01"),
    ("q1+find1+item", "opposite@line:01"),
    ("q4+find1+item", "opposite@letter:011"),
    ("next.letter+find1+item", "e+1@quarter:0101"),
    ("next.word+find1+item", "opposite@word:01"),
)


@pytest.fixture(scope="module")
def ctx():
    return ei.context(rd.manuscript_sections(), rd.manuscript_lines())


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(4000)


def program_of(name: str) -> st.Program:
    head, rest = name.split("+", 1)
    return lamac.walk_program(head, rest) if "." in head else lamac.program_named(name)


def planted(ctx, plain, pname, sname, seed=7):
    program, step = program_of(pname), ei.step_named(sname)
    book = ei.book_of(ctx.wheel, ctx.composer, program, step)
    settings = np.flatnonzero((book >= 0).any((1, 2))).tolist()[:3]
    made, used = ei.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        plain,
        seed,
        program.walk,
        step,
        ctx.lines,
        permutation=np.random.default_rng(seed).permutation(17),
    )
    return program, step, book, made, used, ctx.with_page(made.sections)


@pytest.mark.parametrize("pname,sname", ROUND_TRIPS)
def test_the_state_is_read_where_the_scribe_put_it(ctx, plain, pname, sname):
    """Written forward with the state, read back under the true setting: every word, the variant of every letter."""
    program, step, book, made, used, plant_ctx = planted(ctx, plain, pname, sname)
    for k, setting in enumerate(made.settings):
        got = ei.read(
            plant_ctx.universe, book[setting : setting + 1], plant_ctx.paragraph_pages()[k], program.walk, step
        )
        assert got.read.words_read == 1.0
        assert sum(len(p) for w in got.read.pieces[0] for p in w) == sum(
            len(u[0][0]) for word in made.sections[k] for u in word[0]
        )
        assert sum(v for w in got.variants[0] for v in w) == sum(v for w in used[k] for v in w)


def test_without_the_state_the_varied_words_are_not_read(ctx, plain):
    """The point of the state: the program without its variation does not read the text it varied."""
    program, _, _, made, _, plant_ctx = planted(ctx, plain, "next.word+find1+item", "opposite@word:01")
    page = plant_ctx.paragraph_pages()[0]
    setting = made.settings[0]
    plain_book = ctx.composer.codebook(program)
    got = rd.read(plant_ctx.universe, plain_book[setting : setting + 1], page, walk=program.walk)
    assert got.words_read < 0.9


def test_variations():
    assert ei.varied(("o", "k", "e", "e", "y"), "e-1") == ("o", "k", "e", "y")
    assert ei.varied(("o", "k", "e", "y"), "e+1") == ("o", "k", "e", "e", "y")
    assert ei.varied(("e",), "e-1") is None
    assert ei.varied(("d", "a", "i", "i", "n"), "i-1") == ("d", "a", "i", "n")
    assert ei.varied(("d", "a", "i", "n"), "i-1") == ("d", "a", "i", "n")
    assert ei.varied(("ch", "o", "r"), "e+1") == ("ch", "o", "r")
    assert ei.varied(("o", "i", "i"), "i+1") == ("o", "i", "i")
    assert ei.varied(("a", "r"), "i+1") == ("a", "i", "r")
    assert ei.varied(("a", "i", "r"), "i-1") == ("a", "r")
    assert ei.varied(("a", "l"), "i+1") == ("a", "l")


def test_the_space_is_listed_once():
    fixed, walking = ei.ei_steps(False), ei.ei_steps(True)
    assert len({s.name for s in walking}) == len(walking)
    assert {s.name for s in fixed} < {s.name for s in walking}
    assert all(s.clock != "quarter" for s in fixed)
    assert ei.step_named("e+1@word:011") in walking


def test_pairs_of_the_babble():
    assert ei_wheel.pair_kind(tuple("qokeey"), tuple("qokey")) == "e"
    assert ei_wheel.pair_kind(tuple("qokeedy"), tuple("okedy")) == "e+q"
    assert ei_wheel.pair_kind(("d", "a", "i", "i", "n"), ("d", "a", "i", "n")) == "i"
    assert ei_wheel.pair_kind(tuple("qokeey"), tuple("qokal")) is None
    assert ei_wheel.pair_kind(tuple("okeey"), tuple("okeey")) is None


@pytest.fixture(scope="module")
def para_ctx():
    from bruteforcers.short_programs import scoring as sc

    return sc.Context.of(rd.manuscript_sections(), lines=rd.manuscript_lines(), all_cuts=True, ei=True)


def test_a_program_with_a_step_by_paragraph_is_named_back():
    program = ei.program_named("next.word+opposite+next2+below+item~i+1@para")
    assert isinstance(program, ei.ParaProgram)
    assert program.walk.name == "next.word"
    assert program.cost == program.program.cost + 1
    assert ei.program_named(program.name) == program
    assert ei.program_named("q1+find4+item") == lamac.program_named("q1+find4+item")
    with pytest.raises(ValueError):
        ei.program_named("q1+find4+item~e+1@word")


@pytest.mark.parametrize(
    "name", ("q1+opposite+next2+below+item~i+1@para", "next.word+opposite+next2+below+item~opposite@para")
)
def test_the_book_by_paragraph_is_the_copy_then_the_variant(para_ctx, name):
    program = ei.program_named(name)
    book = para_ctx.book(program)
    plain_book = para_ctx.book(program.program)
    half = len(plain_book)
    assert book.shape == (2 * half, *plain_book.shape[1:])
    assert (book[:half] == plain_book).all()
    assert ei.varies(book)
    assert not (book[half:][plain_book < 0] >= 0).any()


@pytest.mark.parametrize(
    "name", ("q1+opposite+next2+below+item~i+1@para", "next.word+opposite+next2+below+item~opposite@para")
)
def test_the_state_by_paragraph_is_read_as_a_setting(para_ctx, plain, name):
    """A plant with a varied and a copied paragraph: the plain reader over the doubled book reads every word, in the state."""
    program = ei.program_named(name)
    book = para_ctx.book(program)
    half = len(book) // 2
    settings, permutation = ei.draw(book, plain, 11, program.walk, False)
    assert min(settings) < half <= max(settings)
    made = pl.write(
        para_ctx.universe,
        book,
        settings,
        pl.lengths_of(para_ctx.sections),
        plain,
        11,
        permutation=permutation,
        walk=program.walk,
        lines=para_ctx.lines,
    )
    plant_ctx = para_ctx.with_page(made.sections)
    for k, setting in enumerate(settings):
        page = plant_ctx.paragraph_pages()[k]
        alone = rd.read(plant_ctx.universe, book[setting : setting + 1], page, walk=program.walk)
        assert alone.words_read == 1.0
        if setting >= half:
            copied = rd.read(plant_ctx.universe, book[setting - half : setting - half + 1], page, walk=program.walk)
            assert copied.value < alone.value


def test_the_doubled_book_reads_as_the_machine_of_the_state(para_ctx, plain):
    """para_book read by the plain reader = ei_step.read with the clock `para` (its own machine): the same bits."""
    program = ei.program_named("q1+opposite+next2+below+item~e+1@para")
    book = para_ctx.book(program)
    half = len(book) // 2
    step_book = ei.book_of(para_ctx.wheel, para_ctx.composer, program.program, program.step)
    setting = int(np.flatnonzero((book[half:] >= 0).any((1, 2)) & (book[:half] != book[half:]).any((1, 2)))[0])
    pair = np.ascontiguousarray(book[[setting, setting + half]])
    made = pl.write(
        para_ctx.universe,
        book,
        [setting + half],
        [pl.lengths_of(para_ctx.sections)[0]],
        plain,
        3,
        permutation=np.random.default_rng(3).permutation(17),
    )
    page = rd.page_of(para_ctx.universe, made.sections)
    doubled = rd.read(para_ctx.universe, pair, page)
    machine = ei.read(para_ctx.universe, step_book[setting : setting + 1], page, None, program.step)
    assert doubled.words_read == machine.read.words_read == 1.0
    assert doubled.value == pytest.approx(machine.read.value)


def test_a_varied_half_in_the_gaps_is_no_program_of_its_own(para_ctx):
    """The opposite of ring 4 after find4 falls into gaps under every setting: nothing to read beyond the copy."""
    book = para_ctx.book(ei.program_named("q1+find4+item~opposite@para"))
    assert not (book[len(book) // 2 :] >= 0).any()
    assert not ei.varies(book)
