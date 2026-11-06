import pytest
import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import instructions as ins
from bruteforcers.short_programs import instructions_coverage as ic

ON_THE_ROW = st.Program("q1", ("thread1", "thread2"), "sign")


@pytest.fixture(scope="module")
def world():
    wheel = st.Wheel(fixed_cuts=True)
    return wheel, st.Composer(wheel)


@pytest.fixture(scope="module")
def page(world):
    wheel, _ = world
    universe = rd.Universe.of(wheel)
    return universe, ic.PageCoverage.of(universe, "f66r")


def pieces_of(wheel: st.Wheel) -> dict[int, tuple[str, ...]]:
    return {i: p for p, i in wheel.universe.items()}


@pytest.mark.parametrize(
    "program",
    [ON_THE_ROW, st.Program("q2", ("below",), "item"), st.Program("q3", ("thread4",), "unit")],
    ids=lambda p: p.name,
)
def test_no_operation_is_the_program_itself(world, program):
    _, composer = world
    assert np.array_equal(ins.book_of(composer, program, "none"), composer.codebook(program, gap="none"))


def test_the_instructions_are_v_and_the_numbered_signs():
    assert [ins.is_instruction(x) for x in ("v", "@171;", "@1171;", "@169;v", "o", "s")] == [1, 1, 1, 1, 0, 0]


def test_the_row_hits_instructions_and_the_bare_book_never_writes_them_as_letters(world):
    wheel, composer = world
    pos = composer.position(ON_THE_ROW.input, ON_THE_ROW.steps)
    hit = ins.instruction_hits(wheel, pos)
    assert hit.any()
    pieces = pieces_of(wheel)
    bare = ins.book_of(composer, ON_THE_ROW, "none").reshape(-1)
    assert all(ins.is_instruction(pieces[i][0]) for i in bare[hit] if i >= 0)


@pytest.mark.parametrize("ring", ins.OUTPUT_RINGS)
def test_a_ring_switch_changes_only_the_letters_on_an_instruction(world, ring):
    wheel, composer = world
    pos = composer.position(ON_THE_ROW.input, ON_THE_ROW.steps)
    hit = ins.instruction_hits(wheel, pos)
    bare = ins.book_of(composer, ON_THE_ROW, "none").reshape(-1)
    switched = ins.book_of(composer, ON_THE_ROW, f"sign_ring{ring}").reshape(-1)
    assert np.array_equal(bare[~hit], switched[~hit])
    on = st.apply(wheel, pos, f"thread{ring}")
    assert np.array_equal(switched[hit], st.finish(wheel, on, "sign")[hit])
    assert (switched[hit] >= 0).any()


def test_a_bench_at_an_instruction_is_the_gallows_of_the_row_under_the_thread(world):
    wheel, composer = world
    pieces = pieces_of(wheel)
    row = wheel.rings[st.ROW_RING]
    benches = 0
    for inp in ("q1", "q2", "q3", "q4"):
        for ring in ins.OUTPUT_RINGS:
            program = st.Program(inp, (f"thread{ring}",), "sign")
            pos = composer.position(program.input, program.steps)
            hit = ins.instruction_hits(wheel, pos)
            benched = ins.book_of(composer, program, "sign_bench").reshape(-1)
            bare = ins.book_of(composer, program, "none").reshape(-1)
            assert np.array_equal(bare[~hit], benched[~hit])
            for k in np.flatnonzero(hit & (benched >= 0)).tolist():
                cell = (pos.cell[k] - wheel.shift[pos.setting[k], st.ROW_RING, pos.ring[k]]) % len(row.item)
                assert pieces[benched[k]] == (f"[{row.texts[row.item[cell]]}]",)
                benches += 1
    assert benches > 0


def test_on_the_row_the_sign_under_the_thread_is_the_instruction_itself_so_no_bench(world):
    wheel, composer = world
    pos = composer.position(ON_THE_ROW.input, ON_THE_ROW.steps)
    hit = ins.instruction_hits(wheel, pos)
    benched = ins.book_of(composer, ON_THE_ROW, "sign_bench").reshape(-1)
    assert hit.any() and (benched[hit] < 0).all()


@pytest.mark.parametrize("op", ins.OPS[1:])
def test_every_operation_keeps_the_bare_pieces_off_an_instruction(world, op):
    wheel, composer = world
    program = st.Program("q2", ("below",), "item")
    pos = composer.position(program.input, program.steps)
    hit = ins.instruction_hits(wheel, pos)
    bare = ins.book_of(composer, program, "none").reshape(len(pos.ring), -1)[:, 0]
    machine = ins.machine_of(composer, program, op)
    first = np.concatenate([machine.stay[0], machine.move[0]], axis=2).reshape(len(pos.ring), -1)
    kept = (first == bare[:, None]).any(1) | (bare < 0)
    assert kept[~hit].all()


def test_a_sign_switch_moves_only_at_an_instruction_and_takes_the_letter_again_there(world):
    _, composer = world
    program = st.Program("q1", ("thread4",), "sign")
    ops = ins.Operations(composer, program.input, program.steps)
    machine = ops.machine("sign", "sign_switch3")
    size = len(ops.pos.ring)
    stay0, move0 = (b.reshape(size, -1)[:, 0] for b in (machine.stay[0], machine.move[0]))
    stay1, move1 = (b.reshape(size, -1)[:, 0] for b in (machine.stay[1], machine.move[1]))
    there = ops.written("all3", "sign")[:, 0]
    assert ops.hit.any()
    assert (stay0[ops.hit] < 0).all() and (move0[~ops.hit] < 0).all()
    assert np.array_equal(move0[ops.hit & ~ops.hit_there[3]], there[ops.hit & ~ops.hit_there[3]])
    assert np.array_equal(stay1[~ops.hit_there[3]], there[~ops.hit_there[3]])
    assert (move1[~ops.hit_there[3]] < 0).all()


@pytest.mark.parametrize("name", ["q1+below+item", "q2+thread4+sign", "q3+thread4+find3+find4+unit"])
def test_the_packed_coverage_is_reading_coverage(world, page, name):
    _, composer = world
    universe, cover = page
    parts = name.split("+")
    program = st.Program(parts[0], tuple(parts[1:-1]), parts[-1])
    book = ins.machine_of(composer, program, "bench_row").stay[0]
    plain = rd.Coverage(universe, rd.page_of(universe, cover.sections, lines=cover.lines)).per_setting(book)
    assert np.array_equal(cover.state.free(book), plain)
    empty = np.full_like(book, -1)
    assert np.array_equal(cover.state.machine(book, empty, empty, empty), plain)


@pytest.mark.parametrize("op", ["sign_switch3", "bench_ring1"])
def test_a_plant_written_by_a_machine_is_written_by_it_in_full(world, page, op):
    _, composer = world
    universe, cover = page
    program = st.Program("q3", ("thread4", "find3", "find4"), "unit")
    machine = ins.machine_of(composer, program, op)
    assert machine.stateful
    plain = pl.latin_letters(3000)
    shape = pl.lengths_of(cover.sections)
    settings, permutation, _ = ic.plant_draw(machine, plain, 7, len(shape))
    made = ins.write(universe, machine, settings, shape, plain, 7, permutation)
    assert made.switches > 0
    planted = ic.PageCoverage.of_sections(universe, "plant", made.sections, cover.lines)
    per = planted.state.machine(*machine.stay, *machine.move)
    assert per.max(0).sum() == planted.words
