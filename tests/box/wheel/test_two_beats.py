"""
box.wheel.two_beats: the second pointer and its window, the setting held along the words, the step at a bench, the
order of the beats.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))

from box.wheel import two_discs
from box.wheel import two_beats

R_OF_QUARTER_4 = 54 % two_discs.LETTERS


@pytest.fixture(scope="module")
def drawn() -> two_discs.Discs:
    return two_discs.Discs.drawn()


@pytest.fixture(scope="module")
def cipher(drawn) -> two_beats.Cipher:
    return two_beats.Cipher(drawn, two_beats.Window(anchor=54, width=1))


def test_the_outer_beat_is_the_table_of_two_discs(drawn, cipher):
    setting = two_beats.Setting(65)
    table = drawn.standing(65, slack=0.5).table(two_beats.ROW_CUT)

    assert cipher.outer(setting) == dict(table.letters_of)
    assert cipher.read(two_beats.OUTER, "qokeody", setting) == {R_OF_QUARTER_4}
    assert cipher.read(two_beats.OUTER, "qokeeody", setting) == {R_OF_QUARTER_4}
    left_out = two_beats.Setting(65, skip=True)
    assert {"qokedy", "qokeedy"} <= cipher.write(two_beats.OUTER, R_OF_QUARTER_4, left_out)
    assert not cipher.read(two_beats.OUTER, "qokedy", setting)


def test_at_turn_65_the_window_on_the_spoke_of_qokar_shows_oteeody(drawn, cipher):
    names = {"".join(drawn.items(ring)[item]) for ring, off, item in cipher.shown(65)}
    assert "oteeody" in names

    setting = two_beats.Setting(65)
    assert cipher.read(two_beats.WINDOW, "cheody", setting) == {two_beats.Cut("ch", 4, 0, 3)}
    assert cipher.read(two_beats.WINDOW, "sheody", setting) == {two_beats.Cut("sh", 4, 0, 3)}
    assert not cipher.read(two_beats.WINDOW, "chedy", setting)
    left_out = two_beats.Setting(65, skip=True)
    assert cipher.read(two_beats.WINDOW, "chedy", left_out) == {two_beats.Cut("ch", 4, 0, 3)}
    assert cipher.read(two_beats.WINDOW, "sheedy", left_out) == {two_beats.Cut("sh", 4, 0, 2)}
    assert not cipher.read(two_beats.WINDOW, "sheody", left_out)
    assert not cipher.read(two_beats.WINDOW, "eody", setting), "a bare tail is a word only with `bare`"


def test_what_is_written_reads_back_and_what_is_read_is_written(cipher):
    for setting in (two_beats.Setting(65), two_beats.Setting(12, skip=True)):
        for beat in two_beats.BEATS:
            for word, symbols in cipher.words(beat, setting).items():
                for symbol in symbols:
                    assert word in cipher.write(beat, symbol, setting)


def test_a_wider_window_shows_the_neighbours_and_a_bare_piece_is_a_word(drawn):
    wide = two_beats.Cipher(drawn, two_beats.Window(anchor=54, width=3, bare=True))
    ring4 = [
        "".join(drawn.items(4)[item]) for ring, off, item in sorted(wide.shown(65), key=lambda one: one[1]) if ring == 4
    ]

    assert ring4 == ["sheky", "oteeody", "x"]
    setting = two_beats.Setting(65)
    whole, after_sh = two_beats.Cut("", 4, -1, 0), two_beats.Cut("sh", 4, -1, 1)
    assert wide.read(two_beats.WINDOW, "sheky", setting) == {whole, after_sh}, "the item itself, or sh + its tail"
    assert two_beats.Cut("", 4, 0, 3) in wide.read(two_beats.WINDOW, "eody", setting)
    narrow = two_beats.Cipher(drawn, two_beats.Window(anchor=54, width=1))
    assert set(narrow.inner(setting)) < set(wide.inner(setting))


def test_the_window_in_a_gap_shows_nothing_or_the_neighbours(drawn):
    standing = drawn.standing(0)
    gap = next(place for place in range(two_discs.PLACES) if standing.on_spoke(place)[4] is None)

    assert all(ring != 4 for ring, _, _ in two_beats.shown(drawn, 0, gap, 1))
    beside = [off for ring, off, _ in two_beats.shown(drawn, 0, gap, 3) if ring == 4]
    assert beside == [-1, 1]


def test_the_window_shows_what_the_spoke_of_two_discs_meets(drawn):
    for turn in (0, 17, 65):
        standing = drawn.standing(turn, reach=1)
        for anchor in range(0, two_discs.PLACES, 5):
            met = {
                (lying.ring, lying.off, lying.item)
                for ring in two_discs.INNER_RINGS
                for lying in standing.inner[ring][anchor]
            }
            assert set(two_beats.shown(drawn, turn, anchor, 3)) == met


def test_a_bench_steps_the_turn_or_flips_the_skip_and_the_setting_is_held():
    start = two_beats.Setting(4)
    signs = ["", "k", "", "t", ""]

    step = two_beats.settings_along(start, signs, two_beats.Bench("step", (66,)))
    assert [one.turn for one in step] == [4, 2, 2, 0, 0]
    by_sign = two_beats.settings_along(start, signs, two_beats.Bench("sign", (1, 10, 0, 0)))
    assert [one.turn for one in by_sign] == [4, 14, 14, 15, 15]
    flipped = two_beats.settings_along(start, signs, two_beats.Bench("skip"))
    assert [one.skip for one in flipped] == [False, True, True, False, False]
    assert two_beats.settings_along(start, signs, two_beats.Bench()) == [start] * 5
    with pytest.raises(ValueError):
        two_beats.Bench("step")


def test_the_bench_of_a_word():
    assert two_beats.bench_sign("shckheody") == "k"
    assert two_beats.bench_sign("octhody") == "t"
    assert two_beats.bench_sign("chedy") == ""
    assert two_beats.bench_sign("cphocthy") == "p"


def test_the_beats_take_turns_and_a_bench_may_turn_the_order():
    counted = [True, True, False, True, True]

    assert two_beats.beats_along(counted, two_beats.OUTER) == [0, 1, None, 0, 1]
    assert two_beats.beats_along(counted, two_beats.WINDOW) == [1, 0, None, 1, 0]
    benched = [False, False, False, True, False]
    assert two_beats.beats_along(counted, two_beats.OUTER, benched, flips=True) == [0, 1, None, 1, 0]
    assert two_beats.beats_along(counted, two_beats.OUTER, benched, flips=False) == [0, 1, None, 0, 1]


def test_the_tails_of_an_item_with_and_without_its_o():
    oteeody = ("o", "t", "e", "e", "o", "d", "y")

    assert two_beats.tails(oteeody, skip=False)["eody"] == {3}
    assert two_beats.tails(oteeody, skip=True)["edy"] == {3}
    assert two_beats.tails(oteeody, skip=True)["dy"] == {4, 5}
    assert "" not in two_beats.tails(("o",), skip=True)
