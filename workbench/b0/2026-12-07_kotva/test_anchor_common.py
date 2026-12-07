"""
anchor_common.py: the parameters of a word, the split by pages, the unread words, the nulls and the plant.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-07_kotva/test_anchor_common.py -q
"""

from __future__ import annotations

import functools
import collections

import numpy as np

import anchor_common as anchor
import homofon_common as homofon
from box.battery import edit_digits
from box.battery import additive_key
from box.battery import many_to_one
from box.control import streams
from box.plaintext import folded17

WHOLE = anchor.Axis("whole", "free", False)
NEAR_SUM = anchor.Axis("sum", "near", False)
TALL = anchor.Axis("sum", "near", False, "tall")
UNREAD = anchor.Axis("sum", "near", False, "tall", "unread")
QUICK = many_to_one.Budget(restarts=4, heats=60)
QUICK_STAGES = additive_key.Stages(fits=2000, polish=1)


@functools.cache
def shape(merge: bool = False) -> anchor.Marked:
    return anchor.manuscript("hand 2", 6, merge)


@functools.cache
def plant(axis: anchor.Axis = WHOLE, errors: float = 0.0) -> anchor.Plant:
    return anchor.planted(shape(axis.merge), axis, "latin", errors, 1)


def test_parameters_of_a_word() -> None:
    qokeedy = anchor.label_of(("q", "o", "k", "e", "e", "d", "y"), False)
    assert qokeedy[0] == ("k", "y") and str(qokeedy[1]) == "qo/e2/eedy"
    assert anchor.parts_of(qokeedy, WHOLE) == (("stem", ("k", "y")), ("adjustment", qokeedy[1]))
    assert anchor.parts_of(qokeedy, NEAR_SUM) == (("stem", ("k", "y")), ("prefix", "qo"), ("e", 2), ("ending", "dy"))
    qokeody = ("q", "o", "k", "e", "o", "d", "y")
    assert anchor.label_of(qokeody, True) == anchor.label_of(("q", "o", "k", "e", "d", "y"), True)
    assert anchor.label_of(qokeody, False) != anchor.label_of(("q", "o", "k", "e", "d", "y"), False)
    assert anchor.spans_of(WHOLE) == (8, 8) and anchor.spans_of(NEAR_SUM) == (8, 1, 1, 1)
    assert anchor.spans_of(anchor.Axis("whole", "near", False)) == (8, 3)
    assert len(anchor.free_axes()) == 8 and len(anchor.fixed_axes()) == 15
    assert len({str(axis) for axis in anchor.all_axes()}) == 23
    assert str(WHOLE) == "whole free" and str(TALL) == "sum near anchor tall bare common"


def test_the_parts_of_a_summed_shift_are_the_edit_of_edit_digits() -> None:
    seen = 0
    for token in homofon.manuscript("hand 2", 3).tokens():
        edit = edit_digits.edit(token.units)
        parts = anchor.parts_of(anchor.label_of(token.units, False), NEAR_SUM)
        assert parts[1:] == (("prefix", edit.prefix), ("e", edit.e), ("ending", edit.ending))
        seen += 1
    assert seen > 1000


def test_the_anchor_is_a_sign_of_the_row_of_the_wheel() -> None:
    places = anchor.row_places()
    assert [places[sign] for sign in ("o", "l", "d", "r", "k", "m", "f", "p", "t", "s", "y", "e")] == [
        0,
        1,
        2,
        3,
        6,
        7,
        8,
        8,
        10,
        11,
        14,
        15,
    ]
    assert "ch" not in places and "sh" not in places and "ain" not in places and len(set(places.values())) == 17
    assert [anchor.anchor_place(("o", "l", "k", "y"), rule) for rule in anchor.ANCHOR_AXIS] == [6, 0, 14]
    assert [anchor.anchor_place(("ch", "o", "l"), rule) for rule in anchor.ANCHOR_AXIS] == [0, 0, 1]
    assert [anchor.anchor_place(("sh", "ain"), rule) for rule in anchor.ANCHOR_AXIS] == [None, None, None]
    chol = (("ch", "o", "l"), anchor.label_of(("ch", "o", "l"), False)[1])
    assert anchor.parts_of(chol, TALL)[0] == ("anchor", 0)
    bare = anchor.label_of(("sh", "ain"), False)
    assert anchor.parts_of(bare, TALL)[0] == ("anchor", "bare")
    assert anchor.parts_of(bare, UNREAD)[0] is None


