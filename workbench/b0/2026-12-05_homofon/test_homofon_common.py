"""
homofon_common.py: the classes, the split by pages, the reader, the plant and the nulls.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-05_homofon/test_homofon_common.py -q
"""

from __future__ import annotations

import functools
import collections

import numpy as np

import homofon_common as homofon
from box.battery import many_to_one
from box.control import streams
from box.plaintext import folded17

DROP = homofon.Axis(48, "pair", "drop", False)
QUICK = many_to_one.Budget(restarts=6, heats=60)


@functools.cache
def shape() -> homofon.Text:
    return homofon.manuscript("hand 2", 6)


@functools.cache
def plant(form: str = "free", errors: float = 0.0) -> homofon.Plant:
    return homofon.planted(shape(), DROP, "latin", form, errors, 1)


def flat(pages: tuple) -> list:
    return [found for page in pages for line in page for found in line]


def squeezed(chain) -> list[int]:
    return [int(a) for a, b in zip(chain, [None, *chain]) if a != b]


def test_classes_of_words() -> None:
    qokeedy = ("q", "o", "k", "e", "e", "d", "y")
    qokeody = ("q", "o", "k", "e", "o", "d", "y")
    qokedy = ("q", "o", "k", "e", "d", "y")
    assert homofon.label_of(qokeedy, DROP) == (("k", "y"), "qo/e2/eedy")
    assert homofon.label_of(qokeedy, homofon.Axis(48, "type", "drop", False)) == qokeedy
    merged = homofon.Axis(48, "pair", "drop", True)
    assert homofon.label_of(qokeody, merged) == homofon.label_of(qokedy, merged)
    assert homofon.label_of(qokeody, DROP) != homofon.label_of(qokedy, DROP)
    assert homofon.without_inserted_o(("o", "d", "y")) == ("o", "d", "y")
    assert len(homofon.all_axes()) == 16


def test_the_split_is_by_pages_alternately() -> None:
    text = shape()
    assert [page.name for page in text.learning()] == ["f75r", "f76r", "f77r"]
    assert [page.name for page in text.held_out()] == ["f75v", "f76v", "f77v"]
    marked = homofon.labelled(text, DROP)
    assert len(marked.learning()) == 3 and len(marked.held_out()) == 3


def test_classes_come_from_the_learning_pages_and_a_new_class_is_outside() -> None:
    lines = lambda *words: (tuple(words),)
    text = homofon.Labelled((lines("a", "a", "b"), lines("a", "c", "b")), (lines("a", "a", "b"), lines("a", "c", "b")))
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    rng = np.random.default_rng(1)
    dropped = homofon.read(text, homofon.Axis(2, "type", "drop", False), model, rng, QUICK)
    assert set(dropped.top) == {"a", "b"} and len(dropped.letters[0]) == 2 and dropped.kept == ((True, False, True),)
    classed = homofon.read(text, homofon.Axis(2, "type", "class", False), model, rng, QUICK)
    assert len(classed.key) == 3 and len(classed.letters[0]) == 3
    assert classed.letter_of("c") == int(classed.key[2]) and dropped.letter_of("c") is None


def test_the_plant_keeps_the_shape_and_what_is_outside_k() -> None:
    text, made = shape(), plant().text
    assert [[len(line) for line in page.lines] for page in made.pages] == [[len(line) for line in page.lines] for page in text.pages]
    labels = [homofon.label_of(token.units, DROP) for token in text.tokens()]
    top = set(homofon.most_frequent(labels, DROP.k))
    for had, now in zip(text.tokens(), made.tokens()):
        inside = homofon.label_of(had.units, DROP) in top
        assert inside == (homofon.label_of(now.units, DROP) in plant().truth)
        assert inside or had == now


def test_the_plant_is_read_back_by_its_key() -> None:
    made = plant()
    read = [made.truth[label] for token in made.text.tokens() if (label := homofon.label_of(token.units, DROP)) in made.truth]
    plain = squeezed(made.plain)
    assert squeezed(read) == plain[: len(squeezed(read))]
    assert len(read) > 1000


def test_the_plant_is_as_poor_as_the_manuscript() -> None:
    text, made = homofon.labelled(shape(), DROP), homofon.labelled(plant().text, DROP)
    top = homofon.most_frequent(flat(text.labels), DROP.k)
    assert abs(homofon.class_entropy(text, top) - homofon.class_entropy(made, top)) < 0.15
    assert abs(homofon.repeats(text, top) - homofon.repeats(made, top)) < 0.02
    near = homofon.labelled(plant("near").text, DROP)
    assert abs(homofon.repeats(text, top) - homofon.repeats(near, top)) < 0.02


def test_errors_are_local() -> None:
    clean, slipped = plant().text.tokens(), plant("free", 0.05).text.tokens()
    assert len(clean) == len(slipped)
    changed = sum(a != b for a, b in zip(clean, slipped)) / len(clean)
    assert 0.01 < changed < 0.12
    assert collections.Counter(homofon.label_of(t.units, DROP) in plant().truth for t in clean) == collections.Counter(
        homofon.label_of(t.units, DROP) in plant().truth for t in slipped
    )


def test_the_nulls_keep_what_they_should() -> None:
    text = homofon.labelled(shape(), DROP)
    rng = np.random.default_rng(2)
    line = homofon.null_text(text, "line", DROP, rng)
    for had, now, types_had, types_now in zip(flat_lines(text.labels), flat_lines(line.labels), flat_lines(text.types), flat_lines(line.types)):
        assert sorted(map(repr, had)) == sorted(map(repr, now))
        assert had[0] == now[0] and had[-1] == now[-1]
        assert collections.Counter(zip(had, types_had)) == collections.Counter(zip(now, types_now))
    assert line.labels != text.labels

    whole = homofon.null_text(text, "all", DROP, rng)
    assert collections.Counter(flat(whole.labels)) == collections.Counter(flat(text.labels))
    assert [[len(l) for l in page] for page in whole.labels] == [[len(l) for l in page] for page in text.labels]

    deal = homofon.null_text(text, "deal", DROP, rng)
    assert deal.types == text.types
    of_type = collections.defaultdict(set)
    for label, kind in zip(flat(deal.labels), flat(deal.types)):
        of_type[kind].add(label[0] == "rest" or label)
    assert all(len(found) == 1 for found in of_type.values())
    top = homofon.most_frequent(flat(text.labels), DROP.k)
    had = sorted(collections.Counter(found for found in flat(text.labels) if found in top).values())
    now = sorted(collections.Counter(found for found in flat(deal.labels) if found[0] == "class").values())
    assert len(now) == DROP.k and max(abs(a - b) for a, b in zip(had, now)) <= 2
    assert sum(a != ("class", b) for a, b in zip(flat(deal.labels), flat(text.labels))) > 0.5 * len(flat(text.labels))


def flat_lines(pages: tuple) -> list:
    return [line for page in pages for line in page]


def test_the_reader_reads_the_plant_and_not_its_null() -> None:
    made = plant()
    text = homofon.labelled(made.text, DROP)
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    found = homofon.read(text, DROP, model, streams.np_rng(1, "test"), QUICK)
    assert homofon.letters_back(found, text, made.truth) > 0.6
    null = homofon.read(homofon.null_text(text, "line", DROP, np.random.default_rng(3)), DROP, model, streams.np_rng(2, "test"), QUICK)
    assert found.order > null.order + 0.3
    judged = homofon.judged(found)
    assert judged.letters == sum(len(page) for page in found.letters) and judged.c > homofon.judged(null).c
