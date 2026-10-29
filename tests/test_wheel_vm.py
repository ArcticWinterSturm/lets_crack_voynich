"""
wheel_vm: the bytecode interpreter of the wheel against geo_readback (one batch of wave 1, bit for bit, on a cheap
language), the software and the hardware fused multiply-add giving the same numbers, the programs it refuses, the
text form round trip, and the new instructions writing a text they read back.
"""

import sys
import random
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from box.plaintext import latin17  # noqa: E402
from box.report import legacy  # noqa: E402
from box.score import search_result  # noqa: E402
from box.wheel import readback  # noqa: E402
from box.wheel import machine_spaces  # noqa: E402
import wheel_vm as vm  # noqa: E402


class Flat:
    def p(self, unit: str) -> float:
        return 0.05


@pytest.fixture(scope="module")
def world():
    rng = np.random.default_rng(4)
    bigram = rng.random((17, 17)) + 0.05
    bigram /= bigram.sum(1, keepdims=True)
    unigram = rng.random(17) + 0.05
    unigram /= unigram.sum()
    lm = latin17.LatinModel(np.log2(unigram), np.log2(bigram), ((1, 0.2), (2, 0.3), (3, 0.3), (5, 0.2)), 1000, 1)
    return readback.World(lm, Flat(), readback.WheelTable.real(), None)


@pytest.fixture(scope="module")
def page():
    return readback.Page.of_f66r()


def test_one_batch_of_wave_1_scores_bit_for_bit(world, page):
    batch = readback.Batch("letter", "thread", "after", "one")
    ref = readback.Reader(world, search_result.TOL, legacy.Progress(None, 0))
    machine = vm.Machine(world, page, world.real, "letter", [vm.ViewSpec(3, "after", "thread").name], reader=ref)
    totals, explained = ref.run_batch(page, world.real, batch)
    for k in (0, 7, 30, 47):
        member = readback.MEMBERS[k]
        scale, expl = machine.score(machine.assemble(vm.wave1_program(readback.Machine(batch, member))), machine.keys(page.events(world.real, member)))
        total = np.float64(0.0)
        for x in np.log2(scale):
            total += x
        assert total == totals[k]
        assert (expl == explained[k]).all()


def test_decode_and_forward_match_geo_readback(world, page):
    ref = readback.Reader(world, search_result.TOL, legacy.Progress(None, 0))
    mine = vm.Reader(world)
    machine = readback.Machine(readback.Batch("letter", "ruler", "before", "wordlast"), readback.MEMBERS[13])
    mine.machines[(id(page), world.real.name, "letter")] = vm.Machine(world, page, world.real, "letter", [vm.ViewSpec(3, "before", "ruler").name], reader=ref)
    assert mine.decode(page, world.real, machine) == readback.decode(page, ref, machine)
    plain = [(k % 17,) for k in range(5 * page.size)]
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    assert mine.forward(page, world.real, machine, plain, lengths=lengths) == readback.forward(page, world.real, machine, plain, lengths=lengths)


def test_software_fma_gives_the_hardware_numbers(world, page, monkeypatch):
    if vm.variant() != "x86_64_fma":
        pytest.skip("needs an x86_64 CPU with FMA")
    machine = vm.Machine(world, page, world.real, "letter", ["r3.after.thread"])
    program = machine.assemble("unit letter\nslip exact\nline:\n  set B search 0\n  reset cursor\nletter:\n  find\n  emit r3.after.thread\n  step 1\n")
    settings = np.array([[b, 0, 0, 0] for b in range(0, 68, 9)])
    hardware = machine.score(program, machine.keys(), settings, mode=1)
    monkeypatch.setattr(vm, "_LIB", vm.load("x86_64"))
    soft = vm.Machine(world, page, world.real, "letter", ["r3.after.thread"])
    assert (soft.score(program, soft.keys(), settings, mode=1) == hardware).all()


def test_text_form_round_trip():
    names = ["r3.after.thread.d68", "r3.after.thread.d68.bench", "r1.after.thread"]
    ids = {n: k for k, n in enumerate(names)}
    text = "\n".join([
        "unit letter", "slip exact", "sense -1", "dynamic R=3 G=4", "op 5 jmpq 1", "op 15 view r3.after.thread.d68.bench",
        "ringview 0=r1.after.thread 1=r3.after.thread.d68", "graph next=1,3,3,2 ring=0,1,1,0 quarter=-,-,2,3", "markring 1=0 2=1 3=0",
        "page:", "  set DIR -1", "  set ORIGIN page 0", "line:", "  set B search 0", "  reset cursor",
        "letter:", "  find", "  emit R +34", "  step -17", "word:", "  align last", "  mark free turn", "  graph_step",
    ])
    image = vm.assemble(text, ids)
    again = vm.assemble(vm.disassemble(image, names), ids)
    assert (image == again).all()


