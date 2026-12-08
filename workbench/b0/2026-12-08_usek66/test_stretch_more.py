"""
Tests of stretch_more.py: the stems without `e`, the family entered, the plant held as not READ.

Run from data/ (X as in stretch_gate.py):
    env $X timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-08_usek66/test_stretch_more.py -q
"""

from __future__ import annotations

import spoj_text
import stretch_more as more
import spoj_common as spoj
import stretch_gate as gate
import stretch_units as units
import stretch_families as families


def test_no_stem_keeps_an_e_and_no_anchor_falls_on_it():
    unit = units.unit_of(units.LEARN_SIDES, 1, "noe")
    text = spoj_text.manuscript(unit, units.pages_of(unit))
    plain = spoj_text.manuscript(units.unit_of(units.LEARN_SIDES), 3)

    assert not any("e" in stem for stem in text.stems)
    assert any("e" in stem for stem in plain.stems)
    assert int((spoj.anchors_of(plain, "tall") == 15).sum()) == 66
    assert int((spoj.anchors_of(text, "tall") == 15).sum()) == 0
    assert text.edits == plain.edits


def test_the_family_has_the_nine_axes_on_both_texts():
    cells = families.FAMILIES[more.FAMILY].cells(units.unit_of(units.LEARN_SIDES))

    assert len(cells) == 18
    assert {units.parsed(cell.unit)[2] for cell in cells} == {"noe", "merge+noe"}
    assert all(not cell.axis.variant for cell in cells)


def test_the_plant_held_by_hand_is_not_read_whatever_its_rows_say():
    (family, name), _ = next(iter(more.NOT_READ.items()))
    rows = {
        (family, name, 1, "text"): {"c": -3.2, "e": 0.8, "back": 1.0},
        (family, name, 1, "line"): {"c": [-4.0] * 20, "e": [0.5] * 20},
    }

    assert gate.judged(rows, family, name, 1, ("line",))["read"] is False
    assert more.JUDGED(rows, family, name, 1, ("line",))["read"] is True
    assert gate.judged(rows, family, name, 2, ("line",)) == {}
