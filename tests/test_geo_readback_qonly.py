"""
The axis qonly of geo_readback2 / geo_readback3 (RemoteFox 28 Oct: a piece that is q alone is written as q or as
the next piece, never as nothing): the scribe writes it so and the reader takes it back, no power plant keeps an
empty word, the legacy path (qonly None, as B2 / C2 / A2 ran) is untouched, a text where no piece is q alone reads
bit for bit under both values, the job files and the floors of both waves.
"""

import json
import shlex
import pytest
import random
import lamac_queue
import numpy as np
from pathlib import Path
from box.wheel import readback
from box.plaintext import latin17
from box.score import search_result
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback2 as g2
from bruteforcers.geo_readback import geo_readback3 as g3

DATA = Path(__file__).resolve().parent.parent / "data"
BEFORE = machine_spaces.Batch("letter", "thread", "before", "none", "T34", "r1")
BEFORE_VERBOSE = machine_spaces.Batch("verbose", "thread", "before", "none", "T34", "r1")


@pytest.fixture(scope="module")
def world():
    return readback.World.build()


@pytest.fixture(scope="module")
def page():
    return readback.Page.of_f66r()


def q_alone_cells(wheel, batch):
    return [(s, o) for s in range(machine_spaces.NPOS) for o in range(machine_spaces.NPLACE) if machine_spaces.q_only(wheel.cut_piece(batch, 1, s, o))]


def test_the_wheel_cuts_q_alone_only_on_qokar_and_the_next_piece_is_o(world):
    wheel = machine_spaces.Wheel(world.real)
    cells = q_alone_cells(wheel, BEFORE)
    assert len(cells) == 17
    for sigma, offset in cells:
        assert wheel.written(BEFORE, 1, sigma, offset)[0] == ("q",)
        assert wheel.written(BEFORE, 1, sigma, offset, "q")[0] == ("q",)
        assert wheel.written(BEFORE, 1, sigma, offset, "piece")[0] == ("o",)
    assert not q_alone_cells(wheel, machine_spaces.Batch("letter", "thread", "after", "none", "T34", "r1"))


@pytest.mark.parametrize("qonly", g2.QONLY)
@pytest.mark.parametrize("batch", [BEFORE, BEFORE_VERBOSE, machine_spaces.Batch("letter", "ruler", "before", "one", "T4", "alt31"), machine_spaces.Batch("verbose", "beak", "before", "none", "T234", "r1", r1beak=332)])
def test_every_piece_written_under_qonly_is_a_core_of_its_cell(world, batch, qonly):
    wheel = machine_spaces.Wheel(world.real)
    for ring in sorted({batch.ring(0), batch.ring(1)}):
        cells = wheel.cells(batch, ring, search_result.TOL, qonly)
        for sigma in range(machine_spaces.NPOS):
            for offset in range(machine_spaces.NPLACE):
                piece, _ = wheel.written(batch, ring, sigma, offset, qonly)
                cell = sigma * machine_spaces.NPLACE + offset
                assert piece in {cells.cores[k] for k in cells.index[cell] if k < len(cells.cores)}


def first_change(old_log, new_log, qonly):
    """The first piece where the text under qonly parts from the legacy one: legacy's piece + q / + o (None: nowhere)."""
    from bruteforcers.geo_readback import geo_readback_qonly_probe as probe

    return probe.first_change(old_log, new_log, qonly)


def power_plants(shard):
    classes = g2.power_classes("2aq")
    for c in g2.power_slice("2aq", shard, g2.power_parts("2aq")):
        members = [b for b in machine_spaces.space_batches("2aq") if g2.power_class(b) == classes[c]]
        for r in range(g2.POWER_REPLICATES):
            rng = random.Random(f"{g2.SEED} power 2aq {c} {r}")
            batch = rng.choice(members)
            yield c, r, machine_spaces.Machine(batch, rng.choice(machine_spaces.space_members("2aq", batch.geometry))), rng


