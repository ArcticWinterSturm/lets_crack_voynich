"""
The axis input of geo_readback2 / geo_readback3 (TODO T120): input 2 reads and writes bit for bit as before the axis
(43eefa1e); input 4 enters the letter on ring 4's alphabet (17 signs on 30 items, homophones), its line runs through
an item of the letter's sign, static batches are out, writer and reader agree, its plants are found and read back,
the floors keep the two inputs apart, and the job files run under names of their own.
"""

import sys
import json
import shlex
import random
import argparse
import subprocess
import dataclasses
import importlib.util
import pytest
import numpy as np
import lamac_queue
from box.plaintext import latin17
from box.score import search_result
from box.wheel import readback
import geo_readback2 as g2
from box.wheel import machine_spaces
import geo_readback3 as g3
from pathlib import Path

BEFORE = "43eefa1e"
REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data"


@pytest.fixture(scope="module")
def world():
    return readback.World.build()


@pytest.fixture(scope="module")
def page():
    return readback.Page.of_f66r()


def import_at(commit: str, name: str, tmp: Path):
    source = subprocess.run(["git", "show", f"{commit}:scripts/{name}.py"], cwd=REPO, capture_output=True, text=True, check=True).stdout
    path = tmp / f"{name}_before.py"
    path.write_text(source)
    spec = importlib.util.spec_from_file_location(f"{name}_before", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def before(tmp_path_factory, geo_readback_before_1b):
    """geo_readback2 and geo_readback3 at 43eefa1e (before the axis), the old wave 3 on the old wave 2."""
    tmp = tmp_path_factory.mktemp("before")
    current_gr = sys.modules["geo_readback"]
    sys.modules["geo_readback"] = geo_readback_before_1b
    try:
        old2 = import_at(BEFORE, "geo_readback2", tmp)
        current = sys.modules["geo_readback2"]
        sys.modules["geo_readback2"] = old2
        try:
            old3 = import_at(BEFORE, "geo_readback3", tmp)
        finally:
            sys.modules["geo_readback2"] = current
    finally:
        sys.modules["geo_readback"] = current_gr
    yield old2, old3
    del sys.modules["geo_readback2_before"], sys.modules["geo_readback3_before"]


@pytest.fixture
def entered():
    g3.enter("3aq4")
    yield
    g3.enter("3aq")


def test_the_spaces_of_input_2_are_the_spaces_before_the_axis(before):
    old2, old3 = before
    for space in ("2a", "2b", "2aq"):
        assert [b.describe() for b in machine_spaces.space_batches(space)] == [b.describe() for b in old2.space_batches(space)]
        assert g2.space_size(space) == old2.space_size(space) and g2.power_classes(space) == old2.power_classes(space)
        assert g2.parts_for(space, "manuscript") == old2.parts_for(space, "manuscript")
    assert [b.describe() for b in g3.space_batches()] == [b.describe() for b in old3.space_batches()]
    assert g3.power_classes() == old3.power_classes() and g3.parts_for("manuscript") == old3.parts_for("manuscript")
    assert old2.CHANGES in g2.CHANGES and old3.CHANGES in g3.CHANGES


@pytest.mark.parametrize("name, qonly", [("plantA1", None), ("plantA3", "q")])
def test_input_2_writes_and_reads_bit_for_bit_as_before_the_axis(world, page, before, name, qonly):
    old2, _ = before
    machine, old_machine = g2.PLANTS["2a"][name], old2.PLANTS["2a"][name]
    text, _ = g2.make_text(name, "2aq", page, world)
    assert text.words == old2.make_text(name, "2aq", page, world)[0].words
    members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:2]
    a = old2.Reader(world, anchor=True, qonly=qonly).run(text, old2.Wheel(world.real), old_machine.batch, members)
    b = g2.Reader(world, anchor=True, qonly=qonly).run(text, machine_spaces.Wheel(world.real), machine.batch, members)
    assert a[0].tobytes() == b[0].tobytes() and a[1].tobytes() == b[1].tobytes()
    plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size)]
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    assert old2.write(page, old2.Wheel(world.real), old_machine, plain, lengths=lengths, anchor=True, qonly="piece") == machine_spaces.write(page, machine_spaces.Wheel(world.real), machine, plain, lengths=lengths, anchor=True, qonly="piece")


