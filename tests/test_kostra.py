import sys
import random
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra  # noqa: E402
import lamac_queue  # noqa: E402

BRANCHES = [
    kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 3, empty=True),
    kostra.Skeleton(2, "23", "copy", 3, "half1", "char", 5, "fwd", "overwrite", 1.0, True, "2-4"),
    kostra.Skeleton(2, "23", "copy", 4, "proj_above", "line", 7, "fwd", "prepend", 0.8, True, "3"),
    kostra.Skeleton(4, "34", "copy", 3, "last2", "char", 2, "rev", "overwrite", 1.0, True, "2", pf="merge", rs="merge"),
    kostra.Skeleton(4, "34", "copy", 3, "whole", "vword", 9, "rev", "prepend", 0.6, True, "4", q="keep", form="A"),
    kostra.Skeleton(2, "23", "signs", 4, "sign", "char", 11, "fwd", "overwrite", 1.0, True, "1"),
    kostra.Skeleton(4, "23", "signs", 2, "sign", "vword", 13, "rev", "overwrite", 0.8, True, "2-4"),
    kostra.Skeleton(2, "23", "signs", 2, "sign", "vword", 0, empty=False),
]


@pytest.mark.integration
@pytest.mark.parametrize("sk", BRANCHES, ids=lambda sk: sk.name)
def test_every_plant_unwinds_at_its_true_settings(sk):
    result = kostra.check(sk, n_pages=2)
    assert result["passed"], result
    assert result["coverage"] == 1.0


def test_empty_no_needs_items_that_always_write():
    device = kostra.Device(kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 1))
    with pytest.raises(ValueError):
        kostra.random_key(device, "abcdefghilmnoprstuv", random.Random(0))


def test_seam_tables_leave_out_the_row_without_a_start_and_ties():
    tables = kostra.seam_tables()
    assert all(start != "-" for _, start in tables.pairs)
    assert "d" in tables.undecided_fwd and "d" not in tables.fwd
    assert tables.rev == {"o": "r"}


@pytest.mark.parametrize("seam,mode,prob", [(s, m, p) for s, m, p in kostra.seam_variants() if p == 1.0])
def test_unwinding_the_seam_gives_back_the_written_word(seam, mode, prob):
    sk = kostra.Skeleton(seam=seam, seam_mode=mode, seam_prob=prob)
    tables = kostra.seam_tables()
    written = [("d", "a", "r"), ("o", "k", "y"), ("o", "l"), ("s", "a", "m"), ("o", "r")]
    line = kostra.apply_seam(written, sk, tables, random.Random(0))
    for k, word in enumerate(written):
        options = kostra.variants(line, k, sk, tables)
        assert any(fits(v, word) for v in options), (k, line, options)


def fits(v: kostra.Variant, word: tuple) -> bool:
    if len(v.core) != len(word):
        return False
    return all(a == b or (v.open_first and i == 0) or (v.open_last and i == len(word) - 1) for i, (a, b) in enumerate(zip(v.core, word)))


def test_the_queue_names_a_kostra_job_by_its_job_option():
    row = "kostra_p1: --job kostra_p1_x --ring 2 --cut 23 --family copy --out 4 --emit whole --group 2-4 --form B".split()
    assert lamac_queue.job_name(row) == "kostra_p1_x"
    assert lamac_queue.SCRIPTS["kostra_p1:"] == "kostra_fingerprints.py"


def test_the_skeleton_goes_through_queue_arguments_and_back():
    import argparse

    sk = kostra.Skeleton(4, "34", "copy", 3, "last2", "char", 0, "rev", "prepend", 0.8, True, "3", "merge", "s", "keep", "A")
    p = argparse.ArgumentParser()
    kostra.add_arguments(p)
    assert kostra.from_args(p.parse_args(sk.args())) == sk


@pytest.mark.parametrize("reach", ["nearest", "next"])
def test_reaching_over_a_gap_leaves_no_letter_silent(reach):
    at = kostra.Device(kostra.Skeleton(2, "23", "copy", 4, "whole"))
    over = kostra.Device(kostra.Skeleton(2, "23", "copy", 4, "whole", reach=reach))
    assert not at.always
    assert len(over.always) == over.n_items
    assert all(a == b for ta, tb in zip(at.tables, over.tables) for a, b in zip(ta, tb) if a is not None)


def test_reading_over_ring_4_differs_only_from_ring_2_to_ring_3():
    plain = kostra.Device(kostra.Skeleton(2, "23", "copy", 3, "whole", reach="nearest"))
    over = kostra.Device(kostra.Skeleton(2, "23", "copy", 3, "whole", reach="nearest", read="over4"))
    assert plain.tables != over.tables
    assert all(v[3] == 3 and v[0] == 2 for v in kostra.device_variants() if v[6] == "over4")


