import random

import numpy as np
import pytest

from vm2 import core
from vm2 import lattices
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import f66r_column as fc
from bruteforcers.short_programs import instructions as ins

PROGRAM = st.Program("q1", ("below", "bench2"), "item")
FAMILY = 1


@pytest.fixture(scope="module")
def world():
    wheel = st.Wheel()
    composer = st.Composer(wheel)
    universe = rd.Universe.of(wheel)
    return wheel, composer, universe


@pytest.fixture(scope="module")
def f58r():
    return rd.manuscript_sections("f58r"), rd.manuscript_lines("f58r")


@pytest.mark.parametrize("program", ["q1+next2+thread4+item", "any+below+thread4+item", "q3+below+bench2+sign"])
def test_every_rule_off_reads_as_reading_does(world, f58r, program):
    wheel, composer, universe = world
    sections, lines = f58r
    parts = program.split("+")
    prog = st.Program(parts[0], tuple(parts[1:-1]), parts[-1])
    book = composer.codebook(prog)
    bound = wr.bind(composer, universe, prog)
    page = rd.page_of(universe, sections, lines=lines)
    ctx = wr.Context.of(universe, sections, lines)
    for family in wr.FAMILIES:
        old = rd.read(universe, rd.trimmed(np.ascontiguousarray(book[wr.family_slice(family)]), prog.choices), page)
        values, got, _ = wr.read_family(ctx, bound, wr.Rules(), family)
        assert values == old.values
        words = [
            None if got.letters[t] is None or got.way[t] == -2 else got.letters[t] for t in range(len(got.letters))
        ]
        assert words == [w for s in old.reading.sections for w in s]


def test_rules_off_program_is_reading_compiled(world):
    _, composer, universe = world
    bound = wr.bind(composer, universe, PROGRAM)
    ours = wr.compiled(wr.Rules(), bound, FAMILY, "read")
    theirs = rd.compiled(wr.FAMILY, bound.choices)
    assert ours.S == theirs.S
    assert [r.tolist() for r in ours.code] == [r.tolist() for r in theirs.code]


@pytest.mark.parametrize(
    "rules",
    [
        wr.Rules(),
        wr.Rules(turn="line", turn_step=5),
        wr.Rules(autokey="letter", moves=tuple(range(17))),
        wr.Rules(q_prefix="qok", q_aim=True),
        wr.Rules(sign_ops=(0, 1, 2, 3, 5)),
        wr.Rules(column="step", column_steps=tuple(range(17)), turn="word"),
        wr.Rules(aim="lastrow.near", turn="line", turn_step=17),
    ],
)
def test_rules_name_round_trip(rules):
    assert wr.rules_named(rules.name) == rules


def write_plant(world, bound, rules, sections, lines, columns=None, seed=3, family=FAMILY):
    _, _, universe = world
    rng = random.Random(seed)
    perm = np.random.default_rng(seed).permutation(pl.ALPHABET)
    plain = [int(perm[x]) for x in pl.latin_letters(5000)]
    alive = np.flatnonzero(bound.alive(family))
    _, _, cut = wr.strip_q(sections, rules.q_prefix)
    shape = [[max(1, len(w[0]) - len(c)) for w, c in zip(s, cs)] for s, cs in zip(sections, cut)]
    for _ in range(40):
        starts = [int(rng.choice(alive)) for _ in sections]
        try:
            return wr.write(universe, bound, family, rules, shape, lines, plain, starts, rng, columns, cut)
        except wr.DeadTurn:
            continue
    raise AssertionError("no plant")


