"""
Tests of ending_common.py on small made-up texts (no manuscript is read).

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec \
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_konec/test_ending_common.py -q
"""

from __future__ import annotations

import math
import random

import numpy as np
import pytest

import edit_common as edit
import ending_common as endings

LONG = ("q", "o", "k", "e", "d", "y")
SHORT = ("q", "o", "k", "e", "y")
OTHER_LONG = ("o", "t", "e", "d", "y")
OTHER_SHORT = ("o", "t", "y")
PLAIN = ("o", "l")
DAIIN = ("d", "aiin")
DAIN = ("d", "ain")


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


def lined(settings: list[list[bool]], width: int = 6, pages: int = 6) -> edit.Corpus:
    """Pages of paragraphs whose every line is `width` words of one stem, long or short by the setting of the line."""
    page = [[[LONG if long else SHORT] * width for long in paragraph] for paragraph in settings]
    return corpus_of([page] * pages)


def test_families_are_apart_and_free_needs_both_endings() -> None:
    corpus = corpus_of([[[[LONG, SHORT, DAIIN, DAIN, OTHER_LONG, PLAIN]]]])
    field = endings.field_of(corpus, "N4")
    assert field.family.tolist() == [0, 0, 1, 1, 0, -1]
    assert field.long.tolist() == [1, 0, 1, 0, 1, -1]
    assert field.free.tolist() == [True, True, True, True, False, False]
    assert len(endings.pairs_of(field, "y", 10).first) == 1
    assert len(endings.pairs_of(field, "ain", 10).first) == 1


def test_pairs_carry_distance_kind_and_breaks() -> None:
    corpus = corpus_of([[[[LONG, PLAIN, SHORT], [LONG]], [[SHORT]]], [[[LONG, SHORT]]]])
    pairs = endings.pairs_of(endings.field_of(corpus, "N4"), "y", 10)
    found = sorted(
        zip(
            pairs.first.tolist(),
            pairs.second.tolist(),
            pairs.distance.tolist(),
            pairs.kind.tolist(),
            pairs.breaks.tolist(),
        )
    )
    assert found == [
        (0, 2, 2, 0, 0),
        (0, 3, 3, 1, 1),
        (0, 4, 4, 2, 2),
        (2, 3, 1, 1, 1),
        (2, 4, 2, 2, 2),
        (3, 4, 1, 2, 1),
        (5, 6, 1, 0, 0),
    ]
    assert pairs.own[0] == pytest.approx((2 * 1 + 2 * 1) / (4 * 3))


def test_skips_leave_words_out_but_keep_distances() -> None:
    corpus = corpus_of([[[[LONG, SHORT, LONG, SHORT]], [[LONG, LONG, SHORT, SHORT], [SHORT, LONG, LONG, SHORT]]]])
    field = endings.field_of(corpus, "N4")
    inner = endings.pairs_of(field, "y", 10, "edge words")
    assert sorted(set(inner.first.tolist()) | set(inner.second.tolist())) == [1, 2, 5, 6, 9, 10]
    later = endings.pairs_of(field, "y", 10, "first lines")
    assert min(later.first.tolist()) == 8
    with pytest.raises(ValueError):
        endings.pairs_of(field, "y", 10, "nothing at all")


def test_setting_of_a_line_drops_at_the_line_break() -> None:
    rng = random.Random(1)
    corpus = lined([[rng.random() < 0.5 for _ in range(6)] for _ in range(4)])
    field = endings.field_of(corpus, "N4")
    values = dict(zip(endings.VALUES, endings.gauge_of(field, "y").values(field.long)))
    assert values["near"] == 1.0
    assert values["line drop"] > 0.3
    assert abs(values["paragraph drop"]) < 0.2
    assert values["unanimous line"] == 1.0


def test_setting_of_a_paragraph_drops_at_the_paragraph_break_only() -> None:
    rng = random.Random(2)
    corpus = lined([[rng.random() < 0.5] * 3 for _ in range(8)], pages=8)
    field = endings.field_of(corpus, "N4")
    values = dict(zip(endings.VALUES, endings.gauge_of(field, "y").values(field.long)))
    assert values["line drop"] == pytest.approx(0.0)
    assert values["paragraph drop"] > 0.3
    assert values["unanimous paragraph"] == 1.0
    assert values["unanimous page"] < 1.0


