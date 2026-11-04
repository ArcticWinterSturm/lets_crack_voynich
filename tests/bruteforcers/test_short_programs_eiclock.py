import json
import shlex
import argparse

import pytest
import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_clocks as space
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_ei as wave2
from bruteforcers.short_programs import short_programs_eiclock as wave
from bruteforcers.short_programs import short_programs_eiclock_floor as floor

CLOCKED = (
    "q1+opposite+find4+thread1+item~i+1@word:01",
    "q2+find4+thread1+item~e+1@letter:011",
    "q1+opposite+find4+thread1+unit~i+1@line:001",
    "next.letter+opposite+find4+thread1+item~opposite@quarter:0110",
    "next.word+find1+item~opposite@line:01",
    "prev.letter+opposite+find4+thread1+item~i+1@letter:01",
)


@pytest.fixture(scope="module")
def ctx():
    return wave2.context()


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(8000)


def planted(ctx, plain, name, seed=7):
    program = ei.program_named(name)
    book = ctx.book(program)
    letters = (ctx.book(program.program) >= 0).any(2).sum(1)
    settings = np.argsort(-letters, kind="stable")[:3].tolist()
    made = wave.write_plant(ctx, program, settings, plain, seed, np.random.default_rng(seed).permutation(17))
    return program, book, made, ctx.with_page(made.sections)


def test_a_program_with_a_clock_is_named_back():
    for name in CLOCKED:
        program = ei.program_named(name)
        assert isinstance(program, ei.ClockProgram) and program.name == name
        assert program.cost == program.program.cost + 2
    assert isinstance(ei.program_named(CLOCKED[0]).walk, lamac.st.Walk)
    assert isinstance(ei.program_named(CLOCKED[4]).walk, ei.ClockWalk)
    with pytest.raises(ValueError):
        ei.program_named("q1+find4+item~e+1@quarter:0110")
    with pytest.raises(ValueError):
        ei.program_named("place.driven+find4+item~e+1@word:01")


@pytest.mark.parametrize("name", CLOCKED)
def test_the_clock_is_read_where_the_scribe_put_it(ctx, plain, name):
    """Written forward with the clock, read back under the true setting: every word; the copy alone reads fewer."""
    program, book, made, plant_ctx = planted(ctx, plain, name)
    copy = ctx.book(program.program)
    assert ei.clock_varies(program, book, copy)
    fewer = 0
    for k, setting in enumerate(made.settings):
        page = plant_ctx.paragraph_pages()[k]
        assert rd.read(plant_ctx.universe, book[setting : setting + 1], page, walk=program.walk).words_read == 1.0
        alone = rd.read(plant_ctx.universe, copy[setting : setting + 1], page, walk=program.program.walk)
        fewer += alone.words_read < 1.0
    assert fewer


@pytest.mark.parametrize("name", (CLOCKED[0], CLOCKED[1], CLOCKED[4], CLOCKED[5]))
def test_the_clock_reads_as_the_machine_of_the_state(ctx, plain, name):
    """The walk reader over the clock's book = ei_step.read with the register E (its own machine): the same bits."""
    program, book, made, plant_ctx = planted(ctx, plain, name)
    step_book = ei.book_of(ctx.wheel, ctx.composer, program.program, program.step)
    for k, setting in enumerate(made.settings[:2]):
        page = plant_ctx.paragraph_pages()[k]
        walked = rd.read(plant_ctx.universe, book[setting : setting + 1], page, walk=program.walk)
        machine = ei.read(plant_ctx.universe, step_book[setting : setting + 1], page, program.program.walk, program.step)
        assert walked.words_read == machine.read.words_read == 1.0
        assert walked.value == pytest.approx(machine.read.value)


def test_the_quarter_clock_varies_the_quarters_of_its_pattern(ctx):
    program = ei.program_named(CLOCKED[3])
    book = ctx.book(program).reshape(len(ctx.wheel.settings), 17, 4, -1)
    copy = ctx.book(program.program).reshape(book.shape)
    assert (book[:, :, [0, 3]] == copy[:, :, [0, 3]]).all()
    assert (book[:, :, [1, 2]] != copy[:, :, [1, 2]]).any()


def test_families_are_named_back_and_ordered():
    families = space.families()
    assert len({f.tag for f in families}) == len(families)
    assert all(space.family_named(f.tag) == f for f in families)
    assert {f.clock for f in families if f.kind == "driven"} == {"quarter"}
    family = space.Family("fixed", "word", 3, "i-1")
    programs = space.programs(family, range(space.size(family)))
    assert len({p.name for p in programs}) == len(programs)
    assert all(space.family_of_program(p) == family for p in programs[:20])
    for family in (space.Family("walks", "quarter", None, "e-1"), space.Family("walks", "line", 2, "opposite")):
        last = space.programs(family, range(space.size(family) - 1, space.size(family)))[0]
        assert space.family_of_program(last) == family


def test_the_interleaved_parts_cover_a_family_once():
    base = {"programs": "", "family": "w3eifix_word2_im1", "parts": 7}
    names = [p.name for k in range(7) for p in wave.chosen_programs(argparse.Namespace(**base, part=k))]
    assert len(names) == len(set(names)) == space.size(space.family_named("w3eifix_word2_im1"))


def test_a_job_line_goes_through_the_queue_under_its_own_name():
    import lamac_queue as queue

    line = shlex.split(
        "short_programs_eiclock: run --family w3eicut_line2_ip1 --part 0 --parts 20 --job short_programs_w3eicut_line2_ip1_0000"
    )
    assert queue.job_name(line) == "short_programs_w3eicut_line2_ip1_0000"
    assert queue.SCRIPTS[line[0]] == "bruteforcers/short_programs/short_programs_eiclock.py"


def test_the_jobs_name_their_family(capsys, monkeypatch):
    monkeypatch.setitem(wave.SECONDS_X86, ("fixed", "word"), 10.0)
    args = argparse.Namespace(kinds="fixed", clocks="word", periods="2", variations="opposite,i+1", hours=1.0)
    wave.jobs(args)
    names = [shlex.split(line)[-1] for line in capsys.readouterr().out.splitlines()]
    assert len(set(names)) == len(names)
    assert {n.rsplit("_", 1)[0] for n in names} == {"short_programs_w3eifix_word2_opp", "short_programs_w3eifix_word2_ip1"}


def test_wave_three_has_its_own_registration_and_the_others_keep_theirs():
    shas = {wave.control_box().sha, wave2.control_box().sha, lamac.control_box().sha}
    assert len(shas) == 3
    assert wave2.control_box().registration["script"] == "short_programs_ei.py"


def test_the_floor_names_the_family_and_refuses_wave_two(tmp_path):
    assert floor.family_of(ei.program_named(CLOCKED[0])) == "quarter · i+1@word2"
    assert floor.family_of(ei.program_named(CLOCKED[3])) == "walk by letter · opposite@quarter"
    path = tmp_path / "short_programs_w2fix_opp_0000.json"
    path.write_text(json.dumps({"registration": wave2.control_box().sha, "text": "manuscript", "records": []}))
    with pytest.raises(ValueError):
        floor.read_checkpoints([str(path)], wave.control_box().sha)
