import json
import random

import pytest

import sieve_axes as sx
import sieve_grammar as sg
import sieve_pool

KEPT = ["M2", "M3a", "M3y", "M4", "M6", "M7", "M8", "M9e", "M9a", "M11", "M13", "M14b", "M15", "M27h", "M27x", "M28"]
P = sg.Program


def device_table(program):
    """Everything a core reads from its device: places, cell places, and per cell x turn the positions' quarter,
    beak distance and piece under every output quarter."""
    d = sieve_pool.device_of(program)
    head = (tuple(sorted(d.places.items())), tuple(d.cell_place), len(d.cells))
    plain, shifted = [], []
    for ps in d.cells:
        for t in range(sg.STEPS):
            plain.append(tuple((d.quarter_of(p, t), round(d.beak_distance(p, t), 6), d.piece(p, t, None)) for p in ps))
            shifted.append(tuple(tuple(d.piece(p, t, q) for p in ps) for q in range(4)))
    return head, tuple(plain), tuple(shifted)


@pytest.mark.integration
def test_twin_program_is_exactly_the_programs_whose_device_is_the_same():
    space = sieve_pool.Space("l2xd")
    programs = [sx.program_at(p, (2,)) for p in range(space.programs)]
    tables = {str(p): device_table(p) for p in programs}
    for moves_output in (False, True):
        key = (lambda t: t) if moves_output else (lambda t: t[:2])
        first = {}
        for p in programs:
            first.setdefault(key(tables[str(p)]), p)
        expected = {str(p): first[key(tables[str(p)])] for p in programs if first[key(tables[str(p)])] != p}
        got = {str(p): sieve_pool.twin_program(p, moves_output) for p in programs if sieve_pool.twin_program(p, moves_output)}
        assert got == expected
    assert len(got) == 15


def tiny(monkeypatch):
    for h in sx.HANDS:
        monkeypatch.setitem(sx._SHAPES, h, [[6, 7, 5, 6, 7, 6], [7, 6, 6, 5, 7, 6]])
    monkeypatch.setattr(sieve_pool.sg, "LANGUAGES", ("latin", "castilian", "enhg"))
    monkeypatch.setattr(sieve_pool.sx, "AXIS_F", (0.14, 0.41))
    for measure in (2, 3):
        monkeypatch.setitem(sieve_pool.sx.F_GRIDS, measure, (0.14, 0.41))


PAIRS = [
    (sx.Core(P((2, "item"), (), (2, "above")), "word", 3), sx.Core(P((2, "item"), (), (1, "arc")), "word", 3)),
    (sx.Core(P((3, "unit"), (), (4, "arc")), "letter", 5, "one"), sx.Core(P((3, "unit"), (), (3, "below")), "letter", 5, "one")),
    (sx.Core(P((4, "sign"), (), (4, "arc")), "prevword", 2, "beak", "hands", "char", "input"), sx.Core(P((4, "sign"), (), (4, "spoke")), "prevword", 2, "beak", "hands", "char", "input")),
    (sx.Core(P((2, "item"), (), (2, "arc")), "autokey", 1, "any", "free", "word", "output"), sx.Core(P((2, "item"), (), (2, "spoke")), "autokey", 1, "any", "free", "word", "output")),
]


def test_a_core_and_its_twin_write_the_same_text_and_get_the_same_record_from_the_same_seed(monkeypatch):
    tiny(monkeypatch)
    bands = {h: {**sx.bands()[h], **{c: (None, None) for c in KEPT + ["M1"]}} for h in sx.HANDS}
    bands["1"]["M27x"] = (0.0, 0.5)
    monkeypatch.setattr(sieve_pool.sx, "bands", lambda readings=None: bands)
    reached = 0
    for dup, twin in PAIRS:
        moves = dup.graph != "none" and dup.control in ("output", "both")
        assert sieve_pool.twin_program(dup.program, moves) == twin.program
        a, b = sieve_pool.device_of(dup.program), sieve_pool.device_of(twin.program)
        for scribe in (sx.Scribe(), sx.SCRIBES[77], sx.SCRIBES[400]):
            ta = sx.generate(a, dup, scribe, "latin", 0.3, random.Random(9), "2")
            tb = sx.generate(b, twin, scribe, "latin", 0.3, random.Random(9), "2")
            assert ta == tb
        ra = sieve_pool.evaluate(1, dup, KEPT, seed_index=7)
        rb = sieve_pool.evaluate(2, twin, KEPT, seed_index=7)
        strip = lambda r: json.dumps({k: v for k, v in r.items() if k not in ("i", "core", "sec", "rb_sec")}, sort_keys=True)
        assert strip(ra) == strip(rb)
        reached += "hands" in ra
    assert reached >= 2
    seeing = sx.Core(P((2, "item"), (), (2, "arc")), "autokey", 1, "any", "free", "word", "output")
    assert sieve_pool.twin_program(seeing.program, False) == P((2, "item"), (), (2, "spoke"))
    assert sieve_pool.twin_program(P((3, "item"), (), (3, "arc")), True) is None
    assert sieve_pool.twin_program(P((3, "item"), (), (1, "arc")), False) is None


