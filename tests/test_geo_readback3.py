"""
geo_readback3: the scribe makes the count from the wheel's piece (never adds it), the writer and the reader agree
(every piece written is a core of its cell, the turn read off the text is the turn written), wave 2's machines
read and write bit for bit as in geo_readback2, a plant is found and read back, and the job lines run geo_readback3.
"""

import shlex
import pytest
import random
import lamac_queue
import numpy as np
from pathlib import Path
from box.sources import f66r
from box.wheel import readback
from box.plaintext import latin17
from box.score import search_result
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback2 as g2
from bruteforcers.geo_readback import geo_readback3 as g3


@pytest.fixture(scope="module")
def world():
    return readback.World.build()


@pytest.fixture(scope="module")
def page():
    return readback.Page.of_f66r()


def unit(*readings: tuple[str, ...]) -> readback.Unit3:
    return readback.Unit3(tuple(readings), 0.0, 1.0)


def test_the_scribe_writes_the_a_family_and_the_free_e_with_k():
    daiin = (unit(("d",)), unit(("aiin",)))
    assert [readback.readings_of(g3.produce(daiin, "i", k))[0] for k in g3.COUNTS] == [("d", "ain"), ("d", "aiin"), ("d", "aiiin")]
    assert readback.readings_of(g3.produce((unit(("aiir",)),), "i", 3))[0] == ("aiiir",)
    assert readback.readings_of(g3.produce((unit(("ar",)), unit(("al",))), "i", 1))[0] == ("ar", "al")
    pchchy = (unit(("p",)), unit(("e", "e")), unit(("e", "e")), unit(("y",)))
    assert readback.readings_of(g3.produce(pchchy, "e", 1))[0] == ("p", "e", "y")
    assert readback.readings_of(g3.produce(pchchy, "e", 3))[0] == ("p", "e", "e", "e", "y")
    bench = unit(("s", "e", "e"), ("e", "s", "e"), ("e", "e", "s"))
    sheer = (bench, unit(("e",)), unit(("r",)))
    assert readback.readings_of(g3.produce(sheer, "e", 2)) == (("s", "e", "e", "e", "e", "r"), ("e", "s", "e", "e", "e", "r"), ("e", "e", "s", "e", "e", "r"))


def test_the_count_comes_from_the_state_or_the_letters_place():
    assert [g3.count_at("state", s, 5) for s in (0, 1, 2, 3)] == [1, 2, 3, 1]
    assert [g3.count_at("place", 16, o) for o in (1, 2, 3)] == [1, 2, 3]
    assert g3.count_at("place", 16, 1) == 1 + (17 % 17) % 3


def test_the_turn_is_the_count_written():
    base = machine_spaces.Batch("letter", "thread", "whole", "none", "T3", "alt13")
    icount = g3.with_step(base, "icount", "i", "state", 1, 0)
    nr = g3.with_step(base, "icount_nr", "i", "state", 1, 1)
    back = g3.with_step(base, "icount_nr", "i", "state", 1, -1)
    ecount = g3.with_step(base, "ecount", "e", "state", 17, 0)
    assert g3.turn_of(icount, ("d", "aiin", "o", "ain")) == 1
    assert g3.turn_of(icount, ("d", "aiir")) == 2 and g3.turn_of(nr, ("d", "aiir")) == -2 and g3.turn_of(back, ("d", "aiir")) == 2
    assert g3.turn_of(nr, ("aiiin",)) == 3 and g3.turn_of(back, ("aiiin",)) == -3
    assert g3.turn_of(icount, ("o", "k", "ar")) == 0 and g3.turn_of(base, ("ain",)) == 0
    assert g3.turn_of(ecount, ("e", "e", "k", "e", "y")) == 3
    assert g3.move_of(ecount, ("e", "e")) == ecount.sense * 17 * 2
    assert g3.turn_of(g3.with_step(base, "none", "i", "state", 1, 0), ("ain",)) == 0


def test_the_bench_order_never_changes_the_turn_of_a_word_of_f66r(page):
    base = machine_spaces.Batch("letter", "thread", "whole", "none", "T3", "alt13")
    split = set()
    for step, count, nr in (("icount", "i", 0), ("icount_nr", "i", 1), ("ecount", "e", 0)):
        batch = g3.with_step(base, step, count, "state", 1, nr)
        for word in page.words:
            by_letters: dict = {}
            for reading in word:
                by_letters.setdefault(tuple(sorted(reading)), set()).add(g3.turn_of(batch, reading))
            assert all(len(turns) == 1 for turns in by_letters.values())
            if len({g3.turn_of(batch, reading) for reading in word}) > 1:
                split.add(tuple(sorted(word)))
    assert len(split) == 3 and {(("d", "a", "i", "s"), ("d", "air")), (("o", "k", "ch", "y"), ("o", "k", "e", "e", "y"))} < split


