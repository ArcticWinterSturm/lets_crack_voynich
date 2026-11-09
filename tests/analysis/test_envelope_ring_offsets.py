import math
import random
import itertools
from collections import Counter

import numpy as np

from box.wheel import envelope
from box.sources import manuscript
from analysis.kolo import envelope_ring_offsets as ero


def enumerated(variants: tuple) -> dict[str, tuple[Counter, Counter]]:
    found = [d for variant in variants for d in variant.decompositions()]
    fewest = min(d.size for d in found)
    least = min(d.cost for d in found)
    ids = ero.piece_ids()
    out = {}
    for name, weights in (
        ("weighted", [math.exp(fewest - d.size) for d in found]),
        ("cheapest", [float(d.cost == least) for d in found]),
    ):
        total = sum(weights)
        pairs, singles = Counter(), Counter()
        for d, w in zip(found, weights):
            taken = [ids[piece.letters] for piece in d.pieces]
            for i in taken:
                singles[i] += w / total
            for i, j in itertools.combinations(taken, 2):
                pairs[i, j] += w / total
        out[name] = (pairs, singles)
    return out


def test_the_lattice_sums_equal_the_listed_decompositions() -> None:
    for word in manuscript.page("f58r").words()[:60]:
        variants = tuple(envelope.decompose_spellings(word.variants))
        if all(variant.fewest() is None for variant in variants):
            assert all(record is None for record in ero.records_of(variants).values())
            continue
        listed = enumerated(variants)
        found = ero.records_of(variants)
        for name in ("weighted", "cheapest"):
            pairs, singles = listed[name]
            got = found[name]
            assert {k for k, v in pairs.items() if v > 1e-12} == set(got.pairs)
            assert all(abs(pairs[k] - got.pairs[k]) < 1e-9 for k in got.pairs)
            assert all(abs(singles[k] - got.pieces[k]) < 1e-9 for k in got.pieces)
        count = sum(variant.count() for variant in variants)
        assert (found["unique"] is not None) == (count == 1)


def test_a_family_boundaries_of_a_planted_word() -> None:
    assert ero.a_family_inner(tuple("daiin")) == frozenset({2, 3, 4})
    assert ero.a_family_inner(tuple("oaly")) == frozenset({2})
    assert ero.a_family_inner(tuple("oaiy")) == frozenset()


def test_the_crackers_units_as_letters() -> None:
    assert ero.units_to_letters(["@169;v", "[k]", "ch"]) == [
        chr(envelope.PRIVATE_USE + 169),
        "v",
        "e",
        "k",
        "e",
        "ch",
    ]


def test_a_pair_on_one_thread_lands_on_the_offset_of_its_discs() -> None:
    ids = ero.piece_ids()
    hists = ero.piece_hists(ero.place_angles())
    one = [p for p, places in enumerate(ero.place_angles()) if len(places) == 1]
    first = next(p for p in one if ero.place_angles()[p][0][0] == 1)
    second = next(p for p in one if ero.place_angles()[p][0][0] == 3)
    entries = ero.Entries(
        1,
        np.array([0]),
        np.array([first]),
        np.array([second]),
        np.array([1.0]),
        np.zeros((1, len(ids))),
        1,
        1,
    )
    found = ero.pair_hists(entries, hists)[0, ero.PAIRS.index((1, 3))]
    expected = (
        ero.place_angles()[second][0][2] - ero.place_angles()[first][0][2]
    ) % 360
    assert (
        abs(found.argmax() * ero.DEGREES - expected // ero.DEGREES * ero.DEGREES)
        <= ero.DEGREES
    )
    assert abs(found.sum() - 1.0) < 1e-9


def test_the_within_unit_deal_keeps_every_unit_its_pieces() -> None:
    entries = ero.Entries(
        2,
        np.array([0, 0, 0, 1, 1]),
        np.array([1, 2, 3, 4, 5]),
        np.array([10, 20, 30, 40, 50]),
        np.ones(5),
        np.zeros((2, 60)),
        5,
        5,
    )
    dealt = ero.shuffled_second(entries, np.random.default_rng(random.randrange(1000)))
    assert sorted(dealt[:3]) == [10, 20, 30]
    assert sorted(dealt[3:]) == [40, 50]
