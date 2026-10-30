import random

import pytest

from box.language import e_state
from box.language import e_words
from box.control import page_value
from analysis.stranka import e_state_mark as esm


@pytest.mark.parametrize(
    "written, skeleton, high, e_high, e_start, e_inner, e_sh",
    [
        ("qockhy", "qoky", True, 2, 0, 0, 0),
        ("qokchy", "qoky", True, 2, 0, 0, 0),
        ("qokeey", "qoky", True, 2, 0, 0, 0),
        ("chol", "ol", False, 0, 2, 0, 0),
        ("ol", "ol", False, 0, 0, 0, 0),
        ("chedy", "dy", False, 0, 3, 0, 0),
        ("olchey", "oly", False, 0, 0, 3, 0),
        ("shedy", "Sdy", False, 0, 0, 1, 2),
        ("cheky", "ky", True, 3, 0, 0, 0),
        ("ckhhy", "ky", True, 3, 0, 0, 0),
        ("chotey", "oty", True, 1, 2, 0, 0),
        ("daiin", "daiin", False, 0, 0, 0, 0),
    ],
)
def test_parse_skeleton_and_places(written, skeleton, high, e_high, e_start, e_inner, e_sh):
    assert e_words.parse(written) == e_words.Parsed(skeleton, high, e_high, e_start, e_inner, e_sh)


def word(written: str, page: str = "p0", line: int = 0, pos: int = 1) -> e_words.Word:
    return e_words.Word(page, False, (page, 0, line), pos, True, e_words.parse(written))


def test_parts_split_the_e_by_place():
    ws = [word("chotey"), word("chol")]
    assert [(t.key, t.value) for t in esm.tokens_part(ws, "C1")] == [(("oty", 2), 1)]
    assert [(t.key, t.value) for t in esm.tokens_part(ws, "C2")] == [(("oty", 1), 2)]
    assert [(t.key, t.value) for t in esm.tokens_part(ws, "C3")] == [("ol", 2)]
    assert [(t.key, t.value) for t in esm.tokens_part(ws, "C4")] == [(("oty", 1), 2), (("ol", 0), 2)]
    assert e_words.tokens_all([word("cheeeeky")])[0].value == e_words.CAP


def synthetic(rng: random.Random, pages: int = 30, lines: int = 6, per_line: int = 8) -> list[e_state.Token]:
    out = []
    for p in range(pages):
        for k in range(lines):
            for n in range(per_line):
                key = f"s{rng.randrange(6)}"
                out.append(e_state.Token(f"p{p}", key, rng.choice((0, 1, 2)), k == 0, (f"p{p}", 0, k), n, 0 < n < per_line - 1))
    return out


@pytest.fixture
def few_draws(monkeypatch):
    monkeypatch.setattr(esm, "NULL_DRAWS", 30)


def test_measure_sees_page_not_skeleton(few_draws):
    rng = random.Random(1)
    base = page_value.deal(synthetic(rng), rng)
    page = e_state.measure(page_value.page_plant(base, 0.4, rng, minority=True), rng)
    skeleton = e_state.measure(e_state.skeleton_plant(base, 0.4, rng), rng)
    assert page["z"] >= 3 and page["cross_z"] >= 3
    assert skeleton["z"] < 3 and skeleton["cross_z"] < 3


def test_neighbours_see_line_not_page(few_draws):
    rng = random.Random(2)
    base = page_value.deal(synthetic(rng), rng)
    assert esm.neighbours(e_state.line_plant(base, 1.0, rng), rng)["z"] >= 3
    assert esm.neighbours(page_value.page_plant(base, 0.4, rng, minority=True), rng)["z"] < 3


def test_skeleton_plant_keeps_values_of_the_key():
    rng = random.Random(3)
    tokens = synthetic(rng)
    allowed = page_value.options(tokens)
    assert all(t.value in allowed[t.key] for t in e_state.skeleton_plant(tokens, 1.0, rng))
