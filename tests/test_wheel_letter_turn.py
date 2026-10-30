import random
import inspect
import dataclasses

import pytest

from analysis.kolo import wheel_letter_turn as wlt


def test_a_family_variants_fold_to_the_wheel_variant_with_the_same_ending():
    assert wlt.a_merged("ain") == "aiin"
    assert wlt.a_merged("aiiin") == "aiin"
    assert wlt.a_merged("air") == "aiir"
    assert wlt.a_merged("aiir") == "aiir"
    assert wlt.a_merged("ar") == "ar"
    assert wlt.a_merged("al") == "al"
    assert wlt.a_merged("o") == "o"


def test_row_device_has_place_nine_as_one_cell_and_every_position_writes_at_every_turn():
    device = wlt.build_device("r2o4")
    assert "p" not in device.cells
    assert "f" in device.cells
    assert len(device.cell_of) == 72
    assert all(len(row) == wlt.CLICKS for row in device.out)
    assert sorted(p for ps in device.positions_of for p in ps) == list(range(len(device.cell_of)))
    assert all(all(row) for row in device.usable)
    assert all(g in wlt.GALLOWS for row in device.gallows for g in row)


def test_turn_rules():
    device = wlt.build_device("r2o4")
    step = wlt.Machine("r2o4", "step", 5, "page", "first")
    beak = wlt.Machine("r2o4", "beak+", 3, "page", "first")
    back = wlt.Machine("r2o4", "beak-", 3, "page", "first")
    assert wlt.next_turn(device, step, 0, 66) == 3
    assert wlt.next_turn(device, beak, 10, 0) == (device.clicks[10] + 3) % wlt.CLICKS
    assert wlt.next_turn(device, back, 10, 0) == (3 - device.clicks[10]) % wlt.CLICKS


def test_write_letter_without_errors_writes_the_output_of_the_first_occurrence():
    device = wlt.build_device("r1o3")
    machine = wlt.Machine("r1o3", "step", 1, "page", "first")
    cell = device.cells.index("o")
    unit, turn = wlt.write_letter(device, machine, cell, 7, random.Random(1), 0.0, ["e"], wlt.Counter())
    assert unit == device.out[device.positions_of[cell][0]][7]
    assert turn == 8


def test_write_letter_keeps_out_of_units_the_book_never_writes():
    inventory = frozenset({"o", "e", "d", "y", "l", "s", "t", "r", "ar", "k", "m", "aiin", "f", "al", "q", "p"})
    device = wlt.build_device("r2o4", inventory)
    machine = wlt.Machine("r2o4", "step", 1, "page", "random")
    tally = wlt.Counter()
    rng = random.Random(2)
    written = [wlt.write_letter(device, machine, cell, t, rng, 0.0, ["e"], tally)[0] for cell in range(len(device.cells)) for t in range(wlt.CLICKS)]
    off = [u for u in written if u not in inventory]
    assert tally["off raw"] > 0
    assert len(off) == tally["off left"]


@pytest.mark.parametrize("units", [("e", "k", "e", "d", "y"), ("q", "o", "k", "e", "e", "d", "y"), ("e", "d", "e", "y"), ("d", "aiin"), ("o", "", "l")])
def test_spelled_units_read_back_with_every_unit_in_its_slot(units):
    word = wlt.read_word(wlt.spell(units))
    assert len(word.slots) == len(units)
    assert all(u in slot for u, slot in zip(units, word.slots))


def test_writer_is_the_inverse_of_the_first_reading():
    for written in ("qokeedy", "chedy", "shedy", "ckhy", "cthey", "daiin", "okaiin", "sheey", "chkeedy", "@170;ol"):
        word = wlt.read_word(written)
        again = wlt.read_word(wlt.spell(word.units))
        assert again.units == word.units
        assert (again.core_start, again.core_end) == (word.core_start, word.core_end)
    assert wlt.read_word(wlt.spell(("s", "e", "e"))).slots[0] == frozenset("srde")


def test_core_cut_of_a_word():
    word = wlt.read_word("qokeedy")
    assert word.units == ("q", "o", "k", "e", "e", "d", "y")
    assert word.units[word.core_start:word.core_end] == ("k", "e", "e")
    empty = wlt.read_word("daiin")
    assert empty.core_start == empty.core_end


def test_block_stats_count_blocks_at_their_place():
    words = [wlt.read_word(w) for w in ("qokey", "daiin", "ody", "oqok")]
    stats = wlt.block_stats(words, frozenset({("d", "aiin")}))
    assert stats["qok rate"] == 500
    assert stats["qok at place"] == 0.5
    assert stats["daiin at place"] == 1.0
    assert stats["ody at place"] == 1.0
    assert stats["dy at place"] == 1.0
    assert stats["top"] == 0.25
    assert stats["core types/k"] == 1000.0


def shape_of(lines: list[list[str]]) -> list[wlt.Page]:
    return [wlt.Page("f1r", [[wlt.read_word(w) for w in line] for line in lines])]


SHAPE = [["qokeedy", "daiin", "chol", "okaiin"], ["shedy", "qotedy", "dar"]]
PLAIN = ["gallia", "est", "omnis", "divisa", "in", "partes", "tres"] * 50


