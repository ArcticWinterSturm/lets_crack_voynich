"""
Tests of state_common.py and state_run.py. Run from data/ with the path of state_run.py's docstring:
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-08_stav/ -q
"""

from __future__ import annotations

import functools
import collections

import numpy as np
import pytest

import state_run
import state_pool
import state_common as st
from box.battery import edit_digits

V = st.View
RANDOM_NULLS = (
    (V("S1", "end7"), "line"),
    (V("S1", "end7"), "seam"),
    (V("S1", "end7"), "adjust"),
    (V("S1", "mask"), "seam"),
    (V("S1", "anchor"), "seam"),
    (V("S3", "end7", "start3", reset="paragraph"), "seam"),
    (V("S1A", "end7"), "seam"),
    (V("S4E"), "adjust"),
)
WRITTEN = (
    V("S1", "end7"),
    V("S1A", "last"),
    V("S2A", "end7"),
    V("S2K", "end3"),
    V("S2P", "end3"),
    V("S2M", "end2"),
    V("S2E", "end6"),
    V("S3", "end7", "start3", reset="paragraph"),
    V("S3W", "last", "fine", reset="paragraph"),
    V("S1", "end7", opening="setting"),
)


@functools.cache
def hand() -> st.pair.Text:
    return st.manuscript("hand 2", 2)


def rng(*parts: object) -> np.random.Generator:
    return st.streams.np_rng(7, *parts)


def test_special_stretch_holds_out_f66r() -> None:
    text = st.manuscript("f57r+f88v>f66r")
    cols = st.columns_of(text, V("S1", "end7"))
    assert text.pages == ("f57r", "f66r", "f88v")
    assert set(cols.page[~cols.learning()].tolist()) == {1}


def test_what_a_word_hands_on() -> None:
    word = ("q", "o", "k", "e", "e", "d", "y")
    assert st.handed_on(word, "last", "tall") == "y"
    assert st.handed_on(word, "end7", "tall") == "dy"
    assert st.handed_on(("ch", "e", "y"), "end7", "tall") == "y"
    assert st.handed_on(("d", "aiin"), "end7", "tall") == "n"
    assert st.handed_on(("o", "k", "al"), "end6", "tall") == "l"
    assert st.handed_on(("o", "k", "ar"), "end6", "tall") == "rs"
    assert st.handed_on(("o", "k", "ar"), "end3", "tall") == "liquid"
    assert st.handed_on(("o", "k", "ar"), "end2", "tall") == "other"
    assert st.handed_on(word, "end2", "tall") == "y"
    assert st.handed_on(word, "mask", "tall") == "eedy"
    assert st.handed_on(("ch", "o", "l"), "mask", "tall") == "other"
    assert st.handed_on(word, "anchor", "tall") == st.stem_runs.row_places()["k"]
    assert st.start_of(word, "start3") == "tall"
    assert st.start_of(("ch", "e", "d", "y"), "start3") == "bench"
    assert st.start_of(("d", "aiin"), "start3") == "other"
    assert st.start_of(word, "fine") == ("qo", "k")
    with pytest.raises(ValueError):
        st.handed_on(word, "end9", "tall")


def test_state_is_what_the_word_before_hands_on_and_start_after_a_reset() -> None:
    text = hand()
    for reset in ("line", "paragraph"):
        cols = st.columns_of(text, V("S1", "last", reset=reset))
        of = text.line if reset == "line" else text.paragraph
        for at in range(len(text)):
            first = at == 0 or of[at] != of[at - 1]
            assert cols.opens[at] == first
            assert cols.state[at] == (st.START if first else text.units[at - 1][-1])


@pytest.mark.parametrize(("view", "kind"), RANDOM_NULLS)
def test_two_draws_of_a_null_are_two_texts(view: st.View, kind: str) -> None:
    text = hand()
    one = st.null_columns(text, view, kind, rng(kind, 1))
    two = st.null_columns(text, view, kind, rng(kind, 2))
    again = st.null_columns(text, view, kind, rng(kind, 1))
    own = st.columns_of(text, view)
    words = [tuple(zip(cols.stem, cols.edit, cols.state)) for cols in (own, one, two, again)]
    assert words[1] != words[0] and words[2] != words[0]
    assert words[1] != words[2]
    assert words[1] == words[3]


def test_seam_null_keeps_every_state_and_every_edge_of_a_word() -> None:
    text = hand()
    for view in (V("S1", "end7"), V("S1", "mask"), V("S1", "anchor"), V("S2P", "end3")):
        source = st.seam_source(text, view, rng("seam", str(view)))
        dealt = text.with_words(text.name, source)
        assert sorted(source.tolist()) == list(range(len(text)))
        assert st.columns_of(dealt, view).state == st.columns_of(text, view).state
        assert [units[0] for units in dealt.units] == [units[0] for units in text.units]
        assert [units[-1] for units in dealt.units] == [units[-1] for units in text.units]
        assert dealt.units != text.units
        assert (text.page[source] == text.page).all()


