import re
import json
import shlex
import argparse

import pytest

from bruteforcers.short_programs import ei_wave
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_ei as wave
from bruteforcers.short_programs import short_programs_ei_floor as floor_ei

DROPPED = "q1+above+item~i+1@para"


@pytest.fixture(scope="module")
def ctx():
    return wave.context()


def test_a_job_line_of_wave_two_goes_through_the_queue_under_its_own_name():
    import lamac_queue as queue

    line = shlex.split(
        "short_programs_ei: run --kind cuts --variation i+1 --part 0 --parts 20 --job short_programs_w2cut_ip1_0000"
    )
    assert queue.job_name(line) == "short_programs_w2cut_ip1_0000"
    assert queue.SCRIPTS[line[0]] == "bruteforcers/short_programs/short_programs_ei.py"


def test_wave_two_has_its_own_registration_and_wave_one_keeps_its_own():
    assert wave.control_box().sha != lamac.control_box().sha
    assert lamac.control_box().registration["script"] == "short_programs.py"


def test_the_list_holds_every_variation_and_names_its_programs_back():
    data = wave.bundled()
    assert data["variations"] == list(ei_wave.VARIATIONS)
    for key in ("fixed", "cuts", "bases"):
        for variation, names in data[key].items():
            assert names and all(ei_wave.variation_of(n) == variation for n in names)
    program = wave.family_programs("walks", "i-1", range(1))[0]
    assert isinstance(program, ei.ParaProgram) and program.walk is not None and program.walk.drive is None
    assert wave.family_programs("driven", "i-1", range(1))[0].walk.drive is not None
    assert [len(wave.kind_walks(k)) for k in ("walks", "driven")] == [9, 5]


def test_the_interleaved_parts_cover_a_family_once():
    for kind, variation in (("fixed", "i-1"), ("walks", "opposite")):
        base = {"programs": "", "kind": kind, "variation": variation, "parts": 7}
        names = [p.name for k in range(7) for p in wave.chosen_programs(argparse.Namespace(**base, part=k))]
        assert len(names) == len(set(names)) == wave.family_size(kind, variation)
        assert all(n.endswith(f"~{variation}@para") for n in names)


def test_the_jobs_name_their_family_and_variation(capsys):
    wave.jobs(argparse.Namespace(kind="cuts", variations="opposite,i+1,i-1", hours=1.0))
    lines = capsys.readouterr().out.splitlines()
    names = [shlex.split(line)[-1] for line in lines]
    assert len(set(names)) == len(names)
    assert {n.rsplit("_", 2)[1] for n in names} == {"opp", "ip1", "im1"}
    assert all(n.startswith("short_programs_w2cut_") for n in names)
    with pytest.raises(ValueError):
        wave.jobs(argparse.Namespace(kind="cuts", variations="e+2", hours=1.0))

JUMP_FROM_GAP = re.compile(r"\+(opposite|thread2)\+(next2|prev2|opposite2)\+")


def test_every_listed_program_changes_its_book(ctx):
    for kind in wave.KINDS:
        for variation in wave.VARIATIONS:
            size = wave.family_size(kind, variation)
            for program in wave.family_programs(kind, variation, range(0, size, size // 2)):
                book = ctx.book(program)
                if not (book >= 0).any():
                    # Listed before a quarter jump from a gap of the row was closed (steps.apply): it writes nothing now.
                    assert JUMP_FROM_GAP.search(program.name), program.name
                    continue

                assert ei.varies(book), program.name


def test_the_floor_names_the_family_with_its_variation():
    assert floor_ei.family_of(ei.program_named("q1+opposite+find4+thread1+unit~i+1@para")) == "quarter · unit · i+1"
    assert (
        floor_ei.family_of(ei.program_named("next.word+find4+thread1+item~opposite@para")) == "walk by word · opposite"
    )
    assert floor_ei.aliases_of("q1+opposite+find4+thread1+item~opposite@para", {}) == 1


def test_the_floor_names_a_varied_paragraph_by_the_copys_setting(ctx):
    for name in ("q1+opposite+find4+thread1+item~i+1@para", "next.word+find4+thread1+item~opposite@para"):
        program = ei.program_named(name)
        book = ctx.book(program)
        assert len(book) == 2 * len(ctx.wheel.settings)
        varied = floor_ei.setting_of(ctx, program, book, len(ctx.wheel.settings) + 5)
        assert varied.startswith(f"setting 5 {program.variation}: ")
        assert floor_ei.setting_of(ctx, program, book, 5).startswith("setting 5 as copied: ")
        assert floor_ei.setting_of(ctx, program, book, -1) == "nothing read"


def test_the_floor_of_wave_two_refuses_wave_one(tmp_path):
    path = tmp_path / "short_programs_w1_0000.json"
    path.write_text(json.dumps({"registration": lamac.control_box().sha, "text": "manuscript", "records": []}))
    with pytest.raises(ValueError):
        floor_ei.read_checkpoints([str(path)], wave.control_box().sha)


def test_a_job_writes_what_the_floor_reads(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    path = tmp_path / "test_w2_probe.json"
    args = argparse.Namespace(
        programs=DROPPED,
        kind=None,
        variation=None,
        part=None,
        parts=None,
        text="manuscript",
        plant_program=wave.PLANT_PROGRAM,
        plant_seed=1,
        unsure="defined",
        job=None,
        checkpoint=str(path),
    )
    wave.run(args)
    record = json.loads(path.read_text())
    assert record["registration"] == wave.control_box().sha and record["finished"]
    table, _ = floor_ei.read_checkpoints([str(path)], wave.control_box().sha)
    assert table.dropped == {("quarter · i+1", record["records"][0]["dropped"]): [DROPPED]}