@pytest.mark.parametrize(
    "kind",
    [
        "turn word",
        "turn line",
        "autokey letter",
        "autokey piece",
        "q aim",
        "ops",
        "aim ahead",
        "aim same",
        "plain q2",
        "plain same",
    ],
)
def test_a_plant_written_under_a_rule_reads_back_under_it(world, f58r, kind):
    _, composer, universe = world
    sections, lines = f58r
    bound = wr.bind(composer, universe, PROGRAM)
    quarters = (0, 17, 34, 51)
    rng = random.Random(7)
    rules = {
        "turn word": wr.Rules(turn="word", turn_step=17),
        "turn line": wr.Rules(turn="line", turn_step=34),
        "autokey letter": wr.Rules(autokey="letter", moves=tuple(rng.choice(quarters) for _ in range(17))),
        "autokey piece": wr.Rules(autokey="piece", moves=tuple(rng.choice(quarters) for _ in bound.key_names("piece"))),
        "q aim": wr.Rules(q_prefix="qok", q_aim=True),
        "ops": wr.Rules(sign_ops=(1, 2, 3, 4, 5)),
        "aim ahead": wr.Rules(aim="last.ahead"),
        "aim same": wr.Rules(aim="lastrow.same"),
        "plain q2": wr.Rules(aim="plain.q2"),
        "plain same": wr.Rules(aim="plain.same"),
    }[kind]
    family = 3 if rules.aim else FAMILY
    made = write_plant(world, bound, rules, sections, lines, family=family)
    ctx = wr.Context.of(universe, made.sections, lines, prefix=rules.q_prefix)
    on = wr.read(ctx, bound, rules)
    off = wr.read(ctx, bound, wr.Rules(q_prefix=rules.q_prefix))
    if rules.aim:
        assert set(on.families) == {family}
    assert on.words_read == 1.0
    assert on.value >= off.value


def test_the_column_aims_the_beak_and_reads_back(world):
    _, composer, universe = world
    sections, lines = rd.manuscript_sections(fc.PAGE), rd.manuscript_lines(fc.PAGE)
    columns = [wr.column_code(line.sign, line.place) for line in fc.lines()]
    bound = wr.bind(composer, universe, PROGRAM)
    made = write_plant(world, bound, wr.Rules(column="aim"), sections, lines, columns)
    ctx = wr.Context.of(universe, made.sections, lines, columns)
    on = wr.read(ctx, bound, wr.Rules(column="aim"))
    assert on.words_read == 1.0
    keyed = sorted({(k, line) for k, row in enumerate(lines) for line in row})
    place, _ = wr.column_tables()
    checked = 0
    for k, (row, turns) in enumerate(zip(lines, on.turns)):
        for line, word in zip(row, turns):
            code = columns[keyed.index((k, line))]
            if code != wr.NO_SIGN and word:
                assert {t % wr.QUARTER for t in word} == {place[code]}
                checked += 1
    assert checked > 200


def test_the_row_holds_every_sign_four_times_and_f_p_twice():
    places = wr.row_places()
    assert places["o"] == (0, 17, 34, 51)
    assert places["f"] == (8, 25) and places["p"] == (42, 59)
    assert places["e"] == (15, 32, 49, 66)


def test_the_beak_turns_to_the_sign_of_the_plain_letter():
    third = wr.plain_places("plain.q3")
    assert third.shape == (68, 17)
    assert third[5, 0] == 34 and third[60, 16] == 50
    same = wr.plain_places("plain.same")
    assert same[5, 3] == 3 and same[40, 3] == 37
    assert wr.rules_named(wr.Rules(aim="plain.q3").name) == wr.Rules(aim="plain.q3")


def test_the_beak_turns_to_the_sign_just_written():
    o = wr.row_places()["o"]
    assert wr.aim_target(5, o, "ahead") == 17
    assert wr.aim_target(5, o, "back") == 0
    assert wr.aim_target(5, o, "near") == 0
    assert wr.aim_target(10, o, "near") == 17
    assert wr.aim_target(60, o, "ahead") == 0
    assert wr.aim_target(40, o, "same") == 34
    assert wr.aim_target(40, wr.row_places()["f"], "same") == 25
    assert wr.aim_sign(("o", "k", "e", "e", "a", "l"), "last") == "l"
    assert wr.aim_sign(("d", "a", "i", "i", "n"), "last") is None
    assert wr.aim_sign(("d", "a", "i", "i", "n"), "lastrow") == "d"
    assert wr.aim_sign(("[k]",), "last") == "k"
    pieces = (("a",), ("o", "d"))
    targets = wr.aim_targets(pieces, "last.ahead")
    assert targets[0].tolist() == list(range(68))
    assert targets[1, 3] == 19 and targets[1, 2] == 2


def test_qokar_stands_over_l_d_r_of_quarter_4():
    assert wr.qokar_places() == (52, 53, 54)


def test_the_q_prefix():
    chain = lambda units: tuple((((u,), False),) for u in units)
    assert wr.q_prefix_length(chain(["q", "o", "k", "e", "e", "dy"]), "qok") == 3
    assert wr.q_prefix_length(chain(["q", "o", "e", "dy"]), "qok") == 2
    assert wr.q_prefix_length(chain(["q", "o", "k"]), "qo") == 2
    assert wr.q_prefix_length(chain(["q", "o", "k"]), "qok") == 0
    assert wr.q_prefix_length(chain(["o", "k"]), "q") == 0


