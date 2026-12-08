"""
Tests of stretch_units.py and of the rule of stretch_gate.py: the units entered into the readers, the pages
renumbered, the blocks of f66r as sections, the rule `third` of the share of `-eody`, the verdict of a cell.

Run from data/ (X as in stretch_gate.py):
    env $X timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-08_usek66/test_stretch_units.py -q
"""

from __future__ import annotations

import pytest

import spoj_text
import grouped_run
import pair_common as pair
import stretch_gate as gate
import stretch_units as units
import anchor_common as anchor
import section_common as section

TALL = anchor.Axis("sum", "near", False, "tall")


def test_the_main_split_learns_on_the_sides_and_reads_f66r():
    unit = units.unit_of(units.LEARN_SIDES)
    text = spoj_text.manuscript(unit, units.pages_of(unit))

    assert text.pages == ("f57r", "f66r", "f88v")
    assert int(text.learning().sum()) == 218
    assert int((~text.learning()).sum()) == 289


def test_the_other_split_reads_both_sides_as_one_page():
    unit = units.unit_of(units.LEARN_F66R)
    for text in (
        spoj_text.manuscript(unit, units.pages_of(unit)),
        pair.manuscript(unit, units.pages_of(unit), False, False),
        grouped_run.manuscript(unit, units.pages_of(unit)),
    ):
        assert text.pages == ("f66r", "f57r+f88v")
        assert int((text.page == 0).sum()) == 289
        assert int((text.page == 1).sum()) == 218


def test_a_laid_stretch_keeps_the_sides_of_the_split():
    unit = units.unit_of(units.LEARN_SIDES, 2)
    text = spoj_text.manuscript(unit, units.pages_of(unit))

    assert text.pages == ("f57r", "f66r", "f88v", "f66r") * 2
    assert int(text.learning().sum()) == 2 * 218
    assert int((~text.learning()).sum()) == 4 * 289

    other = units.unit_of(units.LEARN_F66R, 2)
    laid = spoj_text.manuscript(other, units.pages_of(other))
    assert laid.pages == ("f66r", "f57r+f88v") * 2
    assert int(laid.learning().sum()) == 2 * 289


def test_the_units_of_the_readers_stay_as_they_were():
    assert spoj_text.manuscript("f57r+f66r").pages == ("f66r", "f57r")
    assert section.manuscript("special", 3, "paragraph").split == "sections"


def test_sections_are_the_blocks_of_f66r_and_the_split_is_by_pages():
    unit = units.unit_of(units.LEARN_SIDES)
    cut = section.manuscript(unit, units.pages_of(unit), "paragraph")

    assert [found.page for found in cut.sections] == [0] * 2 + [1] * 15 + [2] * 3
    assert cut.learning().tolist() == [True] * 2 + [False] * 15 + [True] * 3
    assert sum(found.size for found in cut.sections) == len(cut.text.labels()) == 507
    assert "".join(cut.sections[4].sign) == "qor"

    other = units.unit_of(units.LEARN_F66R)
    turned = section.manuscript(other, units.pages_of(other), "paragraph")
    assert turned.learning().tolist() == [True] * 15 + [False] * 5
    assert [len(run) for run in turned.runs(False)] == [218]


def test_the_share_of_eody_gives_the_regime_by_three_rules():
    unit = units.unit_of(units.LEARN_SIDES)
    cut = section.manuscript(unit, units.pages_of(unit), "paragraph")
    modes = {
        name: section.given_state(cut, section.Setting("o_regime", sign=name), TALL, None).mode.tolist()
        for name in ("any", "third", "half")
    }
    signs = ["".join(found.sign) for found in cut.sections]
    qor, fary, doly = signs.index("qor"), signs.index("fary"), signs.index("doly")

    assert modes["half"][:2] == [1, 0]
    assert [modes[name][qor] for name in modes] == [1, 1, 1]
    assert [modes[name][fary] for name in modes] == [1, 1, 0]
    assert [modes[name][doly] for name in modes] == [1, 0, 0]
    with pytest.raises(ValueError):
        section.given_state(cut, section.Setting("o_regime", sign="most"), TALL, None)


