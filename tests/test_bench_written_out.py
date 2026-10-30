import random

import pytest

from analysis.lavice import bench_written_out as bwo


@pytest.mark.parametrize(
    "written, expected",
    [
        ("ckhy", [("", "k", 2, "y", 1)]),
        ("keey", [("", "k", 2, "y", 0)]),
        ("qokeey", [("qo", "k", 2, "y", 0)]),
        ("qockhy", [("qo", "k", 2, "y", 1)]),
        ("kedy", [("", "k", 1, "dy", 0)]),
        ("chckhedy", [("ch", "k", 3, "dy", 1)]),
        ("cthol", [("", "t", 2, "ol", 1)]),
        ("kchy", []),
        ("qoky", []),
        ("daiin", []),
    ],
)
def test_forms_of_reads_bench_and_written_out_e(written, expected):
    assert [(f.prefix, f.sign, f.n_e, f.rest, f.bench) for f in bwo.forms_of(written, "f1r")] == expected


def test_continuation_classes():
    assert [f.cls for f in bwo.forms_of("ckhy", "p") + bwo.forms_of("kedy", "p") + bwo.forms_of("cthol", "p")] == ["y", "dy", "other"]


def synthetic(by_page: bool, rng: random.Random) -> list[bwo.Form]:
    """Two words with y and two with dy on 30 pages; the bench chosen by the page or by the continuation."""
    forms = []
    pages = [f"p{k}" for k in range(30)]
    leaning = {p: rng.random() < 0.5 for p in pages}
    for p in pages:
        for prefix in ("", "qo"):
            for rest in ("y", "dy"):
                for _ in range(4):
                    lean = leaning[p] if by_page else rest == "y"
                    bench = int(rng.random() < (0.8 if lean else 0.2))
                    forms.append(bwo.Form(p, "", prefix, "k", 2, rest, bench))
    return forms


def test_dealt_keeps_the_benches_of_every_stem():
    forms = synthetic(True, random.Random(1))
    out = bwo.dealt(forms, random.Random(2))
    for stem in {f.stem for f in forms}:
        assert sum(f.bench for f in out if f.stem == stem) == sum(f.bench for f in forms if f.stem == stem)


def test_cont_plant_benches_before_y_only():
    forms = synthetic(True, random.Random(3))
    out = bwo.cont_plant(forms, 1.0, random.Random(4))
    assert all(f.bench == (f.rest == "y") for f in out)


def test_the_measures_tell_page_from_continuation():
    rng = random.Random(5)
    page = synthetic(True, rng)
    cont = synthetic(False, rng)
    assert bwo.measure(bwo.tokens_a(page), rng)["z"] >= 3
    assert bwo.measure(bwo.tokens_a(page), rng)["cross_z"] >= 3
    assert bwo.measure(bwo.tokens_b(page), rng)["z"] < 3
    assert bwo.measure(bwo.tokens_b(cont), rng)["z"] >= 3
    assert bwo.measure(bwo.tokens_a(cont), rng)["z"] < 3


@pytest.mark.parametrize(
    "prefix, cls, group",
    [
        ("", "start", None),
        ("ch", "ee", "bench stroke"),
        ("she", "ee", "bench stroke"),
        ("chee", "other", "bench stroke"),
        ("ckh", "other", "bench stroke"),
        ("qo", "qo", "other stroke"),
        ("cho", "other", "other stroke"),
        ("d", "other", "other stroke"),
        ("l", "l", "other stroke"),
    ],
)
def test_prefix_classes_and_stroke_groups(prefix, cls, group):
    assert (bwo.prefix_class(prefix), bwo.stroke_group(prefix)) == (cls, group)


def by_prefix(preference: dict[str, float], rng: random.Random) -> list[bwo.Form]:
    """Four prefixes (two per stroke group) on 30 pages, the bench drawn with the prefix's probability."""
    return [
        bwo.Form(f"p{k}", "", prefix, "k", 2, "y", int(rng.random() < preference[prefix]))
        for k in range(30)
        for prefix in preference
        for _ in range(4)
    ]


def test_preference_plant_takes_the_preferred_form_where_the_hand_writes_it():
    forms = by_prefix({"ch": 0.5, "qo": 0.5}, random.Random(6)) + [bwo.Form("p0", "", "qo", "k", 1, "dy", 0)]
    out = bwo.preference_plant(forms, lambda f: f.prefix, {"ch": 1, "qo": 1}, 1.0, random.Random(7))
    assert all(f.bench == (f.n_e == 2) for f in out)


def test_within_group_sees_the_prefix_and_not_the_pen():
    rng = random.Random(8)
    pen = by_prefix({"ch": 0.8, "sh": 0.8, "qo": 0.2, "o": 0.2}, rng)
    state = by_prefix({"ch": 0.8, "sh": 0.2, "qo": 0.8, "o": 0.2}, rng)
    classes = bwo.fine_classes(pen)
    assert bwo.measure(bwo.tokens_between(pen), rng)["z"] >= 3
    for group in bwo.GROUPS:
        assert bwo.measure(bwo.tokens_within(pen, group, classes), rng)["z"] < 3
        assert bwo.measure(bwo.tokens_within(state, group, classes), rng)["z"] >= 3


def test_dealt_in_cells_keeps_the_benches_of_every_cell():
    forms = by_prefix({"ch": 0.8, "qo": 0.2}, random.Random(9))
    out = bwo.dealt_in_cells(forms, random.Random(10))
    for c in {bwo.cell(f) for f in forms}:
        assert sum(f.bench for f in out if bwo.cell(f) == c) == sum(f.bench for f in forms if bwo.cell(f) == c)


@pytest.mark.parametrize(
    "prefix, place, group",
    [("", "start", None), ("ch", "end", "stroke"), ("che", "end", "stroke"), ("cho", "earlier", "stroke"), ("sheo", "earlier", "stroke"), ("qo", "none", "no stroke"), ("ol", "none", "no stroke")],
)
def test_where_the_bench_stroke_stands(prefix, place, group):
    assert (bwo.stroke_place(prefix), bwo.any_group(prefix)) == (place, group)


def test_end_against_earlier_sees_the_last_stroke_and_not_the_anywhere_stroke():
    rng = random.Random(11)
    last = by_prefix({"ch": 0.9, "cho": 0.1, "qo": 0.1}, rng)
    anywhere = by_prefix({"ch": 0.9, "cho": 0.9, "qo": 0.1}, rng)
    classes = bwo.fine_classes(last)
    assert bwo.measure(bwo.rerun_tokens("E", last, classes), rng)["z"] >= 3
    assert bwo.measure(bwo.rerun_tokens("E", anywhere, classes), rng)["z"] < 3
    assert bwo.measure(bwo.rerun_tokens("B any", anywhere, classes), rng)["z"] >= 3