@pytest.mark.parametrize("name", list(g3.PLANTS))
def test_every_piece_written_is_a_core_of_its_cell(world, name):
    wheel = g3.Wheel3(world.real)
    batch = g3.PLANTS[name].batch
    rng = random.Random(2)
    for ring in sorted({batch.ring(0), batch.ring(1)}):
        cells = wheel.cells(batch, ring, search_result.TOL)
        for _ in range(300):
            sigma, offset = rng.randrange(g3.NPOS), rng.randrange(g3.NPLACE)
            piece, _ = wheel.written(batch, ring, sigma, offset)
            assert piece in {cells.cores[k] for k in cells.index[sigma * g3.NPLACE + offset] if k < len(cells.cores)}


def test_a_turn_goes_to_the_next_word_and_a_reset_overrides_it(world, page):
    batch = g3.PLANTS["plantC4"].batch
    member = g3.PLANTS["plantC4"].member
    moved = g3.moved(page, batch)
    reset, turn, _ = page.events(world.real, readback.Member(machine_spaces.DISCS_OF_SENSE[batch.sense], member.setting, member.rule, member.lone, member.direction))
    _, turned, _ = moved.events(world.real, readback.Member(machine_spaces.DISCS_OF_SENSE[batch.sense], member.setting, member.rule, member.lone, member.direction))
    moves = np.array(moved.moves)
    assert moves.any()
    assert (turned[1:] - turn[1:] == np.where(reset[1:] < 0, moves[:-1], 0)).all() and turned[0] == turn[0]
    assert g3.moved(page, machine_spaces.Batch("letter", "thread", "whole", "none", "T34", "alt13")) is page


def test_wave_2_reads_and_writes_bit_for_bit_on_the_wheel_of_wave_3(world, page):
    old, new = machine_spaces.Wheel(world.real), g3.Wheel3(world.real)
    for name, machine in g2.PLANTS["2a"].items():
        members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:12]
        a, ra = g2.Reader(world, anchor=True).run(page, old, machine.batch, members)
        b, rb = g3.Reader3(world, anchor=True).run(page, new, machine.batch, members)
        assert a.tobytes() == b.tobytes() and ra.tobytes() == rb.tobytes()
        plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size)]
        lengths = [len(readback.Page.canonical(w)) for w in page.words]
        assert machine_spaces.write(page, old, machine, plain, lengths=lengths, anchor=True) == g3.write(page, new, machine, plain, lengths=lengths, anchor=True)
        assert g2.decode(page, g2.Reader(world, anchor=True), old, machine) == g3.decode(page, g3.Reader3(world, anchor=True), new, machine)


@pytest.mark.parametrize("name", ["plantC1", "plantC4"])
def test_a_plant_is_found_among_its_keys_and_read_back(world, page, name):
    machine = g3.PLANTS[name]
    text, truth = g3.make_text(name, page, world)
    reader = g3.Reader3(world, anchor=True)
    wheel = g3.Wheel3(world.real)
    members = list(g3.space_members(machine.batch.geometry))
    total, read = reader.run(text, wheel, machine.batch, members)
    k = members.index(machine.member)
    assert np.isfinite(total).all() and total[k] >= total.max() - 20
    assert read[k].mean() > 0.8
    assert latin17.letters_back(g3.decode(text, reader, wheel, machine), truth.plain) > 0.2


@pytest.mark.parametrize("name", list(g3.PLANTS))
def test_the_plants_count_is_made_by_the_machine_not_added(world, page, name):
    machine = g3.PLANTS[name]
    log: dict = {}
    g3.plant(page, world, machine, random.Random(g3.SEED + sum(map(ord, name))), log=log)
    counted = (lambda u: g3.A_FAMILY.match(u)) if machine.batch.count == "i" else (lambda u: u == "e")
    made = sum(1 for cut in log["pieces"] for piece in cut for u in piece if counted(u))
    seen = sum(1 for word in log["written"] for u in word if counted(u))
    # plantC2 counts e: 19 of 27 since ch is a sign of the wheel without e (T139, 7 Nov 2026)
    assert seen >= 20 and made >= 0.7 * seen
    assert sum(1 for word in log["written"] if g3.turn_of(machine.batch, word)) >= 20


def test_the_writer_turns_where_the_reader_turns(world, page):
    """No step inside a word in 3aq: from word to word the writer's beak moves by the reader's turn (signs + count)."""
    machine = g3.PLANTS["plantC2"]
    log: dict = {}
    text, _ = g3.plant(page, world, machine, random.Random(5), log=log)
    reset, turn, _ = machine_spaces.events(g3.moved(text, machine.batch), world.real, machine.batch, machine.member)
    beaks, checked = log["beaks"], 0
    for t in range(1, len(beaks)):
        if reset[t] >= 0 or "q" in log["written"][t]:
            continue
        assert (beaks[t] - beaks[t - 1]) % g3.NPOS == turn[t] % g3.NPOS
        checked += 1
    assert checked > 100 and np.count_nonzero(g3.moved(text, machine.batch).moves) >= 20


