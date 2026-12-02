"""
Tests of bifolio_common on hand made pages (no manuscript).

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-12-02_dvojlist timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-02_dvojlist/test_bifolio_common.py -q
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

import numpy as np
import pytest

import bifolio_common as common


@dataclass(frozen=True)
class Place:
    index: int
    quire: str
    bifolium: tuple[str, str]
    leaf: tuple[str, str, str]
    side: str


def token(*units: str, first: bool = False) -> common.Token:
    return common.Token(tuple(units), first)


def fake_quire(bifolia: int = 4, quire: str = "X") -> tuple[dict[str, Place], list[str]]:
    """A quire of `bifolia` nested bifolia: leaves 1..2n, leaf j conjugate with 2n + 1 - j."""
    binding = {}
    names = []
    for leaf in range(1, 2 * bifolia + 1):
        sheet = min(leaf, 2 * bifolia + 1 - leaf)
        half = "a" if leaf <= bifolia else "z"
        for side in "rv":
            name = f"f{leaf}{side}"
            binding[name] = Place(len(names), quire, (quire, str(sheet)), (quire, str(sheet), half), side)
            names.append(name)

    return binding, names


def page(name: str, words: list[common.Token]) -> common.PageText:
    return common.PageText(name, "2", "B", tuple(words))


def test_counts_of_the_registered_quantities() -> None:
    words = [
        token("d", "aiin", first=True),
        token("ch", "e", "d", "y"),
        token("sh", "e", "e", "y"),
        token("q", "o", "k", "ain"),
        token("o", "t", "air"),
        token("ch", "cth", "y"),
    ]

    assert common.counts_of(words, "n_words", False) == (6.0, 1.0)
    assert common.counts_of(words, "n_words", True) == (5.0, 1.0)
    assert common.counts_of(words, "i_mean", False) == (3.0, 2.0)
    assert common.counts_of(words, "i_mean", True) == (1.0, 1.0)
    assert common.counts_of(words, "i_any", False) == (4.0, 3.0)
    assert common.counts_of(words, "ch_share", False) == (2.0, 3.0)
    assert common.counts_of(words, "k_share", False) == (1.0, 2.0)
    assert common.counts_of(words, "e_mean", False) == (3.0, 6.0)
    assert common.counts_of(words, "pair:chedy/shedy", False) == (1.0, 1.0)
    assert common.counts_of(words, "rest:ch", False) == (1.0, 1.0)
    with pytest.raises(ValueError):
        common.counts_of(words, "nothing", False)


def test_ratio_is_nan_under_the_minimum() -> None:
    assert math.isnan(common.ratio(2.0, 4.0))
    assert common.ratio(2.0, 5.0) == 0.4
    assert common.ratio(7.0, 1.0, "n_words") == 7.0


def test_leaves_of_pairs_conjugate_leaves_and_drops_a_bifolium_without_its_partner() -> None:
    binding, names = fake_quire(3)
    kept = [n for n in names if not n.startswith("f6")]

    bifolia = common.leaves_of(binding, kept)

    pairs = [(a.pages, b.pages) for a, b in bifolia["X"]]
    assert pairs == [(("f2r", "f2v"), ("f5r", "f5v")), (("f3r", "f3v"), ("f4r", "f4v"))]


def test_mirror_sees_a_planted_bifolium_value_and_not_a_dealt_one() -> None:
    rng = np.random.default_rng(1)
    setting = rng.normal(size=(6, 1, 1))
    mirrored = {"X": setting + 0.3 * rng.normal(size=(6, 2, 1))}
    loose = {"X": np.random.default_rng(11).normal(size=(6, 2, 1))}

    seen = common.mirror(mirrored, rng, draws=2000)
    blind = common.mirror(loose, rng, draws=2000)

    assert seen.r > 0.7 and seen.p < 0.01
    assert seen.bifolia == 6 and seen.quires == 1
    assert blind.p > 0.05


def test_mirror_p_is_flat_without_an_effect() -> None:
    rng = np.random.default_rng(2)
    ps = [
        common.mirror({"X": rng.normal(size=(5, 2, 1)), "Y": rng.normal(size=(6, 2, 1))}, rng, draws=300).p
        for _ in range(300)
    ]

    assert 0.4 < float(np.mean(ps)) < 0.6
    assert float(np.mean(np.array(ps) < 0.05)) < 0.1


def test_mirror_same_side_and_same_face() -> None:
    rng = np.random.default_rng(3)
    recto = rng.normal(size=(8, 1))
    verso = rng.normal(size=(8, 1))
    block = np.stack([np.concatenate([recto, verso], axis=1), np.concatenate([verso, recto], axis=1)], axis=1)

    side = common.mirror({"X": block}, rng, face=False, draws=2000)
    face = common.mirror({"X": block}, rng, face=True, draws=2000)

    assert face.r > 0.99 and face.p < 0.01
    assert side.r < face.r


def test_mirror_skips_missing_pages() -> None:
    rng = np.random.default_rng(4)
    block = rng.normal(size=(4, 2, 2))
    block[0, 1, 1] = np.nan

    found = common.mirror({"X": block}, rng, draws=500)

    assert math.isfinite(found.r) and 0 < found.p <= 1


def test_quire_arrays_keeps_quires_with_enough_complete_bifolia() -> None:
    binding, names = fake_quire(4)
    bifolia = common.leaves_of(binding, names)
    values = {name: float(binding[name].index) for name in names}
    values["f1r"] = values["f1v"] = math.nan

    blocks = common.quire_arrays(bifolia, lambda leaf: common.leaf_value(leaf, values), min_bifolia=3)
    none = common.quire_arrays(bifolia, lambda leaf: common.leaf_value(leaf, values), min_bifolia=4)

    assert blocks["X"].shape == (3, 2, 1)
    assert none == {}


def test_leaf_sides_and_pooled() -> None:
    leaf = common.Leaf("X", "1", "a", ("f1r", "f1v"), ("r", "v"))

    assert common.leaf_sides(leaf, {"f1r": 1.0, "f1v": 2.0}) == (1.0, 2.0)
    assert common.leaf_pooled(leaf, {"f1r": (1.0, 2.0), "f1v": (3.0, 6.0)}) == 0.5
    assert math.isnan(common.leaf_pooled(leaf, {"f1r": (1.0, 2.0)}))


def test_residuals_take_the_line_off() -> None:
    x = np.arange(8.0).reshape(4, 2, 1)
    noise = np.array([0.1, -0.1, 0.2, -0.2, 0.0, 0.1, -0.1, 0.0]).reshape(4, 2, 1)

    left = common.residuals({"X": 3 * x + 1 + noise}, {"X": x})["X"]

    assert abs(float(left.mean())) < 1e-9
    assert float(np.abs(left).max()) < 0.3


def test_within_correlation_sees_a_link_inside_groups_only() -> None:
    rng = np.random.default_rng(5)
    x = rng.normal(size=20)
    linked = [(x[:10] + 100, x[:10] - 50), (x[10:], x[10:] + 7)]
    between = [(rng.normal(size=10) + 100, rng.normal(size=10) + 100), (rng.normal(size=10), rng.normal(size=10))]

    r, p, n = common.within_correlation(linked, rng, draws=1000)
    r_between, p_between, _ = common.within_correlation(between, rng, draws=1000)

    assert r > 0.99 and p < 0.01 and n == 20
    assert abs(r_between) < 0.6 and p_between > 0.01


def test_adjusted_columns_split_the_page_mean() -> None:
    low = [token("ch", "e", "y")] * 6 + [token("sh", "e", "y")] * 2 + [token("sh", "o", "l")] * 2
    high = [token("ch", "e", "y")] * 2 + [token("sh", "e", "y")] * 2 + [token("ch", "o", "l")] * 6
    pages = [page("f1r", low), page("f1v", high)]
    quire_of = {"f1r": "X", "f1v": "X"}

    setting, vocabulary = common.adjusted_columns(pages, quire_of, "ch", False)
    own = common.column(pages, "ch_share", False)

    for name in quire_of:
        assert setting[name] + vocabulary[name] == pytest.approx(own[name])
    assert vocabulary["f1r"] == pytest.approx((8 * (8 / 12) + 2 * 0.75) / 10)


def test_dealt_words_keep_page_sizes_and_the_quire_words() -> None:
    pages = [page("f1r", [token("ch", "y")] * 30), page("f1v", [token("sh", "y", first=True)] * 10)]
    quire_of = {"f1r": "X", "f1v": "X"}

    dealt = common.dealt_words(pages, quire_of, random.Random(1))

    assert [len(p.tokens) for p in dealt] == [30, 10]
    assert sum(t.units == ("sh", "y") for p in dealt for t in p.tokens) == 10
    assert all(t.first_line for t in dealt[1].tokens)
    assert any(t.units == ("ch", "y") for t in dealt[1].tokens)


def test_dealt_leaves_move_the_two_sides_of_a_leaf_together() -> None:
    binding, names = fake_quire(4)
    bifolia = common.leaves_of(binding, names)
    pages = [page(name, [token(name)]) for name in names]

    dealt = common.dealt_leaves(pages, bifolia, random.Random(2))

    assert [p.name for p in dealt] == names
    assert sorted(p.tokens[0].units[0] for p in dealt) == sorted(names)
    for recto, verso in zip(dealt[0::2], dealt[1::2]):
        assert recto.tokens[0].units[0][:-1] == verso.tokens[0].units[0][:-1]
    assert [p.tokens[0].units[0] for p in dealt] != names


def test_planted_setting_moves_the_share_by_about_the_shift() -> None:
    binding, names = fake_quire(4)
    words = [token("ch", "y")] * 120 + [token("sh", "y")] * 80 + [token("d", "aiin")] * 60 + [token("d", "ain")] * 40
    pages = [page(name, words) for name in names]
    quire_of = {name: "X" for name in names}
    group_of = {name: binding[name].bifolium for name in names}

    for family, variable, start in (("ch", "ch_share", 0.6), ("i", "i_mean", 1.6)):
        out = common.planted(pages, group_of, quire_of, family, 0.1, random.Random(3))
        values = common.column(out, variable, False)
        moves = {group_of[name]: [] for name in names}
        for name in names:
            moves[group_of[name]].append(values[name] - start)

        for vs in moves.values():
            assert len({v > 0 for v in vs}) == 1
            assert all(0.03 < abs(v) < 0.17 for v in vs)


def test_planted_setting_takes_a_shift_for_every_quire_and_leaf_sd_gives_it() -> None:
    binding, names = fake_quire(4)
    words = [token("ch", "y")] * 120 + [token("sh", "y")] * 80
    pages = [page(name, words) for name in names]
    quire_of = {name: "X" for name in names}
    bifolia = common.leaves_of(binding, names)
    values = {name: 0.5 + 0.1 * (binding[name].index // 2 % 2) for name in names}

    spread = common.leaf_sd(bifolia, values)
    out = common.planted(pages, {name: name for name in names}, quire_of, "ch", {"X": 0.2}, random.Random(4))

    assert spread["X"] == pytest.approx(0.05)
    moved = [abs(v - 0.6) for v in common.column(out, "ch_share", False).values()]
    assert all(0.12 < m < 0.28 for m in moved)