@pytest.mark.integration
def test_no_power_plant_of_a_part_keeps_an_empty_word_and_only_q_alone_changes(world, page):
    wheel = machine_spaces.Wheel(world.real)
    legacy_empty, changed = 0, {qonly: 0 for qonly in g2.QONLY}
    for c, r, machine, rng in power_plants(34):
        skip = 2000 + 9000 * (r + 1) + 37 * c
        verbose = machine.batch.unit == "verbose"
        plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, (1 if verbose else 8) * page.size, skip=skip)]
        kwargs = {} if verbose else {"lengths": [len(readback.Page.canonical(word)) for word in page.words]}
        log: list = []
        legacy = machine_spaces.write(page, wheel, machine, plain, pieces_log=log, anchor=True, **kwargs)
        legacy_empty += sum(1 for word in legacy if not word)
        for qonly in g2.QONLY:
            new_log: list = []
            written = machine_spaces.write(page, wheel, machine, plain, pieces_log=new_log, anchor=True, qonly=qonly, **kwargs)
            assert all(written)
            changed[qonly] += first_change(log, new_log, qonly) is not None
            state = rng.getstate()
            text, _ = g2.plant(page, world, machine, rng, skip=skip, anchor=True, qonly=qonly)
            rng.setstate(state)
            assert all(readback.Page.canonical(word) for word in text.words)
        wheel._written.clear()
    assert legacy_empty > 0 and changed["q"] == changed["piece"] > 0


def test_the_legacy_writer_left_empty_words_where_both_values_write_q_or_o(world, page, monkeypatch):
    wheel = machine_spaces.Wheel(world.real)
    plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, page.size)]
    for member in machine_spaces.space_members("2aq", "T34"):
        machine = machine_spaces.Machine(BEFORE_VERBOSE, member)
        logs = {qonly: [] for qonly in (None, *g2.QONLY)}
        texts = {qonly: machine_spaces.write(page, wheel, machine, plain, pieces_log=logs[qonly], anchor=True, qonly=qonly) for qonly in logs}
        empty = [t for t, word in enumerate(texts[None]) if not word]
        if empty:
            break
    assert empty and all(texts["q"][t] == ("q",) and texts["piece"][t] == ("o",) for t in empty)
    assert all(first_change(logs[None], logs[qonly], qonly) is not None for qonly in g2.QONLY)
    monkeypatch.setattr(g2, "write", lambda *args, **kwargs: [()] * page.size)
    with pytest.raises(ValueError, match="empty words under qonly q"):
        g2.plant(page, world, machine, random.Random(1), anchor=True, qonly="q")
    g2.plant(page, world, machine, random.Random(1), anchor=True)


@pytest.mark.parametrize("name", ["plantA1", "plantA3"])
def test_a_text_where_no_piece_is_q_alone_reads_bit_for_bit_under_both_values(world, page, name):
    machine = g2.PLANTS["2a"][name]
    assert machine.batch.piece != "before"
    real = machine_spaces.Wheel(world.real)
    dealt = g2.DealtWheels(real)
    members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:12]
    timm = page.with_lines(readback.timm_lines(page, random.Random(g2.SEED + g2.TIMMS["timm4"])))
    for wheel in [real, dealt.draw(machine.batch, 1), dealt.draw(machine.batch, 2)]:
        legacy = g2.Reader(world, anchor=True).run(page, wheel, machine.batch, members)
        for qonly in g2.QONLY:
            got = g2.Reader(world, anchor=True, qonly=qonly).run(page, wheel, machine.batch, members)
            assert got[0].tobytes() == legacy[0].tobytes() and got[1].tobytes() == legacy[1].tobytes()
        a = g2.Reader(world, anchor=True).run(timm, wheel, machine.batch, members)[0]
        b = g2.Reader(world, anchor=True, qonly="piece").run(timm, wheel, machine.batch, members)[0]
        assert a.tobytes() == b.tobytes()


