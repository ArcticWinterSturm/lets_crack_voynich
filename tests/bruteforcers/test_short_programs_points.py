import types
import random
import functools

import pytest
import numpy as np

from vm2 import core
from vm2 import check
from vm2 import views
from vm2 import program0 as p0
from box.wheel import geometry_vm
from bruteforcers.short_programs import ei_step
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import wheel_rules
from bruteforcers.short_programs import sieves as sv
from bruteforcers.short_programs import reading as rd

SAMPLE = (
    st.Program("q1", ("next2", "above", "thread3"), "sign"),
    st.Program("any", ("find3", "opposite", "thread1"), "sign"),
    st.Program("q2", ("thread4",), "item"),
    st.Program("q3", ("below", "bench2"), "sign"),
    st.Program("any", ("opposite2", "thread3"), "run"),
    st.Program("next.letter", ("thread4",), "item"),
)
SPAN = st.Program("q3", ("thread4",), "arc_one")


@pytest.fixture(scope="module")
def wheels():
    plain = st.Wheel(fixed_cuts=True)
    middle = st.Wheel(fixed_cuts=True, points=("middle",))
    three = st.Wheel(fixed_cuts=True, points=st.POINTS)
    for wheel in (plain, middle, three):
        wheel.add_spans()
    return plain, middle, three


def test_the_point_on_the_middle_writes_todays_books_bit_for_bit(wheels):
    plain, middle, _ = wheels
    a, b = st.Composer(plain), st.Composer(middle)
    for program in SAMPLE + tuple(
        st.Program(p.input, p.steps, "unit") for p in SAMPLE[:3]
    ):
        assert st.fingerprint(a.codebook(program)) == st.fingerprint(
            b.codebook(program)
        )
    assert st.fingerprint(a.span_book(SPAN)) == st.fingerprint(b.span_book(SPAN))
    assert list(plain.universe) == list(middle.universe)


def test_three_points_are_three_choices_of_a_letter_and_the_middle_is_todays(wheels):
    plain, _, three = wheels
    a, c = st.Composer(plain), st.Composer(three)
    for program in SAMPLE:
        today = a.codebook(program, "none")
        book = c.codebook(program, "none")
        assert book.shape == (*today.shape[:2], today.shape[2] * 3)
        middle = book.reshape(*book.shape[:2], -1, 3)[..., 1]
        assert (pieces_of(plain, today) == pieces_of(three, middle)).all()


def test_the_point_moves_the_thread_inside_the_sign(wheels):
    _, _, three = wheels
    start, middle, end = three.point_cells
    width = (end - start) % 3600
    assert ((middle - start) % 3600 <= width).all()
    assert np.median(width) > 15
    book = st.Composer(three).codebook(st.Program("q1", ("thread3",), "sign"), "none")
    by_point = book.reshape(*book.shape[:2], 3)
    assert (by_point[..., 0] != by_point[..., 2]).mean() > 0.1


def test_a_jump_to_another_quarter_keeps_the_point(wheels):
    _, _, three = wheels
    composer = st.Composer(three)
    before = composer.position("q1", ())
    after = composer.position("q1", ("next2",))
    assert (after.point == before.point).all()
    assert (
        after.cell
        == three.point_cells[before.point, (before.item + st.QUARTER) % st.PLACES]
    ).all()


def test_points_refuse_an_aim_that_is_a_point():
    with pytest.raises(ValueError):
        st.Wheel(aim="start", points=st.POINTS)
    with pytest.raises(ValueError):
        st.Wheel(points=("middle", "middle"))


def test_a_span_book_of_copies_holds_the_fixed_quarter_book(wheels):
    plain, _, three = wheels
    a = st.Composer(plain)
    q1 = a.span_book(st.Program("q1", ("thread4",), "arc_one"), "none")
    anywhere = a.span_book(st.Program("any", ("thread4",), "arc_one"), "none")
    assert anywhere.shape[1:] == (4 * st.NP, 4 * st.NP + 1)
    assert (anywhere[:, ::4, 0:-1:4] == q1[:, :, : st.NP]).all()
    assert (anywhere[:, ::4, -1] == q1[:, :, st.SPAN_TAIL]).all()
    pointed = st.Composer(three).span_book(
        st.Program("q1", ("thread4",), "arc_one"), "none"
    )
    assert (pointed[:, 1::3, 1:-1:3] == q1[:, :, : st.NP]).all()


