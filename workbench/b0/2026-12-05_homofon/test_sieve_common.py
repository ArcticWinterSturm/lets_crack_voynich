"""
sieve_common.py: the filters, the stream, the nulls and the plant of the sieve.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-05_homofon/test_sieve_common.py -q
"""

from __future__ import annotations

import functools
import collections

import numpy as np

import sieve_common as sieve
import homofon_common as homofon

AXIS = homofon.Axis(48, "pair", "drop", False)


@functools.cache
def marks() -> sieve.Marked:
    return sieve.marked("hand 2", 4)


def token(*units: str) -> homofon.Token:
    return homofon.Token(units, "".join(units), "x.1")


def small() -> sieve.Marked:
    line1 = (token("p", "ch", "e", "d", "y"), token("o", "l"), token("q", "o", "k", "ar"), token("d", "aiin"), token("o", "l"), token("sh", "e", "y"))
    line2 = (token("k", "ar"), token("cth", "y"), token("ar"), token("o", "t", "e", "d", "y"))
    text = homofon.Text("small", (homofon.Page("p1", (line1, line2)),))
    opens = (((True, False, False, False, False, False), (False, False, False, False)),)
    return sieve.Marked(text, opens)


def picked(name: str) -> list[str]:
    found = sieve.filter_of(name, small().text)
    return [word.written for word in sieve.stream(small().text, sieve.chosen(small(), found)).tokens()]


def test_filters_choose_what_they_say() -> None:
    assert picked("qo") == ["qokar"]
    assert picked("gallows") == ["qokar", "kar", "otedy"]
    assert picked("bench") == ["pchedy", "shey", "cthy"]
    assert picked("dy") == ["pchedy", "otedy"]
    assert picked("after") == ["qokar", "ol", "shey", "otedy"]


def test_the_stream_keeps_pages_and_drops_empty_lines() -> None:
    found = sieve.filter_of("qo", small().text)
    made = sieve.stream(small().text, sieve.chosen(small(), found))
    assert len(made.pages) == 1 and [len(line) for line in made.pages[0].lines] == [1]


def test_the_opening_words_are_found() -> None:
    opened = [flag for page in marks().opens for line in page for flag in line]
    assert 4 <= sum(opened) <= 60 and len(opened) == len(marks().text.tokens())


def test_the_order_null_keeps_every_line() -> None:
    found = sieve.filter_of("gallows", marks().text)
    made = homofon.labelled(sieve.stream(marks().text, sieve.chosen(marks(), found)), AXIS)
    null, moved = sieve.order_null(made, np.random.default_rng(1))
    for had, now in zip((l for p in made.labels for l in p), (l for p in null.labels for l in p)):
        assert collections.Counter(had) == collections.Counter(now)
    assert 0.2 < moved < 1.0


def test_the_subset_null_has_as_many_types_and_about_as_many_tokens() -> None:
    for name in ("qo", "dy", "after"):
        found = sieve.filter_of(name, marks().text)
        null = sieve.subset_null(marks(), found, np.random.default_rng(2))
        assert null.mode == found.mode
        present = {token.units for token in marks().text.tokens()}
        assert len(null.types) == len(found.types & present)
        had, now = sieve.sizes(marks(), found), sieve.sizes(marks(), null)
        assert abs(had["chosen"] - now["chosen"]) <= 0.2 * had["chosen"]
        assert null.types != found.types


def test_the_plant_writes_only_into_chosen_words() -> None:
    found = sieve.filter_of("qo", marks().text)
    made, truth = sieve.planted(marks(), found, AXIS, "latin", "free", 0.0, 1)
    mask = sieve.chosen(marks(), found)
    flat = [keep for page in mask for line in page for keep in line]
    changed = 0
    for had, now, keep in zip(marks().text.tokens(), made.text.tokens(), flat):
        assert keep or had == now
        assert not keep or sieve.holds("qo", now.units)
        changed += had != now
    assert changed > 0.3 * sum(flat)
    again = sieve.chosen(made, sieve.filter_of("qo", made.text))
    assert again == mask and len(truth) == AXIS.k


def test_the_plant_after_keeps_what_is_chosen() -> None:
    found = sieve.filter_of("after", marks().text)
    made, _ = sieve.planted(marks(), found, AXIS, "latin", "free", 0.0, 1)
    assert sieve.chosen(made, found) == sieve.chosen(marks(), found)
