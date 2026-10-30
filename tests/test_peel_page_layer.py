import numpy
import pytest
import random
from analysis.stranka import peel_page_layer as ppl

from collections import Counter

WORDS = "ckhy kchy keey chky qokeedy qokedy chol ol daiin dain daiiin shedy sheedy chedy ckhckhy qoteedy pchedy fchedy otaiin okar ytchey qokshy".split()


@pytest.mark.parametrize(
    "word, layer, peeled",
    [
        ("daiiin", "L1", "dain"),
        ("chedy", "L2", "Edy"),
        ("chedy", "L1", "EEEdy"),
        ("qokeedy", "L3", "qok*dy"),
        ("qoteedy", "L4", "qoK*dy"),
        ("fchedy", "L5", "P*dy"),
        ("qokeedy", "L6", "K*"),
        ("ol", "L6", "∅"),
        ("chol", "L6", "E"),
        ("sheedy", "L3", "Sdy"),
        ("chedy", "D", "dy"),
    ],
)
def test_layers(word, layer, peeled):
    assert "".join(ppl.peel(ppl.parse(word), layer)) == peeled


def test_three_forms_merge_at_l3_not_before():
    forms = ("ckhy", "kchy", "keey", "chky")
    assert len({ppl.peel(ppl.parse(w), "L2") for w in forms}) == 3
    assert len({ppl.peel(ppl.parse(w), "L3") for w in forms}) == 1


def test_parse_round_trip():
    for w in WORDS:
        assert ppl.parse(ppl.to_eva(ppl.parse(w))) == ppl.parse(w)


@pytest.mark.parametrize("layer", ppl.LAYERS)
def test_machine_peels_back_to_its_base(layer):
    inventory = ppl.Inventory.of(WORDS * 3)
    machine = ppl.Machine(layer, inventory, dict.fromkeys(ppl.SHARE, 0.5), random.Random(1))
    for w in WORDS:
        base = ppl.peel(ppl.parse(w), layer)
        for page in range(6):
            assert ppl.peel(ppl.parse(machine.dress(base, str(page))), layer) == base


def test_random_merge_keeps_block_sizes_inside_edge_classes():
    lines = [WORDS[i : i + 6] for i in range(0, len(WORDS) - 6, 2)] * 3
    pairs = ppl.Pairs(ppl.Sample(lines, ["p"] * len(lines), "L3"))
    merged = pairs.random_merge(random.Random(2))
    peel_sizes = sorted(Counter(pairs.peel_map.tolist()).values())
    assert sorted(Counter(merged.tolist()).values()) == peel_sizes
    for blocks in pairs.edge_blocks:
        members = [t for b in blocks for t in b]
        assert sorted(Counter(merged[members].tolist()).values()) == sorted(len(b) for b in blocks)


def test_link_seen_and_permutation_kills_it():
    rng = random.Random(3)
    cycle = ["qokeedy", "daiin", "chol", "shedy", "otaiin"]
    lines = [[cycle[(k + j) % 5] for j in range(8)] for k in range(200)]
    sample = ppl.Sample(lines, [str(k // 20) for k in range(200)], "L3")
    pairs = ppl.Pairs(sample)
    e, _, z = pairs.excess(pairs.peel_map, numpy.random.default_rng(4), 10)
    assert e > 1.5 and z > 10
    shuffled = [rng.sample(line, len(line)) for line in lines]
    pairs = ppl.Pairs(ppl.Sample(shuffled, sample.pages, "L3"))
    assert abs(pairs.excess(pairs.peel_map, numpy.random.default_rng(5), 10)[2]) < 4
