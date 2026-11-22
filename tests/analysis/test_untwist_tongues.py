"""untwist_tongues: the pieces of the family by language, what a search reads, the summary of the checkpoints."""

from __future__ import annotations

import json
import collections

import numpy as np
import pytest

from analysis.slovo import untwist
from analysis.slovo import untwist_tongues as family


def test_latin_has_every_piece_and_the_other_languages_the_narrow_choice():
    everything = family.pieces()
    by_language = collections.Counter(piece.language for piece in everything)
    italian = {piece.key for piece in everything if piece.language == "italian"}

    assert len({piece.key for piece in everything}) == len(everything)
    assert by_language["latin"] == len(family.first.pieces())
    assert set(by_language) == set(family.models.MEDIEVAL)
    assert len(set(by_language[name] for name in by_language if name != "latin")) == 1
    assert {
        "core none italian",
        "cut:PbtB|eaidcy none italian",
        "core one.sum.line.5 italian",
        "front,ending one.sum.line.5@a+one.sum.line.11@b italian",
    } <= italian
    assert "front one.sum.line.5 italian" not in italian and "front,ending ends_y.last.line.3@a italian" not in italian


def test_what_a_search_reads_is_spelled_word_by_word(monkeypatch):
    monkeypatch.setattr(
        untwist,
        "judged_by_battery",
        lambda sections, seed=0: {"battery": {}, "latin": "", "key": "", "language": "latin", "A_best": [0.0, 0.0], "sections": sections},
    )
    lines = [[(0, 1), (2,)], [(1,)]]
    text = untwist.Text.of(lines, np.array([[0, 0, 1], [0, 0, 0]]))
    found = untwist.Found(np.array([3, 4, 6]), np.arange(untwist.PLACES), 0.0, 1)

    out = family.read_out(text, found, lines)

    assert out["sections"] == [[(3, 4), (5,)], [(4,)]]
    assert out["read"] == "de f e"


def test_the_summary_goes_by_language(tmp_path):
    tests = {"A_latin": [1.0, 0.1], "C_latin": [-3.3, 50.0], "d1": [1.0, 0.0], "d2": [0.6, 1.0], "E_covered": [0.66, 27.0], "E_bits": [-4.7, 90.0]}
    read = {"battery": tests, "latin": "x", "key": "k", "language": "italian", "A_best": [9.0, 12.0], "read": "nel mezzo del cammin"}
    hit = {
        "score": -4.2,
        "null": [-4.7, -4.8],
        "planted": {"score": -4.3, "back": 1.0, **read},
        "symbols": 100,
        "rows": [0],
        "letters": [0],
        **read,
        "seconds": 3,
    }
    flat = {
        "score": -4.7,
        "null": [-4.7, -4.8],
        "planted": {"score": -4.3, "back": 0.99},
        "symbols": 100,
        "rows": [0],
        "letters": [0],
        "battery": None,
        "read": None,
        "seconds": 3,
    }
    lost = dict(flat, score=-3.0, planted={"score": -5.4, "back": 0.2})
    pieces = {"core one.sum.line.5 italian": hit, "core one.sum.line.6 italian": flat, "core one.sum.line.7 latin": lost}
    record = {"registration": "r", "format": family.FORMAT, "part": 0, "parts": 1, "pieces": pieces, "finished": True}
    path = tmp_path / "untwist_tongues_0000.json"
    path.write_text(json.dumps(record))

    out = family.describe_summary([path])

    assert "nel mezzo del cammin" in out and "test A italian z +12.0" in out
    assert "core one.sum.line.7 latin" not in out
    other = tmp_path / "untwist_tongues_0001.json"
    other.write_text(json.dumps(dict(record, registration="s")))
    with pytest.raises(ValueError):
        family.describe_summary([path, other])
