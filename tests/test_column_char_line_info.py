import random
from collections import Counter

import numpy as np

from box.sources.alphabet import CANON
from box.sources.alphabet import BENCH_BEFORE_7NOV
from box.sources.alphabet import BENCH_BEFORE_9NOV
from analysis.f66r import column_char_line_info as cc


def line(glyph: str, page: str, first: str, *rest: str) -> cc.Line:
    return cc.Line(glyph, page, "1", CANON.units(first), tuple(CANON.units(w) for w in rest))


def test_cmi_is_near_zero_for_independent_and_high_for_copied_variables():
    gen = np.random.default_rng(1)
    m = gen.integers(0, 4, 4000)
    x = gen.integers(0, 4, 4000)
    zero = np.zeros(4000, dtype=np.int64)
    assert abs(cc.cmi(m, x, zero, 4, 4, 1)) < 0.01
    assert cc.cmi(m, m, zero, 4, 4, 1) > 1.9


def test_a_unit_is_one_value_whatever_reading_of_it():
    assert cc.key_of(BENCH_BEFORE_7NOV.units("sh")[0]) == "dee|eer|ees|eey"  # 26 Oct: sh is also the bench with y
    assert cc.key_of(BENCH_BEFORE_7NOV.units("ch")[0]) == "ee"
    assert cc.key_of(CANON.units("sh")[0]) == "sh" and cc.key_of(CANON.units("ch")[0]) == "ch"
    assert cc.key_of(CANON.units("cth")[0]) == "cth"
    assert cc.key_of(BENCH_BEFORE_9NOV.units("cth")[0]) == "eet"


def test_core_and_frames_of_a_word():
    assert cc.features_of(CANON.units("qokeedy")) == {"front": "q o", "back": "d y", "core": "k2"}
    assert cc.features_of(CANON.units("daiin"))["core"] == "none"
    assert cc.features_of(BENCH_BEFORE_9NOV.units("cthy"))["core"] == "tb2"


def test_null_draws_permute_glyphs_only_inside_their_page():
    lines = [line(g, page, "daiin", "qokeedy", "chol") for page in ("a", "b") for g in ("y", "d", "s")]
    data = cc.coded(lines)
    groups = cc.strata(lines, data, "page")
    base = np.argsort(groups, kind="stable")
    gen = np.random.default_rng(3)
    for _ in range(20):
        shuffled = np.lexsort((gen.random(len(groups)), groups))
        glyph = np.empty_like(data.glyph)
        glyph[base] = data.glyph[shuffled]
        for page in (0, 1):
            assert sorted(glyph[groups == page]) == sorted(data.glyph[groups == page])


def test_a_planted_setting_raises_the_measure_above_the_page_null():
    rng = random.Random(7)
    words = ["qokeedy", "chedy", "okal", "daiin", "shol", "otedy", "qokain", "chol", "sheey", "ykeedy"]
    lines = [line(rng.choice("yds"), f"p{k % 10}", "daiin", *rng.sample(words, 6)) for k in range(300)]
    plant = cc.planted(lines, "front", 0.6, rng)
    data = cc.coded(plant)
    real = cc.measures(data, data.glyph)["S3"]
    drawn = [d["S3"] for d in cc.null_draws(data, cc.strata(plant, data, "page"), 200, rng)]
    assert real > max(drawn)


def test_label_null_never_draws_the_label_itself_when_it_is_alone():
    word = type("W", (), {"units": CANON.units("okal"), "page": "f1", "hand": "4"})()
    pool = {("f1", 3): ["k"], ("f1", -1): ["k", "t"], ("hand:4", -1): ["k", "t", "l"]}
    drawn, fallback = cc.label_null([word], pool, 50, random.Random(1))
    assert fallback == Counter({"page": 1})
    assert all(d == Counter({"t": 1}) for d in drawn)


def test_page_x_last_null_moves_glyphs_only_between_lines_of_one_page_and_one_last_unit():
    lines = [line(g, page, first, "qokeedy", "chol") for page in ("a", "b") for first in ("daiin", "chedy", "okal") for g in ("y", "d", "s")]
    data = cc.coded(lines)
    groups = cc.strata(lines, data, "page x last")
    assert len(set(groups)) == 2 * len({cc.key_of(CANON.units(w)[-1]) for w in ("daiin", "chedy", "okal")})
    for group in set(groups):
        members = [lines[k] for k in np.flatnonzero(groups == group)]
        assert len({m.page for m in members}) == 1
        assert len({cc.key_of(m.first[-1]) for m in members}) == 1


def old_marked_tokens(hands: str, a23: bool) -> list:
    """The loader before 30 Oct 2026 (corpus.tokens, letter 'L:'), verbatim."""
    import corpus

    if not a23:
        return [t for t in corpus.tokens() if t.kind == "P" and t.place == 1 and t.letter.startswith("L:") and (not hands or t.hand in hands)]

    paragraphs: list[list] = []
    page, closing = None, False
    for token in corpus.tokens():
        if token.kind != "P" or token.place != 1 or token.hand not in hands:
            continue

        if token.opens or token.mark in "@*" or token.page != page or closing or not paragraphs:
            paragraphs.append([])
        else:
            paragraphs[-1].append(token)
        page, closing = token.page, bool(token.closes)
    marked = [[t for t in lines if t.letter != "-"] for lines in paragraphs]
    return [t for lines in marked if len(lines) >= 2 for t in lines]


def test_the_marked_lines_under_zl_are_the_old_ones():
    from box import sources
    from box.sources import paths
    from box.sources import manuscript

    text = sources.pages("zl")
    for hands, a23 in (("123", True), ("", False)):
        with paths.in_data(), manuscript.transcription_corpus("zl"):
            old = [(f"{t.page}.{t.locus}", t.letter[2:]) for t in old_marked_tokens(hands, a23)]
        new = [(line[0].locus, line[0].sign) for line in cc.marked_lines(text, hands, a23)]
        assert new == old
    assert len(cc.book_lines(text, cc.A23_HANDS, True, CANON)) == cc.A23_COUNT
