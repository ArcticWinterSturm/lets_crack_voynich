import random

import pytest

import lamac_kolo as kolo
import lamac_queue
import lamac_teorie as teorie
from language_model import Language


@pytest.fixture(scope="module")
def rings():
    return kolo.load_rings()


def test_every_piece_of_ring_3_lands_on_a_place_number(rings):
    device = teorie.Teorie(rings, 2, [3])
    assert device.turn_matters
    mapped = 0
    for piece in device.pieces:
        for turn in (0, 5, 16):
            out, code = device.map(piece, 0, turn)
            assert (code == 3 and out[0] in device.signs) or (code == 0 and out == [piece])
            mapped += code == 3
    assert mapped >= 2 * len(device.pieces)
    assert device.over_gap(device.pieces) > 0
    assert teorie.Teorie(rings, 2, [3], "nearest").over_gap(device.pieces) == 0
    assert device.map("q", 0, 0) == (["q"], 0)
    assert len(device.signs) == 17


def test_ring_1_and_open_side_4_do_not_need_the_turn(rings):
    fixed = teorie.Teorie(rings, 2, [1])
    assert not fixed.turn_matters
    for piece in fixed.pieces:
        assert fixed.map(piece, 0, 0) == fixed.map(piece, 0, 9)
    slots = teorie.Teorie(rings, 4, [3])
    assert not slots.turn_matters
    assert all(slots.map(p, 0, 3)[0][0] in slots.signs for p in slots.pieces if slots.map(p, 0, 3)[1] == 3)


def test_the_turn_moves_the_place_of_a_ring_3_item(rings):
    device = teorie.Teorie(rings, 2, [3])
    item = next(i for i in range(len(device.written[3])) if device.place_of(3, i, 0) is not None)
    places = {device.place_of(3, item, turn) for turn in range(kolo.TURNS)}
    assert len(places) >= 10


def test_cut_prefers_the_longest_piece_and_both_rings(rings):
    device = teorie.Teorie(rings, 2, [1, 3])
    whole = device.written[3][0][0]
    assert device.cut(whole) == [whole]
    assert any(ring == 1 for ring, _ in device.item_of.values())


def test_shuffled_keeps_pieces_and_changes_geometry(rings):
    device = teorie.Teorie(rings, 2, [3])
    other = device.shuffled(random.Random(1))
    assert other.pieces == device.pieces and other.signs == device.signs
    assert [t for t, _, _ in other.written[3]] == [t for t, _, _ in device.written[3]]
    assert [s for _, s, _ in other.written[3]] != [s for _, s, _ in device.written[3]]


@pytest.mark.parametrize("walk", ["sign", "word", "graph-sign", "graph-word"])
def test_control_decodes_with_the_planted_turns(rings, walk):
    device = teorie.Teorie(rings, 2, [3])
    lang = Language("ofr", "medieval")
    items, plain_bits, noise, turns, _ = teorie.control_items(lang, device, list(range(6)), random.Random(5), None, walk)
    assert noise < 0.5
    seen = set()
    for row in items:
        for state, pieces in row:
            for p in pieces:
                seen.add(device.map(p, 0, turns[state])[0][0])
    assert len(seen) >= 12


def test_walk_along_the_gazes():
    assert [teorie.quarter_walked(n, "graph-word") for n in range(8)] == [0, 1, 2, 3, 2, 3, 2, 3]
    assert [teorie.quarter_walked(n, "word") for n in range(6)] == [0, 1, 2, 3, 0, 1]


def test_queue_names_theory_jobs():
    assert lamac_queue.job_name(["teorie:", "--open", "4", "--out", "13", "--state", "pageline", "--lang", "latin"]) == "teorie_o4_v13_pageline_latin"
    assert lamac_queue.job_name(["teorie:", "--walk", "graph-sign"]) == "teorie_o2_v3_page_graph-sign_ofr"
    assert lamac_queue.job_name(["teorie:", "--sample", "6", "--moves", "300000"]) == "teorie_o2_v3_page_s6_ofr"


def test_control_pieces_come_back_to_their_place(rings):
    device = teorie.Teorie(rings, 2, [3])
    lang = Language("ofr", "medieval")
    items, _, noise, turns, _ = teorie.control_items(lang, device, [0, 0, 1, 1, 2, 2], random.Random(5))
    assert noise < 0.35
    by_symbol = {}
    for row in items:
        for state, pieces in row:
            for p in pieces:
                assert device.cut(p) == [p]
                by_symbol.setdefault((state, p), set()).add(device.map(p, 0, turns[state])[0][0])
    assert all(len(v) == 1 for v in by_symbol.values())


def test_initial_turns_recover_the_planted_turns_up_to_a_shift(rings):
    device = teorie.Teorie(rings, 2, [3])
    lang = Language("ofr", "medieval")
    items, _, _, planted, _ = teorie.control_items(lang, device, [s for s in range(3) for _ in range(30)], random.Random(5))
    guessed = device.initial_turns(items, 3, None)
    assert len({(g - p) % kolo.TURNS for g, p in zip(guessed, planted)}) == 1


def test_projection_pieces_match_the_hand_reading(rings):
    device = teorie.Projection(rings)
    by_sign = {}
    for (t, _, _), c in zip(device.ring4, device.chunks):
        by_sign.setdefault(t, []).append(c)
    assert "oke" in by_sign["e"]
    assert "eod" in by_sign["f"]
    assert any(c.endswith("she") or c.startswith("she") for c in by_sign["aiin"])
    assert device.cut("okeeod") == ["oke", "eod"]
    assert device.turn_matters and device.out_rings == [4]
    assert len(device.shuffled(random.Random(1)).written[4]) == len(device.ring4)


def test_item_steps_and_line_turn(rings):
    steps = teorie.item_steps(rings[3])
    assert steps[0] == 0 and 1 <= steps[1] <= 5
    kolo.LINE_STEPS = steps
    try:
        assert kolo.line_turn(3, 1) == (3 + steps[1]) % kolo.TURNS
        kolo.set_line_step(2)
        assert kolo.line_turn(3, 2) == 7
    finally:
        kolo.LINE_STEPS = None
    assert kolo.line_turn(3, 1) == 4
    assert lamac_queue.job_name(["teorie:", "--pieces", "projection", "--click", "item3", "--state", "pageline"]) == "teorie_o2_v3_pageline_proj_item3_ofr"
    assert lamac_queue.job_name(["teorie:", "--click", "search", "--state", "pageline", "--sample", "6"]) == "teorie_o2_v3_pageline_search_s6_ofr"

