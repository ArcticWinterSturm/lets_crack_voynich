import random

import pytest

from box.control import page_value
from analysis.lavice import bench_shape_page as bsp


@pytest.mark.parametrize(
    "written, expected",
    [
        ("qockhy", ("bench", "k", 2, "qoky", "qo·y")),
        ("qokchy", ("K+ee", "k", 2, "qoky", "qo·y")),
        ("qochky", ("ee+K", "k", 2, "qoky", "qo·y")),
        ("qokeey", ("bare", "k", 2, "qoky", "qo·y")),
        ("qoky", ("bare", "k", 0, "qoky", "qo·y")),
        ("shky", ("sh", "k", 2, "ky", "·y")),
        ("qotshy", ("sh", "t", 2, "qoty", "qo·y")),
        ("chckhy", ("bench", "k", 4, "ky", "·y")),
        ("shckhy", ("bench", "k", 2, "shky", "sh·y")),
        ("ypchedy", ("K+ee", "p", 3, "ypdy", "y·dy")),
        ("daiin", None),
    ],
)
def test_parse_shape_run_and_core(written, expected):
    assert bsp.parse(written) == expected


def test_same_canon_letters_share_core_and_e():
    parsed = [bsp.parse(w) for w in ("qockhy", "qokchy", "qochky", "qokeey")]
    assert {p[0] for p in parsed} == {"bench", "K+ee", "ee+K", "bare"}
    assert len({(p[2], p[3]) for p in parsed}) == 1


def tokens(rng: random.Random, pages: int = 40, per_page: int = 30) -> list[page_value.Token]:
    out = []
    for p in range(pages):
        for _ in range(per_page):
            out.append(page_value.Token(f"p{p}", ("qoky", 2), rng.choice(bsp.SHAPES[:4]), False))
    return out


def test_measure_finds_page_plant_and_not_the_dealt_text():
    rng = random.Random(1)
    base = page_value.deal(tokens(rng), rng)
    dealt = bsp.measure(base, rng)
    planted = bsp.measure(page_value.page_plant(base, 0.6, rng), rng)
    assert abs(dealt["z"]) < 3
    assert planted["z"] >= 3
    assert planted["kept"] == len(base)


def test_plant_keeps_key_and_page():
    rng = random.Random(2)
    base = tokens(rng)
    for out in (page_value.page_plant(base, 0.5, rng), bsp.word_plant(base, 0.5, rng), page_value.slips(base, rng), page_value.deal(base, rng)):
        assert [(t.page, t.key) for t in out] == [(t.page, t.key) for t in base]


def test_minority_plant_moves_only_to_non_dominant_values():
    rng = random.Random(3)
    base = [page_value.Token(f"p{p}", ("qoky", 2), "bare" if k % 5 else "bench", False) for p in range(20) for k in range(20)]
    planted = page_value.page_plant(base, 1.0, rng, minority=True)
    changed = [(a, b) for a, b in zip(base, planted) if a.value != b.value]
    assert changed
    assert all(b.value == "bench" for _, b in changed)
    assert len({t.page for _, t in changed}) < 20


ROW = frozenset("deofgklmprtvxy")


@pytest.mark.parametrize(
    "written, gallows, srd",
    [
        ("qockhey", ("row", "piece"), None),
        ("qokeey", ("piece", "piece"), None),
        ("kchy", ("piece", "none"), None),
        ("okal", ("piece", "row"), None),
        ("shedy", None, ("sh", "row", "none")),
        ("qokar", ("piece", "piece"), None),
        ("chor", None, ("r", "none", "piece")),
        ("oshey", None, ("sh", "row", "row")),
    ],
)
def test_classes_after_and_before(written, gallows, srd):
    assert bsp.gallows_context(written, ROW) == gallows
    assert bsp.srd_context(written, ROW) == srd


def test_transition_plant_sets_bench_by_class_only():
    rng = random.Random(4)
    base = [page_value.Token(f"p{k % 7}", ("qoky", 2, "row" if k % 2 else "piece"), k % 3 == 0, False) for k in range(200)]
    base = [page_value.Token(t.page, t.key, int(t.value), False) for t in base]
    planted = bsp.transition_plant(base, 1.0, rng)
    assert all(t.value == int(t.key[2] == "row") for t in planted)



@pytest.mark.parametrize("written, first", [("ckhy", "y"), ("key", "e"), ("kchy", "e"), ("cthol", "other"), ("ckh", "other")])
def test_first_glyph_after_the_sign(written, first):
    assert bsp.first_after(written) == first
