import pytest
import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import word_grammar as wg

PROGRAMS = (
    "q1+abz:first1.r3:sign.r1:item.r4",
    "q2+opposite+abz1z:before.r3:first2.r4:after.r4",
)


@pytest.fixture(scope="module")
def ctx():
    return wg.context()


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(4000)


def written(ctx, plain, name, seed=7):
    program = wg.program_named(name)
    book = ctx.book(program)
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
    settings = alive[:: max(1, len(alive) // 3)][:3]
    made = wg.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain, seed)
    return program, book, made, ctx.with_page(made.sections)


def read_paragraph(plant_ctx, book, made, program, k):
    setting = made.settings[k]
    return rd.read(
        plant_ctx.universe,
        book[setting : setting + 1],
        plant_ctx.paragraph_pages()[k],
        walk=program.walk,
    )


def test_names_round_trip():
    for name in PROGRAMS:
        assert wg.program_named(name).name == name
    assert wg.program_named("q1+next2+thread4+item").output == "item"


def test_the_book_holds_the_roles_twice(ctx):
    program = wg.program_named(PROGRAMS[0])
    book = ctx.book(program).reshape(-1, 17, wg.ROLES, 2)
    assert (book[..., 0] == book[..., 1]).all()
    assert (book[:, :, wg.ROLE_ONE] == book[:, :, wg.ROLE_A]).all()


@pytest.mark.parametrize("name", PROGRAMS)
def test_the_reading_reads_every_word_up_to_duplicates(ctx, plain, name):
    """
    Written by the plant, read back under the true setting: every word; split as written in nearly every word (the flat
    model takes the fewest pieces where another split writes the same units), there every letter in a class its piece
    allows.
    """
    program, book, made, plant_ctx = written(ctx, plain, name)
    inverse = np.argsort(made.permutation)
    same = total = 0
    for k in range(len(made.settings)):
        got = read_paragraph(plant_ctx, book, made, program, k)
        assert got.words_read == 1.0
        for places, may in zip(got.reading.sections[0], made.allowed[k]):
            total += 1
            if len(places) != len(may):
                continue
            same += 1
            assert all(int(inverse[p]) in allowed for p, allowed in zip(places, may))
    assert same >= 0.9 * total


@pytest.mark.parametrize("name", PROGRAMS)
def test_roles_follow_the_word(ctx, plain, name):
    """A, then B, then Z; or the one letter of a one-letter word."""
    program, book, made, plant_ctx = written(ctx, plain, name)
    got = read_paragraph(plant_ctx, book, made, program, 0)
    for turns in got.turns[0]:
        roles = [now for now, _ in turns]
        if len(roles) == 1:
            assert roles == [wg.ROLE_ONE]
            continue
        assert roles[0] == wg.ROLE_A and roles[-1] == wg.ROLE_Z
        assert all(r == wg.ROLE_B for r in roles[1:-1])


def test_a_wrong_grammar_reads_less(ctx, plain):
    """The same three books in other roles do not write the plant's paragraph as well."""
    program, book, made, plant_ctx = written(ctx, plain, PROGRAMS[0])
    true = read_paragraph(plant_ctx, book, made, program, 0)
    swapped = wg.program_named("q1+abz:item.r4:sign.r1:first1.r3")
    other = read_paragraph(plant_ctx, ctx.book(swapped), made, swapped, 0)
    assert other.words_read < true.words_read


def test_one_unit_apart():
    from bruteforcers.short_programs import word_grammar_family as wf

    assert wf.one_unit_apart(("q", "o", "k", "e", "e", "dy"), ("q", "o", "k", "e", "dy"))
    assert wf.one_unit_apart(("d", "aiin"), ("s", "aiin"))
    assert not wf.one_unit_apart(("d", "aiin"), ("d", "aiin"))
    assert not wf.one_unit_apart(("o", "k"), ("o", "k", "e", "e"))


def test_positional_deal_keeps_starts_and_ends(ctx):
    import random

    from bruteforcers.short_programs import word_grammar_family as wf

    section = ctx.sections[0]
    dealt = wf.positional_dealt(section, random.Random(3))
    assert [len(w[0]) for w in dealt] == [len(rd.atoms_of(w)) for w in section]

    def ends(words, at):
        return sorted(str(w[0][at]) for w in words if len(w[0]) > 1)

    original = [[tuple(rd.atoms_of(w))] for w in section]
    assert ends(dealt, 0) == ends(original, 0)
    assert ends(dealt, -1) == ends(original, -1)