def test_twin_placeholders_take_their_twins_record_in_the_summary(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sx, "MEASURE", 1)
    space = sieve_pool.space_of("l2xd")
    names = {str(sx.program_at(p, (2,))): p for p in range(space.programs)}
    dup, rep = names["in2item . out2above"], names["in2item . out1arc"]
    auto = space.autos.index(("any", "none", "word", "input"))
    single = space.index_of(dup, 4, auto)
    assert sieve_pool.twin_index(space, single) == space.index_of(rep, 4, auto)
    rep_rec = {"i": space.index_of(rep, 4, auto), "core": "x", "f1": [], "rbp": True, "sec": 9.0, "rb_sec": 1.0, "hands": {h: {"p": h == "3", "t": 3} for h in sx.HANDS}, "mo": {"2": ["M11"]}}
    cls = {"cls": [dup, auto], "a": 10, "n": 2, "tw": rep}
    rep_cls = [dict(rep_rec, i=space.index_of(rep, r, auto)) for r in (10, 11)]
    state = {"records": [{"i": single, "tw": space.index_of(rep, 4, auto)}, cls, {"i": space.index_of(dup, 30, auto), "tw": space.index_of(rep, 30, auto)}, rep_rec, *rep_cls]}
    (tmp_path / "cp.json").write_text(json.dumps(state))
    recs = {r["i"]: r for r in sieve_pool.load_records([str(tmp_path / "cp.json")])}
    for r in (4, 10, 11):
        got = recs[space.index_of(dup, r, auto)]
        assert got["tw"] == space.index_of(rep, r, auto) and got["sec"] == 0.0 and got["hands"] == rep_rec["hands"]
        assert got["core"] == str(space.core_at(space.index_of(dup, r, auto)))
    assert space.index_of(dup, 30, auto) not in recs
    assert len(recs) == 6


def test_l2xd_runner_leaves_a_placeholder_for_a_twin_and_runs_nothing(tmp_path, monkeypatch):
    import argparse

    monkeypatch.chdir(tmp_path)
    space = sieve_pool.space_of("l2xd")
    names = {str(sx.program_at(p, (2,))): p for p in range(space.programs)}
    dup, rep = names["in1item . out2arc"], names["in1item . out1below"]
    auto = space.autos.index(("one", "none", "word", "input"))
    ran = []
    monkeypatch.setattr(sieve_pool, "evaluate", lambda index, core, kept, **kw: ran.append(index) or {"i": index, "core": str(core), "f1": ["x"], "sec": 0.0})
    monkeypatch.setattr(sieve_pool, "report", lambda records: None)
    cp = tmp_path / "checkpoints" / "unit.json"
    cp.parent.mkdir()
    args = argparse.Namespace(kept=",".join(KEPT), units=f"{dup}.{auto}.0.5,{rep}.{auto}.0.2", l2x_shards=None, shards=None, readback="cut", checkpoint=cp, job="unit")
    monkeypatch.setattr(sieve_pool, "blind", lambda core: True)
    sieve_pool.run_l2xd(args)
    state = json.loads(cp.read_text())
    assert state["records"][0] == {"cls": [dup, auto], "a": 0, "n": 5, "tw": rep}
    assert ran == [space.index_of(rep, r, auto) for r in (0, 1)]
    shard = next(s for s in range(sieve_pool.L2XD_SHARDS["cut"]) if any(sieve_pool.twin_index(space, space.core(p)[0]) is not None for p in space.shard(s, sieve_pool.L2XD_SHARDS["cut"])))
    monkeypatch.setattr(sieve_pool, "blind", lambda core: False)
    ran.clear()
    args = argparse.Namespace(kept=",".join(KEPT), units=None, l2x_shards=str(shard), shards=sieve_pool.L2XD_SHARDS["cut"], readback="cut", checkpoint=tmp_path / "checkpoints" / "s.json", job="s")
    sieve_pool.run_l2xd(args)
    recs = json.loads(args.checkpoint.read_text())["records"]
    twins = [r for r in recs if "tw" in r]
    assert twins and all(sieve_pool.twin_index(space, r["i"]) == r["tw"] for r in twins)
    assert sorted(ran) == sorted(r["i"] for r in recs if "tw" not in r)
