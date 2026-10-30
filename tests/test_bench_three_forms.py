import random

import pytest

from analysis.lavice import bench_three_forms as b3


@pytest.mark.parametrize(
    "written, expected",
    [
        ("ckhy", [("", "k", 2, "y", "bench")]),
        ("kchy", [("", "k", 2, "y", "ch")]),
        ("keey", [("", "k", 2, "y", "ee")]),
        ("qokeeey", [("qo", "k", 3, "y", "ee")]),
        ("qockhey", [("qo", "k", 3, "y", "bench")]),
        ("kchedy", [("", "k", 3, "dy", "ch")]),
        ("kedy", [("", "k", 1, "dy", None)]),
        ("qoky", [("qo", "k", 0, "y", None)]),
        ("chcthy", [("ch", "t", 2, "y", "bench")]),
    ],
)
def test_high_shapes(written, expected):
    assert [(s.prefix, s.sign, s.n_e, s.rest, s.form) for s in b3.high_shapes(written)] == expected


def test_the_three_forms_are_one_key():
    words = [("p", "p.1", w, None, None) for w in ("ckhy", "kchy", "keey", "qokeey")]
    keys = [t.key for t in b3.high_tokens(words)]
    assert keys[0] == keys[1] == keys[2] != keys[3]


@pytest.mark.parametrize(
    "written, expected",
    [
        ("shy", [("", 2, "y", "bench")]),
        ("chsy", [("", 2, "y", "before")]),
        ("seey", [("", 2, "y", "after")]),
        ("esey", [("", 2, "y", "both")]),
        ("shedy", [("", 3, "dy", "bench")]),
        ("dais", []),
        ("sol", [("", 0, "ol", None)]),
    ],
)
def test_plume_shapes(written, expected):
    assert [(s.prefix, s.n_e, s.rest, s.form) for s in b3.plume_shapes(written)] == expected


def test_categorical_cross_sees_a_page_style():
    rng = random.Random(1)
    groups = []
    for _ in range(30):
        pages = [f"p{k}" for k in range(10) for _ in range(3)]
        groups.append(([("bench" if int(p[1:]) % 2 else "ee") if rng.random() < 0.8 else "ch" for p in pages], pages))
    flat = [([rng.choice(("bench", "ch", "ee")) for _ in v], p) for v, p in groups]
    assert b3.categorical_cross(groups) > 0.3
    assert abs(b3.categorical_cross(flat)) < 0.05


def synthetic(rng: random.Random) -> tuple[list, dict]:
    """60 pages, 12 lines each, every line one token of a word (two words) between neighbours from a small stock."""
    stock = ["daiin", "chol", "shey", "okaiin", "qokain", "otedy", "chedy", "ol", "ar", "dar"]
    words, readings = [], {w: ((w,),) for w in stock}
    for page in range(60):
        for line in range(12):
            words.append((f"p{page}", f"p{page}.{line}", rng.choice(("qockhy", "qokchy", "qokeey", "ckhy", "keey")), rng.choice(stock), rng.choice(stock)))
    return words, readings


def test_the_controls_tell_page_from_company():
    rng = random.Random(2)
    words, readings = synthetic(rng)
    tokens = b3.with_two_forms(b3.high_tokens(words))
    base = b3.dealt(tokens, rng)
    assert b3.page_measure(b3.page_plant(base, 1.0, rng), rng)["cross_z"] >= 3
    assert b3.page_measure(base, rng)["cross_z"] < 3
    company = b3.neighbour_plant(base, 1.0, rng)
    assert b3.neighbour_measure(b3.company(company, readings), rng)["same z"] >= 3
    assert b3.neighbour_measure(b3.company(b3.page_plant(base, 0.8, rng), readings), rng)["same z"] < 3


def test_neighbour_plant_keeps_the_forms_and_dealt_keeps_the_counts():
    rng = random.Random(3)
    words, readings = synthetic(rng)
    tokens = b3.with_two_forms(b3.high_tokens(words))
    assert [t.form for t in b3.neighbour_plant(tokens, 1.0, rng)] == [t.form for t in tokens]
    out = b3.dealt(tokens, rng)
    for key in {t.key for t in tokens}:
        assert sorted(t.form for t in out if t.key == key) == sorted(t.form for t in tokens if t.key == key)