def test_a_cell_is_read_only_above_every_draw_of_every_null():
    def rows(line_c: float, back: float = 1.0) -> dict:
        return {
            ("R", "cell", 1, "text"): {"c": -3.2, "e": 0.8, "back": back},
            ("R", "cell", 1, "line"): {"c": [line_c] * 20, "e": [0.5] * 20},
            ("R", "cell", 1, "adjust"): {"c": [-4.0] * 20, "e": [0.5] * 20},
        }

    nulls = ("line", "adjust")
    assert gate.judged(rows(-4.0), "R", "cell", 1, nulls) == {
        "over": {"line": (20, 20), "adjust": (20, 20)},
        "probe": True,
        "read": True,
    }
    assert gate.judged(rows(-3.0), "R", "cell", 1, nulls)["read"] is False
    assert "read" not in gate.judged(rows(-4.0), "R", "cell", 1, (*nulls, "matched"))
    assert gate.judged(rows(-4.0), "R", "cell", 2, nulls) == {}

    lost = {("R", "cell", 1, "text"): {"c": -3.2, "e": 0.8, "back": 0.2}}
    assert gate.judged(lost, "R", "cell", 1, nulls) == {"over": {}, "probe": False, "read": False}


def test_the_inserted_o_moves_the_anchor_and_the_variants_take_it_back():
    eody, edy = ("ch", "e", "o", "d", "y"), ("ch", "e", "d", "y")
    assert anchor.anchor_place(anchor.label_of(eody, False)[0], "first") == 15
    assert anchor.anchor_place(anchor.label_of(edy, False)[0], "first") == 14
    assert anchor.label_of(eody, True) == anchor.label_of(edy, True)

    stem = anchor.label_of(eody, False)[0]
    assert units.anchor_place(units.Varied(stem, False, False), "first") == 15
    assert units.anchor_place(units.Varied(stem, False, True), "first") == 0
    assert units.anchor_place(units.Varied(stem, True, False), "first") is None
    assert units.own_sign(units.Varied(stem, True, False), "first") == "ch"
    assert units.own_sign(stem, "first") is None


def test_e_is_the_anchor_of_a_sixth_of_the_words_of_f57r_and_f66r():
    unit = units.unit_of(units.LEARN_SIDES)
    cut = section.manuscript(unit, 2, "paragraph")
    labels = cut.text.labels()
    shares = {
        rule: sum(anchor.anchor_place(label[0], rule) == 15 for label in labels) / len(labels)
        for rule in ("first", "tall")
    }

    assert len(labels) == 376
    assert round(100 * shares["first"], 1) == 18.1
    assert round(100 * shares["tall"], 1) == 11.2


def test_a_text_variant_is_part_of_the_name_of_a_unit():
    unit = units.unit_of(units.LEARN_SIDES, 2, "merge+noe")

    assert unit == "f57r+f88v>f66r x2 merge+noe"
    assert units.parsed(unit) == (units.LEARN_SIDES, 2, "merge+noe")
    assert units.parsed(units.unit_of(units.LEARN_F66R)) == (units.LEARN_F66R, 1, "")
    merged = spoj_text.manuscript(units.unit_of(units.LEARN_SIDES, 1, "merge"), 3)
    plain = spoj_text.manuscript(units.unit_of(units.LEARN_SIDES), 3)
    assert merged.written == plain.written
    assert sum(one != other for one, other in zip(merged.stems, plain.stems)) > 20
    with pytest.raises(ValueError):
        units.unit_of(units.LEARN_SIDES, 1, "other")


def test_a_cell_with_its_texts_and_no_line_is_still_to_be_probed():
    back = {"over": {}}
    assert gate.state_of([back, back]) == "in progress"
    assert gate.state_of([{"over": {}, "probe": False, "read": False}, back]) == "plant not back"
    assert gate.state_of([{"over": {"line": (19, 20)}, "probe": False, "read": False}, back]) == "under line"
    assert gate.state_of([{}, back]) == "not run"