def test_nulls_keep_what_they_say() -> None:
    rng = random.Random(3)
    words = [LONG, SHORT, OTHER_LONG, OTHER_SHORT, PLAIN]
    corpus = corpus_of([[[[rng.choice(words) for _ in range(8)] for _ in range(5)]] for _ in range(4)])
    field = endings.field_of(corpus, "N4")
    draws = np.random.default_rng(3)
    after = np.where(field.edge & (np.arange(len(field.stem)) % 8 == 7), -1, np.concatenate([field.stem[1:], [-1]]))
    for null in endings.NULLS:
        source = endings.phrases.dealt(field.groups[null], draws)
        assert (field.stem[source] == field.stem).all()
        assert (field.page[source] == field.page).all()
        assert (field.family[source] == field.family).all()
        if null in ("n", "sn"):
            assert (after[source] == after).all()
    moved = endings.phrases.dealt(field.groups["a"], draws)
    assert (field.long[moved] != field.long).any()


def test_measured_sees_a_planted_jump_and_not_a_dealt_text() -> None:
    rng = random.Random(4)
    words = [LONG, SHORT, LONG, SHORT, OTHER_LONG, OTHER_SHORT, PLAIN]
    shape = corpus_of(
        [[[[rng.choice(words) for _ in range(8)] for _ in range(4)] for _ in range(3)] for _ in range(12)]
    )
    planted = endings.jump("jump", shape, endings.stretch_keys(shape, "line"), 1.0, rng)
    assert [token.stem for token in planted.tokens] == [token.stem for token in shape.tokens]
    seen = endings.measured(
        endings.gauge_of(endings.field_of(planted, "N4"), "y"), ("a",), 99, np.random.default_rng(4)
    )
    assert seen["hold p a"] == 0.01 and seen["drops p a"] == 0.01
    blind = endings.measured(endings.gauge_of(endings.field_of(shape, "N4"), "y"), ("a",), 99, np.random.default_rng(4))
    assert blind["hold p a"] > 0.01


def test_plants_keep_the_stems_and_the_shape() -> None:
    rng = random.Random(5)
    words = [LONG, SHORT, OTHER_LONG, OTHER_SHORT, PLAIN, DAIIN, DAIN]
    shape = corpus_of([[[[rng.choice(words) for _ in range(7)] for _ in range(4)] for _ in range(2)] for _ in range(5)])
    made = [
        endings.choice("choice", shape, 0.5, rng),
        endings.jump("hidden", shape, endings.hidden_keys(shape, 10, rng), 0.5, rng),
        endings.drift("drift", shape, 8.0, 2.0, rng),
    ]
    for planted in made:
        assert [token.stem for token in planted.tokens] == [token.stem for token in shape.tokens]
        assert [token.locus for token in planted.tokens] == [token.locus for token in shape.tokens]
        assert [endings.family_of(token) for token in planted.tokens] == [
            endings.family_of(token) for token in shape.tokens
        ]


def test_stretch_keys_count_three_lines_from_the_start_of_the_paragraph() -> None:
    corpus = corpus_of([[[[PLAIN]] * 4, [[PLAIN]] * 2]])
    assert len(set(endings.stretch_keys(corpus, "line"))) == 6
    assert [key[1] for key in endings.stretch_keys(corpus, "3 lines")] == [0, 0, 0, 1, 0, 0]
    assert len(set(endings.stretch_keys(corpus, "paragraph"))) == 2
    with pytest.raises(ValueError):
        endings.stretch_keys(corpus, "page")


def test_segment_counts_and_runs() -> None:
    corpus = corpus_of([[[[LONG] * 5, [SHORT] * 2 + [PLAIN]], [[LONG, SHORT]]]])
    field = endings.field_of(corpus, "N4")
    assert endings.stem_group_count(field, "line") == (1, 1)
    assert endings.stem_group_count(field, "paragraph") == (1, 1)
    assert endings.stem_group_count(field, "page") == (1, 1)
    assert [len(run) for run in endings.runs_of_ending(field, "y")] == [5, 2, 1, 1]
    members, owner = endings.segment_groups(field, "y", "paragraph")
    assert len(members) == 7 and set(owner.tolist()) == {0}


def test_drops_join_the_two_and_skip_what_cannot_be_counted() -> None:
    columns = [endings.VALUES.index("line drop"), endings.VALUES.index("paragraph drop")]
    dealt = np.zeros((50, len(endings.VALUES)))
    dealt[:, columns[0]] = np.linspace(-1, 1, 50)
    dealt[:, columns[1]] = math.nan
    value = np.zeros(len(endings.VALUES))
    value[columns[0]], value[columns[1]] = 5.0, math.nan
    size, p = endings.drops(value, dealt)
    assert size > 5 and p == pytest.approx(1 / 51)