def test_segment_null_keeps_the_seams_as_a_multiset_and_changes_their_order() -> None:
    text = hand()
    for view in (V("S3", "end7", "start3", reset="paragraph"), V("S3", "last", "fine"), V("S1A", "end7")):
        own = st.columns_of(text, view)
        source = st.seam_source(text, view, rng("segments", str(view)))
        dealt = st.columns_of(text.with_words(text.name, source), view)
        assert sorted(source.tolist()) == list(range(len(text)))
        labels = [st.word_labels(cols, view) for cols in (own, dealt)]
        for page in range(own.pages):
            mine = np.flatnonzero(own.page == page)
            before, after = ([found[at] for at in mine] for found in labels)
            assert collections.Counter(before) == collections.Counter(after)
        assert labels[0] != labels[1]


def test_adjust_keeps_states_and_stems_and_the_edits_of_every_group() -> None:
    text = hand()
    view = V("S1", "end7")
    own = st.columns_of(text, view)
    dealt = st.null_columns(text, view, "adjust", rng("adjust"))
    assert dealt.state == own.state and dealt.stem == own.stem
    groups = [collections.Counter(zip(cols.page.tolist(), cols.stem, cols.state, cols.edit)) for cols in (own, dealt)]
    assert groups[0] == groups[1]
    assert dealt.edit != own.edit


def test_halves_moves_the_states_on_by_one_word() -> None:
    text = hand()
    view = V("S1", "end7")
    own = st.columns_of(text, view)
    moved = st.null_columns(text, view, "halves", rng("halves"))
    first = np.flatnonzero(own.page == 0)
    assert [moved.state[at] for at in first[1:]] == [own.state[at] for at in first[:-1]]
    assert moved.stem == own.stem and moved.edit == own.edit


def test_dealt_within_stays_inside_the_groups() -> None:
    group = np.array([0, 1, 0, 2, 1, 0, 2, 2])
    source = st.dealt_within(group, rng("dealt"))
    assert sorted(source.tolist()) == list(range(len(group)))
    assert (group[source] == group).all()


@pytest.mark.parametrize("view", WRITTEN)
def test_a_plant_is_written_by_the_classes_its_reader_reads(view: st.View) -> None:
    plant = st.planted(hand(), view, "latin", 1)
    cols = st.columns_of(plant.text, view)
    truth = np.concatenate(plant.truth).reshape(len(cols), -1)
    quiet = st.idle(cols, view)
    letter_of: dict = {}
    for at, labels in enumerate(st.word_labels(cols, view)):
        if quiet[at]:
            assert (truth[at] == -1).all()
            continue
        for slot, label in enumerate(labels):
            assert letter_of.setdefault((slot, label), int(truth[at, slot])) == truth[at, slot]
            assert truth[at, slot] >= 0
    assert len(plant.text) == len(hand())
    assert (plant.text.line == hand().line).all()
    assert set(plant.text.units) <= set(hand().units)


def test_a_plant_holds_the_plain_text_in_order() -> None:
    view = V("S1A", "end7")
    plant = st.planted(hand(), view, "latin", 1)
    wrote = np.concatenate(plant.truth)
    plain = st.anchor.plain_stock("latin", max(len(hand()), st.anchor.DRY_WORDS), 500 + 1511 % 6000)
    at = 0
    for letter in wrote:
        while plain[at] != letter:
            at += 1
        at += 1
    assert at <= len(wrote) / (1 - plant.skipped) + 1


@pytest.mark.parametrize("view", (V("S4W"), V("S4E"), V("S4WE", reset="paragraph")))
def test_a_walk_plant_moves_by_the_step_of_its_word(view: st.View) -> None:
    plant = st.planted(hand(), view, "latin", 1)
    cols = st.columns_of(plant.text, view)
    truth = np.concatenate(plant.truth)
    step_of: dict = {}
    before = None
    for at, labels in enumerate(st.word_labels(cols, view)):
        before = None if cols.opens[at] else before
        assert step_of.setdefault((before, labels), int(truth[at])) == truth[at]
        before = int(truth[at])


def test_walked_is_the_walk_and_breaks_at_an_unseen_word() -> None:
    rows = np.array([[0, 3], [1, 3], [2, 4], [0, 4], [1, -1], [2, 3], [0, 3]])
    opens = np.array([True, False, False, True, False, False, True])
    theta = np.array([2, 5, 11, 1, 7])
    sigma = np.arange(st.LETTERS)[::-1].copy()
    found = st.walked(rows, opens, theta, sigma)
    assert found.tolist() == [16 - 3, 16 - 9, 16 - (9 + 18) % 17, 16 - 9, -1, -1, 16 - 3]
    whole = rows[:4]
    walk = st.Walk(whole, opens[:4], np.zeros(4, dtype=np.int64), np.full(5, -1))
    assert sigma[walk.places(theta)].tolist() == found[:4].tolist()


