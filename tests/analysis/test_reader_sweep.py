"""reader_sweep: the schemes cut the ten places of a unit into one symbol or two, the pieces are dealt to the jobs, the summary reads their checkpoints."""

from __future__ import annotations

import json

import pytest

from analysis.slovo import reader_sweep as sweep
from analysis.slovo import move_reader as one_disc


def test_a_scheme_writes_a_unit_as_its_places():
    unit = one_disc.parts_of(("q", "o", "k", "e", "e", "d", "y"))
    scheme = sweep.Scheme((0, 1, 2, 3), (4, 5, 6, 7, 8, 9))

    assert scheme.key == "PbtB|eaidcy"
    assert scheme.symbols_of(unit) == [("first", "qo..k."), ("second", "ee...d..y")]
    assert sweep.Scheme((2, 4), ()).symbols_of(unit) == [("first", "k.ee")]
    assert sweep.Scheme((2, 4), ()).key == "te"


def test_every_scheme_keeps_the_order_of_the_places_and_leaves_out_at_most_two():
    found = sweep.every_scheme()

    assert len(found) == len(set(found))
    assert all(list(one.first + one.second) == sorted(one.first + one.second) for one in found)
    assert all(len(one.first + one.second) >= len(sweep.PLACES_OF_A_UNIT) - sweep.LEFT_OUT for one in found)


def test_the_jobs_take_every_piece_once():
    everything = sweep.pieces()
    parts = 7

    assert len(everything) == len(sweep.schemes()) * len(sweep.READERS)
    assert sorted(piece for part in range(parts) for piece in everything[part::parts]) == sorted(everything)


def test_the_rows_of_a_scheme_have_at_least_the_shortest_number_of_symbols():
    rows, names = sweep.written(sweep.schemes()[0])

    assert len(rows) == len(names)
    assert min(sum(len(word) for word in row) for row in rows) >= sweep.SHORTEST
    assert set(names[0]) == {"first", "page"}


def test_the_summary_ranks_the_pieces_whose_planted_latin_came_back(tmp_path):
    key = sweep.schemes()[0].key
    piece = {
        "symbols": 100,
        "kinds": [20],
        "lines": 9,
        "planted": -4.9,
        "back": 0.97,
        "text": -4.0,
        "text_null": -4.1,
        "chain": -4.0,
        "chain_null": -4.05,
        "seconds": 3,
    }
    lost = dict(piece, back=0.1, text=-3.0)
    record = {
        "registration": "r",
        "format": sweep.FORMAT,
        "part": 0,
        "parts": 1,
        "pieces": {f"{key} letters": piece, f"{key} one disc": lost},
        "finished": True,
    }
    path = tmp_path / "reader_sweep_0000.json"
    path.write_text(json.dumps(record))

    out = sweep.describe_summary([path])

    assert "letters: 1 pieces, the planted Latin came back (>= 0.9) in 1" in out
    assert "one disc: 1 pieces, the planted Latin came back (>= 0.9) in 0" in out
    assert "+0.0500" in out
    other = tmp_path / "reader_sweep_0001.json"
    other.write_text(json.dumps(dict(record, registration="s")))
    with pytest.raises(ValueError):
        sweep.describe_summary([path, other])