@pytest.mark.parametrize("letter, code", [("  find\n  emit r3.after.thread\n  set D1 1\n", -13), ("  find\n", -12), ("  find\n  emit r3.after.thread\n  emit r3.after.thread\n", -12)])
def test_programs_the_reading_back_cannot_hold_are_refused(world, page, letter, code):
    machine = vm.Machine(world, page, world.real, "letter", ["r3.after.thread"])
    program = machine.assemble("unit letter\nletter:\n" + letter)
    with pytest.raises(vm.VmError, match=f"vm_score: {code}"):
        machine.score(program, machine.keys())


def test_marker_graph_and_glyph_operations_write_what_they_read(world, page):
    views = vm.human_views("after", "thread")
    axes = {"discs": "12|34", "input": "row", "quarters": "none", "direction": 1, "counter": "same", "output": "graph", "piece": "after", "shape": "thread", "step": "align word", "place16": "bench", "count": "i turn", "unit": "letter"}
    writer = vm.Machine(world, page, world.real, "letter", views)
    program = writer.assemble(vm.human_program(axes))
    rng = random.Random(1)
    plain = [rng.randrange(17) for _ in range(6 * page.size)]
    drawn = np.array([[rng.randrange(68), 0, 0, 0] for _ in page.lines])
    marks = [rng.randrange(1, 4) for _ in page.words]
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    words, taken = writer.forward(program, writer.keys(page_in=[3, 0, 0, 0]), plain, lengths=lengths, setting=drawn, per_line=True, marks=marks)
    assert all(w[-1] in vm.A_FAMILY_N.values() for w in words)
    reader = vm.Machine(world, page.with_lines(readback.laid_out(words, page)), world.real, "letter", views)
    read, state = reader.decode(program, reader.keys(page_in=[3, 0, 0, 0]), drawn, per_line=True)
    truth, at = [], 0
    for k in taken:
        truth.append(tuple(plain[at : at + k]))
        at += k
    chance = latin17.letters_back(read, truth[7:] + truth[:7])
    assert latin17.letters_back(read, truth) > 2 * chance
    assert (state[:, 0] >= 0).mean() > 0.8
    regs = vm.Machine.registers(program, int(state[5, 1]))
    assert set(regs) == {"P", "R", "G"} and 0 <= regs["P"] < 68 and 0 <= regs["R"] < 3 and 0 <= regs["G"] < 4


def test_settings_in_a_batch_score_as_one_at_a_time(world, page):
    machine = vm.Machine(world, page, world.real, "letter", vm.human_views("after", "thread"))
    axes = {"discs": "12|34", "input": "row", "quarters": "none", "direction": -1, "counter": "same", "output": "ring3", "piece": "after", "shape": "thread", "step": "align letter", "place16": "copy", "count": "none", "unit": "letter"}
    program = machine.assemble(vm.human_program(axes))
    keys = machine.keys(page_in=[5, 0, 0, 0])
    settings = np.array([[b, 0, 0, 0] for b in range(0, 68, 3)])
    batched = machine.score(program, keys, settings, mode=2)
    single = machine.score(program, keys, settings, mode=3)
    assert np.abs(batched - single).max() < 1e-6


def test_the_e_marker_writes_a_run_of_e_it_reads_as_the_count(world, page):
    views = vm.human_views("whole", "thread")
    axes = {"discs": "12|34", "input": "row", "quarters": "none", "direction": 1, "counter": "same", "output": "ring3", "piece": "whole", "shape": "thread", "step": "none", "place16": "copy", "count": "e turn", "unit": "letter"}
    writer = vm.Machine(world, page, world.real, "letter", views)
    program = writer.assemble(vm.human_program(axes))
    rng = random.Random(2)
    plain = [rng.randrange(17) for _ in range(6 * page.size)]
    drawn = np.array([[rng.randrange(68), 0, 0, 0] for _ in page.lines])
    marks = [rng.randrange(1, 4) for _ in page.words]
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    words, taken = writer.forward(program, writer.keys(page_in=[2, 0, 0, 0]), plain, lengths=lengths, setting=drawn, per_line=True, marks=marks)
    assert all(w[-c:] == ("e",) * c for w, c in zip(words, marks))
    reader = vm.Machine(world, page.with_lines(readback.laid_out(words, page)), world.real, "letter", views)
    read, _ = reader.decode(program, reader.keys(page_in=[2, 0, 0, 0]), drawn, per_line=True)
    truth, at = [], 0
    for k in taken:
        truth.append(tuple(plain[at : at + k]))
        at += k
    assert latin17.letters_back(read, truth) > 2 * latin17.letters_back(read, truth[7:] + truth[:7])