def test_walk_search_finds_a_planted_walk() -> None:
    model = st.model_of("latin")
    letters = st.anchor.plain_stock("latin", 1500, 700)[:1500]
    sigma = rng("walk sigma").permutation(st.LETTERS)
    place = np.argsort(sigma)[letters]
    opens = np.arange(len(letters)) % 9 == 0
    before = np.where(opens, 0, np.roll(place, 1))
    rows = ((place - before) % st.LETTERS)[:, None]
    walk = st.Walk(rows, opens, np.zeros(len(rows), dtype=np.int64), np.arange(st.LETTERS))
    theta, found, score = st.walk_search(walk, model, rng("walk search"), st.WalkBudget(restarts=2, moves=4000))
    assert (found[walk.places(theta)] == letters).mean() > 0.9
    assert score == pytest.approx(walk.score(np.arange(st.LETTERS), sigma, model), rel=0.02)


def test_seam_of_the_manuscript_is_above_its_shuffled_lines() -> None:
    seam, shuffled = st.seam_bits(hand(), rng("seam bits"), 5)
    assert seam > shuffled + 0.1
    assert st.edge_bits(["a", "b", "a", "b"], ["x", "y", "x", "y"]) == pytest.approx(1.0)
    assert st.shares_off(["a", "a"], ["b", "b"]) == 1.0 and st.shares_off(["a", "b"], ["b", "a"]) == 0.0


def test_cells_parts_and_files() -> None:
    view = V("S1A", "end7")
    own = state_run.Cell("hand 2", 12, view, view)
    crossed = state_run.Cell("hand 2", 12, V("K0"), view)
    assert state_run.parts_of(own) == ("text", "line", "seam", "halves")
    assert state_run.parts_of(crossed) == ("text", "line")
    assert state_run.nulls_of(own.name) == st.NULLS["S1A"] and state_run.nulls_of(crossed.name) == ("line",)
    assert state_pool.file_of(own.name) == "plant" and state_pool.file_of(crossed.name) == "cross"
    assert state_pool.file_of(state_run.Cell("hand 2", 12, V("K0"), V("K0")).name) == "cross"
    assert state_pool.file_of(state_run.Cell("hand 2", 12, view).name) == "manuscript"
    assert state_run.cell_of(__import__("dataclasses").asdict(crossed)) == crossed
    names = [cell.name for cell in state_run.plant_cells()]
    assert len(names) == len(set(names))


def test_the_second_search_and_the_other_nulls_wait_for_the_probe() -> None:
    view = V("S1A", "end7")
    first = state_run.Cell("hand 2", 12, view, view)
    second = state_run.Cell("hand 2", 12, view, view, search=2)
    good = {"text": {"c": 1.0, "e": 1.0}, "line": {"c": [0.0] * st.DRAWS, "e": [0.0] * st.DRAWS}}
    bad = {"text": {"c": 1.0, "e": 0.0}, "line": {"c": [0.0] * st.DRAWS, "e": [0.0] * st.DRAWS}}
    assert state_run.worth_running(first, "text", {}) and state_run.worth_running(first, "line", {})
    assert not state_run.worth_running(first, "seam", {}) and not state_run.worth_running(second, "text", {})
    assert state_run.worth_running(first, "seam", {first.name: good})
    assert not state_run.worth_running(first, "seam", {first.name: bad})
    assert state_run.worth_running(second, "text", {first.name: good})
    assert not state_run.worth_running(second, "halves", {first.name: good})
    assert state_run.worth_running(second, "halves", {first.name: good, second.name: good})
    assert all(edit_digits.stem(units) for units in hand().units)


def test_a_plant_the_rule_cannot_write_is_a_row_and_decides_the_cell() -> None:
    view = V("S1A", "end7")
    cell = state_run.Cell("hand 2", 12, view, view)
    rows = {cell.name: {"text": {"unwritable": True}}}
    assert state_run.probed(rows[cell.name]) is False
    assert not state_run.worth_running(cell, "line", rows)
    assert state_run.verdict_of(rows[cell.name], cell.name) == {"unwritable": True, "probe": False, "read": False}
    assert "UNWRITABLE" in state_run.line_of(cell.name, rows[cell.name])
    cols = st.columns_of(hand(), view)
    unit_of = np.zeros((2, 3), dtype=np.int64)
    after = np.zeros((2, 3), dtype=np.int64)
    with pytest.raises(st.Unwritable):
        st.written(view, cols, unit_of, after, np.ones(3), np.ones(50, dtype=np.int64), rng("unwritable"))