def test_wave_3_of_input_2_reads_bit_for_bit_as_before_the_axis(world, page, before):
    _, old3 = before
    old_text, _ = old3.make_text("plantC3", page, world)
    assert g3.make_text("plantC3", page, world)[0].words == old_text.words
    members = list(g3.space_members(g3.PLANTS["plantC3"].batch.geometry))[:2]
    a = old3.Reader3(world, anchor=True).run(old_text, old3.Wheel3(world.real), old3.PLANTS["plantC3"].batch, members)
    b = g3.Reader3(world, anchor=True).run(old_text, g3.Wheel3(world.real), g3.PLANTS["plantC3"].batch, members)
    assert a[0].tobytes() == b[0].tobytes()


@pytest.mark.integration
def test_a_power_plant_of_input_2_writes_the_record_of_before_the_axis_but_for_the_registration(before, tmp_path):
    old2, _ = before
    records = []
    for module, name in ((old2, "old.json"), (g2, "new.json")):
        args = argparse.Namespace(space="2aq", qonly="q", shard=1, shards=module.power_parts("2aq"), limit=1, tol=search_result.TOL, checkpoint=str(tmp_path / name), job=None, readings="legacy")
        module.power(args)
        records.append(json.loads((tmp_path / name).read_text()))
    old, new = records
    assert old["registration"] != new["registration"] and new.pop("readings") == "legacy"
    for record in records:
        del record["registration"]
        for plant in record["plants"]:
            del plant["seconds"]
    assert old == new


def test_ring_4s_alphabet_is_17_signs_on_30_items_in_the_order_from_the_rows_zero(world):
    alphabet = machine_spaces.ring4_alphabet(world.real)
    assert [sign for sign, _ in alphabet] == ["l", "r", "m", "aiin", "d", "@170;", "e", "f", "s", "y", "k", "x", "@171;", "ar", "o", "t", "v"]
    assert sum(len(items) for _, items in alphabet) == 30
    assert {sign: len(items) for sign, items in alphabet if len(items) > 1} == {"l": 5, "r": 3, "s": 3, "y": 3, "d": 2, "x": 2, "o": 2}
    dealt = readback.null_draw("wheel", None, world.real, 1)[1]
    assert sorted(sign for sign, _ in machine_spaces.ring4_alphabet(dealt)) == sorted(sign for sign, _ in alphabet)


@pytest.mark.parametrize("geometry", ["T34", "T4", "T234"])
def test_the_line_of_input_4_runs_through_an_item_of_the_letters_sign(world, geometry):
    wheel = machine_spaces.Wheel(world.real)
    alphabet = machine_spaces.ring4_alphabet(world.real)
    batch = machine_spaces.Batch("letter", "thread", "whole", "none", geometry, "r1", input=4)
    on_ring4, _ = wheel.angles(batch.geo, "thread", 4, batch.r1beak, 4)
    place = (np.arange(machine_spaces.NPOS)[:, None] + np.arange(machine_spaces.NPLACE)[None, :]) % machine_spaces.NPLACE
    for (sigma, offset), angle in np.ndenumerate(on_ring4[0]):
        sign, items = alphabet[place[sigma, offset]]
        assert any(abs(float(angle) - item.middle) < 1e-6 for item in items), (sigma, offset, sign)
    states = {tuple(np.round(on_ring4[0][place == j], 6)) for j in range(machine_spaces.NPLACE)}
    assert any(len(set(s)) > 1 for s in states) == batch.geo.moves(4)


def test_a_static_batch_writes_one_piece_a_letter_whatever_the_state(world):
    wheel = machine_spaces.real_wheel()
    place = (np.arange(machine_spaces.NPOS)[:, None] + np.arange(machine_spaces.NPLACE)[None, :]) % machine_spaces.NPLACE
    seen = set()
    for batch in machine_spaces.all_batches("2a"):
        entered4 = dataclasses.replace(batch, input=4)
        key = (batch.geometry, batch.shape, batch.output, batch.r1beak)
        if key in seen:
            continue
        seen.add(key)
        moves = False
        for ring in {batch.ring(0), batch.ring(1)}:
            psi = wheel.angles(entered4.geo, entered4.shape, ring, entered4.r1beak, 4)[0][0]
            moves |= any(len(set(np.round(psi[place == j], 6))) > 1 for j in range(machine_spaces.NPLACE))
        assert machine_spaces.static(entered4) == (not moves), entered4.describe()
    assert all(not machine_spaces.static(b) and b.input == 4 for b in machine_spaces.space_batches("2aq4"))


