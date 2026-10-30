import json
import random
import hashlib
from pathlib import Path

import pytest

import lamac_queue
import native_sieve
import sieve_pool
import sieve_axes as sx
import sieve_grammar as sg

DATA = Path(sieve_pool.__file__).parent.parent / "data"
# The pieces of 15 programs of l2 and l3 (moves and edits) written by the code before the span axis (HEAD 342a601e).
OLD_PIECES = "d31ef228de525823fa88c7aae061116550f3beedc6697e155b7d002648608307"


@pytest.fixture(autouse=True)
def in_data(monkeypatch):
    monkeypatch.chdir(DATA)


def test_the_old_programs_write_bit_for_bit_as_before():
    w = sg.wheel()
    progs = [sx.program_at(i, (2,)) for i in range(0, 192, 17)] + [sx.program_at(i, (3,)) for i in range(0, sx.program_count(3), 4001)]
    h = hashlib.sha256()
    for p in progs:
        for cls in (sx.Device,) if p.vout[1] == "arc" else (sg.Device, sx.Device):
            d = cls(w, p)
            h.update(repr((str(p), [list(ps) for ps in d.cells], sorted(d.places.items()))).encode())
            for ps in d.cells:
                for pos in ps:
                    for turn in range(17):
                        if cls is sg.Device:
                            h.update(repr(d.piece(pos, turn)).encode())
                        else:
                            for q in (None, 0, 1, 2, 3):
                                h.update(repr(d.piece(pos, turn, q)).encode())
    assert h.hexdigest() == OLD_PIECES


def test_span_modes_parse_and_stay_out_of_the_old_grammar():
    assert len(sg.SPAN_MODES) == 15 == len(set(sg.SPAN_MODES))
    assert sg.span_of("fw2run") == ("fw", 2, "run") and sg.span_of("bwx") == ("bw", None, "stop") and sg.span_of("fw1") == ("fw", 1, "stop")
    assert all(sg.span_of(m) is None for m in sx.OUT_MODES)
    assert not set(sg.SPAN_MODES) & set(sx.OUT_MODES)
    with pytest.raises(ValueError):
        sg.Device(sg.wheel(), sg.Program((1, "item"), (), (1, "fw2run")))


def test_the_stream_takes_from_the_unit_entered():
    w = sg.wheel()
    s = sg.unit_stream(w, 1)
    i = next(i for i, (t, _, _) in enumerate(w.rings[1]) if sg.units_of(t) == ("o", "k", "e", "e", "s"))
    k = s.at[i, 1]
    assert s.take(k, "fw1") == ("k",)
    assert s.take(k, "fw2stop") == s.take(k, "fw2run") == s.take(k, "fw2fit") == ("k", "e")
    assert s.take(k, "fwx") == ("k", "e", "e", "s")
    assert s.take(k, "bw2run") == ("o", "k") and s.take(k, "bwx") == ("o", "k")
    assert s.take(k, "bw3stop") == ("o", "k") and s.take(k, "bw3fit") is None
    nxt = sg.units_of(w.rings[1][i + 1][0])
    last = s.at[i, 4]
    assert s.take(last, "fw3stop") == ("s",) and s.take(last, "fw3fit") is None
    assert s.take(last, "fw3run") == ("s", *(nxt + sg.units_of(w.rings[1][i + 2][0]))[:2])
    assert s.take(s.at[0, 0], "bw2run") == (s.units[-1], s.units[0])


def test_a_unit_input_with_a_span_has_a_position_per_unit_and_its_cell_writes_its_unit():
    w = sg.wheel()
    d = sx.Device(w, sg.Program((1, "unit"), (), (1, "fw1")))
    old = sx.Device(w, sg.Program((1, "unit"), (), (1, "spoke")))
    assert len(d.cells) == len(old.cells) == 20
    assert sum(map(len, d.cells)) == sum(len(sg.units_of(t)) for t, _, _ in w.rings[1])
    for c, ps in enumerate(d.cells):
        unit = sg.units_of(w.rings[1][ps[0][1]][0])[ps[0][2]]
        assert all(d.piece(p, t) == (unit,) for p in ps for t in (0, 5, 16))
        assert {(p[0], p[1]) for p in ps} == set(old.cells[c])
    assert sx.rule_blind(d, sx.Core(d.program, "word", 1, "any"))


def test_the_output_on_another_ring_crosses_the_cut_with_the_turn():
    d = sx.Device(sg.wheel(), sg.Program((1, "unit"), (), (3, "fw1")))
    pos = d.cells[0][0]
    assert len({d.piece(pos, t) for t in range(17)}) > 1


