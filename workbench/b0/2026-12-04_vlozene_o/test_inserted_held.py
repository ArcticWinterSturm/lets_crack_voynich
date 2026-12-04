"""
Tests of the tables and gates of inserted_held.py on made-up texts and made-up rows (no manuscript is read).

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o \
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_vlozene_o/test_inserted_held.py -q
"""

from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

import inserted_held as held
import inserted_common as inserted
import test_inserted_common as made_up


@pytest.fixture(scope="module")
def values() -> dict:
    text = inserted.held("setting", made_up.mixed_pages(), "line", 1.0, True, random.Random(4))
    return held.measure(held.Case(text, "nothing", inserted.NULLS, 120, curve=True), random.Random(1))


def test_words_follow_the_limits_of_the_registration() -> None:
    word = lambda across, within: held.word_of(
        held.words_of({"both p c": across, "both p n": 0.9, "same both p n": within})
    )
    assert word(0.01, 0.9) == "setting"
    assert word(0.2, 0.01) == "batch"
    assert word(0.2, 0.2) == "nothing"
    assert word(0.03, 0.001) == "undecided"
    assert word(0.2, 0.03) == "undecided"


def test_a_planted_setting_is_read_and_printed(values: dict) -> None:
    assert held.word_of(values) == "setting"
    table = held.unit_table(values, inserted.NULLS)
    assert "pairs of different bodies" in table and "pairs of same bodies" in table
    assert held.value_line(values, held.PLANT_NULLS).endswith(held.WORDS["setting"])


def test_gate_prints_the_word_and_respects_a_failed_control(values: dict) -> None:
    run = SimpleNamespace(rows=[SimpleNamespace(kind="manuscript", values=values)])
    assert held.gate(run, SimpleNamespace(word="holds")).endswith(f"GATE: {held.WORDS['setting']}")
    assert held.gate(run, SimpleNamespace(word="control failed")).endswith("(the control failed)")
    assert "NOT MEASURED" in held.gate(SimpleNamespace(rows=[]), SimpleNamespace(word="holds"))


def test_the_size_gate_takes_the_smallest_size_read_right() -> None:
    def rows(tail: str, loud: int, pairs: int) -> list:
        out = []
        for kind in (*held.QUIET, *held.LOUD):
            hits = loud if kind in held.LOUD else 0
            out += [
                SimpleNamespace(kind="candidate", name=kind + tail, values={"setting": int(k < hits), "pairs": pairs})
                for k in range(held.PLANTS)
            ]
        return out

    thin = f" on every {held.THIN}. page"
    shapes = {"": 5000, thin: 2500}
    needed, lines = held.needed_pairs(SimpleNamespace(rows=rows("", 20, 5400) + rows(thin, 20, 2700)), shapes)
    assert needed == 2500 and len(lines) == 2
    needed, _ = held.needed_pairs(SimpleNamespace(rows=rows("", 19, 5400) + rows(thin, 12, 2700)), shapes)
    assert needed == 5000
    needed, _ = held.needed_pairs(SimpleNamespace(rows=rows("", 10, 5400) + rows(thin, 12, 2700)), shapes)
    assert needed is None


def test_rows_without_edge_words_and_first_lines_are_measured() -> None:
    text = made_up.mixed_pages(pages=3)
    whole = held.pairs_of_shape(text)
    for skip in ("edge words", "first lines"):
        found = held.measure(held.Case(text, skip, held.PLANT_NULLS, 10), random.Random(2))
        assert 0 < found["pairs"] < whole
