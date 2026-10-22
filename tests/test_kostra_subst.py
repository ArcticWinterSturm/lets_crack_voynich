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
    table = [(("o", "d"),), (("d", "a", "r"),), None, (("o", "d"),)]
    index = p4s.SubstitutedIndex(table, p4s.partners_of(p4s.mark_pairs(), {}))
    assert index.get(("d", "d")) == (0, 3)
    assert index.get(("o", "o")) == (0, 3)
    assert index.get(("e", "d")) is None
    assert index.get(("d", "r", "a"), ()) == (1,)
    assert index.get(("first", ("r", "r"))) == (1,)
    assert index.get(("last", ("d", "a"))) == (1,)


def test_every_reading_of_a_piece_answers_and_the_a_family_is_one_unit():
    table = [(("s", "e", "e"), ("e", "s", "e"), ("d", "e", "e")), (("o", "aiin"),)]
    index = p4s.SubstitutedIndex(table, p4s.partners_of(p4s.mark_pairs(), {}))
    assert index.get(("e", "s", "e")) == (0,)
    assert index.get(("y", "e", "e")) == (0,)
    assert index.get(("o", "aiin")) == (1,)
    assert index.get(("o", "a")) is None


def test_the_targets_are_read_in_units():
    words = ki.target_words(ki.TARGETS["ykeeschem"], {})
    assert words == [("o", "t", "e", "e", "e", "o", "d", "aiin"), ("e", "e", "t", "y"), ("y", "k", "e", "e", "s", "e", "e", "e", "m")]
    assert p4s.target_length() == 21


def test_old_names_and_the_glyph_runs_are_refused(monkeypatch):
    with pytest.raises(ValueError, match="glyph alphabet"):
        ki.main()
    with pytest.raises(ValueError, match="glyph alphabet"):
        kv.main()
    monkeypatch.setattr(sys, "argv", ["x", "--job", "kostra_p4s_k2c23copy4whole_words", "--check"])
    for name in PATCHED:
        monkeypatch.setattr(ki, name, getattr(ki, name))
    with pytest.raises(ValueError, match="glyph alphabet"):
        p4s.main()


@pytest.mark.parametrize("planted", [0, 1])
def test_planted_inscriptions_with_an_error_of_the_scribe_are_found(installed, planted):
    installed("words")
    base = kostra.Skeleton(2, "23", "copy", 3, "whole", reach="nearest")
    found = [p4s.control(base, turn, variant, p4s.mark_pairs(), planted, 1) for turn in kostra.TURNS for variant in kostra.seam_variants()[:3]]
    assert all(c["found"] for c in found), found
    assert all(bool(c["error"]) == bool(planted) for c in found)


def test_one_error_only_adds_composing_starts(installed):
    installed("words")
    sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 5, empty=True, reach="nearest")
    device = p4s.substituted(kostra.Device(sk), p4s.partners_of(p4s.mark_pairs(), {}))
    targets = [ki.target_words(t, {}) for t in ki.TARGETS.values()]
    clean, tolerant = p4s.count_hits(device, sk, targets, 0), p4s.count_hits(device, sk, targets, 1)
    for a, b in zip(clean, tolerant):
        assert all(b[k] >= v for k, v in a.items() if k not in ("open", "impossible"))


def test_a_left_out_piece_is_found_only_with_an_error():
    sk = kostra.Skeleton(2, "23", "copy", 4, "whole", "line", 0, empty=True, reach="nearest")
    device = kostra.Device(sk)
    items = [i for i in device.writing if device.tables[0][i] and len(device.tables[0][i]) >= 3][:2]
    assert len(items) == 2 and not device.silent[0]
    reading = ("abc",)
    target = [tuple(u for i in items[:2] for u in device.tables[0][i])]
    options = [kostra.variants(target, 0, sk, kostra.seam_tables())]
    assert p4s.composes(device, sk, 0, reading, options, {}, 0) == "no"
    assert p4s.composes(device, sk, 0, reading, options, {}, 1) == "yes"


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
    found = [p4s.control(base, turn, variant, p4s.mark_pairs(), 0, 0) for turn in kostra.TURNS for variant in kostra.seam_variants()[:4]]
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


def test_a_device_that_writes_nothing_is_impossible_not_a_crash(installed):
    installed("words")
    base = kostra.Skeleton(2, "23", "copy", 4, "proj_below")
    sk = kostra.Skeleton(2, "23", "copy", 4, "proj_below", "vword", 0, empty=True)
    device = kostra.Device(sk)
    assert not device.writing
    record = p4s.measure(sk, device, p4s.mark_pairs(), 1)
    assert record["null_tables"] == [0, 0, 0] and all(h.get("impossible") for h in record["manuscript"])
    control = p4s.control(base, "vword", kostra.seam_variants()[0], p4s.mark_pairs(), 1, 1)
    assert control["found"] is None and "impossible" in control["why"]
