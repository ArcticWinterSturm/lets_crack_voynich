import random

import pytest

import lamac_kolo as kolo
import lamac_queue
import wheel_programs as wp
from lamac_hruba import ProgramDevice


@pytest.fixture(scope="module")
def wheel():
    return wp.Wheel(kolo.load_rings())


def test_moves_stay_on_the_wheel(wheel):
    pos = (2, 0)
    for name in wp.MOVES:
        out = wheel.move(pos, name, 0)
        assert out is None or (out[0] in (1, 2, 3, 4) and 0 <= out[1] < len(wheel.rings[out[0]]))
    assert wheel.move((4, 0), "below", 0) is None
    assert wheel.move((1, 0), "above", 0) is None
    assert wheel.move((2, 5), "next", 0) == (2, 6)


def test_turn_moves_the_crossing(wheel):
    a = wheel.move((2, 10), "below", 0)
    b = wheel.move((2, 10), "below", 6)
    assert a is not None and b is not None and a != b


def test_emits(wheel):
    item = next(i for i, g in enumerate(wheel.glyphs[3]) if len(g) >= 4)
    whole = wheel.emit((3, item), "whole", 0)
    assert wheel.emit((3, item), "half1", 0) + wheel.emit((3, item), "half2", 0) == whole
    assert wheel.emit((3, item), "sign", 0) is None
    proj = wheel.emit((4, 0), "proj_above", 0)
    assert proj is None or isinstance(proj, str)


def test_programs_are_enumerated_and_merged(wheel):
    progs = list(wp.programs(max_path=1, second=False))
    assert len(progs) == 4 * (1 + len(wp.MOVES)) * len(wp.EMITS)
    tables = wp.distinct(wheel, max_path=1, second=False)
    assert 1 < len(tables) < len(progs)
    prog = wp.Program(2, ("below",), "proj_above")
    tab = wheel.table(prog)
    assert len(tab) == kolo.TURNS and len(tab[0]) == len(wheel.rings[2])


def test_program_device_cuts_and_maps(wheel):
    prog = wp.Program(2, ("below",), "proj_above")
    key = tuple(tuple(p for _, p in row) for row in wheel.table(prog))
    device = ProgramDevice(wheel, prog, key)
    assert device.turn_matters
    piece = device.pieces[0]
    out, code = device.map(piece, 0, 0)
    assert code in (0, 3)
    assert device.cut(piece) == [piece]
    other = device.shuffled(random.Random(1))
    assert other.pieces == device.pieces


def test_tables_round_trip_through_the_file(wheel, tmp_path):
    import os
    path = tmp_path / "t.jsonl"
    tables = wp.distinct(wheel, max_path=1, second=False)
    with path.open("w") as f:
        for key, prog in tables.items():
            import json
            f.write(json.dumps({"program": str(prog), "start": prog.start, "path1": prog.path1, "emit1": prog.emit1, "path2": prog.path2, "emit2": prog.emit2, "table": key}) + "\n")
    back = list(wp.read_tables(path, 0, 1))
    assert len(back) == len(tables)
    assert all(key in tables and str(tables[key]) == str(prog) for prog, key in back)
    assert len(list(wp.read_tables(path, 1, 3))) == len(range(1, len(tables), 3))


def test_queue_names_brute_jobs():
    assert lamac_queue.job_name(["hruba:", "--shard", "3", "--shards", "14", "--lang", "latin"]) == "hruba_3of14_latin"


def test_null_is_the_program_on_a_shuffled_wheel(wheel):
    prog = wp.Program(2, ("below",), "proj_above")
    key = tuple(tuple(p for _, p in row) for row in wheel.table(prog))
    device = ProgramDevice(wheel, prog, key)
    null = device.shuffled(random.Random(1))
    assert null.program == prog and null.n_items == device.n_items
    assert set(null.pieces) != set(device.pieces)
    assert sorted(t for t, _, _ in null.wheel.rings[3]) == sorted(t for t, _, _ in wheel.rings[3])


def test_tables_round_trip_through_the_file(wheel, tmp_path):
    import os
    path = tmp_path / "t.jsonl"
    tables = wp.distinct(wheel, max_path=1, second=False)
    with path.open("w") as f:
        for key, prog in tables.items():
            import json
            f.write(json.dumps({"program": str(prog), "start": prog.start, "path1": prog.path1, "emit1": prog.emit1, "path2": prog.path2, "emit2": prog.emit2, "table": key}) + "\n")
    back = list(wp.read_tables(path, 0, 1))
    assert len(back) == len(tables)
    assert all(key in tables and str(tables[key]) == str(prog) for prog, key in back)
    assert len(list(wp.read_tables(path, 1, 3))) == len(range(1, len(tables), 3))


def test_queue_names_brute_jobs():
    assert lamac_queue.job_name(["hruba:", "--shard", "3", "--shards", "14", "--lang", "latin"]) == "hruba_3of14_latin"


def test_null_differs_per_turn_or_regroups(wheel):
    prog = wp.Program(2, ("below",), "proj_above")
    key = tuple(tuple(p for _, p in row) for row in wheel.table(prog))
    device = ProgramDevice(wheel, prog, key)
    other = device.shuffled(random.Random(1))
    assert len({tuple(sorted(d.items())) for d in other.by_turn}) > 1
    prog2 = wp.Program(3, (), "whole")
    key2 = tuple(tuple(p for _, p in row) for row in wheel.table(prog2))
    fixed = ProgramDevice(wheel, prog2, key2)
    assert not fixed.turn_matters
    null = fixed.shuffled(random.Random(1))
    assert sorted(null.by_turn[0].values()) == sorted(fixed.by_turn[0].values())
