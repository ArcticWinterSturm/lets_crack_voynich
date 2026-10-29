import sys
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import word_parts  # noqa: E402
import wheel_part_gate as gate  # noqa: E402

RINGS = {1: ["saly", "o", "okeey", "d", "aiin", "ar", "y", "sh"], 2: ["o", "l", "k", "@169;v", "t", "y"]}


def counted(*words: tuple[str, ...]) -> Counter:
    return Counter(word_parts.split(w) for w in words)


def test_words_split_into_start_core_ending():
    assert word_parts.split(("q", "o", "k", "e", "e", "d", "y")) == (("q", "o"), ("k",), ("e", "e", "d", "y"))
    assert word_parts.split(("ch", "o", "l")) == ((), ("ch",), ("o", "l"))
    assert word_parts.split(("d", "a", "i", "n")) == (("d",), (), ("a", "i", "n"))


def test_levels_merge_free_variants_then_the_canon_and_pairs_of_neighbours():
    exact = gate.inventories(RINGS, "exact")
    assert ("ch",) in exact["ring1"] and ("k",) in exact["ring2"]
    assert ("a", "i", "n") in exact["ring1"]
    assert ("e", "e") in gate.inventories(RINGS, "canon")["ring1"]
    pair = gate.inventories(RINGS, "pair")
    assert ("o", "e", "e") not in pair["ring1"]
    assert ("e", "e", "s", "a", "l", "y") in pair["ring1"]
    assert ("y", "o") in pair["ring2"] and ("o", "y") in pair["ring2"]
    assert pair["wheel"] == pair["ring1"] | pair["ring2"]


def test_word_coverage_needs_every_non_empty_part():
    words = counted(("o", "k", "y"), ("o", "k", "e", "d", "y"), ("ch", "a", "i", "n"))
    inv = gate.inventories(RINGS, "exact")["wheel"]
    assert gate.word_coverage(gate.leveled(words, "exact"), inv) == 2 / 3


def test_the_null_keeps_item_lengths_and_the_ring_glyphs():
    null = gate.shuffled_rings(RINGS, random.Random(3))
    for ring, texts in RINGS.items():
        assert [len(gate.UNIT.findall(t)) for t in null[ring]] == [len(gate.UNIT.findall(t)) for t in texts]
        assert sorted(u for t in null[ring] for u in gate.UNIT.findall(t)) == sorted(u for t in texts for u in gate.UNIT.findall(t))


def test_a_plant_of_this_unit_is_covered_wholly_and_noise_takes_some_away():
    rng = random.Random(1)
    words = counted(("q", "o", "k", "e", "e", "d", "y"), ("ch", "o", "l"), ("d", "a", "i", "n"), ("o", "t", "a", "r"), ("p", "ch", "e", "y"))
    for kind, level in (("single", "exact"), ("pair", "pair")):
        plant = gate.planted(words, RINGS, kind, rng)
        inv = gate.inventories(RINGS, level)["wheel"]
        assert gate.word_coverage(gate.leveled(plant, level), inv) == 1.0
        noisy = gate.with_noise(Counter({p: 50 for p in plant}), RINGS, 0.5, rng)
        assert gate.word_coverage(gate.leveled(noisy, level), inv) < 1.0