def test_search_table_finds_a_separable_table():
    target = (3, 0, 2, 1, 3, 3)
    score = lambda table: -sum(abs(a - b) for a, b in zip(table, target))
    table, got, sweeps = wr.search_table(score, (0,) * 6, 4, 200, random.Random(1))
    assert table == target and got == 0 and sweeps >= 1
    fixed, _, _ = wr.search_table(score, (0,) * 6, 4, 200, random.Random(1), entries=(0, 2))
    assert fixed == (3, 0, 2, 0, 0, 0)


def test_a_book_of_an_instruction_binds_with_the_rules_of_the_state(world):
    wheel, composer, universe = world
    program = st.Program("q1", ("thread4",), "item")
    book = ins.book_of(composer, program, "sign_bench")
    bound = wr.bind(composer, universe, program, "none", book=book)
    benches = list(wheel.bench_id.values())

    assert all(np.array_equal(bound.books[f], book[wr.family_slice(f)]) for f in wr.FAMILIES)
    assert np.isin(bound.books[0], benches).any()
    assert not np.isin(wr.bind(composer, universe, program, "none").books[0], benches).any()


def test_a_written_word_in_eva_and_the_turn_after_every_word(world):
    _, composer, universe = world
    bound = wr.bind(composer, universe, PROGRAM)
    plain = [int(x) for x in pl.latin_letters(400)]
    alive = bound.alive(FAMILY)
    start = next(t for t in range(wr.FAMILY) if all(alive[(t + k) % wr.FAMILY] for k in range(5)))
    rules = wr.Rules(turn="word", turn_step=1)
    made = wr.write(universe, bound, FAMILY, rules, [[2, 3, 2, 4]], [[0, 0, 0, 0]], plain, [start], random.Random(1))

    assert made.turns == tuple((start + k) % wr.FAMILY for k in range(1, 5))
    assert wr.eva(("[t]", "o", "l")) == "cthol" and wr.eva(("ch", "e", "[k]", "y")) == "checkhy"
    assert all(wr.eva(wr.units_written(word)) for word in made.sections[0])
    again = wr.write(universe, bound, FAMILY, rules, [[2, 3, 2, 4]], [[0, 0, 0, 0]], plain, [start], random.Random(1), machine=wr.writer(universe, bound, FAMILY, rules))
    assert again.sections == made.sections


def test_a_text_reads_back_from_the_start_it_was_written_from(world):
    _, composer, universe = world
    bound = wr.bind(composer, universe, PROGRAM)
    plain = [int(x) for x in pl.latin_letters(600)]
    rules = wr.Rules(aim="last.ahead")
    machine = wr.writer(universe, bound, 3, rules)
    start = int(np.flatnonzero(bound.alive(3))[0])
    rows = [[3, 2, 4, 3], [2, 3, 3]]
    made = [wr.write(universe, bound, 3, rules, [row], [[0] * len(row)], plain[k * 200 :], [start], random.Random(1), machine=machine) for k, row in enumerate(rows)]
    ctx = wr.Context.of(universe, [one.sections[0] for one in made], [[0] * len(row) for row in rows])

    value, words = wr.read_from(ctx, machine, start)

    assert all(word is not None for word in words)
    assert [len(word) for word in words] == [len(true) for one in made for true in one.truth[0]]
    assert value >= max(wr.read_from(ctx, machine, other)[0] for other in range(wr.FAMILY))


def test_every_section_reads_back_from_the_start_it_was_written_from(world):
    _, composer, universe = world
    bound = wr.bind(composer, universe, st.Program("q4", ("thread4", "thread2"), "item"), "none")
    plain = [int(x) for x in pl.latin_letters(600)]
    rules = wr.Rules(turn="word", turn_step=1)
    machine = wr.writer(universe, bound, 3, rules)
    starts = [5, 40]
    rows = [[3, 2, 4, 3], [2, 3, 3]]
    made = [wr.write(universe, bound, 3, rules, [row], [[0] * len(row)], plain[k * 200 :], [start], random.Random(1), machine=machine) for k, (row, start) in enumerate(zip(rows, starts))]
    ctx = wr.Context.of(universe, [one.sections[0] for one in made], [[0] * len(row) for row in rows])

    _, words = wr.read_given(ctx, machine, starts)

    assert [word for word in words] == [true for one in made for true in one.truth[0]]
    assert wr.read_given(ctx, machine, [starts[0]] * 2) == wr.read_from(ctx, machine, starts[0])
    with pytest.raises(ValueError):
        wr.read_given(ctx, machine, starts[:1])


