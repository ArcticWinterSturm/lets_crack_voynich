import random
from box.wheel import atlas
from collections import Counter
from analysis.kolo import wheel_atlas as wa
from analysis.kolo import wheel_atlas_rules as rules


def test_shuffled_wheel_keeps_the_inventory_and_ring_sizes():
    wheel = atlas.load_wheel()
    other = rules.shuffled(wheel, random.Random(1), row=True)
    for ring in atlas.RING_ORDER:
        assert len(other.by_ring[ring]) == len(wheel.by_ring[ring])
        assert Counter(i.text for i in other.by_ring[ring]) == Counter(i.text for i in wheel.by_ring[ring])
    row = other.by_ring["2"]
    assert [i.text for i in row[:17]] == [i.text for i in row[17:34]]
    assert [i.text for i in row[:17]] != [i.text for i in wheel.by_ring["2"][:17]]


def test_frame_rule_reads_the_two_examples_of_ring_3():
    wheel = atlas.load_wheel()
    pairs = rules.mark_pairs(wheel)
    for word in ("okeeod", "lkeeol"):
        found = rules.frame_rules(atlas.word_readings((word,), False), pairs)
        assert found and found[0][0] == "frame from a pair of marks", word
    assert not rules.frame_rules(atlas.word_readings(("daiin",), False), pairs)


def test_same_item_rule_holds_for_a_word_cut_inside_one_item():
    wheel = atlas.load_wheel()
    index = atlas.PieceIndex(wheel)
    run = wa.decompose(atlas.word_readings(("okeeod",), False), index, backward=False, letters=True)
    found = dict(rules.rules_of(run.kept, index, rules.Relations(wheel)))
    assert run.best == (0, 1)
    assert "same item" not in found or found["same item"]


def test_strip_produced_removes_e_and_initial_q():
    readings = atlas.word_readings(("qokeedy",), False)
    stripped = rules.strip_produced(readings)
    assert all("e" not in r.units and r.units[0] != "q" for r in stripped)
    assert any(r.units == ("o", "k", "d", "y") for r in stripped)


def test_greedy_cover_counts_rules():
    measured = rules.Measured({"a": {"w1": 5, "w2": 3}, "b": {"w3": 2}, "c": {"w1": 5}}, {"w1": 2, "w2": 2, "w3": 2}, 0, 0, {})
    assert rules.greedy(measured, 10) == (1, 1, 2)


def test_relation_masks_agree_with_the_atlas_relation():
    wheel = atlas.load_wheel()
    relations = rules.Relations(wheel)
    rng = random.Random(3)
    for _ in range(300):
        a, b = rng.choice(wheel.items), rng.choice(wheel.items)
        rel = atlas.relation(atlas.Place(a, 0, 0, 1, False), atlas.Place(b, 0, 0, 1, False), wheel)
        mask = relations.mask(a, b)
        assert bool(mask & 1) == rel["same_item"]
        assert bool(mask & 2) == (rel["delta_items"] is not None and abs(rel["delta_items"]) == 1)
        assert bool(mask & 4) == rel["same_ray"]
        assert bool(mask & 8) == (rel["same_row_place"] and rel["delta_row_places"] != 0)
        for k, delta in enumerate(rules.ROW_DELTAS):
            assert bool(mask & (1 << (4 + k))) == (rel["delta_row_places"] == delta)
