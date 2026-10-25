import random

import pytest

import wheel_letter_turn as wlt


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
    assert set(u for row in device.out for u in row) <= set(device.out_units)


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
    unit, turn = wlt.write_letter(device, machine, cell, 7, random.Random(1), 0.0, ["e"])
    assert unit == device.out[device.positions_of[cell][0]][7]
    assert turn == 8


@pytest.mark.parametrize("units", [("e", "k", "e", "d", "y"), ("q", "o", "k", "e", "e", "d", "y"), ("e", "d", "e", "y"), ("d", "aiin"), ("o", "", "l")])
def test_spelled_units_read_back_with_every_unit_in_its_slot(units):
    word = wlt.read_word(wlt.spell(units))
    assert len(word.slots) == len(units)
    assert all(u in slot for u, slot in zip(units, word.slots))


def test_bench_with_a_sign_reads_as_all_nine_readings_in_every_slot():
    word = wlt.read_word(wlt.spell(("e", "d", "e")))
    assert word.slots[0] == frozenset("srde")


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
