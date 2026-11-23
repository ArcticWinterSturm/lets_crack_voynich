"""autokey_orders: the orders as data, the language over their classes as the battery counts it, members and parts, the summary."""

from __future__ import annotations

import json
import collections

import numpy as np
import pytest

from analysis.slovo import untwist
from analysis.slovo import autokey_orders as family

PLACES = family.PLACES


def test_the_special_places_are_v_and_the_numbered_signs():
    assert family.special() == (4, 9, 12, 13, 16)


def test_the_classes_of_latin17_count_as_the_battery_counts_them():
    classes = family.folded_classes(family.latin17_folding())
    uni, pairs = family.class_counts("latin", classes)
    battery = untwist.language_of("latin")

    assert "".join(one[0] for one in classes) == family.latin17.LETTERS17
    assert np.log2(uni / uni.sum()) == pytest.approx(battery.uni, abs=2e-4)
    assert np.log2(pairs / pairs.sum(1, keepdims=True)) == pytest.approx(battery.pairs, abs=2e-4)


def test_every_order_is_a_partition_on_distinct_places_and_none_twice():
    everything = family.orders()
    by_axis = collections.Counter(order.axis for order in everything)
    seen = set()

    assert everything[0].key == "a000" and everything[0].places == tuple(range(PLACES))
    assert everything[0].classes == family.folded_classes(family.latin17_folding())
    assert len({order.key for order in everything}) == len(everything)
    assert set(by_axis) == set("abcde")
    for order in everything:
        letters = "".join(order.classes)
        assert len(letters) == len(set(letters)) and set(letters) <= set(family.LETTERS)
        assert len(order.classes) == len(order.places) == len(set(order.places)) in (12, PLACES)
        same = (order.language, order.classes, family.canonical(order.places))
        assert same not in seen
        seen.add(same)


def test_the_twelve_classes_lie_on_the_written_places():
    pairs = [order for order in family.orders() if order.classes == family.PAIRS12]

    assert pairs and all(not set(order.places) & set(family.special()) for order in pairs)


def test_a_turn_a_mirror_and_a_step_of_the_row_are_one_order():
    places = tuple(np.random.default_rng(0).permutation(PLACES).tolist())

    assert family.canonical(places) == family.canonical(tuple((3 * place + 5) % PLACES for place in places))
    assert family.canonical(places) == family.canonical(tuple((-place) % PLACES for place in places))
    assert family.canonical(tuple(range(PLACES))) == tuple(range(PLACES))


def test_folding_drops_the_letters_of_no_class():
    folded = family.folder(("a", "bc", "e"))

    assert folded("abcdxe ba!") == "ABBCBA"


def test_planted_letters_stand_on_the_places_of_their_classes():
    order = next(order for order in family.orders() if order.axis == "e")

    places = family.plain_places(order, 500)

    assert len(places) == 500 and set(places.tolist()) <= set(order.places)


def test_members_go_by_text_and_a_part_is_one_text():
    order_count = len(family.orders())
    texts = collections.Counter(member.text for member in family.members())

    assert (
        texts["eight"]
        == texts["four"]
        == texts["zl_a"]
        == texts["zl_b"]
        == order_count * len(family.KS) * len(family.CUTS)
    )
    assert all(len({member.text for member in part}) == 1 for part in family.parts())
    assert sum(len(part) for part in family.parts()) == len(family.members())
    assert family.Member.parsed("e012 k16 front zl_b") == family.Member("e012", 16, "front", "zl_b")


def test_the_battery_runs_on_what_is_found_and_on_the_planted_text_only_when_asked(monkeypatch):
    lines = [[(0, 1), (2,)], [(1, 2)]]
    places = np.zeros((2, 3), dtype=np.int64)
    calls = []

    def read(lines, count, k, uni, chain, starts, rng):
        return family.reader.Judged(5, starts, -4.0, -4.5, np.zeros(starts), 0.5, 0.1, 1, places, None)

    monkeypatch.setattr(family.reader, "text_of", lambda text, cut: (lines, np.zeros(3, dtype=np.int64)))
    monkeypatch.setattr(family.reader, "judged", read)
    monkeypatch.setattr(family.reader, "planted", lambda own, kinds, places, k, rng: own)
    monkeypatch.setattr(family, "plain_places", lambda order, count: np.zeros(count, dtype=np.int64))
    monkeypatch.setattr(
        untwist,
        "judged_by_battery",
        lambda sections, seed=0: calls.append(sections)
        or {"battery": {}, "latin": "", "language": "latin", "A_best": [0.0, 0.0]},
    )
    member = family.Member("a000", 5, "core", "eight")

    quiet = family.judged(member, whole_way=True, plant_battery=False)
    loud = family.judged(member, whole_way=True, plant_battery=True)

    assert quiet["battery"] == {} and quiet["planted"]["battery"] is None
    assert loud["planted"]["battery"] == {} and len(calls) == 3
    assert quiet["read"] == "aa a aa"


def test_the_summary_shows_the_found_member_with_its_reading(tmp_path):
    tests = {
        "A_latin": [1.0, 0.1],
        "C_latin": [-3.3, 50.0],
        "d1": [1.0, 0.0],
        "d2": [0.6, 1.0],
        "E_covered": [0.66, 27.0],
        "E_bits": [-4.7, 90.0],
    }
    hit = {
        "best": -4.9,
        "null": -5.3,
        "above_null": 0.4,
        "above_starts": 0.3,
        "at_best": 3,
        "starts": 10,
        "symbols": 3815,
        "found": True,
        "battery": tests,
        "latin": "in principio erat",
        "language": "latin",
        "A_best": [1.0, 2.0],
        "read": "in principio",
        "seconds": 50,
    }
    miss = hit | {"above_null": 0.01, "found": False, "battery": None, "read": None}
    record = {
        "registration": "r",
        "format": family.FORMAT,
        "part": 0,
        "members": {"a000 k5 core eight": hit, "a000 k6 core eight": miss},
        "finished": True,
    }
    path = tmp_path / "one.json"
    path.write_text(json.dumps(record))

    out = family.describe_summary([path])

    assert "2 members" in out and "in principio" in out
    assert out.index("a000 k5 core eight") < out.index("a000 k6 core eight")