def test_the_ring_per_piece_book_is_the_rings_books_side_by_side(wheels):
    plain, _, _ = wheels
    composer = st.Composer(plain)
    programs = tuple(st.Program("q2", (f"thread{k}",), "arc_one") for k in (1, 3, 4))
    book = composer.ring_span_book(programs, "none")
    for k, program in enumerate(programs):
        assert (
            book[:, :, k * (st.NP + 1) : (k + 1) * (st.NP + 1)]
            == composer.span_book(program, "none")
        ).all()


def test_chain_paths_count_the_sequences_of_threads():
    coverage = types.SimpleNamespace(types=[(2, [(0, 1, 5), (1, 2, 6), (0, 2, 7)])])
    book = np.full((1, 2, 3), -1)
    book[0, 0, 1] = 5
    book[0, 1, 0] = 5
    book[0, 0, 2] = 6
    book[0, 1, 2] = 6
    book[0, 1, 1] = 7
    paths = sp.chain_paths(coverage, book)
    assert paths.tolist() == [[2.0]]
    assert sp.chain_readings(coverage, book[0], 0, copies=1) == 2
    assert sp.chain_readings(coverage, book[0], 0, copies=2) == 1
    two_rings = np.concatenate([book, np.full((1, 2, 3), -1)], axis=2)
    two_rings[0, 0, 3 + 2] = 7
    assert sp.chain_paths(coverage, two_rings, rings=2).tolist() == [[3.0]]
    assert sp.chain_paths(coverage, two_rings, rings=2, rule="word").tolist() == [[3.0]]
    assert sp.chain_paths(coverage, two_rings, rings=2, rule="section").tolist() == [
        [2.0],
        [1.0],
    ]


def test_the_scribes_paths_and_the_readers_readings_of_a_code_book():
    coverage = types.SimpleNamespace(
        types=[(2, [(0, 1, 3), (1, 2, 3), (0, 2, 4)])], size=5
    )
    book = np.full((1, 17, 2), -1)
    book[0, 0, :] = 3
    book[0, 1, 0] = 3
    book[0, 2, 1] = 4
    assert rd.Coverage.paths(coverage, book).tolist() == [[10.0]]
    assert rd.Coverage.readings(coverage, book[0], 0) == 5


def test_a_plant_written_with_the_points_reads_back(wheels):
    _, _, three = wheels
    composer = st.Composer(three)
    universe = rd.Universe.of(three)
    program = st.Program("q1", ("next2", "above", "thread3"), "sign")
    book = composer.codebook(program)
    plain = pl.latin_letters(1500)
    shape = [[5, 3, 6, 4, 7, 2, 5, 6, 4, 3] * 3]
    setting = int(np.flatnonzero((book >= 0).any((1, 2)))[3])
    permutation = np.random.default_rng(3).permutation(pl.ALPHABET)
    made = pl.write(universe, book, [setting], shape, plain, 3, permutation=permutation)
    page = rd.page_of(universe, made.sections)
    got = rd.read(universe, book[setting : setting + 1], page)
    assert got.words_read == 1.0