def test_a_written_numbered_sign_with_a_letter_reads_back_as_one_unit():
    chains = wr.chains_of_written(wr.eva(("o", "@169;v", "v", "@170;", "[t]")))

    assert any(tuple(unit[0][0][0] for unit in chain)[:4] == ("o", "@169;v", "v", "@170;") for chain in chains)
    assert wr.chains_of_written("ovd") == lattices.chains_of_spellings(("ovd",), bench_units=True)


def test_read_from_refuses_rules_whose_quarter_the_reading_chooses(world):
    _, composer, universe = world
    bound = wr.bind(composer, universe, PROGRAM)
    ctx = wr.Context.of(universe, [[]], [[]])

    with pytest.raises(ValueError):
        wr.read_from(ctx, wr.writer(universe, bound, FAMILY, wr.Rules(column="aim")), 0)


def two_roles(world, first: st.Program, rest: st.Program, family: int = 3) -> wr.Bound:
    _, composer, universe = world
    books = [rd.trimmed(np.ascontiguousarray(composer.codebook(p, "none")[wr.family_slice(family)]), 1)[:, :, :1] for p in (first, rest)]
    book = np.ascontiguousarray(np.concatenate(books, axis=2))
    return wr.Bound("roles", [book], 1, wr.ROLES, [np.zeros(book.size, dtype=np.int64)], {}, tuple(universe.pieces), None, wr.ROLES)


def test_a_word_of_two_roles_writes_its_first_letter_by_the_first_book(world):
    _, _, universe = world
    bound = two_roles(world, st.Program("q4", ("thread1",), "item"), st.Program("q4", ("thread4", "thread2"), "item"))
    rules = wr.Rules(aim="plain.q1")
    machine = wr.writer(universe, bound, 0, rules)
    start = int(np.flatnonzero(bound.alive(0))[0])
    plain = [int(x) for x in pl.latin_letters(600)]
    made = wr.write(universe, bound, 0, rules, [[4, 3, 5]], [[0, 0, 0]], plain, [start], random.Random(1), machine=machine)
    ctx = wr.Context.of(universe, made.sections, [[0, 0, 0]])

    _, words = wr.read_given(ctx, wr.given_reader(universe, bound, 0, rules), [start])

    assert words == list(made.truth[0])
    book = bound.books[0]
    first = wr.units_written(made.sections[0][0])
    assert universe.pieces[int(book[start, made.truth[0][0][0], 0])] == first[: len(universe.pieces[int(book[start, made.truth[0][0][0], 0])])]


def test_a_text_with_jumps_under_qokar_reads_back_from_the_start_given(world):
    _, composer, universe = world
    bound = wr.bind(composer, universe, st.Program("q4", ("thread4", "thread2"), "item"), "none")
    rules = wr.Rules(aim="plain.q1", q_prefix="qo", q_aim=True)
    plain = [int(x) for x in pl.latin_letters(600)]
    cut = [[(), ("q", "o"), (), ("q", "o")]]
    made = wr.write(universe, bound, 3, rules, [[2, 3, 2, 3]], [[0] * 4], plain, [7], random.Random(2), q_cut=cut)
    ctx = wr.Context.of(universe, made.sections, [[0] * 4], prefix="qo")

    _, words = wr.read_given(ctx, wr.given_reader(universe, bound, 3, rules), [7])

    assert [wr.units_written(word)[:2] for word in made.sections[0]][1] == ("q", "o")
    assert words == list(made.truth[0])
    with pytest.raises(ValueError):
        wr.read_given(ctx, wr.writer(universe, bound, 3, rules), [7])


def test_the_scribe_jumps_under_qokar_only_where_a_word_cannot_be_written(world):
    _, universe = world[1], world[2]
    bound = two_roles(world, st.Program("q4", ("thread1",), "item"), st.Program("q4", ("thread4",), "item"))
    rules = wr.Rules(aim="plain.q1", q_prefix="qo", q_aim=True)
    plain = [int(x) for x in pl.latin_letters(900)]
    shape = [[3, 2, 4, 3, 2, 3, 4, 2]]
    made = wr.write(universe, bound, 0, rules, shape, [[0] * 8], plain, [5], random.Random(3), jump=("q", "o"))
    jumped = [wr.units_written(word)[:2] == ("q", "o") for word in made.sections[0]]
    ctx = wr.Context.of(universe, made.sections, [[0] * 8], prefix="qo")

    _, words = wr.read_given(ctx, wr.given_reader(universe, bound, 0, rules), [5])

    assert all(word is not None for word in words)
    assert any(jumped) or made.left_out == 0
    with pytest.raises(ValueError):
        wr.write(universe, bound, 0, wr.Rules(aim="plain.q1"), shape, [[0] * 8], plain, [5], random.Random(3), jump=("q", "o"))


