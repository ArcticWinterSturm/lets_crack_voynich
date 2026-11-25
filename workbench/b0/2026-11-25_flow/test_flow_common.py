"""
flow_common.py: the place it starts from, the writer against the reader, a wheel redrawn with no error.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_flow timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-11-25_flow/test_flow_common.py -q
"""

from __future__ import annotations

import random

import numpy as np

import flow_common as flow

DEMO = flow.Config("A", 4, flow.X3, "firstrow", "droprow", "item")
STATION = 3 * flow.SIGNS + 3


def test_station_r_of_quarter_4_writes_the_line_of_f66r() -> None:
    words = flow.table(flow.drawn(), DEMO)[STATION]

    assert flow.place_name(STATION) == "r q4"
    assert {"qokeeody", "qokeody", "qokar"} <= set(words)
    assert abs(words.index("qokeeody") - words.index("qokeody")) == 1


def test_counts_under_qokar_are_the_signs_of_the_row() -> None:
    wheel = flow.drawn()
    item, first, last = flow.under(wheel, 1, np.zeros(1), wheel.row[[STATION]])

    assert wheel.rings[1][item[0]].text == "qokar"
    assert (first[0], last[0]) == (3, 1)


def test_reader_gets_back_what_the_writer_wrote() -> None:
    words = flow.table(flow.drawn(), DEMO)
    signs = [random.Random(1).randrange(flow.SIGNS) for _ in range(200)]
    for family, step, policy in (("A", 0, "q2"), ("A", 1, "alt"), ("B1", -1, "alt"), ("B1", 0, "free")):
        written = flow.written(words, family, STATION, step, policy, signs, random.Random(2))
        for t, (word, sign) in enumerate(zip(written, signs)):
            left = flow.read(words, family, STATION, step, policy, word, t)
            assert (sign in left) == bool(word)


def test_unique_masks_agree_with_the_reader() -> None:
    words = flow.table(flow.drawn(), DEMO)
    alone, lost, _ = flow.unique_masks(flow.numbered(words))
    for sign in range(flow.SIGNS):
        word = words[STATION][flow.SIGNS + sign]
        left = flow.read(words, "A", STATION, 0, "q2", word, 0)
        assert alone[STATION, flow.SIGNS, sign] == (left == {sign})
        assert lost[STATION, flow.SIGNS, sign] == (word == "")


def test_a_wheel_redrawn_with_no_error_writes_the_same() -> None:
    wheel = flow.drawn()
    other = flow.redrawn(wheel, random.Random(3), 0.0)

    assert flow.table(other, DEMO) == flow.table(wheel, DEMO)
    assert flow.table(flow.redrawn(wheel, random.Random(3), 0.5), DEMO) != flow.table(wheel, DEMO)


def test_dealt_wheel_keeps_the_items_and_the_beaks() -> None:
    wheel, other = flow.drawn(), flow.dealt(1)
    for ring in flow.OUTPUT_RINGS:
        assert sorted(item.text for item in wheel.rings[ring]) == sorted(item.text for item in other.rings[ring])
    for dial in (flow.V4, flow.V3):
        assert other.rings[dial.ring][dial.place].text == "v"
