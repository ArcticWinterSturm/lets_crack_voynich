"""dial_foursome: a procedure writes all of its own text under the turn that wrote it and less under another, a letter is set in the quarter its place in the foursome gives."""

from __future__ import annotations

import random

import pytest

from analysis.kolo import dial_sieve as ds
from analysis.kolo import dial_sweep as sweep
from analysis.kolo import dial_foursome as foursome

KEY = "1.4.110.35+60"
WORDS = 80
ROUND = (0, 1, 2, 3)


@pytest.fixture(scope="module")
def written() -> foursome.planted.Plant:
    return foursome.write(sweep.grown_of(KEY), random.Random(7), WORDS, ROUND, foursome.ON)


def test_the_procedure_writes_all_of_its_text_under_the_true_turn_and_less_under_another(written):
    row = foursome.judged(KEY, written.text, foursome.ON, foursome.turns_of("different", foursome.ON))

    assert row.open == WORDS
    assert row.in_rows["1234"] == WORDS
    assert max(count for name, count in row.in_rows.items() if name != "1234") < WORDS
    assert row.free == WORDS


def test_the_count_anew_at_a_word_reads_its_own_text_and_not_the_other_count():
    plant = foursome.write(sweep.grown_of(KEY), random.Random(7), WORDS, ROUND, foursome.WORD)
    turns = foursome.turns_of("different", foursome.WORD)

    assert foursome.judged(KEY, plant.text, foursome.WORD, turns).in_rows["1234"] == WORDS
    assert foursome.judged(KEY, plant.text, foursome.ON, foursome.turns_of("different", foursome.ON)).in_rows["1234"] < WORDS


def test_a_piece_in_a_quarter_has_the_dial_of_its_own_disc_there():
    pieces = sweep.pieces_of(sweep.grown_of(KEY), ds.SIGN)
    inside = foursome.in_quarters(pieces)

    for quarter, cut in enumerate(inside):
        for ring, axis in zip(ds.DISCS, (1, 0)):
            for _, where in cut[ring]:
                places = where.any(axis=axis).nonzero()[0]
                assert set(places // sweep.SIGNS) == {quarter}
    for ring in ds.DISCS:
        for piece, where in pieces[ring]:
            parts = [found for cut in inside for other, found in cut[ring] if other == piece]
            assert (sum(part.astype(int) for part in parts) == where).all()


def test_the_turns_with_the_count_running_on_are_one_of_every_set_of_rotations():
    on = foursome.turns_of("different", foursome.ON)
    word = foursome.turns_of("different", foursome.WORD)

    assert len([turn for turn in on if len(set(turn)) == 4]) == 6
    assert len([turn for turn in word if len(set(turn)) == 4]) == 24
    assert sum(foursome.is_round(foursome.name_of(turn)) for turn in on) == 2
    assert sum(foursome.is_round(foursome.name_of(turn)) for turn in word) == 8
    assert len(foursome.turns_of("all", foursome.ON)) == 70


def test_a_turn_is_four_quarters():
    assert foursome.turn_of("1432") == (0, 3, 2, 1)
    with pytest.raises(ValueError):
        foursome.turn_of("1235")


@pytest.fixture
def ring_1_turns():
    sweep.lay_out("1|2|34")
    yield
    sweep.lay_out("12|3|4")


def test_where_ring_1_turns_the_discs_are_ring_1_and_rings_3_and_4_together(ring_1_turns):
    assert ds.DISCS == (1, 3)
    assert ds.DISC_RINGS == {1: (1,), 3: (3, 4)}
    assert ds.STANDING_RINGS == (2,)
    assert {first.ring for first, _ in ds.dial_pairs()} == {1}
    assert {second.ring for _, second in ds.dial_pairs()} == {3, 4}
    for disc in ds.DISCS:
        for part in ds.parts_of(disc):
            assert part.blade.ring != 2
            assert set(ds.DISC_RINGS[disc]) & {part.blade.marker.ring, part.blade.ring}


def test_no_part_has_its_mark_and_its_ring_on_one_disc(ring_1_turns):
    for disc in ds.DISCS:
        for part in ds.parts_of(disc):
            assert {part.blade.marker.ring, part.blade.ring} != {3, 4}


def test_the_wheel_as_drawn_comes_back_with_its_parts_and_keys(ring_1_turns):
    sweep.lay_out("12|3|4")

    assert ds.DISCS == (3, 4)
    assert ds.STANDING_RINGS == (1, 2)
    assert (len(ds.dial_pairs()), len(ds.parts_of(3)), len(ds.parts_of(4))) == (20, 320, 328)
    assert sweep.grown_of(KEY).key == KEY


def test_a_layout_needs_two_turning_discs_beside_the_row():
    with pytest.raises(ValueError):
        ds.lay_out("1|2|3|4")
    with pytest.raises(ValueError):
        ds.lay_out("12|34")