@pytest.mark.parametrize("name", ["plantA1", "plantA2", "plantA3"])
def test_every_piece_input_4_writes_is_a_core_of_its_cell(world, name):
    batch = g2.PLANTS["2a4"][name].batch
    wheel = machine_spaces.Wheel(world.real)
    rng = random.Random(4)
    for ring in sorted({batch.ring(0), batch.ring(1)}):
        cells = wheel.cells(batch, ring, search_result.TOL)
        for _ in range(200):
            sigma, offset = rng.randrange(machine_spaces.NPOS), rng.randrange(machine_spaces.NPLACE)
            piece, _ = wheel.written(batch, ring, sigma, offset)
            assert piece in {cells.cores[k] for k in cells.index[sigma * machine_spaces.NPLACE + offset] if k < len(cells.cores)}


def test_the_glyph_in_front_of_input_4_is_the_rows(world):
    wheel = machine_spaces.Wheel(world.real)
    batch = machine_spaces.Batch("verbose", "thread", "whole", "none", "T34", "r1", input=4)
    _, fronts = wheel.angles(batch.geo, "thread", 1, 308, 4)
    for sigma, offset in [(0, 0), (5, 3), (40, 16)]:
        glyph = wheel.front_glyph(4, float(fronts[0][sigma, offset]))
        row = next((item for item in world.real.row if readback.within(np.array(float(fronts[0][sigma, offset])), item.start, item.end)), None)
        assert glyph == (row.key if row is not None and row.key in readback.WRITABLE else None)
        piece, _ = wheel.written(batch, 1, sigma, offset)
        assert piece[: 1 if glyph else 0] == ((glyph,) if glyph else ())


def test_the_block_setting_of_input_4_starts_the_alphabet_at_the_blocks_second_sign(world, page):
    origin = machine_spaces.block_origin4(page, world.real)
    signs = [sign for sign, _ in machine_spaces.ring4_alphabet(world.real)]
    for rows in page.blocks:
        sign = page.row_sign[rows[1]]
        texted = [r for r in rows if r in page.line_row]
        if sign in signs:
            assert origin[page.line_start[page.line_row.index(texted[0])]] == signs.index(sign)
    batch = g2.PLANTS["2a4"]["plantA2"].batch
    _, _, got = machine_spaces.events(page, world.real, batch, g2.PLANTS["2a4"]["plantA2"].member)
    assert np.array_equal(got, origin)


@pytest.mark.parametrize("name", ["plantA1", "plantA3"])
def test_a_plant_of_input_4_is_found_among_its_keys_read_back_and_told_from_input_2(world, page, name):
    machine = g2.PLANTS["2a4"][name]
    text, truth = g2.make_text(name, "2aq4", page, world)
    reader = g2.Reader(world, anchor=True)
    wheel = machine_spaces.Wheel(world.real)
    members = list(machine_spaces.space_members("2aq4", machine.batch.geometry))
    members = [m for m in members if m.origin in (0, machine.member.origin)]
    total, read = reader.run(text, wheel, machine.batch, members)
    k = members.index(machine.member)
    assert total[k] >= total.max() - 20 and read[k].mean() > 0.8
    assert latin17.letters_back(g2.decode(text, reader, wheel, machine), truth.plain) > 0.3
    twin, _ = reader.run(text, wheel, dataclasses.replace(machine.batch, input=2), [machine.member])
    assert twin[0] < total[k] - g2.MARGIN


