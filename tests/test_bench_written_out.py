import random

import pytest

import bench_written_out as bwo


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
