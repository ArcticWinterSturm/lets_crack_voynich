"""untwist_sweep: the pieces of the family, the words of a cut of reader_sweep, the summary of the checkpoints."""

from __future__ import annotations

import json

import pytest

from analysis.slovo import untwist_sweep as family


def test_the_family_has_every_cut_with_no_rule_and_every_rule_without_an_autokey():
    everything = family.pieces()
    keys = {piece.key for piece in everything}

    assert len(keys) == len(everything)
    assert {f"{cut} none" for cut in family.CUTS} <= keys
    assert {
        "core one.sum.line.5",
        "front e.sum.page.3",
        "front,ending one.sum.line.5@a+one.sum.line.11@b",
        "core one.sum.page.3+last_place.last.page.7",
        "piece e.sum.line.4",
    } <= keys
    assert sum(key.startswith(family.SCHEME_OF_THE_SWEEP) for key in keys) == len(family.reader_sweep.schemes())
    assert all(":vowels" not in key for key in keys)


def test_a_cut_of_the_reader_sweep_gives_words_no_rule_reads():
    key = family.SCHEME_OF_THE_SWEEP + family.reader_sweep.schemes()[0].key
    words = family.written(key)

    assert all(len(word.symbols) % 2 == 0 for word in words[0])
    assert not family.more.turns_of(words, family.NO_RULE).any()


def test_the_summary_ranks_the_pieces_and_shows_what_the_battery_read(tmp_path):
    tests = {"A_latin": [1.0, 0.1], "C_latin": [-3.3, 50.0], "d1": [1.0, 0.0], "d2": [0.6, 1.0], "E_covered": [0.66, 27.0], "E_bits": [-4.7, 90.0]}
    read = {
        "score": -4.6,
        "null": [-5.1, -5.2],
        "planted": {"score": -4.9, "back": 1.0, "battery": tests, "latin": "in hoc libro"},
        "symbols": 100,
        "rows": [0],
        "letters": [0],
        "battery": tests,
        "latin": "ars longa",
        "seconds": 3,
    }
    flat = {
        "score": -5.1,
        "null": [-5.1, -5.2],
        "planted": {"score": -4.9, "back": 0.99},
        "symbols": 100,
        "rows": [0],
        "letters": [0],
        "battery": None,
        "latin": None,
        "seconds": 3,
    }
    lost = dict(flat, score=-3.0, planted={"score": -5.4, "back": 0.2})
    record = {
        "registration": "r",
        "format": family.FORMAT,
        "part": 0,
        "parts": 1,
        "pieces": {"core one.sum.line.5": read, "core one.sum.line.6": flat, "core one.sum.line.7": lost},
        "finished": True,
    }
    path = tmp_path / "untwist_sweep_0000.json"
    path.write_text(json.dumps(record))

    out = family.describe_summary([path])

    assert "came back (>= 0.9) in 2; the battery saw 1" in out
    assert "1 pieces at 0.05 and more" in out
    assert "ars longa" in out and "core one.sum.line.7" not in out
    other = tmp_path / "untwist_sweep_0001.json"
    other.write_text(json.dumps(dict(record, registration="s")))
    with pytest.raises(ValueError):
        family.describe_summary([path, other])
