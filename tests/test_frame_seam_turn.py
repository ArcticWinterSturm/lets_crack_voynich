import random

import numpy as np
import pytest
from analysis.kolo import frame_seam_turn as fst

GRID = fst.CLICKS


class NoSeams:
    def score(self, mark: str, word: str) -> None:
        return None

    def strong(self, mark: str, word: str) -> bool:
        return False


@pytest.fixture(scope="module")
def wheel():
    return fst.wheel_of_scan()


def test_deal_keeps_items_lengths_and_gaps(wheel):
    ring = wheel[3]
    dealt = fst.deal_ring(ring, random.Random(1))
    assert sorted(item.text for item in dealt.items) == sorted(item.text for item in ring.items)
    assert sum(item.length for item in dealt.items) == pytest.approx(sum(item.length for item in ring.items))
    gaps = [(ring.items[(k + 1) % len(ring.items)].start - ring.items[k].end) % 360 for k in range(len(ring.items))]
    dealt_gaps = [(dealt.items[(k + 1) % len(dealt.items)].start - dealt.items[k].end) % 360 for k in range(len(dealt.items))]
    assert dealt_gaps == pytest.approx(gaps)


def test_marks_over_mark_word_and_gap(wheel):
    table = fst.sign_table(wheel[3])
    mark = next(item for item in wheel[3].items if item.text == "o")
    word = next(item for item in wheel[3].items if item.text == "okeeod")
    angles = np.array([mark.signs[0].middle, word.signs[2].middle])
    assert fst.marks_over(table, angles).tolist() == ["o", ""]


def test_one_disc_more_adds_only_the_pair_of_rings_1_and_2(wheel):
    found = fst.profiles(wheel, NoSeams(), GRID)
    two = fst.scan(found, "12|34", GRID)["frame"]
    three = fst.scan(found, "1|2|34", GRID)["frame"].reshape(GRID, GRID)
    assert three[0] - found[1, 2].frame[0] == pytest.approx(two)


def test_planted_frames_stand_at_the_planted_setting(wheel):
    rng = random.Random(3)
    base = fst.dealt(wheel, rng)
    planted = fst.plant(base, "12|34", (17,), "frame", 6, NoSeams(), GRID, rng)
    assert fst.scan(fst.profiles(planted, NoSeams(), GRID), "12|34", GRID)["frame"][17] >= 6