def test_the_span_spaces_follow_l2xd_and_parse_back():
    l2xd, same, other = (sieve_pool.space_of(n) for n in ("l2xd", "l2u", "l2uo"))
    assert l2xd.base == 0 and same.base == l2xd.size and other.base == same.base + same.size
    assert same.programs == 60 and other.programs == 180
    assert (same.rules, same.autos) == (l2xd.rules, l2xd.autos)
    for space, side in ((same, "same"), (other, "other")):
        for index in random.Random(3).sample(range(space.size), 20):
            core = space.core_at(index)
            assert (core.program.vin[0] == core.program.vout[0]) == (side == "same") and core.program.vin[1] == "unit"
            assert sx.parse_core(str(core)) == core
            assert sieve_pool.twin_index(space, index) is None


def test_records_of_a_span_space_never_mix_with_l2xd(tmp_path):
    rec = {"i": 5, "core": "x", "mv": 3, "f1": ["F1w"]}
    span = {**rec, "i": sieve_pool.space_of("l2u").base + 5, "sp": "l2u"}
    path = tmp_path / "lamac_sieve_pool_x_run.txt"
    path.write_text("".join(f"RESULT {json.dumps(r)}\n" for r in (rec, span)))
    assert [r["i"] for r in sieve_pool.load_records([str(path)], measure=3)] == [5]
    assert [r["i"] for r in sieve_pool.load_records([str(path)], measure=3, space="l2u")] == [span["i"]]


def test_a_class_record_of_a_span_space_expands_to_its_own_indices():
    space = sieve_pool.space_of("l2u")
    prog, auto = 3, 7
    rec = {"cls": [prog, auto], "a": 0, "si": space.base, "v": [{"mv": 3, "f1": ["F1w"]}], "m": [0, 0], "sec": 2.0, "rb_sec": 0.0, "sp": "l2u"}
    out = list(sieve_pool.expand(rec))
    assert [r["i"] for r in out] == [space.base + space.index_of(prog, rule, auto) for rule in (0, 1)]
    assert all(r["sp"] == "l2u" and r["core"] == str(space.core_at(r["i"] - space.base)) for r in out)


def test_span_jobs_run_measure_3_only_and_are_named_by_the_space(monkeypatch):
    monkeypatch.setattr(sieve_pool, "blind_classes", lambda *_: [(2, 3, True), (4, 5, False)])
    monkeypatch.setattr(sieve_pool, "PER_JOB_M3", {k: (400, 4) for k in sieve_pool.PER_JOB_M3})
    with pytest.raises(SystemExit):
        sieve_pool.l2xd_jobs("cut", [], measure=2, space_name="l2u")
    lines = sieve_pool.l2xd_jobs("cut", [], measure=3, space_name="l2u")
    names = [lamac_queue.job_name(x.split()) for x in lines]
    assert len(set(names)) == len(names) and all(n.startswith("sieve_pool_l2u3_cut_") for n in names)
    assert all(x.startswith("sieve_pool: run --space l2u --measure 3 --readback cut") for x in lines)
    shards = {int(s) for x in lines if "--l2x-shards" in x for s in x.split("--l2x-shards ")[1].split()[0].split(",")}
    assert shards == set(range(sieve_pool.shards_of("l2u", "cut")))
    assert any("--units 4.5.0.181" in x for x in lines)


def test_a_span_run_refuses_measure_2():
    import argparse

    args = argparse.Namespace(measure=2, space="l2u", kept="M1", l2x_shards="0", shards=10, units=None, job=None, checkpoint=None, readback="cut", alphabet="fold", key="drawn")
    with pytest.raises(SystemExit):
        sieve_pool.run_l2xd(args)


def test_the_span_plants_are_spans_with_a_spoke_twin_of_as_many_cells():
    variants = sieve_pool.check_variants(span=True)
    assert len(variants) == 40 and all(i >= sieve_pool.SPAN_BASE for i, _ in variants)
    for core, _, _ in sieve_pool.span_plants():
        assert sg.span_of(core.program.vout[1]) is not None
        assert len(sieve_pool.device_of(sieve_pool.spoke_twin(core).program).cells) == len(sieve_pool.device_of(core.program).cells)
    assert sieve_pool.plant_at(sieve_pool.SPAN_BASE)[0] == sieve_pool.span_plants()[0][0] and sieve_pool.plant_at(0) == sieve_pool.plants()[0]


@pytest.mark.skipif(native_sieve.LIB is None, reason=native_sieve.BACKEND)
def test_a_span_text_and_its_readback_are_the_pythons(monkeypatch):
    for core in (sx.Core(sg.Program((1, "unit"), (), (1, "fw2run")), "word", 1, "any"), sx.Core(sg.Program((1, "unit"), (), (3, "bw2stop")), "letter", 3, "one", "hands", "word", "both")):
        device = sieve_pool.device_of(core.program)
        got = []
        for active in (False, True):
            monkeypatch.setattr(native_sieve, "ACTIVE", active)
            r = random.Random(9)
            text = sx.generate(device, core, sx.SCRIBES[11], "latin", 0.32, r, "2")
            got.append((text, r.getstate(), sx.readback(device, core, "latin", 4, pages=4, measure=3)))
        assert native_sieve.same(got[0][0], got[1][0]) and got[0][1] == got[1][1] and got[0][2] == got[1][2], str(core)