def test_the_search_modes_score_as_the_parity_mode(world, page):
    machine = vm.Machine(world, page, world.real, "letter", vm.human_views("before", "ruler"))
    axes = {"discs": "1|2|34", "input": "row", "quarters": "none", "direction": 1, "counter": "opposite", "output": "ring3", "piece": "before", "shape": "ruler", "step": "+1 letter", "place16": "beak", "count": "i state", "unit": "letter"}
    program = machine.assemble(vm.human_program(axes))
    keys = machine.keys(page_in=[9, 0, 0, 0])
    for b in (0, 23, 51):
        setting = np.array([[b, 0, 0, 0]])
        scale, _ = machine.score(program, keys, setting, mode=0)
        assert machine.score(program, keys, setting, mode=1)[0] == pytest.approx(np.log2(scale).sum(), abs=1e-6)


def test_random_words_keep_the_lengths_and_the_units(page):
    words = [("o", "k", "e"), ("d", "aiin"), ("e", "e", "d", "y", "o")]
    dealt = vm.random_words(words, random.Random(3))
    assert [len(w) for w in dealt] == [len(w) for w in words]
    assert sorted(u for w in dealt for u in w) == sorted(u for w in words for u in w)
    null = vm.random_words_page(page)
    assert [len(line) for line in null.lines] == [len(line) for line in page.lines]
    assert [len(readback.Page.canonical(w)) for w in null.words] == [len(readback.Page.canonical(w)) for w in page.words]


def test_floor_1_orders_by_the_excess_over_random_words(world, page):
    axes = {"discs": "12|34", "input": "row", "quarters": "none", "direction": 1, "counter": "same", "output": "ring3", "piece": "after", "shape": "thread", "step": "none", "place16": "copy", "count": "none", "unit": "letter"}
    programs = [vm.human_program(axes), vm.human_program(dict(axes, shape="ruler")), vm.human_program(dict(axes, step="+1 letter"))]
    floor = vm.ReadBack(world, page, world.real, "letter", sorted(set(vm.human_views("after", "thread") + vm.human_views("after", "ruler"))), starts=vm.STARTS[:3])
    ranked = [floor.rank(p) for p in programs]
    for r, p in zip(ranked, programs):
        assert r.excess == r.raw - r.null
        assert r.null == floor.best(floor.null, p)[0]
        assert floor.raw(p).raw == r.raw and len(r.beaks) == len(page.lines) and r.start in [tuple(s) for s in vm.STARTS[:3]]
    order = vm.by_excess(ranked)
    assert [ranked[k].excess for k in order] == sorted((r.excess for r in ranked), reverse=True)


def test_the_marker_rings_stay_in_the_header():
    names = ["r1.after.thread", "r3.after.thread.d68", "r4.after.thread.d68"]
    axes = {"discs": "12|34", "input": "row", "quarters": "none", "direction": 1, "counter": "same", "output": "ring3", "piece": "after", "shape": "thread", "step": "none", "place16": "copy", "count": "i ring", "unit": "letter"}
    image = vm.assemble(vm.human_program(axes), {n: k for k, n in enumerate(names)})
    assert image[vm.H["mring"] + 1 : vm.H["mring"] + 4].tolist() == [0, 1, 2]
    assert vm.H["mring"] + 4 <= vm.HDR
    assert "markring 1=0 2=1 3=2" in vm.disassemble(image, names)


