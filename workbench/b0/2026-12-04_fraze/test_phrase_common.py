"""
Tests of phrase_common.py on small made-up units (no manuscript). Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_fraze/test_phrase_common.py -q
"""

from __future__ import annotations

import random

import numpy as np
import pytest

import edit_common as edit
import phrase_common as phrases

QUIRES = {"p0": "A", "p1": "A", "p2": "B"}


def corpus_of(pages: dict[str, list[str]]) -> edit.Corpus:
    """Pages of lines written as words in EVA units separated by spaces, units by dots (`qo.k.e.e.d.y`)."""
    tokens = []
    line = 0
    for page, lines in pages.items():
        for text in lines:
            words = [tuple(word.replace("qo", "q.o").split(".")) for word in text.split()]
            for place, units in enumerate(words):
                tokens.append(
                    edit.token_of(units, "".join(units), page, line, line, place, len(words), False, f"{page}.{line}")
                )
            line += 1
    return edit.Corpus("made up", edit.COMPONENTS, tuple(tokens))


def small() -> phrases.Unit:
    return phrases.unit_of(
        corpus_of(
            {
                "p0": ["qo.k.e.e.d.y o.t.e.d.y d.aiin", "o.k.e.y qo.t.e.d.y d.ar"],
                "p1": ["qo.k.e.e.d.y o.t.e.d.y d.ain"],
                "p2": ["o.k.e.e.d.y o.t.e.e.y d.aiin", "d.ar d.ar"],
            }
        ),
        "N4",
        QUIRES,
    )


def test_stems_and_free() -> None:
    unit = small()
    assert unit.stem[0] == unit.stem[3] == unit.stem[6] == unit.stem[9]
    assert unit.free[0] and unit.free[2]
    assert not unit.free[5]
    assert unit.before[0] == -1 and unit.before[1] == unit.stem[0]
    assert unit.after[2] == -1 and unit.after[0] == unit.stem[1]


def test_scope_pairs_of_runs() -> None:
    unit = small()
    runs = phrases.runs_of(unit, 2)
    assert phrases.repeated_runs(runs) == 2
    assert phrases.scope_pairs(runs) == {
        "other pages": 8,
        "same page other line": 1,
        "same quire other page": 3,
        "other quires": 5,
    }
    assert runs.fixed == (0, 0)


def test_fixed_runs_are_left_out() -> None:
    unit = phrases.unit_of(corpus_of({"p0": ["d.ar d.ar o.l"], "p1": ["d.ar d.ar o.l"], "p2": ["d.ar"]}), "N4", QUIRES)
    runs = phrases.runs_of(unit, 2)
    assert len(runs.start) == 0
    assert runs.fixed == (2, 2)


def test_agreement_counts_positions_and_phrases() -> None:
    unit = small()
    found = phrases.agreement(unit, phrases.runs_of(unit, 3))
    main, whole = phrases.SCOPES.index("other pages"), 0
    assert found[main, whole, 0] == pytest.approx(3 / 9)
    assert found[main, whole, 1] == 0
    assert found[main, phrases.COMPONENTS.index("prefix"), 0] == pytest.approx(7 / 9)
    assert np.isnan(found[phrases.SCOPES.index("same page other line"), whole, 0])


def test_dealing_keeps_stem_and_page() -> None:
    unit = small()
    rng = np.random.default_rng(0)
    for null in ("a", "s", "n", "p"):
        source = phrases.dealt(phrases.null_groups(unit, null), rng)
        assert sorted(source.tolist()) == list(range(len(unit.stem)))
        assert (unit.stem[source] == unit.stem).all()
        assert (unit.page[source] == unit.page).all()
    assert (unit.before[phrases.dealt(phrases.null_groups(unit, "s"), rng)] == unit.before).all()
    with pytest.raises(ValueError):
        phrases.null_groups(unit, "x")


def test_movable_falls_with_a_stricter_null() -> None:
    unit = small()
    runs = phrases.runs_of(unit, 2)
    loose = phrases.movable(phrases.null_groups(unit, "a"), runs)
    assert loose >= phrases.movable(phrases.null_groups(unit, "s"), runs)


def big(share: float, seed: int) -> phrases.Unit:
    """Twelve pages of a few phrases of three stems; with `share` a phrase is written as on its first place."""
    rng = random.Random(seed)
    words = {"k": ["qo.k.e.e.d.y", "o.k.e.d.y", "k.e.e.y", "qo.k.e.y"], "t": ["o.t.e.d.y", "qo.t.e.e.y", "t.e.y"]}
    words["d"] = ["d.aiin", "d.ain"]
    first: dict[str, str] = {}
    pages = {}
    for page in range(12):
        lines = []
        for _ in range(10):
            stems_of_line = "".join(rng.choice("ktd") for _ in range(6))
            line = []
            for at in range(0, 6, 3):
                key = stems_of_line[at : at + 3]
                fresh = " ".join(rng.choice(words[stem]) for stem in key)
                line.append(first.setdefault(key, fresh) if rng.random() < share else fresh)
            lines.append(" ".join(line))
        pages[f"q{page}"] = lines
    return phrases.unit_of(corpus_of(pages), "N4", {})