@pytest.mark.parametrize(
    "program",
    (
        st.Program("any", ("thread4",), "arc_one"),
        st.Program("q1", ("thread4",), "span_item"),
    ),
)
def test_a_span_plant_of_copies_reads_back_by_its_chain_and_not_its_atoms(
    wheels, program
):
    """
    The words are read by the chain, their atoms dealt are not, and the plain letters of every word are among the
    word's readings (spans.chain_readings). Which reading the flat reader picks is not tested: it takes the fewest
    letters, and a span book leaves several letter sequences a word even without points (the decoder's ambiguity).
    """
    _, _, three = wheels
    composer = st.Composer(three)
    universe = rd.Universe.of(three)
    copies = three.choices(program)
    book = composer.span_book(program)
    setting = int(np.flatnonzero((book >= 0).any((1, 2)))[7])
    permutation = np.random.default_rng(3).permutation(pl.ALPHABET)
    shape = [[5, 3, 6, 4, 7, 2, 5, 6, 4, 3] * 2]
    made = sp.write(
        universe,
        book,
        program.output,
        [setting],
        shape,
        pl.latin_letters(1500),
        3,
        permutation,
        copies=copies,
    )
    assert made.plant.written > 0
    walk = sp.SpanWalk(program.output, copies)
    got = rd.read(
        universe,
        book[setting : setting + 1],
        rd.page_of(universe, made.plant.sections),
        walk=walk,
    )
    truth = made.plant.truth[0]
    coverage = rd.Coverage(universe, rd.page_of(universe, made.plant.sections))
    found = [
        tuple(letters)
        in sp.readings_of_chain(
            coverage, book[setting], int(coverage.word_type[w]), copies, 10**6
        )
        for w, letters in enumerate(truth)
    ]
    same = sum(found) / len(found)
    atoms = rd.page_of(
        universe, [rd.dealt_words(made.plant.sections[0], random.Random(1))]
    )
    dealt = rd.read(universe, book[setting : setting + 1], atoms, walk=walk)
    print(
        f"{program.name}: copies {copies}, words read {got.words_read:.3f}, "
        f"plain among the readings {same:.3f}, atoms dealt read {dealt.words_read:.3f}"
    )
    assert got.words_read >= 0.9
    assert same >= got.words_read
    assert dealt.words_read < got.words_read - 0.2


def test_layer_one_with_one_row_point_on_the_middle_is_todays_tables():
    today = geometry_vm.build_tables("12|34")
    one = geometry_vm.build_tables("12|34", row_points=(geometry_vm.DEFAULT_POINT,))
    assert today.arrays.keys() == one.arrays.keys()
    for name, array in today.arrays.items():
        assert np.array_equal(
            array, one.arrays[name], equal_nan=array.dtype.kind == "f"
        )
    three = geometry_vm.build_tables("12|34", row_points=p0.ROW_POINTS)
    item = three.arrays["ring3_item"]
    assert item.shape[1] == 3 * 68
    assert np.array_equal(item[:, 68:136], today.arrays["ring3_item"])
    world, _ = views.geometry_world(three)
    assert world.view_b[0] == 3 * 68 * 2


@pytest.fixture(scope="module")
def points_plant():
    """Latin written by Program 0 (gap next) with the point the scribe's choice: per word one point (at random)."""
    plain = check.latin_words(160)
    machine = machine_for(p0.Options(gap="next", point="choose"))
    holes = p0.holes(
        machine.compiled, machine.world, view="r4.whole", origin=5, rotation=60
    )
    text = check.layout(len(plain), holes)
    rng = random.Random(4)
    order = [point for word in plain for point in [rng.sample(range(3), 3)] * len(word)]
    return plain, check.write(
        machine, text, plain, random.Random(1), share=0.0, prefer=lambda k: order[k]
    )


@functools.cache
def machine_for(options: p0.Options) -> core.Machine:
    tables = p0.layer_one(options)
    world, tabs = p0.world(options, tables)
    return check.machine(p0.program(world, tabs, options, tables), world)


def letters_back(options: p0.Options, plant: check.Plant) -> float:
    machine = machine_for(options)
    holes = p0.holes(
        machine.compiled, machine.world, view="r4.whole", origin=5, rotation=60
    )
    text = core.Text(
        plant.text.line_of_word,
        plant.text.seg_start,
        np.array([holes] * len(plant.text.holes)),
    )
    decoded, _ = check.read(machine, plant, text=text)
    return check.back(decoded, plant.plain)


def test_program_0_reads_back_a_plant_written_with_the_points_it_chose(points_plant):
    _, plant = points_plant
    chosen = letters_back(p0.Options(gap="next", point="choose"), plant)
    middle = letters_back(p0.Options(gap="next"), plant)
    shuffled = letters_back(
        p0.Options(gap="next", point="choose"), plant.shuffled(random.Random(2))
    )
    print(
        f"point chosen {chosen:.3f}, middle only {middle:.3f}, shuffled {shuffled:.3f}"
    )
    assert chosen >= 0.6
    assert middle <= chosen - 0.1
    assert shuffled <= chosen - 0.15