@pytest.mark.parametrize(
    "sk",
    [
        kostra.Skeleton(2, "23", "copy", 3, "whole", "char", 5, "fwd", "prepend", 0.8, False, "2-4", reach="next", read="over4"),
        kostra.Skeleton(4, "34", "copy", 3, "whole", "vword", 4, "rev", "overwrite", 1.0, False, "3", reach="nearest"),
    ],
    ids=lambda sk: sk.name,
)
def test_plants_unwind_with_reach_and_read(sk):
    assert kostra.check(sk, n_pages=2)["passed"]


@pytest.mark.integration
def test_page_settings_align_without_a_key_up_to_one_offset():
    from collections import Counter

    sk = kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 7, reach="nearest")
    rng = random.Random(5)
    device = kostra.Device(sk)
    layout = kostra.shape(kostra.manuscript("B", "strip", "asis", "asis")[:10])
    letters = kostra.plain_letters(kostra.plain_language(), 20000, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, sk, key, letters, layout, settings, rng)
    found = kostra.Unwinder(device, sk).unwind_aligned(pages).settings
    offsets = Counter((a - b) % device.n_settings for a, b in zip(found, settings))
    assert offsets.most_common(1)[0][1] >= 8


def test_a_device_with_fewer_items_than_letters_is_impossible_not_an_error():
    import kostra_fingerprints as p1

    sk = kostra.Skeleton(4, "23", "copy", 3, "first2", "vword", 0)
    device = kostra.Device(sk)
    assert len(device.always) < len(kostra.plain_alphabet())
    assert p1.n_steps(sk, 0) == 0
    assert "usable items" in p1.impossible_why(device)


def test_the_status_line_is_read_by_the_overview(monkeypatch, tmp_path):
    import argparse
    import time

    import lamac
    import lamac_view
    import kostra_fingerprints as p1

    seen = {}
    monkeypatch.setattr(lamac, "put_status", lambda name, text, status_dir, force=False: seen.update(text=text))
    args = argparse.Namespace(checkpoint=tmp_path / "kostra_p1_x.json", status_dir=tmp_path)
    for done, what in ((0, "steps (controls of branch 1/6 vword_e1)"), (12, "steps (branch 2/6 vword_e1 k 11)")):
        p1.status(args, "kostra_p1", done, 204, what, time.time() - 60, done)
        m = lamac_view.PROGRESS.search(seen["text"])
        assert m and m.group(2) == str(done) and m.group(4) == what


def test_the_inscription_has_three_hundred_readings_and_finds_its_plants():
    import kostra_inscription as p4

    assert len(p4.readings()) == 300
    found = [p4.control(kostra.Skeleton(2, "23", "copy", 4, "whole"), turn, variant) for turn in kostra.TURNS for variant in kostra.seam_variants()[:3]]
    assert all(c["found"] for c in found), found


def test_distinct_items_needs_a_matching():
    import kostra_inscription as p4

    assert p4.distinct_items({"a": frozenset({1, 2}), "b": frozenset({1})})
    assert not p4.distinct_items({"a": frozenset({1}), "b": frozenset({1})})


def test_the_row_alphabets_are_seventeen_letters_in_order():
    import kostra_alphabet as p3

    variants = p3.alphabets()
    assert variants[0] == "abcdefgilmnoprstv"
    assert all(len(a) == 17 and list(a) == sorted(a) for a in variants)
    assert len(set(variants)) == len(variants)
    assert p3.fold_word("quiz", p3.BASE) == "cvis"


def test_item_em_resolves_a_letter_whose_partners_change():
    from collections import Counter

    sets = Counter({(0, 1): 50, (0, 2): 50})
    p = kostra.item_em(sets, 3, iters=60)
    assert p[0] > 0.95
    assert -kostra.set_loglik(sets, p) / 100 < 0.1


def test_coverage_alignment_finds_the_true_page_settings_of_a_plant():
    sk = kostra.Skeleton(4, "34", "signs", 2, "sign", "vword", 3, reach="nearest")
    rng = random.Random(7)
    device = kostra.Device(sk)
    layout = kostra.shape(kostra.manuscript("B", "strip", "asis", "asis")[:4])
    letters = kostra.plain_letters(kostra.plain_language(), 20000, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, sk, key, letters, layout, settings, rng)
    unwound = kostra.Unwinder(device, sk, align="coverage").unwind_aligned(pages)
    assert unwound.settings == settings
    assert unwound.coverage == 1.0