def test_encipher_keeps_the_shape_and_frame_copy_keeps_the_frames():
    shape = shape_of(SHAPE)
    sources = wlt.FrameSources.of(shape[0].lines)
    device = wlt.build_device("r2o4")
    stream = wlt.encipher(device, wlt.Machine("r2o4", "step", 5, "line", "random", "none", "stream"), shape, PLAIN, sources, random.Random(3), errors=0.0)
    assert [len(line) for line in stream[0].lines] == [len(line) for line in shape[0].lines]
    copy = wlt.encipher(device, wlt.Machine("r2o4", "beak+", 7, "word", "first", "core", "copy"), shape, PLAIN, sources, random.Random(3), errors=0.0)
    for written, original in zip(copy[0].lines[0], shape[0].lines[0]):
        assert written.units[:original.core_start] == original.units[:original.core_start]
        tail = len(original.units) - original.core_end
        assert written.units[len(written.units) - tail:] == original.units[original.core_end:]
    assert copy[0].lines[0][1].units == ("d", "aiin")


def test_static_first_choice_is_a_fixed_alphabet():
    shape = shape_of(SHAPE * 3)
    sources = wlt.FrameSources.of(shape[0].lines)
    device = wlt.build_device("r3o1")
    text = wlt.encipher(device, wlt.Machine("r3o1", "step", 0, "page", "first", "none", "plain"), shape, ["ab"] * 400, sources, random.Random(5), errors=0.0)
    units = {u for line in text[0].lines for w in line for u in w.units}
    assert len(units) <= 2


def test_cuts_of_the_core():
    word = wlt.read_word("qokeedy")
    assert wlt.cut_of(word, "span") == (("q", "o"), ("d", "y"), 3)
    assert wlt.cut_of(word, "one") == (("q", "o"), ("e", "e", "d", "y"), 1)
    assert wlt.cut_of(word, "oneafter") == (("q", "o", "k"), ("e", "d", "y"), 1)
    assert wlt.cut_of(word, "counter") == (("q", "o"), ("d", "y"), 1)
    plain = wlt.read_word("daiin")
    for cut in ("span", "one", "oneafter", "counter"):
        assert wlt.cut_of(plain, cut)[2] == 0
    chedy = wlt.read_word("chedy")
    assert wlt.cut_of(chedy, "one") == ((), ("e", "e", "d", "y"), 1)
    assert wlt.cut_of(chedy, "counter")[2] == 0


def test_counter_machine_writes_gallows_and_runs_of_e():
    shape = shape_of(SHAPE * 2)
    sources = wlt.FrameSources.of(shape[0].lines)
    device = wlt.build_device("r2o4")
    machine = wlt.CounterMachine("r2o4", "step", 5, "page", "random", "quarter", "after", "none")
    text = wlt.encipher_counter(device, machine, shape, PLAIN, sources, random.Random(4), errors=0.0)
    for line in text[0].lines:
        for w in line:
            assert w.units[0] in wlt.GALLOWS
            assert set(w.units[1:]) <= {"e"}
            assert len(w.units) <= 4
    copy = wlt.encipher_counter(device, wlt.CounterMachine("r2o4", "beak+", 0, "word", "random", "cycle", "before", "copy"), shape, PLAIN, sources, random.Random(4), errors=0.0)
    assert copy[0].lines[0][1].units == ("d", "aiin")
    assert copy[0].lines[0][0].units[:2] == ("q", "o")
    assert copy[0].lines[0][0].units[-2:] == ("d", "y")


def test_e_runs():
    sources = wlt.FrameSources.of(shape_of(SHAPE)[0].lines)
    machine = wlt.CounterMachine("r2o4", "step", 1, "page", "random", "quarter", "after", "none")
    assert [wlt.e_run(machine, t, 0, sources) for t in (0, 17, 34, 67)] == [3, 2, 1, 0]
    cycle = dataclasses.replace(machine, emode="cycle")
    assert [wlt.e_run(cycle, 0, c, sources) for c in range(7)] == [3, 3, 2, 2, 1, 0, 3]
    ring3 = dataclasses.replace(machine, emode="ring3e")
    assert all(0 <= wlt.e_run(ring3, t, 0, sources) <= 6 for t in range(wlt.CLICKS))


def test_path_checks_keep_every_word():
    shape = shape_of(SHAPE * 3)
    checks = wlt.path_checks(shape, random.Random(1))
    for text in checks.values():
        assert [len(line) for line in text[0].lines] == [len(line) for line in shape[0].lines]
        assert sorted(w.units for w in wlt.words_of(text)) == sorted(w.units for w in wlt.words_of(shape))


def test_shape_bands_are_the_fixed_two_sided_rule():
    assert wlt.SHAPE_BANDS == wlt.ShapeBands(h_margin=0.15, i_margin=0.1, core_low=0.5, core_high=2.0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        wlt.SHAPE_BANDS.h_margin = 9.0
    assert list(inspect.signature(wlt.held).parameters) == ["stats", "floor", "ceiling"]


def test_held_rejects_a_text_more_regular_than_the_book():
    floor = {"H(unit|before)": 2.4, "I(unit;place)": 0.64, "core types/k": 58.5}
    ceiling = {"H(unit|before)": 2.43, "I(unit;place)": 0.70, "core types/k": 86.0}
    for b in wlt.BLOCKS:
        floor[f"{b} rate"] = ceiling[f"{b} rate"] = 50.0
        floor[f"{b} at place"] = ceiling[f"{b} at place"] = 0.9
    inside = dict(floor, **{"H(unit|before)": 2.41, "I(unit;place)": 0.66, "core types/k": 70.0})
    assert all(wlt.held(inside, floor, ceiling).values())
    degenerate = dict(inside, **{"H(unit|before)": 1.9, "core types/k": 20.0})
    flags = wlt.held(degenerate, floor, ceiling)
    assert not flags["H"] and not flags["cores"]
    assert wlt.held_one_sided(degenerate, floor, ceiling)
    noisy = dict(inside, **{"H(unit|before)": 2.7, "I(unit;place)": 0.85})
    flags = wlt.held(noisy, floor, ceiling)
    assert not flags["H"] and not flags["I"]