def test_the_whole_run_marker_reads_no_more_than_the_shared_one(world, page):
    views = vm.human_views("before", "thread")
    axes = {"discs": "12|34", "input": "row", "quarters": "none", "direction": 1, "counter": "same", "output": "ring3", "piece": "before", "shape": "thread", "step": "none", "place16": "copy", "count": "e turn", "unit": "letter"}
    writer = vm.Machine(world, page, world.real, "letter", views)
    shared = writer.assemble(vm.human_program(axes))
    rng = random.Random(3)
    plain = [rng.randrange(17) for _ in range(6 * page.size)]
    drawn = np.array([[rng.randrange(68), 0, 0, 0] for _ in page.lines])
    marks = [rng.randrange(1, 4) for _ in page.words]
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    words, taken = writer.forward(shared, writer.keys(page_in=[2, 0, 0, 0]), plain, lengths=lengths, setting=drawn, per_line=True, marks=marks)
    reader = vm.Machine(world, page.with_lines(readback.laid_out(words, page)), world.real, "letter", views)
    whole = reader.assemble("markrun whole\n" + vm.human_program(axes))
    assert "markrun whole" in vm.disassemble(whole, reader.names)
    settings = np.array([[b, 0, 0, 0] for b in range(0, 68, 4)])
    a = reader.score(reader.assemble(vm.human_program(axes)), reader.keys(page_in=[2, 0, 0, 0]), settings, mode=1)
    b = reader.score(whole, reader.keys(page_in=[2, 0, 0, 0]), settings, mode=1)
    assert (b <= a + 1e-3).all() and (b < a - 1e-3).any()
    read, _ = reader.decode(whole, reader.keys(page_in=[2, 0, 0, 0]), drawn, per_line=True)
    truth, at = [], 0
    for k in taken:
        truth.append(tuple(plain[at : at + k]))
        at += k
    assert latin17.letters_back(read, truth) > 2 * latin17.letters_back(read, truth[7:] + truth[:7])


RING4 = {"discs": "12|34", "input": "ring4", "quarters": "none", "direction": 1, "counter": "glyph", "output": "ring1", "piece": "before", "shape": "thread", "step": "align word", "place16": "bench", "count": "e turn", "unit": "letter"}


def test_ring_4_has_two_holes_and_its_find_is_dead(world):
    assert np.flatnonzero(vm.find4_table(world.real) < 0).tolist() == [9, 16]
    assert "ring 4" in vm.dead(RING4)
    assert vm.dead(dict(RING4, input="row")) is None
    assert not any(a["input"] == "ring4" and not vm.dead(a) for a in vm.human_space("C"))


def test_the_writer_refuses_a_letter_on_a_hole_of_ring_4_and_writes_the_others(world, page):
    writer = vm.Machine(world, page, world.real, "letter", vm.human_views("before", "thread"))
    program = writer.assemble(vm.human_program(RING4))
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    drawn = np.array([[b % 68, 0, 0, 0] for b in range(0, 7 * len(page.lines), 7)])
    marks = [1 + k % 3 for k in range(page.size)]
    letters = [0, 1, 2, 3, 5, 6] * page.size
    keys = writer.keys(page_in=[5, 0, 0, 0])
    words, taken = writer.forward(program, keys, letters, lengths=lengths, setting=drawn, per_line=True, marks=marks)
    assert len(words) == page.size and min(taken) >= 1
    hole = letters[:40] + [4] + letters[40:]
    with pytest.raises(vm.Unwritable, match="cannot write word") as refused:
        writer.forward(program, keys, hole, lengths=lengths, setting=drawn, per_line=True, marks=marks)
    assert refused.value.code == -6 and refused.value.letter == 40 and refused.value.plain == 4


def test_the_writer_refuses_a_free_marker_without_a_count(world, page):
    writer = vm.Machine(world, page, world.real, "letter", vm.human_views("before", "thread"))
    program = writer.assemble(vm.human_program(dict(RING4, input="row")))
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    with pytest.raises(vm.Unwritable, match="its marker") as refused:
        writer.forward(program, writer.keys(page_in=[5, 0, 0, 0]), list(range(17)) * page.size, lengths=lengths, setting=np.zeros((len(page.lines), 4)), per_line=True)
    assert refused.value.code == -7 and refused.value.word == 0


QWRITER = {"discs": "12|34", "input": "row", "quarters": "none", "direction": 1, "counter": "same", "output": "ring1", "piece": "before", "shape": "thread", "step": "none", "place16": "copy", "count": "none", "unit": "letter"}


def q_plant(world, page, axes, seed):
    writer = vm.Machine(world, page, world.real, "letter", vm.human_views(axes["piece"], axes["shape"]))
    program = writer.assemble(vm.human_program(axes))
    rng = random.Random(seed)
    plain = [rng.randrange(17) for _ in range(6 * page.size)]
    drawn = np.array([[rng.randrange(68), 0, 0, 0] for _ in page.lines])
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    words, taken = writer.forward(program, writer.keys(page_in=[4, 0, 0, 0]), plain, lengths=lengths, setting=drawn, per_line=True)
    truth, at = [], 0
    for k in taken:
        truth.append(tuple(plain[at : at + k]))
        at += k
    return words, truth, drawn