def test_given_places_are_not_searched_and_the_null_takes_them_in_another_order() -> None:
    labels = shape().labels()
    numbering = anchor.numbered(labels, TALL)
    given = {part[1]: numbering.fixed[number] for part, number in numbering.number.items() if part[0] == "anchor"}
    assert given.pop("bare") == -1 and all(place == value for place, value in given.items())
    assert all(numbering.fixed[number] == -1 for part, number in numbering.number.items() if part[0] != "anchor")
    order = np.arange(17)[::-1]
    turned = anchor.numbered(labels, TALL, order)
    assert all(
        turned.fixed[number] == 16 - part[1]
        for part, number in turned.number.items()
        if part[0] == "anchor" and part[1] != "bare"
    )
    rows = anchor.numbered(labels, UNREAD).rows(labels, UNREAD)
    share = float((rows < 0).any(1).mean())
    assert 0.01 < share < 0.06
    assert sum(len(run) for run in anchor.row_runs(rows)) == int((rows >= 0).all(1).sum())


def test_the_plant_of_a_given_anchor_is_written_by_its_key_and_keeps_what_it_cannot_write() -> None:
    for axis in (TALL, UNREAD):
        made = plant(axis)
        labels = made.text.labels()
        rows = made.numbering.rows(labels, axis)
        wrote = np.concatenate(made.truth)
        writable = (rows >= 0).all(1)
        assert (writable == (wrote >= 0)).all()
        assert (made.key.letters(rows)[writable] == wrote[writable]).all()
        assert (made.key.theta[made.numbering.fixed >= 0] == made.numbering.fixed[made.numbering.fixed >= 0]).all()
        kept = [(mine, theirs) for mine, theirs, ok in zip(labels, shape().labels(), writable) if not ok]
        assert all(mine == theirs for mine, theirs in kept)
    assert (np.concatenate(plant(TALL).truth) >= 0).all() and (np.concatenate(plant(UNREAD).truth) < 0).any()


def test_the_reader_of_a_given_anchor_returns_most_of_its_plant() -> None:
    made = plant(TALL)
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    found = anchor.read(made.text, TALL, model, streams.np_rng(1, "read"), QUICK, QUICK_STAGES)
    assert anchor.letters_back(found, made.truth) > 0.6
    turned = anchor.read(
        made.text,
        TALL,
        model,
        streams.np_rng(1, "read"),
        QUICK,
        QUICK_STAGES,
        order=np.random.default_rng(3).permutation(17),
    )
    assert anchor.letters_back(turned, made.truth) < anchor.letters_back(found, made.truth)


def test_the_split_is_by_pages_and_an_unseen_parameter_is_unread() -> None:
    text = shape()
    assert len(text.learning()) == 3 and len(text.held_out()) == 3
    learned = [label for page in text.learning() for label in anchor.page_labels(page)]
    numbering = anchor.numbered(learned, WHOLE)
    assert (numbering.rows(learned, WHOLE) >= 0).all()
    stems = {label[0] for label in learned}
    adjustments = {label[1] for label in learned}
    held = [label for page in text.held_out() for label in anchor.page_labels(page)]
    unseen = np.array([label[0] not in stems or label[1] not in adjustments for label in held])
    assert ((numbering.rows(held, WHOLE) < 0).any(1) == unseen).all()
    assert 0.05 < unseen.mean() < 0.4
    assert abs(anchor.profile(text, WHOLE)["unread"] - unseen.mean()) < 1e-3