def test_a_packed_script_says_which_parts_it_holds(tmp_path) -> None:
    view = V("S1A", "end7")
    parts = [(state_run.Cell("hand 2", 12, view, view), "text"), (state_run.Cell("hand 3", 12, view), "seam")]
    script = tmp_path / "packed.py"
    script.write_text(state_pool.packed([parts[:1], parts[1:]]))
    assert state_pool.sent_parts(script) == {(cell.name, part) for cell, part in parts}


def test_clean_text_cuts_l_words_as_the_original_and_drops_first_lines() -> None:
    import sys

    sys.path[:0] = [str(state_run.HERE.parent / "2026-11-24_slovo"), str(state_run.HERE.parent / "2026-11-24_zdi")]
    import slovo_wordwise_null as original

    raw, clean = st.manuscript("hand 2", 2), st.manuscript("hand 2", 2, "clean")
    shapes = {units for unit in st.UNITS for units in st.manuscript(unit).units}
    assert len(shapes) > 2500
    assert [units for units in shapes if st.cut_after_l(units) != original.cut_after_l(units)] == []
    assert st.joined_after_l() == {after for sign, after in original.pairs_inside_items() if sign == "l"}
    assert st.cut_after_l(("o", "l", "ch", "e", "d", "y")) == [("o", "l"), ("ch", "e", "d", "y")]
    assert st.cut_after_l(("o", "l", "k", "e", "e", "d", "y")) == [("o", "l", "k", "e", "e", "d", "y")]
    assert len(clean) != len(raw) and clean.name.endswith(" clean")
    assert len(set(clean.paragraph.tolist())) <= len(set(raw.paragraph.tolist()))
    split = st.manuscript("hand 2", 2, "clean+bench")
    assert not any(unit in st.BENCHES for units in split.units for unit in units)
    assert any(unit in st.BENCHES for units in clean.units for unit in units)
    with pytest.raises(ValueError):
        st.manuscript("hand 2", 2, "cleaner")


def test_a_word_with_a_bench_sets_the_state_anew() -> None:
    text = hand()
    plain = st.columns_of(text, V("S1A", "end7"))
    zero = st.columns_of(text, V("S1A", "end7", bench="zero"))
    held = [bool(st.bench_of(units)) for units in text.units]
    assert any(held)
    for at, bench in enumerate(held):
        assert zero.state[at] == (st.START if bench else plain.state[at])
    step = V("S1A", "end7", bench="step")
    labels = st.word_labels(st.columns_of(text, step), step)
    assert all(found[0][-1] == ("bench", st.bench_of(units)) for found, units in zip(labels, text.units))
    with pytest.raises(ValueError):
        st.labels_of(V("S2A", "end7", bench="step"), ("k",), st.edit_digits.edit(("k", "y")), "", "y", "")


@pytest.mark.parametrize(
    "view", (V("S1A", "end7", bench="zero"), V("S1A", "end7", bench="step"), V("S2A", "end7", bench="zero"))
)
def test_a_plant_with_the_bench_axis_is_written_as_it_is_read(view: st.View) -> None:
    test_a_plant_is_written_by_the_classes_its_reader_reads(view)


def test_plans_and_names_of_clean_cells() -> None:
    view = V("S1A", "end7")
    assert state_run.Cell("hand 2", 12, view, clean="clean").name.startswith("hand 2 12 pages clean | S1A")
    assert state_run.Cell("hand 2", 12, view).name.startswith("hand 2 12 pages | S1A")
    names = [cell.name for cell in state_run.plant_cells()]
    assert len(names) == len(set(names))
    assert not any("f57r" in name and "clean" in name.split(" | ")[0] for name in names)


def test_a_held_bench_stays_until_the_next_bench_or_reset() -> None:
    opens = np.array([True, False, False, False, False, True, False])
    assert st.held_benches(("", "cth", "", "ckh", "", "cph", ""), opens) == ["", "", "cth", "cth", "ckh", "", "cph"]
    text = hand()
    view = V("S1A", "end7", bench="held")
    cols, plain = st.columns_of(text, view), st.columns_of(text, V("S1A", "end7"))
    assert [state[0] for state in cols.state] == list(plain.state)
    assert {state[1] for state in cols.state} > {""}
    assert all(state == (st.START, "") for state, first in zip(cols.state, cols.opens) if first)
    source = st.seam_source(text, view, rng("held seam"))
    assert st.columns_of(text.with_words(text.name, source), view).state == cols.state


@pytest.mark.parametrize("view", (V("S1A", "end7", bench="held"), V("S2A", "end7", bench="held")))
def test_a_plant_with_a_held_bench_is_written_as_it_is_read(view: st.View) -> None:
    test_a_plant_is_written_by_the_classes_its_reader_reads(view)