def test_ring_1_turns_with_the_pointer_only_under_1_2_34(world):
    assert vm.ViewSpec.parse("r1.before.thread.turn").disc == 0 and vm.ViewSpec.parse("r1.before.thread").disc == 3
    assert "r1.before.thread.turn" in vm.human_program(dict(QWRITER, discs="1|2|34"))
    assert "r1.before.thread.turn" not in vm.human_program(QWRITER)
    stand, turn = vm.View(vm.ViewSpec.parse("r1.before.thread"), world.real, search_result.TOL), vm.View(vm.ViewSpec.parse("r1.before.thread.turn"), world.real, search_result.TOL)
    assert stand.pick[: vm.NPOS] != turn.pick[: vm.NPOS] or stand.pick[5 * vm.NPOS : 6 * vm.NPOS] != turn.pick[5 * vm.NPOS : 6 * vm.NPOS]
    with pytest.raises(vm.VmError, match="only ring 1"):
        vm.ViewSpec.parse("r3.before.thread.turn")


@pytest.mark.parametrize("axes, writes", [(QWRITER, True), (dict(QWRITER, discs="1|2|34"), False), (dict(QWRITER, discs="1|2|34", counter="opposite"), True), (dict(QWRITER, output="ring3"), False)])
def test_writes_q_is_what_the_writer_writes(world, page, axes, writes):
    assert vm.writes_q(axes) is writes
    assert (vm.dead(axes) is None) is writes
    seen = 0
    for seed in range(4):
        words, _, _ = q_plant(world, page, axes, seed)
        seen += sum("q" in w for w in words)
    assert (seen > 0) is writes


def test_the_q_mask_keeps_the_true_program_and_cuts_one_that_cannot_write_q(world, page):
    words, taken, drawn = q_plant(world, page, QWRITER, 0)
    assert sum("q" in w for w in words) >= 3
    cipher = page.with_lines(readback.laid_out(words, page))
    views = vm.human_views("before", "thread")
    plain_reader = vm.Machine(world, cipher, world.real, "letter", views)
    anchored = vm.Machine(world, cipher, world.real, "letter", views, q_anchor=True)
    keys = anchored.keys(page_in=[4, 0, 0, 0])
    true = anchored.assemble(vm.human_program(QWRITER))
    settings = np.array([[b, 0, 0, 0] for b in range(68)])
    lines = anchored.score(true, keys, settings, mode=2)
    at_drawn = np.array([lines[n, b] for n, (b, *_) in enumerate(drawn)])
    assert np.isfinite(at_drawn).all()
    assert np.allclose(anchored.score(true, keys, settings, mode=3), lines, atol=1e-6, equal_nan=True)
    assert (at_drawn <= np.array([plain_reader.score(true, keys, settings, mode=2)[n, b] for n, (b, *_) in enumerate(drawn)]) + 1e-6).all()
    read, _ = anchored.decode(true, keys, drawn, per_line=True)
    assert latin17.letters_back(read, taken) > 2 * latin17.letters_back(read, taken[7:] + taken[:7])
    blind = anchored.assemble(vm.human_program(dict(QWRITER, output="ring3")))
    cut = anchored.score(blind, keys, settings, mode=2).max(1)
    q_lines = [n for n, line in enumerate(cipher.lines) if any("q" in readback.Page.canonical(cipher.words[t]) for t in range(cipher.line_start[n], cipher.line_start[n] + len(line)))]
    assert q_lines and np.isneginf(cut[q_lines]).all()
    assert np.isfinite(np.delete(cut, q_lines)).all()


def test_the_turning_ring_1_meets_the_lines_where_wave_2_t2_does(world):
    table = world.real
    wheel = machine_spaces.Wheel(table)
    sigma = np.arange(vm.NPOS)[:, None]
    k = (sigma + np.arange(vm.NPLACE)[None, :]) % vm.NPOS
    ours = (table.rowmid[k] - table.rowmid[sigma] + table.beak4) % 360
    for shape in ("thread", "ruler"):
        lines, _ = wheel.angles(machine_spaces.GEOMETRIES["T2"], shape, 1)
        assert np.abs((lines[0] - ours + 180) % 360 - 180).max() < 1e-9
    lines, _ = wheel.angles(machine_spaces.GEOMETRIES["T2"], "beak", 1)
    assert np.abs((lines[0] - table.beak4 + 180) % 360 - 180).max() < 1e-9
