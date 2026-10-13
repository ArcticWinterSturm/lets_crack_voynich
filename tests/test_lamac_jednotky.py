import random

import pytest

import lamac
import lamac_queue
import lamac_jednotky as jednotky
from lines import GLYPHS
from language_model import Language


@pytest.fixture(scope="module")
def glyph_lines():
    lines = lamac.lines_of("23")[:40]
    return [[tuple(GLYPHS.findall(w)) for w in words] for words in lines]


def test_candidates_are_common_groups_longest_first(glyph_lines):
    cands = jednotky.candidate_units(glyph_lines, 10, 5)
    assert len(cands) == 15
    assert [len(c) for c in cands] == [3] * 5 + [2] * 10
    assert all(isinstance(c, tuple) for c in cands)


def test_cut_prefers_longest_active_unit():
    active = sorted([("a", "i", "n"), ("a", "i"), ("c", "h")], key=lambda g: -len(g))
    assert jednotky.cut(("d", "a", "i", "n"), active) == ["d", "ain"]
    assert jednotky.cut(("d", "a", "i", "r"), active) == ["d", "ai", "r"]
    assert jednotky.cut(("c", "h", "o"), []) == ["c", "h", "o"]


def test_shuffle_keeps_word_lengths_and_glyphs(glyph_lines):
    shuffled = jednotky.shuffle_in_lines(glyph_lines, random.Random(1))
    for row, srow in zip(glyph_lines, shuffled):
        assert [len(w) for w in row] == [len(w) for w in srow]
        assert sorted(g for w in row for g in w) == sorted(g for w in srow for g in w)


def test_control_is_prefix_free_and_decodable(glyph_lines):
    lang = Language("ofr", "medieval")
    enc, plain_bits, groups = jednotky.control_lines(lang, glyph_lines, random.Random(5))
    keys = list(groups)
    for a in keys:
        for b in keys:
            assert a == b or a[:len(b)] != b
    active = sorted([g for g in groups if len(g) >= 2], key=lambda g: -len(g))
    assert len(active) >= 5
    for row in enc[:5]:
        for w in row:
            pieces = jednotky.cut(w, active)
            assert all(tuple(GLYPHS.findall(p)) in groups for p in pieces)
    assert plain_bits < 3.5


def test_queue_names_unit_jobs():
    assert lamac_queue.job_name(["jednotky:", "--lang", "latin"]) == "jednotky_latin"
    assert lamac_queue.job_name(["jednotky:", "--part", "kontrola"]) == "jednotky_ofr_kontrola"
