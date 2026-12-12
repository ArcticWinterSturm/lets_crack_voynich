"""
Tests of syll_common.py, syll_i386.py and syll_run.py. Run from data/ with the path of syll_run.py's docstring and
$W/2026-11-24_meze added (the module of I386 the remade texts are held to):
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-09_slabiky/ -q
"""

from __future__ import annotations

import functools
import collections

import numpy as np
import pytest

import syll_run
import syll_text
import syll_i386
import syll_common as syll
from box.battery import edit_digits
from box.battery import syllable_key
from box.control import streams


@functools.cache
def stretch() -> syll.pair.Text:
    return syll_text.manuscript("f57r+f88v>f66r", syll_text.CLEAN)


def draw(kind: str, number: int) -> syll.pair.Text:
    return syll.null_text(stretch(), kind, streams.np_rng(1, "test", kind, number))


def test_the_stretch_with_f66r_learns_on_the_two_other_pages() -> None:
    text = stretch()
    learning = syll_text.learning(text)
    assert {text.pages[number] for number in np.unique(text.page[learning])} == {"f57r", "f88v"}
    assert {text.pages[number] for number in np.unique(text.page[~learning])} == {"f66r"}


@pytest.mark.parametrize("kind", ["line", "seam", "adjust", "band"])
def test_two_draws_of_a_null_give_two_texts_with_the_words_of_the_stretch(kind: str) -> None:
    one, two = draw(kind, 0), draw(kind, 1)
    assert one.units != two.units
    assert one.units != stretch().units
    assert collections.Counter(one.units) == collections.Counter(stretch().units)
    assert one.line.tolist() == stretch().line.tolist()


def test_every_null_keeps_what_it_says() -> None:
    text = stretch()
    lines = np.split(np.arange(len(text)), np.flatnonzero(np.diff(text.line)) + 1)
    by_line = draw("line", 0)
    for line in lines:
        assert sorted(by_line.units[at] for at in line) == sorted(text.units[at] for at in line)
        assert by_line.units[line[0]] == text.units[line[0]]
        assert by_line.units[line[-1]] == text.units[line[-1]]

    seam = draw("seam", 0)
    assert [(word[0], word[-1]) for word in seam.units] == [(word[0], word[-1]) for word in text.units]
    adjust = draw("adjust", 0)
    assert [edit_digits.stem(word) for word in adjust.units] == [edit_digits.stem(word) for word in text.units]
    counts = collections.Counter(text.units)
    band = draw("band", 0)
    assert [counts[word].bit_length() for word in band.units] == [counts[word].bit_length() for word in text.units]


def test_an_unknown_null_is_refused() -> None:
    with pytest.raises(ValueError):
        syll.null_text(stretch(), "no such", streams.np_rng(1))


def test_given_leaves_no_value_without_a_symbol_and_follows_the_counts() -> None:
    symbols = collections.Counter({"a": 50, "b": 30, "c": 10, "d": 5, "e": 5})
    values = collections.Counter({"x": 60, "y": 30, "z": 10})
    found = syll.given(symbols, values)
    assert set(found.values()) == {"x", "y", "z"}
    assert found["a"] == "x"
    assert found["b"] == "y"
    mass = collections.Counter()
    for symbol, value in found.items():
        mass[value] += symbols[symbol]
    assert mass["x"] > mass["y"] > mass["z"]


def test_a_planted_catalogue_writes_one_syllable_per_word_with_the_words_of_the_stretch() -> None:
    view = syll.View("K")
    plant = syll.planted(stretch(), view, 1)
    assert len(plant.text) == len(stretch()) == len(plant.truth)
    assert set(plant.text.units) <= set(stretch().units)
    assert plant.text.line.tolist() == stretch().line.tolist()
    written: dict = {}
    for word, syllable in zip(plant.text.units, plant.truth):
        assert written.setdefault(word, syllable) == syllable
    plain = syllable_key.plain("latin", True, 2 * len(stretch()), syll.SKIP + 977)
    kept = [syllable for syllable in plain if syllable in set(plant.truth)]
    assert list(plant.truth) == kept[: len(plant.truth)]
    assert syll.planted(stretch(), view, 2).truth != plant.truth


def test_a_planted_structured_text_has_one_onset_per_stem_and_one_rhyme_per_edit() -> None:
    plant = syll.planted(stretch(), syll.View("S"), 1)
    onset_of: dict = {}
    rhyme_of: dict = {}
    for word, syllable in zip(plant.text.units, plant.truth):
        onset, rhyme = syllable_key.parts(syllable)
        assert onset_of.setdefault(edit_digits.stem(word), onset) == onset
        assert rhyme_of.setdefault(edit_digits.edit(word), rhyme) == rhyme
    assert "" in onset_of.values()
    assert any(len(rhyme) > 1 for rhyme in rhyme_of.values())
    assert 0.0 <= plant.new < 1.0


