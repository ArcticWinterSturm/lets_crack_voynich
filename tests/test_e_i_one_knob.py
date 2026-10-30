import random

import pytest

from box.language import e_state
from analysis.stranka import e_i_one_knob as knob


def tokens(rng: random.Random, pages: int, values: tuple[int, ...], keys: int = 4, per_page: int = 30) -> list[e_state.Token]:
    out = []
    for p in range(pages):
        for n in range(per_page):
            out.append(e_state.Token(f"p{p}", f"k{rng.randrange(keys)}", rng.choice(values), n < 8, (f"p{p}", 0, n // 8), n % 8, 0 < n % 8 < 7))
    return out


def test_page_shifts_are_means_of_the_shifts_from_the_key_mean():
    t = [e_state.Token(p, "k", v, False, (p, 0, 0), 0, True) for p, v in (("a", 1), ("a", 1), ("b", 3), ("b", 3))]
    assert knob.page_shifts(t, 2) == {"a": -1.0, "b": 1.0}
    assert knob.page_shifts(t, 3) == {}


def test_ranked_plant_takes_the_value_at_the_page_rank_never_the_dominant():
    values = {"lo": (2, 2, 2, 1, 3), "mid": (2, 2, 2, 1, 3), "hi": (2, 2, 2, 1, 3)}
    t = [e_state.Token(p, "k", v, False, (p, 0, 0), 0, True) for p, vs in values.items() for v in vs]
    got = knob.ranked_plant(t, 1.0, {"lo": 0.0, "mid": 0.5, "hi": 0.99}, random.Random(1))
    assert [x.value for x in got if x.page == "lo"] == [1] * 5
    assert [x.value for x in got if x.page == "mid"] == [2, 2, 2, 1, 3]
    assert [x.value for x in got if x.page == "hi"] == [3] * 5


@pytest.fixture
def few_draws(monkeypatch):
    monkeypatch.setattr(knob, "NULL_DRAWS", 200)


def test_measure_sees_one_state_and_not_two(few_draws):
    rng = random.Random(5)
    hand = (tokens(rng, 50, (0, 1, 2, 3)), tokens(rng, 50, (1, 2, 3)))
    one = [knob.measure([knob.planted(hand, "one state 0.4", rng)], rng)["z"] for _ in range(3)]
    two = [knob.measure([knob.planted(hand, "two states 0.4", rng)], rng)["z"] for _ in range(3)]
    assert min(one) > 3
    assert max(abs(z) for z in two) < 3


def test_rule_is_two_sided_and_checks_the_04_plant():
    rule = knob.rule("x")
    assert rule.holds == "|z| >= 3"
    assert [c.candidates for c in rule.checks] == ["one state 0.4", ("0 dealt", "two states 0.4")]
    assert rule.power.reference == "one state 0.4"