def test_runs_break_at_unread_words() -> None:
    runs = anchor.runs_of(np.array([3, 4, -1, -1, 5, -1]))
    assert [run.tolist() for run in runs] == [[3, 4], [5]]
    reading = anchor.reading_of((np.array([3, -1, 5]), np.array([-1, -1])))
    assert reading.sections == [[(3,), None, (5,)]]


def test_null_line_keeps_the_edges_and_the_words_of_every_line() -> None:
    text = shape()
    null = anchor.null_text(text, "line", streams.np_rng(1, "line"))
    moved = 0
    for page, new_page in zip(text.pages, null.pages):
        for line, new in zip(page, new_page):
            assert line[0] == new[0] and line[-1] == new[-1]
            assert collections.Counter(line) == collections.Counter(new)
            moved += line != new
    assert moved > 50


def test_null_adjust_keeps_every_stem_in_place_and_the_adjustments_of_a_stem_on_its_page() -> None:
    text = shape()
    null = anchor.null_text(text, "adjust", streams.np_rng(1, "adjust"))
    changed = 0
    for page, new_page in zip(text.pages, null.pages):
        old, new = anchor.page_labels(page), anchor.page_labels(new_page)
        assert [label[0] for label in old] == [label[0] for label in new]
        assert collections.Counter(old) == collections.Counter(new)
        changed += sum(a != b for a, b in zip(old, new))
    assert changed > 200


def test_null_all_keeps_the_words_and_the_shape() -> None:
    text = shape()
    null = anchor.null_text(text, "all", streams.np_rng(1, "all"))
    assert collections.Counter(text.labels()) == collections.Counter(null.labels())
    assert [[len(line) for line in page] for page in text.pages] == [
        [len(line) for line in page] for page in null.pages
    ]


def test_the_plant_is_written_by_its_key_on_the_shape_of_the_manuscript() -> None:
    for axis in (WHOLE, NEAR_SUM):
        made = plant(axis)
        assert [[len(line) for line in page] for page in made.text.pages] == [
            [len(line) for line in page] for page in shape().pages
        ]
        rows = made.numbering.rows(made.text.labels(), axis)
        assert (rows >= 0).all()
        assert (made.key.letters(rows) == np.concatenate(made.truth)).all()
        assert additive_key.Stream([rows], made.numbering.spans).in_reach(made.key)
        assert set(made.text.labels()) <= set(shape().labels())
        assert made.balance < 0.05


def test_the_plant_carries_the_plain_text_of_the_language() -> None:
    made = plant()
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    letters = np.concatenate(made.truth)
    assert (model.bits(letters) - model.unigram_bits(letters)) / len(letters) > 0.5


def test_the_plant_is_near_the_manuscript() -> None:
    mine, theirs = anchor.profile(plant().text, WHOLE), anchor.profile(shape(), WHOLE)
    assert abs(mine["stem_bits"] - theirs["stem_bits"]) < 0.6
    assert abs(mine["adjustment_bits"] - theirs["adjustment_bits"]) < 0.3
    assert abs(mine["same_stem"] - theirs["same_stem"]) < 0.02


def test_slips_change_a_small_share_of_the_plant() -> None:
    clean, slipped = plant().text.labels(), plant(WHOLE, 0.05).text.labels()
    share = sum(a != b for a, b in zip(clean, slipped)) / len(clean)
    assert 0.03 < share < 0.2


def test_the_reader_reads_more_of_the_plant_than_chance() -> None:
    made = plant()
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    found = anchor.read(made.text, WHOLE, model, streams.np_rng(1, "read"), QUICK, QUICK_STAGES)
    assert found.learned_letters == sum(len(anchor.page_labels(page)) for page in made.text.learning())
    assert 0.0 < found.unread < 0.4
    assert anchor.letters_back(found, made.truth) > 0.2