@pytest.mark.parametrize("qonly", g2.QONLY)
def test_the_reader_of_each_value_reads_its_own_plant_better_than_the_legacy_reader(world, page, qonly):
    real = machine_spaces.Wheel(world.real)
    machine = machine_spaces.Machine(BEFORE_VERBOSE, machine_spaces.Member("line", "place", "next", 1, 0))
    text, truth = g2.plant(page, world, machine, random.Random(5), anchor=True, qonly=qonly)
    words = [readback.Page.canonical(word) for word in text.words]
    assert any(word[-1:] == ("q" if qonly == "q" else "o",) for word in words)
    own = g2.Reader(world, anchor=True, qonly=qonly)
    legacy = g2.Reader(world, anchor=True)
    assert own.run(text, real, machine.batch, [machine.member])[0][0] > legacy.run(text, real, machine.batch, [machine.member])[0][0]
    assert latin17.letters_back(g2.decode(text, own, real, machine), truth.plain) >= latin17.letters_back(g2.decode(text, legacy, real, machine), truth.plain)


def test_a_q_inside_a_letter_unit_word_is_the_jump_or_a_piece_that_is_q_alone_under_q(world, page):
    real = machine_spaces.Wheel(world.real)
    machine = machine_spaces.Machine(BEFORE, machine_spaces.Member("line", "place", "next", 1, 0))
    reader = g2.Reader(world, anchor=True, qonly="q")
    spans = reader.word_spans(frozenset({("o", "q", "d")}), real.cells(BEFORE, 1, search_result.TOL, "q"), "letter")
    ends = {(a, b) for a, found in spans.starts.items() for b, _ in found}
    assert (1, 2) in ends and not any(a < 2 < b for a, b in ends)
    legacy = g2.Reader(world, anchor=True).word_spans(frozenset({("o", "q", "d")}), real.cells(BEFORE, 1, search_result.TOL), "letter")
    assert not any(a <= 1 < b for a, found in legacy.starts.items() for b, _ in found)
    plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size)]
    lengths = [len(readback.Page.canonical(word)) for word in page.words]
    log: list = []
    machine_spaces.write(page, real, machine, plain, lengths=lengths, pieces_log=log, anchor=True)
    written = machine_spaces.write(page, real, machine, plain, lengths=lengths, anchor=True, qonly="q")
    text = page.with_lines(readback.laid_out(written, page))
    assert any(not piece for cut in log for piece in cut)
    assert reader.run(text, real, BEFORE, [machine.member])[0][0] > g2.Reader(world, anchor=True).run(text, real, BEFORE, [machine.member])[0][0]


@pytest.mark.parametrize("qonly", g2.QONLY)
def test_wave_2_batches_write_under_qonly_bit_for_bit_on_the_wheel_of_wave_3(world, page, qonly):
    old, new = machine_spaces.Wheel(world.real), g3.Wheel3(world.real)
    plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size)]
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    machine = machine_spaces.Machine(BEFORE, machine_spaces.Member("line", "place", "next", 1, 0))
    assert machine_spaces.write(page, old, machine, plain, lengths=lengths, anchor=True, qonly=qonly) == g3.write(page, new, machine, plain, lengths=lengths, anchor=True, qonly=qonly)
    members = list(machine_spaces.space_members("2aq", "T34"))[:6]
    a = g2.Reader(world, anchor=True, qonly=qonly).run(page, old, BEFORE, members)[0]
    b = g3.Reader3(world, anchor=True, qonly=qonly).run(page, new, BEFORE, members)[0]
    assert a.tobytes() == b.tobytes()
    batch = g3.with_step(BEFORE, "icount", "i", "state", 1, 0)
    cells = new.cells(batch, 1, search_result.TOL, qonly)
    for sigma, offset in q_alone_cells(old, BEFORE):
        piece, _ = new.written(batch, 1, sigma, offset, qonly)
        assert piece == ("q",) if qonly == "q" else piece == ("o",)
        assert piece in {cells.cores[k] for k in cells.index[sigma * machine_spaces.NPLACE + offset] if k < len(cells.cores)}


def test_the_registrations_hold_his_words_of_28_october():
    words = "„mno, nevím. buď opíše q, nebo opíše kus“"
    from bruteforcers.geo_readback import geo_readback2_floor as f2
    from bruteforcers.geo_readback import geo_readback3_floor as f3

    assert words in g2.CHANGES and words in g3.CHANGES
    assert f2.QONLY_CHANGES in f2.RULE.changes and f3.QONLY_CHANGES in f3.RULE.changes
    assert g2.RULE.changes == g2.CHANGES