def test_a_word_put_together_comes_apart_into_its_stem_and_edit() -> None:
    made = 0
    for word in set(stretch().units):
        for other in list(set(stretch().units))[:40]:
            stem, edit = edit_digits.stem(word), edit_digits.edit(other)
            found = syll.put_together(stem, edit)
            if found is not None:
                made += 1
                assert edit_digits.stem(found) == stem
                assert edit_digits.edit(found) == edit
    assert made > 100
    assert syll.put_together(("k", "y"), edit_digits.Edit("qo", 2, "dy")) == ("q", "o", "k", "e", "e", "d", "y")


def test_the_columns_of_a_view_number_the_words_or_their_stems_and_edits() -> None:
    catalogue = syll.columns(stretch(), syll.View("K"))
    assert catalogue.tokens.shape == (len(stretch()), 1)
    assert catalogue.sizes == (len(set(stretch().units)),)
    structured = syll.columns(stretch(), syll.View("S"))
    assert structured.tokens.shape == (len(stretch()), 2)
    assert [structured.labels[0][at] for at in structured.tokens[:, 0]] == [
        edit_digits.stem(w) for w in stretch().units
    ]


def test_the_planted_key_scores_and_a_view_with_top_reads_only_its_commonest_words() -> None:
    view = syll.View("K", share=0.9, top=20)
    plant = syll.planted(stretch(), view, 1)
    found = syll.columns(plant.text, view)
    stream = syll.learning_stream(found, view)
    assert (stream.counts[0] > 0).sum() <= 20
    assert np.isfinite(syll.planted_score(found, plant.truth, view))
    read = syll.read(found, view, streams.np_rng(1, "read"), syllable_key.Budget(heats=5, sweeps=2))
    assert 0.0 < read.unread < 1.0
    assert len(set(np.flatnonzero(read.every >= 0)) & set(np.flatnonzero(~read.held))) > 0
    judged = syll.judged(read, syll.models(view)[1])
    assert judged.letters > 0
    assert 0.0 <= judged.e5 <= judged.e3 <= 1.0


def test_the_remade_texts_of_i386_are_the_texts_of_i386() -> None:
    meze = pytest.importorskip("meze_battery_limits")
    for name in ("syll60", "syll200"):
        plain = meze.plain_text(name)
        assert syll_i386.syllabic(syll_i386.held_out_latin(), int(name.removeprefix("syll"))) == plain
        table = meze.code_table(name, plain)
        assert syll_i386.code_table(name, plain) == table
        words = [meze.placed(word, table) for word in plain[meze.SKIP_WORDS :]]
        sections, _ = meze.on_his_lines(words, plain[meze.SKIP_WORDS :])
        theirs = [place for line in sections for word in line for place in word]
        mine = [place for symbol in syll_i386.coded(name, meze.PLACES).symbols for place in divmod(int(symbol), 17)]
        assert mine == theirs


@pytest.mark.parametrize("kind", syll_i386.NULLS)
def test_two_draws_of_a_null_of_i386_give_two_texts(kind: str) -> None:
    text = syll_i386.coded("syll60", 600)
    one = syll_i386.null_text(text, kind, streams.np_rng(1, kind, 0))
    two = syll_i386.null_text(text, kind, streams.np_rng(1, kind, 1))
    assert one.symbols.tolist() != two.symbols.tolist()
    assert sorted(one.symbols.tolist()) == sorted(text.symbols.tolist())
    for line in np.unique(text.line):
        assert sorted(one.symbols[text.line == line].tolist()) == sorted(text.symbols[text.line == line].tolist())


def test_a_cell_is_read_only_above_every_draw_of_every_null() -> None:
    fields = {"view": {"form": "K"}, "kind": "plant"}
    text = {"fields": fields, "c": -3.0, "e3": 0.7, "e5": 0.3, "gain": 0.8}
    low = {"c": -3.5, "e3": 0.5, "e5": 0.1, "gain": -0.5}
    parts = {"text": text} | {
        f"{kind}:{first}": {"draws": [low] * syll_run.CHUNK}
        for kind in syll.NULLS["K"]
        for first in range(0, syll.DRAWS, syll_run.CHUNK)
    }
    assert syll_run.verdict_of(parts)["read"]
    assert not syll_run.verdict_of({"text": text, "line:0": parts["line:0"]})["read"]
    assert syll_run.verdict_of({"text": text, "line:0": parts["line:0"]})["probe"]
    parts["band:15"] = {"draws": [low] * 4 + [low | {"gain": 0.9}]}
    assert not syll_run.verdict_of(parts)["read"]
    assert syll_run.verdict_of(parts)["under"]["gain"] == 19


def test_the_cells_have_names_of_their_own() -> None:
    cells = [*syll_run.plant_cells(), *syll_run.i386_cells(), *syll_run.cross_cells()]
    assert len({cell.name for cell in syll_run.gate_cells()}) == len(syll_run.gate_cells()) == 20
    assert syll_run.parts_of(syll_run.cross_cells()[0], "gate") == ("text", "line:0", "line:5", "line:10", "line:15")
    assert len({cell.name for cell in cells}) == len(cells)
    assert syll_run.cell_of(syll_run.fields_of(cells[0])) == cells[0]
