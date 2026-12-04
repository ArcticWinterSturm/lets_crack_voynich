"""
Tests of inserted_common.py on small made-up texts (no manuscript is read).

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o \
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_vlozene_o/test_inserted_common.py -q
"""

from __future__ import annotations

import random
import collections

import numpy as np
import pytest

import edit_common as edit
import inserted_common as inserted

QOKEEODY = ("q", "o", "k", "e", "e", "o", "d", "y")
QOKEODY = ("q", "o", "k", "e", "o", "d", "y")
QOKEDY = ("q", "o", "k", "e", "d", "y")
CHEODY = ("ch", "e", "o", "d", "y")
CHEDY = ("ch", "e", "d", "y")
SHEODY = ("sh", "e", "o", "d", "y")
SHEDY = ("sh", "e", "d", "y")
OTEEODY = ("o", "t", "e", "e", "o", "d", "y")
OKCHODY = ("o", "k", "ch", "o", "d", "y")
QOKEEY = ("q", "o", "k", "e", "e", "y")
PLAIN = ("o", "l")


def corpus_of(pages: list[list[list[list[tuple]]]]) -> edit.Corpus:
    """Pages of paragraphs of lines of words (units) as a corpus."""
    tokens = []
    paragraph = line = 0
    for number, page in enumerate(pages):
        for lines in page:
            for at, words in enumerate(lines):
                for place, units in enumerate(words):
                    tokens.append(
                        edit.token_of(
                            units,
                            "".join(units),
                            f"p{number}",
                            paragraph,
                            line,
                            place,
                            len(words),
                            at == 0,
                            f"p{number}.{line}",
                        )
                    )
                line += 1
            paragraph += 1
    return edit.Corpus("made up", edit.COMPONENTS, tuple(tokens))


def mixed_pages(pages: int = 8, lines: int = 12) -> edit.Corpus:
    """Pages of two paragraphs whose lines hold three bodies, the `o` in one word of six."""
    rng = random.Random(5)
    plain = (QOKEDY, CHEDY, SHEDY)
    marked = (QOKEODY, CHEODY, SHEODY)
    page = [
        [[(marked if rng.random() < 1 / 6 else plain)[k % 3] for k in range(6)] + [PLAIN] for _ in range(lines)]
        for _ in range(2)
    ]
    return corpus_of([page] * pages)


@pytest.mark.parametrize(
    ("units", "sign", "body"),
    [
        (QOKEEODY, 1, ("k", "y")),
        (QOKEODY, 1, ("k", "y")),
        (QOKEDY, 0, ("k", "y")),
        (CHEODY, 1, ("ch", "y")),
        (CHEDY, 0, ("ch", "y")),
        (SHEODY, 1, ("sh", "y")),
        (OTEEODY, 1, ("t", "y")),
    ],
)
def test_sign_and_body_of_the_words_of_the_question(units: tuple, sign: int, body: tuple) -> None:
    assert inserted.sign_of(units) == sign
    assert inserted.body_of(units) == body


def test_words_of_another_shape_have_no_sign_and_keep_their_stem() -> None:
    assert inserted.sign_of(OKCHODY) == -1
    assert inserted.sign_of(QOKEEY) == -1
    assert inserted.sign_of(("d", "y")) == -1
    assert inserted.body_of(OKCHODY) == ("k", "ch", "o", "y")
    assert inserted.body_of(QOKEEY) == ("k", "y")


def test_the_o_goes_in_and_out_and_only_of_words_with_the_sign() -> None:
    assert inserted.with_sign(QOKEDY, True) == QOKEODY
    assert inserted.with_sign(QOKEEODY, False) == ("q", "o", "k", "e", "e", "d", "y")
    assert inserted.with_sign(QOKEODY, True) == QOKEODY
    with pytest.raises(ValueError):
        inserted.with_sign(QOKEEY, True)


def test_field_marks_sign_and_free_bodies() -> None:
    corpus = corpus_of([[[[QOKEODY, QOKEDY, CHEDY, PLAIN, QOKEEY, SHEODY, SHEDY]]]])
    field = inserted.field_of(corpus)
    assert field.long.tolist() == [1, 0, 0, -1, -1, 1, 0]
    assert field.free.tolist() == [True, True, False, False, False, True, True]
    assert field.stem[0] == field.stem[1] == field.stem[4]


def test_pairs_split_by_body_and_stay_on_the_page() -> None:
    corpus = corpus_of([[[[QOKEODY, SHEDY, QOKEDY], [SHEODY]]], [[[QOKEDY, SHEODY]]]])
    field = inserted.field_of(corpus)
    different = inserted.pairs_of(field, "different", 10)
    same = inserted.pairs_of(field, "same", 10)
    assert sorted(zip(different.first.tolist(), different.second.tolist())) == [(0, 1), (0, 3), (1, 2), (2, 3), (4, 5)]
    assert sorted(zip(same.first.tolist(), same.second.tolist())) == [(0, 2), (1, 3)]
    assert dict(zip(zip(different.first.tolist(), different.second.tolist()), different.kind.tolist()))[(0, 3)] == 1
    with pytest.raises(ValueError):
        inserted.pairs_of(field, "other", 10)


def test_own_is_the_chance_of_two_words_drawn_from_the_page() -> None:
    corpus = corpus_of([[[[QOKEODY, QOKEDY, SHEODY, SHEODY, SHEDY, SHEDY]]]])
    field = inserted.field_of(corpus)
    different = inserted.pairs_of(field, "different", 10)
    same = inserted.pairs_of(field, "same", 10)
    assert np.allclose(different.own, 0.5 * 0.5)
    by_pair = dict(zip(zip(same.first.tolist(), same.second.tolist()), same.own.tolist()))
    assert by_pair[(0, 1)] == 0
    assert by_pair[(2, 3)] == pytest.approx(2 * 1 / (4 * 3))