def excess(unit: phrases.Unit, null: str, seed: int = 0) -> tuple[float, float]:
    runs = phrases.runs_of(unit, 3)
    rng = np.random.default_rng(seed)
    group = phrases.null_groups(unit, null)
    value = phrases.agreement(unit, runs)[0, 0, 0]
    nulls = np.array([phrases.agreement(unit, runs, phrases.dealt(group, rng))[0, 0, 0] for _ in range(100)])
    return float(value - nulls.mean()), phrases.p_value(value, nulls)


def test_repeated_text_stands_over_the_nulls_and_chance_does_not() -> None:
    repeated = big(0.6, 1)
    for null in phrases.NULLS:
        gain, p = excess(repeated, null)
        assert gain > 0.02 and p < 0.02
    gain, p = excess(big(0.0, 2), "a")
    assert abs(gain) < 0.02 and p > 0.02


def test_thinned_keeps_whole_runs_under_the_budget() -> None:
    unit = big(0.5, 3)
    runs = phrases.runs_of(unit, 3)
    thin = phrases.thinned(runs, 40, np.random.default_rng(0))
    assert 0 < phrases.scope_pairs(thin)[phrases.MAIN_SCOPE] <= 40
    per_run = phrases.main_pairs_per_run(runs)
    assert per_run.sum() == phrases.scope_pairs(runs)[phrases.MAIN_SCOPE]
    for number in np.unique(thin.run):
        assert (thin.run == number).sum() == (runs.run == number).sum()


def test_encoded_gives_the_same_word_for_the_same_piece() -> None:
    shape = corpus_of({"p0": ["qo.k.e.e.d.y o.t.e.d.y d.aiin d.aiin"], "p1": ["d.aiin o.t.e.d.y d.ar d.aiin"]})
    pieces = phrases.pieces_of(["abcabc", "xyzabc", "abcabcabcabc"], "chunk")
    assert pieces[:4] == ["abc", "abc", "xyz", "abc"]
    plant = phrases.encoded("plant", pieces, shape)
    assert [token.units for token in plant.tokens][:4] == [
        ("d", "aiin"),
        ("d", "aiin"),
        ("o", "t", "e", "d", "y"),
        ("d", "aiin"),
    ]
    assert [token.locus for token in plant.tokens] == [token.locus for token in shape.tokens]
    with pytest.raises(ValueError):
        phrases.encoded("short", pieces[:3], shape)
    with pytest.raises(ValueError):
        phrases.pieces_of(["a"], "letter")


def test_redrawn_keeps_the_stem() -> None:
    shape = corpus_of({"p0": ["qo.k.e.e.d.y o.k.e.d.y k.e.e.y d.aiin d.ain"] * 4})
    plant = phrases.redrawn("drawn", shape, shape, 1.0, random.Random(0))
    assert [token.stem for token in plant.tokens] == [token.stem for token in shape.tokens]
    assert [token.units for token in plant.tokens] != [token.units for token in shape.tokens]


def test_copied_makes_two_places_alike() -> None:
    unit = big(0.0, 4)
    corpus = edit.Corpus("big", edit.COMPONENTS, unit.tokens)
    runs = phrases.runs_of(unit, 3)
    copy = phrases.unit_of(phrases.copied("copy", corpus, unit, runs, 1.0, random.Random(0)), "N4", {})
    assert (copy.stem == unit.stem).all()
    before = phrases.agreement(unit, runs)[0, 0, 1]
    assert phrases.agreement(copy, phrases.runs_of(copy, 3))[0, 0, 1] > before + 0.02


def test_longest_repeats_finds_the_long_run_first() -> None:
    unit = phrases.unit_of(
        corpus_of(
            {
                "p0": ["o.l qo.k.e.e.d.y o.t.e.d.y d.aiin s.ar", "d.ar o.l"],
                "p1": ["o.k.e.y qo.t.e.e.y d.ain s.ar o.r"],
                "p2": ["d.ar o.l"],
            }
        ),
        "N4",
        QUIRES,
    )
    found = phrases.longest_repeats(unit, 5)
    assert found[0] == (4, [1, 7])
    assert (2, [5, 12]) in found


def test_dealt_stems_keeps_lines_and_words() -> None:
    unit = small()
    dealt = phrases.dealt_stems(unit, np.random.default_rng(0))
    assert sorted(dealt.stem.tolist()) == sorted(unit.stem.tolist())
    assert (dealt.line == unit.line).all()
    assert dealt.before[0] == -1 and dealt.before[1] == dealt.stem[0]
