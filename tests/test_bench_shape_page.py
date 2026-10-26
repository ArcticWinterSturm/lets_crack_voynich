import random

import pytest

import bench_shape_page as bsp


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


def tokens(rng: random.Random, pages: int = 40, per_page: int = 30) -> list[bsp.Token]:
    out = []
    for p in range(pages):
        for _ in range(per_page):
            out.append(bsp.Token(f"p{p}", ("qoky", 2), rng.choice(bsp.SHAPES[:4]), False))
    return out


def test_measure_finds_page_plant_and_not_the_dealt_text():
    rng = random.Random(1)
    base = bsp.deal(tokens(rng), rng)
    dealt = bsp.measure(base, rng)
    planted = bsp.measure(bsp.page_plant(base, 0.6, rng), rng)
    assert abs(dealt["z"]) < 3
    assert planted["z"] >= 3
    assert planted["kept"] == len(base)


def test_plant_keeps_key_and_page():
    rng = random.Random(2)
    base = tokens(rng)
    for out in (bsp.page_plant(base, 0.5, rng), bsp.word_plant(base, 0.5, rng), bsp.slips(base, rng), bsp.deal(base, rng)):
        assert [(t.page, t.key) for t in out] == [(t.page, t.key) for t in base]