def test_the_space_drops_turns_by_filler_and_keeps_every_plant():
    batches = g3.space_batches()
    assert len(batches) == len(set(batches)) and all(g3.kept(g3.drawn(b), (b.step, b.count, b.source, b.click, b.nr)) for b in batches[::37])
    empty = [b for b in g3.base_batches() if not g3.endings(b)]
    assert empty and not any(b.count == "i" and g2.block_key(b) == g2.block_key(e) for e in empty for b in batches[::5])
    assert not any(b.step == "icount_nr" and b.nr == 1 and g3.endings(g3.drawn(b)) == frozenset("n") for b in batches)
    assert all(machine.batch in g3.batch_position() for machine in g3.PLANTS.values())
    assert {(b.step, b.nr) for b in batches} == {("icount", 0), ("icount_nr", 1), ("icount_nr", -1), ("ecount", 0)}
    assert {b.source for b in batches} == set(g3.SOURCES) and {b.click for b in batches} == set(g3.CLICKS)
    k = 4321
    assert g3.machine_index(g3.machine_at(k)) == k
    parts = g3.assignment(5)
    assert sorted(k for part in parts for k in part) == list(range(len(batches)))


def test_the_registration_holds_his_words_and_the_controllers_reading_apart():
    changes = g3.RULE.changes
    assert "„souhlasím s agentkou a otočením o počet i, právě tohle mě" in changes and "nevím jestli vztáhnout to samý i na počet e“" in changes
    assert "The controller's reading (not his words)" in changes and "The agent's (axes, not his)" in changes
    assert {c.name for c in g3.RULE.checks} >= {"plants read back", "plants above their floor + 50", "Timm held out below the other seeds' floor + 50"}


@pytest.mark.parametrize("files, prefix", [("geo_readback3", "geo_readback3_3aq_"), ("geo_readback3b", "geo_readback3b_3aq_")])
def test_every_job_line_runs_geo_readback3_under_its_own_name(files, prefix):
    data = Path(__file__).resolve().parent.parent / "data"
    lines = (data / f"{files}_controls_jobs.txt").read_text().splitlines() + (data / f"{files}_manuscript_jobs.txt").read_text().splitlines()
    names = []
    for line in lines:
        job = shlex.split(line)
        assert lamac_queue.SCRIPTS[job[0]] == "bruteforcers/geo_readback/geo_readback3.py" and job[1] in ("run", "power")
        names.append(lamac_queue.job_name(job))
        assert names[-1] == job[job.index("--job") + 1] and names[-1].startswith(prefix)
    assert len(names) == len(set(names))
    runs = sum(1 for line in lines if " run " in line)
    assert runs == sum(g3.parts_for(text) * (1 + sum(n for _, n in g2.draws_of(text))) for text in g3.texts())


def test_f66r_without_its_sh_words_reads_bit_for_bit_as_under_the_nine_readings(world, page, monkeypatch):
    from box import sources

    lines = f66r.lines
    before = sources.Alphabet(sh_bench=True, ch_bench=True, sh_letters=sources.alphabet.SH_BEFORE_26OCT, bench="split")
    monkeypatch.setattr(f66r, "lines", lambda reading="remotefox", alphabet=None: lines(reading, before))
    nine = readback.Page.of_f66r()
    monkeypatch.setattr(f66r, "lines", lambda reading="remotefox", alphabet=None: lines(reading, sources.BENCH_BEFORE_7NOV))
    page = readback.Page.of_f66r()
    monkeypatch.undo()
    sh = [["sh" in "".join(w.variants) for w in line] for line in f66r.lines()]
    pairs = [(a, b, s) for la, lb, ls in zip(nine.lines, page.lines, sh) for a, b, s in zip(la, lb, ls)]
    assert len(pairs) == sum(map(len, page.lines)) and all(a == b for a, b, s in pairs if not s)
    assert sum(1 for a, b, s in pairs if s and a != b) > 0
    drop = [[w for w, s in zip(line, ls) if not s] for line, ls in zip(page.lines, sh)]
    drop_nine = [[w for w, s in zip(line, ls) if not s] for line, ls in zip(nine.lines, sh)]
    wheel = g3.Wheel3(world.real)
    for machine in list(g2.PLANTS["2a"].values())[:2]:
        members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:12]
        a, ra = g3.Reader3(world, anchor=True).run(page.with_lines(drop), wheel, machine.batch, members)
        b, rb = g3.Reader3(world, anchor=True).run(nine.with_lines(drop_nine), wheel, machine.batch, members)
        assert a.tobytes() == b.tobytes() and ra.tobytes() == rb.tobytes()


def test_the_floor_refuses_checkpoints_read_under_other_sources(tmp_path):
    import json
    from bruteforcers.geo_readback import geo_readback3_floor as floor
    from box import sources

    def written(name, found):
        record = {"space": "3aq", "mode": "power", "registration": "x", "finished": True, "plants": []}
        (tmp_path / name).write_text(json.dumps(record | ({} if found is None else {"sources": found})))
        return str(tmp_path / name)

    floor.index_files([written("a.json", sources.fingerprint())])
    with pytest.raises(ValueError, match="none recorded"):
        floor.index_files([written("a.json", sources.fingerprint()), written("old.json", None)])
