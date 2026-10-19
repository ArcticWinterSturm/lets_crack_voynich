import sys
import random
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra  # noqa: E402
import kostra_gate as gate  # noqa: E402

SMALL_LAYOUT = [[[6, 7, 5], [8]], [[6, 6]]]


def test_piece_counts_lists_every_way_to_split_a_word():
    pieces = frozenset({("o",), ("k",), ("o", "k"), ("e",)})
    assert gate.piece_counts(("o", "k", "e"), pieces, 2) == {2, 3}
    assert gate.piece_counts(("o", "k"), pieces, 2) == {1, 2}
    assert gate.piece_counts(("a",), pieces, 2) == set()


def test_a_plant_is_covered_wholly_and_noise_takes_some_of_it_away():
    sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 3, reach="nearest")
    device = kostra.Device(sk)
    rng = random.Random(1)
    text, _, empty = gate.plant(device, sk, SMALL_LAYOUT, rng)
    assert not empty
    assert gate.coverage(device, gate.words_of(text), 2, 4) == (1.0, 1.0)
    noisy = gate.words_of(gate.with_noise(text, 0.5, rng))
    assert gate.coverage(device, noisy, 2, 4)[0] < 1.0


def test_a_device_with_silent_letters_is_covered_from_one_piece_up():
    sk = kostra.Skeleton(2, "23", "copy", 3, "first1", "vword", 3, reach="nearest")
    device = kostra.Device(sk)
    text, _, empty = gate.plant(device, sk, SMALL_LAYOUT, random.Random(1))
    assert empty
    assert gate.coverage(device, gate.words_of(text), 1, 4)[0] == 1.0
    assert gate.coverage(device, gate.words_of(text), 2, 4)[0] < 1.0


def test_a_word_outside_the_group_does_not_count():
    sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 3, reach="nearest")
    device = kostra.Device(sk)
    text, _, _ = gate.plant(device, sk, SMALL_LAYOUT, random.Random(2))
    words = gate.words_of(text)
    one_wide, _ = gate.coverage(device, words, 2, 4)
    one_narrow, _ = gate.coverage(device, words, 4, 4)
    assert one_wide == 1.0
    assert one_narrow < one_wide


def test_the_verdict_needs_coverage_and_shape():
    assert gate.verdict_of(0.95, 0.8, 24, [9, 11], 36) == ("IN", "goes to the floors")
    assert gate.verdict_of(0.30, 0.8, 24, [9, 11], 36)[0] == "OUT"
    assert gate.verdict_of(0.95, 0.8, 7, [5, 7], 36) == ("OUT", "shape 7/36 under half the measures")
    assert gate.verdict_of(0.95, 0.8, 20, [20, 11], 36) == ("OUT", "shape 20/36 not above the shuffled wheel (20)")


def test_a_device_that_writes_nothing_cannot_hold_the_alphabet():
    assert not gate.holds_the_alphabet(kostra.Device(kostra.Skeleton(2, "23", "copy", 4, "proj_below", "vword", 1)))
    assert gate.holds_the_alphabet(kostra.Device(kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 1, reach="nearest")))


@pytest.mark.integration
def test_four_whole_items_per_word_cover_almost_none_of_the_manuscript():
    sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 1, group="4", form="A", reach="nearest")
    one, any_setting = gate.coverage(kostra.Device(sk), gate.manuscript_words("A", "strip", "asis", "asis"), 4, 4)
    assert one < 0.05
    assert any_setting < 0.2


def test_group_word_writes_one_plain_word_per_written_word_and_covers_itself():
    sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 3, reach="nearest", group="word")
    device = kostra.Device(sk)
    rng = random.Random(4)
    text, key, empty = gate.plant(device, sk, SMALL_LAYOUT, rng)
    assert not empty
    assert " " not in key
    lengths = [len(w) for paragraph in text for line in paragraph for w in line]
    assert min(lengths) >= 1 and max(lengths) <= kostra.WORD_LETTERS * device.longest
    assert gate.coverage(device, gate.words_of(text), 1, kostra.WORD_LETTERS) == (1.0, 1.0)


def test_plain_text_keeps_whole_words_with_spaces():
    text = kostra.plain_text(kostra.plain_language(), 50, random.Random(1))
    words = text.split()
    assert len(words) >= 8
    assert all(1 <= len(w) <= kostra.WORD_LETTERS for w in words)
    assert len(text.replace(" ", "")) >= 50
