import sys
import math
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import word_parts  # noqa: E402
import wheel_part_gate as gate  # noqa: E402
import wheel_ring3_parts as r3  # noqa: E402

RING = ["daiin", "o", "l", "aiin", "y", "okeeod"]


def test_knock_out_drops_the_item_and_its_pairs():
    whole = r3.ring_inventory(RING, "pair")
    assert ("o", "l") in whole and ("l", "o") in whole
    knocked = r3.ring_inventory(RING, "pair", frozenset({2}))
    assert ("l",) not in knocked and ("o", "l") not in knocked and ("l", "a", "i", "n") not in knocked
    assert ("o",) in knocked and ("a", "i", "n", "y") in knocked


def test_writers_name_the_items_and_neighbour_pairs():
    who = r3.writers(RING, "pair")
    assert who[("o",)] == ["1:o"]
    assert who[("o", "l")] == ["1+2:o l"]
    assert who[("l", "o")] == ["2+1:l o"]


def test_null_two_keeps_lengths_when_the_pool_has_them():
    pool = ["k", "r", "s", "d", "ar", "ol", "dy", "chey", "okal", "shkeal", "dal"]
    texts = ["o", "d", "dal", "okal"]
    out = r3.length_matched(texts, pool, random.Random(5))
    assert [len(gate.UNIT.findall(t)) for t in out] == [len(gate.UNIT.findall(t)) for t in texts] == [1, 1, 2, 3]
    assert all(t in pool for t in out) and len(set(out)) == 4


def test_lost_counts_the_tokens_a_part_alone_holds_up():
    words = Counter({word_parts.split(("a", "i", "n")): 3, word_parts.split(("o", "k", "y")): 7})
    inv = r3.ring_inventory(RING, "exact")
    lost = r3.lost(gate.leveled(words, "exact"), inv)
    assert lost[("a", "i", "n")] == 3
    assert lost[("k",)] == 0 and lost[("o",)] == 0


def test_the_plant_puts_the_commonest_parts_on_one_unit_items():
    words = Counter({(("q", "o"), ("k",), ("e", "d", "y")): 9, ((), ("ch",), ("o", "l")): 4})
    plant = r3.planted(RING, words)
    assert plant[0] == "daiin" and plant[5] == "okeeod"
    assert plant[1:5] == ["qo", "k", "edy", "ch"]


def test_z_is_undefined_without_spread():
    assert math.isnan(r3.z(0.3, [0.2, 0.2, 0.2]))
    assert abs(r3.z(0.3, [0.1, 0.3]) - 1.0) < 1e-9