def test_roles_need_two_choices_and_a_known_mode():
    with pytest.raises(ValueError):
        wr.program_text(wr.Rules(), 1, "read", roles=2)
    with pytest.raises(ValueError):
        wr.program_text(wr.Rules(), 2, "guess")
    assert "MOV W, #0" in wr.program_text(wr.Rules(q_prefix="q", q_aim=True), 2, "given", roles=2)


def three_roles(world, first: st.Program, second: st.Program, later: st.Program, family: int = 3) -> wr.Bound:
    _, composer, universe = world
    books = [rd.trimmed(np.ascontiguousarray(composer.codebook(p, "none")[wr.family_slice(family)]), 1)[:, :, :1] for p in (first, second, later)]
    book = np.ascontiguousarray(np.concatenate(books, axis=2))
    return wr.Bound("roles3", [book], 1, 3, [np.zeros(book.size, dtype=np.int64)], {}, tuple(universe.pieces), None, 3)


def test_three_roles_write_the_second_letter_by_the_second_book_and_every_later_by_the_third(world):
    _, _, universe = world
    bound = three_roles(world, st.Program("q4", ("thread1",), "item"), st.Program("q4", ("thread4",), "sign"), st.Program("q4", ("thread3",), "sign"))
    rules = wr.Rules(aim="plain.q1")
    start = int(np.flatnonzero(bound.alive(0))[0])
    plain = [int(x) for x in pl.latin_letters(600)]
    made = wr.write(universe, bound, 0, rules, [[4, 5, 6]], [[0, 0, 0]], plain, [start], random.Random(1))
    book = bound.books[0]
    turn = start

    for word, letters in zip(made.sections[0], made.truth[0]):
        pieces = []
        for k, letter in enumerate(letters):
            pieces += universe.pieces[int(book[turn, letter, min(k, 2)])]
            turn = letter
        assert wr.units_written(word) == tuple(pieces)
    assert any(len(word) >= 3 for word in made.truth[0])
    assert "BR W == #2, wlast" in wr.program_text(rules, 3, "read", roles=3)
    with pytest.raises(ValueError):
        wr.program_text(rules, 2, "read", roles=3)


def test_the_free_mode_reads_every_word_a_rule_of_the_state_writes(world):
    _, _, universe = world
    bound = two_roles(world, st.Program("q4", ("thread1",), "item"), st.Program("q4", ("thread4",), "item"))
    rules = wr.Rules(aim="plain.q1")
    start = int(np.flatnonzero(bound.alive(0))[0])
    plain = [int(x) for x in pl.latin_letters(900)]
    made = wr.write(universe, bound, 0, rules, [[3, 2, 4, 3, 2, 3]], [[0] * 6], plain, [start], random.Random(4))
    ctx = wr.Context.of(universe, made.sections, [[0] * 6])
    free = wr.free_reader(universe, bound, 0)

    got = core.sections(free, ctx.page.built.lattice, ctx.text(free.compiled), "best")

    assert all(letters is not None and way != -2 for letters, way in zip(got.letters, got.way))
    assert "CHOOSE t, 68" in wr.free_program_text(2, roles=2)


def test_an_extended_universe_keeps_its_ids_and_appends_the_pieces(world):
    _, _, universe = world
    extra = tuple(sorted({universe.pieces[a] + universe.pieces[b] for a, b in ((0, 1), (2, 3))} - set(universe.pieces)))
    wider = universe.extended(extra)
    book = np.array([[[len(universe.pieces) + 1]]])

    assert wider.pieces[: len(universe.pieces)] == universe.pieces
    assert wider.pieces[-2:] == list(extra)
    cells = wider.world(book)
    off = int(cells.core_off[len(universe.pieces) + 1])
    assert [wider.units[u] for u in cells.core_units[off : off + len(extra[1])]] == list(extra[1])
    with pytest.raises(ValueError):
        universe.extended((universe.pieces[0],))
