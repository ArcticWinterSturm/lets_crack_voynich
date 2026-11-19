"""state_sweep: the turns a rule gives the symbols of a line, the pieces of the family, the summary of their checkpoints."""

from __future__ import annotations

import json

import numpy as np
import pytest

from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc


def word(signs: tuple[str, ...], page: str = "f1r", symbols: tuple[int, ...] = (0,)) -> sweep.Word:
    units = one_disc.units_of(signs)
    return sweep.Word(symbols, tuple(units), "".join(part for unit in units for part in unit), page)


LINES = [
    [word(("q", "o", "k", "e", "e", "d", "y")), word(("o", "k", "e", "d", "y")), word(("o", "k", "e", "d", "y")), word(("d", "a", "i", "i", "n"))],
    [word(("ch", "o", "l")), word(("o", "t", "a", "l"), symbols=(0, 1)), word(("sh", "e", "y"))],
    [word(("o", "r"), page="f2r"), word(("a", "r"), page="f2r")],
]


def test_no_rule_turns_nothing():
    assert not sweep.turns_of(LINES, sweep.NO_RULE).any()
    with pytest.raises(ValueError):
        sweep.turns_of(LINES, "colour.sum.line.3")


def test_a_fixed_step_a_word_counts_the_words_of_the_stretch():
    assert sweep.turns_of(LINES, "one.sum.line.5").tolist() == [[0, 5, 10, 15], [0, 5, 5, 10], [0, 5, 0, 0]]
    assert sweep.turns_of(LINES, "one.sum.page.5").tolist() == [[0, 5, 10, 15], [3, 8, 8, 13], [0, 5, 0, 0]]


def test_a_feature_is_read_off_the_word_before_or_summed():
    assert sweep.turns_of(LINES, "e.last.line.1").tolist() == [[0, 2, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
    assert sweep.turns_of(LINES, "e.sum.line.1").tolist() == [[0, 2, 3, 4], [0, 0, 0, 0], [0, 0, 0, 0]]
    assert sweep.turns_of(LINES, "last_place.last.line.1").tolist() == [[0, 15, 15, 15], [0, 2, 2, 2], [0, 4, 0, 0]]
    assert sweep.turns_of(LINES, "gallows_place.last.line.2").tolist() == [[0, 14, 14, 14], [0, 0, 0, 5], [0, 0, 0, 0]]
    assert sweep.turns_of(LINES, "same.sum.line.3").tolist() == [[0, 0, 0, 3], [0, 0, 0, 0], [0, 0, 0, 0]]
    assert sweep.turns_of(LINES, "q.last.line.4").tolist() == [[0, 4, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]


def test_the_family_has_every_rule_under_every_hidden_multiplier():
    everything = sweep.pieces()
    rules = 1 + len(sweep.FEATURES) * len(sweep.MODES) * len(sweep.STRETCHES) * (sweep.PLACES - 1)

    assert len(everything) == len(sweep.SCHEMES) * rules * sweep.PLACES
    assert len({piece.key for piece in everything}) == len(everything)
    assert sweep.Piece("core", 16, "one.sum.line.5").key == "core 16 one.sum.line.5"


def test_the_planted_symbol_reads_one_row_of_the_table():
    lines = [[(0,), (0,), (0,)] for _ in range(60)]
    kinds = np.zeros(20, dtype=np.int64)
    turns = np.tile(np.array([0, 5, 10]), (60, 1))
    plant, letters = sweep.planted(lines, kinds, turns, sweep.pair_of(3), np.random.default_rng(1))
    rows: dict[int, set[int]] = {}
    at = 0
    for line in plant:
        before = 0
        for place, (symbol,) in enumerate(line):
            rows.setdefault(symbol, set()).add((letters[at] + 3 * before + turns[0, place]) % sweep.PLACES)
            before = letters[at]
            at += 1

    assert all(len(found) == 1 for found in rows.values())


def test_the_summary_finds_the_one_number_of_times_that_stands_out(tmp_path):
    found = {"core 0 none": {"text": -4.0, "planted": -4.9, "back": 0.97, "symbols": 100, "seconds": 3}}
    for times in range(1, sweep.PLACES):
        found[f"core 0 one.sum.line.{times}"] = {
            "text": -3.5 if times == 5 else -4.0 - times / 1000,
            "planted": -4.9,
            "back": 0.97,
            "symbols": 100,
            "seconds": 3,
        }
    found["core 0 e.sum.line.2"] = {"text": -3.0, "planted": -5.4, "back": 0.1, "symbols": 100, "seconds": 3}
    record = {"registration": "r", "format": sweep.FORMAT, "part": 0, "parts": 1, "pieces": found, "finished": True}
    path = tmp_path / "state_sweep_0000.json"
    path.write_text(json.dumps(record))

    out = sweep.describe_summary([path])

    assert "came back (>= 0.9) in 17" in out
    assert "core 0 one.sum.line.5" in out.split("\n")[4]
    assert "core 0 e.sum.line.2" not in out
    other = tmp_path / "state_sweep_0001.json"
    other.write_text(json.dumps(dict(record, registration="s")))
    with pytest.raises(ValueError):
        sweep.describe_summary([path, other])
