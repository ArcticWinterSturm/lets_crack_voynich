import math
import pytest
import random
import numpy as np
from collections import Counter
from analysis.kolo import wheel_rules as wr


def page(*lines: str, hand: str = "1", firsts: tuple[int, ...] = (0,)) -> wr.Page:
    """A toy page: every line a string of words (letters spelled one by one), paragraphs start at `firsts`."""
    out, paragraph = [], -1
    for at, text in enumerate(lines):
        paragraph += at in firsts
        words = tuple(tuple(word.split(".")) if "." in word else tuple(word) for word in text.split())
        out.append(wr.Line(f"t.{at + 1}", paragraph, at in firsts, words))
    return wr.Page("t", hand, "H", tuple(out))


@pytest.fixture(scope="module")
def book() -> list[wr.Page]:
    return wr.load(wr.sources.using().pages())


def test_words_are_spelled_in_the_wheel_alphabet() -> None:
    assert wr.word_letters("qocthy") == ("q", "o", "^t", "y")
    assert wr.word_letters("shey") == ("sh", "e", "y")
    assert wr.word_letters("chol") == ("ch", "o", "l")
    assert wr.word_letters("daiin") == ("d", "a", "i", "i", "n")


def test_the_ring_pairs_are_the_adjacent_marks_of_ring_1() -> None:
    assert wr.ring_mark_pairs() == [
        ("ar", "vs"),
        ("d", "o"),
        ("l", "m"),
        ("f", "o"),
        ("s", "y"),
        ("a", "r"),
        ("r", "v"),
        ("l", "o"),
        ("k", "o"),
    ]


def test_a_rule_leaves_no_uncertainty_and_a_shuffle_keeps_every_group() -> None:
    unit = np.array([0, 0, 1, 1, 2, 2, 2, 0])
    q = (unit == 0).astype(np.int64)
    assert wr.conditional_entropy(q, unit) == pytest.approx(0.0)
    assert wr.mutual_information(q, unit) == pytest.approx(wr.entropy(Counter(q.tolist())))
    page = np.array([0, 0, 0, 0, 1, 1, 1, 1])
    shuffled = wr.Strata(page).shuffle(q, np.random.default_rng(1))
    for p in (0, 1):
        assert sorted(shuffled[page == p]) == sorted(q[page == p])


def test_q_plants_follow_their_mechanism() -> None:
    pages = [page("qokar okal qotey oldy", "qolchy okeey dal qokal")]
    words = wr.OWords.of(pages)
    assert words.q.sum() == 4
    rule = wr.plant_q(words, "rule", np.random.default_rng(3))
    kt = np.isin(words.unit, words.codes(wr.RULE_UNITS))
    assert (rule == kt).mean() >= 0.75
    random_q = wr.plant_q(words, "random", np.random.default_rng(3))
    assert random_q.shape == words.q.shape


def test_minimal_pairs_on_a_line_against_their_expectation() -> None:
    index = {("d", "o"): 0, ("a", "y"): 1}
    lines = [[tuple("dal"), tuple("oal"), tuple("ky")], [tuple("ky"), tuple("ka")]]
    found = wr.colocation([lines], ["1"], index, 2)
    o_line, e_line = found["line"]
    assert o_line.tolist() == [1, 1]
    assert e_line[0] == pytest.approx(4 / 10)
    assert found["adjacent"][0].tolist() == [1, 2]
    assert found["page"][0].tolist() == [1, 2]


def test_twins_land_on_their_own_line() -> None:
    pages = [page(*["x dal kor tey y"] * 50)]
    setup = type("Setup", (), {"letters": [("d", "o")], "letter_counts": {"d": 5, "o": 5}})()
    planted = wr.plant_twins(pages, setup, [0], random.Random(2))
    changed = [line for line, old in zip(planted[0].lines, pages[0].lines) if line.words != old.words]
    assert changed
    assert all(line.words[0] == ("x",) and line.words[-1] == ("y",) for line in changed)


def test_the_first_line_null_deals_one_line_per_paragraph_and_spread_keeps_the_count() -> None:
    table = wr.LineTable.of([page("x pa pe", "x ka ke", "x ko", "x pe", "x ta", firsts=(0, 3))])
    dealt = table.dealt_first(np.random.default_rng(0))
    assert dealt.sum() == 2
    assert table.first.sum() == 2
    spread = table.plant("spread", np.random.default_rng(0))
    assert spread.pf.sum() == table.pf.sum()
    assert table.rates(table.first.astype(bool))[0] == pytest.approx(3 / 6)


def test_a_drawn_stroke_is_fitted_and_produced_to_the_ring() -> None:
    cx, cy = wr.wheel_data.SCAN_CENTRE
    scan = np.full((cy + 1300, cx + 1300), 230.0)
    theta = math.radians(30)
    for r in np.arange(900, 940, 0.25):
        scan[round(cy - r * math.cos(theta)), round(cx + r * math.sin(theta))] = 40
    start = (cx + 902 * math.sin(theta), cy - 902 * math.cos(theta))
    end = (cx + 938 * math.sin(theta), cy - 938 * math.cos(theta))
    leg = wr.Leg.fit(scan, (round(start[0]), round(start[1])), (round(end[0]), round(end[1])))
    assert abs(leg.tilt()) < 2
    assert leg.crossing(1128, True) == pytest.approx(30, abs=0.5)


def test_qokar_is_its_own_cheapest_piece() -> None:
    found = wr.cheapest_pieces("qokar")
    assert found[(1, 39)] == pytest.approx(1.0)
    assert sum(found.values()) == pytest.approx(1.0)


def test_fake_rings_keep_the_shape_of_the_ring(book: list[wr.Page]) -> None:
    setup = wr.PairSetup.of(book)
    rng = random.Random(5)

    def shared(pairs: list[int]) -> int:
        letters = Counter(letter for i in pairs for letter in setup.letters[i])
        return max(letters.values())

    for _ in range(20):
        fake = setup.fake_ring(rng)
        assert not set(fake) & set(setup.ring)
        assert shared(fake) == shared(setup.testable)