@pytest.mark.parametrize("wave, path, prefix, shards", [
    (2, g2.POWER_QONLY_JOBS, "geo_readback2d_2aq_power_", lambda: g2.power_parts("2aq")),
    (3, g3.POWER_QONLY_JOBS, "geo_readback3c_3aq_power_", lambda: g3.power_parts()),
])
def test_the_job_files_of_qonly_run_both_values_under_new_names(tmp_path, monkeypatch, wave, path, prefix, shards):
    lines = (DATA / path).read_text().splitlines()
    n = shards()
    assert len(lines) == 2 * n
    names = [lamac_queue.job_name(shlex.split(line)) for line in lines]
    assert names == [f"{prefix}{tag}_{k:02d}" for tag in ("qq", "qp") for k in range(n)]
    assert all(lamac_queue.SCRIPTS[shlex.split(line)[0]] == f"bruteforcers/geo_readback/geo_readback{wave}.py" for line in lines)
    assert all(f"--qonly {'q' if '_qq_' in name else 'piece'} " in line and f"--shards {n} " in line for line, name in zip(lines, names))
    monkeypatch.chdir(tmp_path)
    (g2.jobs4 if wave == 2 else g3.jobs2)(None)
    assert (tmp_path / path).read_text().splitlines() == lines


def power_record(tmp_path, name, space, registration, qonly=None):
    from box import sources

    record = {"mode": "power", "space": space, "registration": registration, "sources": sources.fingerprint(), "finished": True, "plants": [{"class": 0, "machine": 0}]}
    (tmp_path / name).write_text(json.dumps(record | ({} if qonly is None else {"qonly": qonly})))
    return str(tmp_path / name)


def test_the_floor_of_wave_2_reads_the_power_under_qonly_as_a_phase_of_its_own(tmp_path):
    from bruteforcers.geo_readback import geo_readback2_floor as floor
    from box import sources

    run = tmp_path / "run.json"
    run.write_text(json.dumps({"space": "2aq", "text": "manuscript", "shard": 0, "shards": 1, "registration": "c2", "sources": sources.fingerprint(), "finished": True, "searches": {"real": {}}}))
    files = [power_record(tmp_path, "a2.json", "2aq", "c2"), power_record(tmp_path, "qq.json", "2aq", "new", "q"), power_record(tmp_path, "qp.json", "2aq", "new", "piece"), str(run)]
    searches, power_records, _, _ = floor.index_files(files)
    assert ("2aq", "manuscript") in searches
    assert len(power_records["2aq"]) == len(power_records[("2aq", "q")]) == len(power_records[("2aq", "piece")]) == 1
    with pytest.raises(ValueError, match="phase A3 checkpoints of 2 registrations"):
        floor.index_files([power_record(tmp_path, "x.json", "2aq", "new", "q"), power_record(tmp_path, "y.json", "2aq", "other", "piece")])


def test_the_floor_of_wave_3_takes_the_power_under_its_own_registration_split_by_qonly(tmp_path):
    from bruteforcers.geo_readback import geo_readback3_floor as floor
    from box import sources

    run = tmp_path / "run.json"
    run.write_text(json.dumps({"space": "3aq", "mode": "run", "text": "manuscript", "shard": 0, "shards": 1, "registration": "runs", "sources": sources.fingerprint(), "finished": True, "searches": {"real": {}}}))
    searches, plants = floor.index_files([str(run), power_record(tmp_path, "old.json", "3aq", "runs"), power_record(tmp_path, "qq.json", "3aq", "new", "q"), power_record(tmp_path, "qp.json", "3aq", "new", "piece")])
    assert "manuscript" in searches and set(plants) == {None, "q", "piece"}
    with pytest.raises(ValueError, match="power under qonly checkpoints of 2 registrations"):
        floor.index_files([power_record(tmp_path, "a.json", "3aq", "runs"), power_record(tmp_path, "b.json", "3aq", "new", "q"), power_record(tmp_path, "c.json", "3aq", "third", "piece")])
