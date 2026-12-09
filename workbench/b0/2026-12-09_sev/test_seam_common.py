"""
Tests of seam_common.py and seam_run.py. Run from data/ with the path of seam_run.py's docstring:
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-09_sev/ -q
"""

from __future__ import annotations

import collections

import numpy as np
import pytest

import seam_run
import state_common as st
import seam_common as seam


def W(word: str) -> tuple[str, ...]:
    return tuple(word.split())


def rng(*parts: object) -> np.random.Generator:
    return np.random.default_rng([7, *(sum(map(ord, str(part))) for part in parts)])


@pytest.fixture(scope="module")
def hand2():
    return seam.manuscript("hand 2")


@pytest.mark.parametrize(
    ("word", "how", "prefix", "core"),
    [
        ("q o k e e d y", "q", "q", "o k e e d y"),
        ("q o k e e d y", "qo", "q o", "k e e d y"),
        ("o k ar", "qo", "", "o k ar"),
        ("o k ar", "qo o", "o", "k ar"),
        ("o", "qo o", "", "o"),
        ("o l", "qo o l y", "o", "l"),
        ("o l k e e d y", "qo o l y", "o l", "k e e d y"),
        ("l ch e d y", "qo o l y", "l", "ch e d y"),
        ("y k e e y", "qo o l y", "y", "k e e y"),
        ("o d aiin", "edit", "", "o d aiin"),
        ("o k aiin", "edit", "o", "k aiin"),
        ("o ar", "qo o l y a", "o ar", ""),
        ("aiin", "qo o l y a", "aiin", ""),
        ("ar o l", "qo o l y a", "ar", "o l"),
        ("d aiin", "qo o l y a", "", "d aiin"),
    ],
)
def test_cut_prefix(word, how, prefix, core):
    assert seam.cut_prefix(W(word), how) == (W(prefix), W(core))


@pytest.mark.parametrize(
    ("word", "how", "body", "tail"),
    [
        ("q o k e e d y", "y", "q o k e e d", "y"),
        ("q o k e e d y", "dy y", "q o k e e", "d y"),
        ("d aiin", "dy y", "d aiin", ""),
        ("d aiin", "dy y n", "d", "aiin"),
        ("o k al", "dy y n", "o k al", ""),
        ("o k al", "dy y n l r s", "o k", "al"),
        ("y", "dy y", "", "y"),
        ("ch e e y", "edit", "ch", "e e y"),
    ],
)
def test_cut_tail(word, how, body, tail):
    assert seam.cut_tail(W(word), how) == (W(body), W(tail))


def test_an_unknown_cut_is_an_error():
    with pytest.raises(ValueError):
        seam.cut_prefix(W("q o k"), "qok")
    with pytest.raises(ValueError):
        seam.cut_tail(W("q o k"), "ky")


def test_a_cut_keeps_the_word_and_leaves_a_core(hand2):
    for how in seam.CUTS:
        for units in set(hand2.units):
            prefix, core = seam.cut_prefix(units, how)
            assert prefix + core == units
            assert core or how.endswith(" a")
    for how in seam.TAILS:
        for units in set(hand2.units):
            body, tail = seam.cut_tail(units, how)
            assert body + tail == units


def test_the_tail_cutter_is_the_tail_cut_of_the_word_read_backwards():
    cutter = seam.tail_cutter("dy y n l r s")
    assert cutter(W("q o k e e d y")[::-1]) == (W("y d"), W("e e k o q"))
    cut = seam.cut_of([W("q o k e e d y")[::-1], W("d aiin")[::-1]], cutter, backwards=True)
    assert cut.prefix.tolist() == ["dy", "aiin"]
    assert cut.core1.tolist() == ["e", "d"]
    assert cut.first.tolist() == ["y", "aiin"]


def test_cut_of_gives_the_first_and_the_last_unit_of_the_word(hand2):
    for how in seam.CUTS:
        cut = seam.cut_of(hand2.units, seam.prefix_cutter(how))
        assert cut.first.tolist() == [units[0] for units in hand2.units]
        assert cut.end.tolist() == [units[-1] for units in hand2.units]


def test_bits_is_edge_bits():
    drawn = rng("bits")
    one = drawn.integers(0, 7, 500).astype(str)
    two = np.char.add(one, drawn.integers(0, 3, 500).astype(str))
    assert seam.bits(one, two) == pytest.approx(st.edge_bits(list(one), list(two)))
    assert seam.bits(one, one) == pytest.approx(seam.entropy(one))
    assert seam.bits(one[:0], two[:0]) == 0.0


def test_the_stretches_are_the_texts_of_the_state_probe(hand2):
    assert hand2.units == st.manuscript("hand 2").units
    assert seam.manuscript("hand 2", "clean").units == st.manuscript("hand 2", None, "clean").units
    assert seam.manuscript("f57r+f88v+f66r").loci == st.manuscript(seam.SPECIAL).loci
    assert seam.page_names("page f66r") == ("f66r",)
    assert "f66r" not in seam.page_names("language B without f66r")
    assert "f76r" in seam.page_names("book hand 2")
    with pytest.raises(ValueError):
        seam.page_names("hand 9")