def test_the_space_of_input_4_is_2as_batches_on_ring_4_through_the_q_sieve():
    entered4 = {dataclasses.replace(b, input=4) for b in machine_spaces.space_batches("2a")}
    assert set(machine_spaces.space_batches("2a4")) == {b for b in entered4 if not machine_spaces.static(b)}
    assert set(machine_spaces.space_batches("2aq4")) == {b for b in machine_spaces.space_batches("2a4") if machine_spaces.writes_q(b)}
    assert all(m.batch in set(machine_spaces.space_batches("2aq4")) for m in g2.PLANTS["2a4"].values())
    assert g2.texts_of("2aq4") == g2.texts_of("2aq")


def test_wave_3_on_input_4_is_2aq4s_blocks_and_enter_restores_3aq(entered):
    assert g3.SPACE == "3aq4" and all(b.input == 4 for b in g3.space_batches())
    assert {g2.block_key(g3.drawn(b)) for b in g3.space_batches()} <= {g2.block_key(b) for b in machine_spaces.space_batches("2aq4")}
    assert all(m.batch in set(g3.space_batches()) for m in g3.PLANTS.values())
    g3.enter("3aq")
    assert len(g3.space_batches()) == 2752 and all(b.input == 2 for b in g3.space_batches())
    with pytest.raises(ValueError, match="space"):
        g3.enter("3aq5")


def test_a_count_plant_of_input_4_reads_back(world, page, entered):
    machine = g3.PLANTS["plantC4"]
    text, truth = g3.make_text("plantC4", page, world)
    reader = g3.Reader3(world, anchor=True)
    wheel = g3.Wheel3(world.real)
    assert latin17.letters_back(g3.decode(text, reader, wheel, machine), truth.plain) > 0.2
    assert g3.counterparts(machine.batch) and all(b.input == 4 for b in g3.counterparts(machine.batch))


def test_the_floors_keep_the_inputs_apart(tmp_path):
    import geo_readback2_floor as floor2
    import geo_readback3_floor as floor3
    from box import sources

    def record(name, space, mode="run"):
        path = tmp_path / name
        body = {"mode": mode, "plants": [{"class": 0, "machine": 0}]} if mode == "power" else {"text": "timm", "shard": 0, "shards": 1, "searches": {"real": {}}}
        path.write_text(json.dumps({"space": space, "registration": "x", "sources": sources.fingerprint(), "finished": True} | body))
        return str(path)

    with pytest.raises(ValueError, match="not of the verdict 2aq4"):
        floor2.index_files([record("a.json", "2aq4"), record("b.json", "2aq")], "2aq4")
    with pytest.raises(ValueError, match="not of the verdict 2aq"):
        floor2.index_files([record("c.json", "2aq4", "power")], "2aq")
    searches, power, _, _ = floor2.index_files([record("d.json", "2aq4"), record("e.json", "2aq4", "power")], "2aq4")
    assert ("2aq4", "timm") in searches and len(power["2aq4"]) == 1
    with pytest.raises(ValueError, match="not 3aq"):
        floor3.index_files([record("f.json", "3aq4")])
    assert "taky má abecedu" in floor2.RULE.changes and "taky má abecedu" in floor3.RULE.changes


@pytest.mark.parametrize("wave, files, prefix, script", [
    (2, g2.INPUT4_JOBS, "geo_readback2e_2aq_", "geo_readback2.py"),
    (3, g3.INPUT4_JOBS, "geo_readback3d_3aq_", "geo_readback3.py"),
])
def test_the_job_files_of_input_4_run_under_names_of_their_own(tmp_path, monkeypatch, wave, files, prefix, script):
    names = []
    for kind, path in files.items():
        lines = (DATA / path).read_text().splitlines()
        for line in lines:
            job = shlex.split(line)
            assert lamac_queue.SCRIPTS[job[0]] == script and job[job.index("--space") + 1] == ("2aq4" if wave == 2 else "3aq4")
            names.append(lamac_queue.job_name(job))
            assert names[-1].startswith(prefix) and names[-1] == job[job.index("--job") + 1]
        if kind == "power":
            assert {job.split("--qonly ")[1].split()[0] for job in lines} == set(g2.QONLY)
    assert len(names) == len(set(names))
    monkeypatch.chdir(tmp_path)
    (g2.jobs5 if wave == 2 else g3.jobs3)(None)
    g3.enter("3aq")
    assert all((tmp_path / path).read_text() == (DATA / path).read_text() for path in files.values())