def test_program_0_with_the_point_a_state_of_the_word_reads_the_same_plant(
    points_plant,
):
    _, plant = points_plant
    by_word = letters_back(p0.Options(gap="next", point="word"), plant)
    middle = letters_back(p0.Options(gap="next"), plant)
    print(f"point of the word {by_word:.3f}, middle only {middle:.3f}")
    assert by_word >= 0.6
    assert by_word > middle


def test_program_0_on_the_middle_is_program_0():
    assert p0.Options(point="middle") == p0.Options()
    assert p0.Options(point="middle").plain
    with pytest.raises(ValueError):
        p0.Options(point="left")
    world, tabs = p0.world(p0.Options(gap="next"))
    with pytest.raises(ValueError):
        p0.program(world, tabs, p0.Options(gap="next", point="choose"))


def pieces_of(wheel: st.Wheel, book: np.ndarray) -> np.ndarray:
    names = np.array(["|".join(p) for p in wheel.universe] + [""], dtype=object)
    return names[np.where(book >= 0, book, len(names) - 1)]


def test_the_shape_sieve_on_words_of_its_own_reference():
    reference = sv.Reference.of(["qokeedy", "qokedy", "daiin", "chol"] * 5)
    words = [sv.glyphs_of(w) for w in ("qokeedy", "qokedy", "daiin", "xx")]
    got = sv.shape(words, reference, 0.0)
    assert got["real_words"] == 0.75
    assert got["q_initial"] == 1.0
    assert got["babble"] == round(1 / 3, 3)
    assert sv.near(("a", "b", "c"), ("a", "c")) and not sv.near(("a", "b"), ("c", "d"))
    kllmt, lost = sv.kllmt_plant(reference, [[3, 2]], list(range(10)), 1)
    assert [len(w) for w in kllmt] == [3, 2] and lost == 0.0


def test_code_that_reads_choices_as_quarters_refuses_the_points(wheels):
    _, middle, three = wheels
    composer = st.Composer(three)
    universe = rd.Universe.of(three)
    program = st.Program("q1", ("thread3",), "item")
    with pytest.raises(ValueError, match="points"):
        wheel_rules.bind(composer, universe, program)
    with pytest.raises(ValueError, match="points"):
        wheel_rules.piece_places(composer, program)
    with pytest.raises(ValueError, match="points"):
        wheel_rules.finish_disc(composer, "q1", 3)
    base = composer.codebook(program)
    with pytest.raises(ValueError, match="points"):
        ei_step.other_book(three, composer, program, base, "opposite")
    with pytest.raises(ValueError, match="points"):
        ei_step.book_of(three, composer, program, ei_step.ei_steps()[0])
    middle.require_one_point("wheel_rules")


def test_a_plant_through_the_ring_per_piece_book_has_its_plain_among_the_readings(
    wheels,
):
    _, _, three = wheels
    composer = st.Composer(three)
    universe = rd.Universe.of(three)
    programs = tuple(st.Program("any", (f"thread{k}",), "arc_item") for k in (1, 3, 4))
    book = composer.ring_span_book(programs, "none")
    copies = three.choices(programs[0])
    setting = 40
    permutation = np.random.default_rng(3).permutation(pl.ALPHABET)
    shape = [[5, 3, 6, 4, 7, 2, 5, 6, 4, 3] * 2]
    made = sp.write(
        universe,
        book,
        "arc_item",
        [setting],
        shape,
        pl.latin_letters(1500),
        3,
        permutation,
        copies=copies,
    )
    assert made.plant.written > 0
    coverage = rd.Coverage(universe, rd.page_of(universe, made.plant.sections))
    found = [
        tuple(letters)
        in sp.readings_of_chain(
            coverage, book[setting], int(coverage.word_type[w]), copies, 10**6
        )
        for w, letters in enumerate(made.plant.truth[0])
        if letters
    ]
    assert sum(found) / len(found) >= 0.9