def test_the_seam_is_the_seam_of_the_state_probe(hand2):
    cut = seam.cut_of(hand2.units, seam.prefix_cutter("qo o"))
    found = seam.seam_parts(cut, seam.inside_lines(hand2.line))
    assert found["seam"] == pytest.approx(st.seam_bits(hand2, rng("seam"), draws=1)[0])
    assert found["both"] == pytest.approx(found["to_mark"] + found["kernel_given"])
    assert found["both"] >= found["seam"] - 1e-9


def test_two_draws_of_a_null_differ_and_keep_what_they_should(hand2):
    cut = seam.cut_of(hand2.units, seam.prefix_cutter("qo o"))
    drawn = rng("nulls")
    for order in (seam.lines_order, seam.inner_order):
        one, two = order(hand2.line, drawn), order(hand2.line, drawn)
        assert (one != two).any()
        assert (hand2.line[one] == hand2.line).all()
        assert sorted(one) == list(range(len(hand2)))
    inner = seam.inner_order(hand2.line, drawn)
    edge = np.r_[True, hand2.line[1:] != hand2.line[:-1]] | np.r_[hand2.line[1:] != hand2.line[:-1], True]
    assert (inner[edge] == np.arange(len(hand2))[edge]).all()

    for page in (hand2.page, None):
        one, two = seam.prefix_source(cut, page, drawn), seam.prefix_source(cut, page, drawn)
        assert (one != two).any()
        assert (cut.core[one] == cut.core).all()
        dealt = cut.prefixes_from(one)
        assert (dealt.core == cut.core).all()
        assert collections.Counter(zip(dealt.prefix, dealt.core)) == collections.Counter(zip(cut.prefix, cut.core))
        assert (dealt.prefix != cut.prefix).any()
        assert 0 < seam.movable(cut, page) < 1
    assert (hand2.page[seam.prefix_source(cut, hand2.page, drawn)] == hand2.page).all()
    assert seam.movable(cut, None) > seam.movable(cut, hand2.page)
    one, two = seam.page_source(hand2.page, drawn), seam.page_source(hand2.page, drawn)
    assert (one != two).any()
    assert (hand2.page[one] == hand2.page).all()


def test_control_sets_have_the_count_of_the_prefixed_words_and_differ(hand2):
    cut = seam.cut_of(hand2.units, seam.prefix_cutter("q"))
    sets = seam.control_sets(cut, 10, rng("control"))
    assert len(sets) == len(set(sets)) == 10
    assert seam.control_sets(cut, 10, rng("control")) == sets
    assert seam.control_sets(cut, 10, rng("another")) != sets
    target = int(cut.prefixed.sum())
    for chosen in sets:
        assert "q" not in chosen
        control = seam.cut_of(hand2.units, seam.control_cutter(chosen))
        assert abs(int(control.prefixed.sum()) - target) <= seam.TOLERANCE * target
        assert set(control.prefix[control.prefixed]) <= chosen
    everything = seam.cut_of(hand2.units, lambda units: (units[:1], units[1:]) if len(units) > 1 else ((), units))
    assert seam.control_sets(everything, 5, rng("none")) == []


def planted(rule: str, drawn: np.random.Generator, lines: int = 400) -> tuple[list[seam.Units], np.ndarray, np.ndarray]:
    """
    A text of lines of eight words. `prefix`: the prefix is a function of the end of the word before (`q o` after
    `y`, `o` after `aiin`, none after `l`) and the core is drawn freely. `core`: no word has a prefix and the first
    unit of the core is a function of the end of the word before.
    """
    after = (
        {"y": W("q o"), "aiin": W("o"), "l": ()} if rule == "prefix" else {"y": W("k"), "aiin": W("ch"), "l": W("d")}
    )
    starts, ends = (W("k"), W("ch"), W("d")), (W("e y"), W("aiin"), W("o l"))
    units, line = [], []
    for number in range(lines):
        before = ""
        for _ in range(8):
            start = starts[drawn.integers(3)] if rule == "prefix" else after.get(before, starts[drawn.integers(3)])
            prefix = after.get(before, ()) if rule == "prefix" else ()
            word = (*prefix, *start, *ends[drawn.integers(3)])
            units.append(word)
            line.append(number)
            before = word[-1]
    return units, np.array(line), np.array(line) // 40