def test_both_counts_only_pairs_with_the_o_in_both_words() -> None:
    corpus = corpus_of([[[[QOKEODY, SHEODY, QOKEDY, SHEDY]]]])
    gauge = inserted.gauge_of(inserted.field_of(corpus), "different")
    values = dict(zip(inserted.VALUES, gauge.values(gauge.field.long).tolist()))
    assert inserted.sizes(gauge)["pairs"] == 4
    assert inserted.sizes(gauge)["pairs with o"] == 3
    assert values["both"] == pytest.approx(1 / 4)
    assert values["either"] == pytest.approx(1 / 3)
    assert values["near"] == pytest.approx(1 / 3)


def test_nulls_keep_the_o_of_every_body_of_every_page() -> None:
    corpus = mixed_pages()
    field = inserted.field_of(corpus)
    rng = np.random.default_rng(3)
    for null in inserted.NULLS:
        dealt = field.long[inserted.drawn(field, null, rng)]
        for page in set(field.page.tolist()):
            for body in set(field.stem.tolist()):
                chosen = (field.page == page) & (field.stem == body)
                assert dealt[chosen].sum() == field.long[chosen].sum()


def test_turning_keeps_the_order_of_a_group_and_moves_it_round() -> None:
    group = np.array([0, 1, 0, 0, 1, 0, 2, 0])
    rng = np.random.default_rng(8)
    seen = set()
    for _ in range(50):
        source = inserted.turned(group, rng)
        assert (group[source] == group).all()
        mine = source[group == 0].tolist()
        members = [0, 2, 3, 5, 7]
        by = members.index(mine[0])
        assert mine == members[by:] + members[:by]
        assert source[6] == 6
        seen.add(by)
    assert seen == {0, 1, 2, 3, 4}


def test_the_turned_null_keeps_batches_and_a_dealing_breaks_them() -> None:
    corpus = mixed_pages()
    text = inserted.held("batch", corpus, "paragraph", 1.0, False, random.Random(9))
    field = inserted.field_of(text)
    gauge = inserted.gauge_of(field, "same")
    rng = np.random.default_rng(2)
    both = lambda source: gauge.values(field.long[source])[inserted.VALUES.index("both")]
    real = gauge.values(field.long)[inserted.VALUES.index("both")]
    kept = np.mean([both(inserted.turned(field.groups["a"], rng)) for _ in range(30)])
    broken = np.mean([both(inserted.phrases.dealt(field.groups["a"], rng)) for _ in range(30)])
    assert kept > broken
    assert abs(kept - real) < abs(broken - real)


def test_choice_keeps_bodies_and_the_count_of_o() -> None:
    corpus = mixed_pages()
    planted = inserted.choice("choice", corpus, random.Random(1))
    assert [inserted.body_of(t.units) for t in planted.tokens] == [inserted.body_of(t.units) for t in corpus.tokens]
    count = lambda text: collections.Counter(
        (t.page, inserted.body_of(t.units)) for t in text.tokens if inserted.sign_of(t.units) == 1
    )
    assert count(planted) == count(corpus)


def test_a_setting_ties_the_bodies_of_a_line_and_a_batch_does_not() -> None:
    corpus = mixed_pages()
    tied = inserted.held("setting", corpus, "line", 1.0, True, random.Random(2))
    apart = inserted.held("batch", corpus, "line", 1.0, False, random.Random(2))
    assert [inserted.body_of(t.units) for t in tied.tokens] == [inserted.body_of(t.units) for t in corpus.tokens]

    def lines_of_one_mind(text: edit.Corpus, by_body: bool) -> float:
        found = collections.defaultdict(set)
        for token in text.tokens:
            if inserted.sign_of(token.units) >= 0:
                key = (token.line, inserted.body_of(token.units)) if by_body else token.line
                found[key].add(inserted.sign_of(token.units))
        return sum(len(signs) == 1 for signs in found.values()) / len(found)

    assert lines_of_one_mind(tied, by_body=False) > 0.7
    assert lines_of_one_mind(apart, by_body=True) > 0.8
    assert lines_of_one_mind(apart, by_body=False) < lines_of_one_mind(tied, by_body=False) - 0.1


def test_the_measure_sees_a_setting_across_bodies_and_not_a_batch() -> None:
    corpus = mixed_pages()
    seen = {}
    for name, across in (("setting", True), ("batch", False)):
        text = inserted.held(name, corpus, "line", 1.0, across, random.Random(4))
        for bodies in inserted.BODIES:
            gauge = inserted.gauge_of(inserted.field_of(text), bodies)
            seen[name, bodies] = inserted.measured(gauge, ("a",), 99, np.random.default_rng(6))
    assert seen["setting", "different"]["both p a"] <= 0.02
    assert seen["setting", "same"]["both p a"] <= 0.02
    assert seen["batch", "different"]["both p a"] > 0.05
    assert seen["batch", "same"]["both p a"] <= 0.02


def test_stretches_of_two_lines_follow_the_paragraph() -> None:
    corpus = corpus_of([[[[QOKEDY], [QOKEDY], [QOKEDY]], [[QOKEDY], [QOKEDY]]]])
    assert inserted.stretch_keys(corpus, "2 lines") == [(0, 0), (0, 0), (0, 1), (1, 0), (1, 0)]
    assert inserted.stretch_keys(corpus, "paragraph") == [(0,), (0,), (0,), (1,), (1,)]
    assert len(set(inserted.stretch_keys(corpus, "line"))) == 5
    with pytest.raises(ValueError):
        inserted.stretch_keys(corpus, "page")
