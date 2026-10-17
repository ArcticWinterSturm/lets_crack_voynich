import sys
import random
from pathlib import Path
from collections import Counter

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra  # noqa: E402
import kostra_inscription as ki  # noqa: E402
import kostra_inscription_subst as p4s  # noqa: E402
import kostra_inscription_variants as kv  # noqa: E402

PATCHED = ("FAMILY", "readings", "key_search", "fits", "rosetta_covers", "print_rules", "TARGETS", "null_targets", "UNKNOWN")


@pytest.fixture
def installed(monkeypatch):
    def install(mode):
        for name in PATCHED:
            monkeypatch.setattr(ki, name, getattr(ki, name))
        kv.install("main", mode)

    return install


def test_the_pairs_are_read_off_the_groups_of_rings_1_and_3():
    pairs = {"-".join(sorted(p)) for p in p4s.mark_pairs()}
    assert pairs == {"a-r", "d-l", "d-o", "f-o", "f-y", "k-o", "l-m", "l-o", "o-v", "r-v", "s-v", "s-y"}


def test_folding_merges_partners_and_drops_a_pair_folded_into_one_glyph():
    partners = p4s.partners_of({frozenset("sr"), frozenset("sy"), frozenset("ar")}, {"s": "r"})
    assert partners == {"r": frozenset("ya"), "y": frozenset("r"), "a": frozenset("r")}


def test_a_stretch_matches_a_piece_up_to_the_table():
    table = [("o", "d"), ("d", "a", "r"), None, ("o", "d")]
    index = p4s.SubstitutedIndex(table, p4s.partners_of(p4s.mark_pairs(), {}))
    assert index.get(("d", "d")) == (0, 3)
    assert index.get(("o", "o")) == (0, 3)
    assert index.get(("e", "d")) is None
    assert index.get(("d", "r", "a"), ()) == (1,)
    assert index.get(("first", ("r", "r"))) == (1,)
    assert index.get(("last", ("d", "a"))) == (1,)


def test_a_null_table_keeps_the_number_of_pairs_and_the_degrees():
    partners = p4s.partners_of(p4s.mark_pairs(), {})
    alphabet = sorted(set("abcdefghiklmnopqrstvxy"))
    null = p4s.random_table(partners, alphabet, random.Random(3))
    degrees = lambda t: sorted(len(v) for v in t.values())  # noqa: E731
    assert degrees(null) == degrees(partners) and null != partners
    assert sum(map(len, null.values())) == sum(map(len, partners.values()))


@pytest.mark.parametrize("mode", ["words", "merged"])
def test_planted_inscriptions_with_replaced_glyphs_are_found(installed, mode):
    installed(mode)
    base = kostra.Skeleton(2, "23", "copy", 4, "whole")
    found = [p4s.control(base, turn, variant, p4s.mark_pairs()) for turn in kostra.TURNS for variant in kostra.seam_variants()[:4]]
    assert all(c["found"] for c in found), found
    assert sum(c["replaced"] for c in found) > 0


def test_the_table_only_adds_composing_starts(installed):
    installed("words")
    sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 5, empty=True)
    device = kostra.Device(sk)
    targets = [ki.target_words(t, {}) for t in ki.TARGETS.values()]
    plain = ki.count_hits(device, sk, targets, False)
    table = ki.count_hits(p4s.substituted(device, p4s.partners_of(p4s.mark_pairs(), {})), sk, targets, False)
    empty = ki.count_hits(p4s.substituted(device, {}), sk, targets, False)
    assert empty == plain
    for a, b in zip(plain, table):
        assert all(b[k] >= v for k, v in Counter(a).items() if k != "open")


def test_abbreviation_plants_give_the_unknowns_an_item(monkeypatch):
    for name in PATCHED:
        monkeypatch.setattr(ki, name, getattr(ki, name))
    kv.install("abbr", "words")
    base = kostra.Skeleton(4, "23", "copy", 4, "first2")
    found = [ki.control(base, turn, variant) for turn in kostra.TURNS for variant in kostra.seam_variants()[:3]]
    assert any("Z" in c.get("reading", "") for c in found), found
    assert all(c["found"] or c["why"] for c in found), found