def test_a_planted_prefix_puts_the_seam_on_the_prefix_and_a_planted_core_on_the_core():
    units, line, page = planted("prefix", rng("plant prefix"))
    found = seam.decomposed(units, line, page, seam.prefix_cutter("qo o"), rng("a"), draws=5, controls=0)
    assert found.over("to_mark") > 1.3
    assert abs(found.over("kernel_given")) < 0.02
    assert abs(found.over("to_kernel")) < 0.02
    assert abs(found.kept("to_mark")) < 0.05
    assert abs(found.kept("to_mark", "stretch")) < 0.05
    assert found.over("to_mark", "inner") > 1.3

    units, line, page = planted("core", rng("plant core"))
    found = seam.decomposed(units, line, page, seam.prefix_cutter("qo o"), rng("b"), draws=5, controls=0)
    assert found.prefixed == 0
    assert abs(found.over("to_mark")) < 1e-9
    assert found.over("kernel_given") > 1.3


def test_the_tail_side_reads_the_text_backwards():
    units, line, page = planted("prefix", rng("plant tail"))
    found = seam.decomposed(
        units, line, page, seam.tail_cutter("dy y n l r s"), rng("c"), draws=5, backwards=True, controls=0
    )
    assert found.over("seam") > 1.3
    assert found.over("to_mark") > 1.3
    assert found.prefixed == pytest.approx(1.0, abs=0.01)
    across = seam.marks_across(units, line, "dy y n l r s", "qo o", rng("d"), draws=5)
    assert across["tail_to_prefix"] > 1.3
    assert abs(across["beyond_marks"]) < 0.05


def test_classes_and_end_kinds():
    assert [seam.core_class(unit) for unit in ("k", "ch", "d", "aiin", "l", seam.EMPTY)] == [
        "tall", "chsh", "d", "a", "other", "other",
    ]  # fmt: skip
    assert seam.three_classes(np.array(["t", "sh", "d", "ar"])).tolist() == ["tall", "chsh", "other", "other"]
    assert seam.end_kind(W("e e d y")) == "mask"
    assert seam.end_kind(W("y")) == "mask"
    assert seam.end_kind(W("e d")) == "other"
    assert seam.end_kind(W("aiin")) == "a"
    assert seam.end_kind(()) == "none"
    assert seam.end_kind(W("o l")) == "other"


def test_lag_shares_and_covering():
    labels = np.array(list("ababab" "aabb"))
    line = np.array([0] * 6 + [1] * 4)
    found = seam.lag_shares(labels, line, (1, 2))
    assert found[1] == pytest.approx(2 / 8)
    assert found[2] == pytest.approx(4 / 6)
    lagged = seam.lagged(labels, line, rng("lag"), 50, (2,))
    assert lagged[2][0] == pytest.approx(4 / 6)
    assert lagged[2][1] < 4 / 6
    assert seam.covering([5, 3, 1, 1], 0.5) == 1
    assert seam.covering([5, 3, 1, 1], 0.9) == 3
    assert seam.shares_apart(["a", "a"], ["b", "b"]) == 1.0


def test_guesses_and_the_table_of_passages():
    units, line, page = planted("prefix", rng("plant guess"), lines=120)
    text = seam.pair.Text("planted", ("a", "b", "c"), tuple(units), (), (), page, line, line)
    cut = seam.cut_of(units, seam.prefix_cutter("qo o"))
    found = seam_run.guesses(cut, cut.end, text)
    assert found["after the last unit before"] == 1.0
    assert found["most frequent"] < 0.5
    assert found["by the first unit of the core"] < 0.5
    table, by_core, common = seam_run.passage_table(text, "qo o")
    assert set(by_core) == {"k", "ch", "d"}
    assert table["y"].most_common(1)[0][0] == "qo"
    assert table["l"].most_common(1)[0][0] == seam.EMPTY
    assert set(table[seam.START]) == {seam.EMPTY}
    assert common in ("qo", "o", seam.EMPTY)


def test_pair_rows_sum_to_the_information():
    drawn = rng("pairs")
    one = drawn.integers(0, 5, 400).astype(str)
    two = np.where(drawn.random(400) < 0.5, one, drawn.integers(0, 5, 400).astype(str))
    rows = seam.pair_rows(one, two)
    assert sum(row[4] for row in rows) == pytest.approx(seam.bits(one, two))
    assert sum(row[2] for row in rows) == 400
    assert rows[0][0] == rows[0][1]
    assert rows[0][3] > 1


def test_q_goes_by_what_it_was_planted_by():
    drawn = rng("q")
    end = drawn.integers(0, 3, 3000).astype(str)
    unit = drawn.integers(0, 3, 3000).astype(str)
    by_end = seam_run.q_bits(end == "0", end, unit)
    assert by_end["I(q; ending before)"] > 0.8
    assert by_end["I(q; unit after o)"] < 0.01
    assert by_end["I(q; ending before | unit after o)"] > 0.8
    assert by_end["I(q; unit after o | ending before)"] < 0.01
    assert seam_run.after_o("k") == "tall"
    assert seam_run.after_o("sh") == "ch sh"
    assert seam_run.after_o("l") == "l"
    assert seam_run.after_o("aiin") == "other"
