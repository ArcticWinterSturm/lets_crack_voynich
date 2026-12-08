"""
beat_common: the cut of the l-words against the rule it is taken from, the search against the component word by
word, the nulls.

Run: timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest workbench/b0/2026-12-08_slozeni/test_beat_common.py -q
"""

import sys
import importlib.util
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(HERE))

import beat_common as common
from box import sources
from box.wheel import two_discs
from box.wheel import two_beats

EARLIER = REPO / "workbench" / "b0" / "2026-11-24_slovo" / "slovo_wordwise_null.py"


@pytest.fixture(scope="module")
def text() -> common.Frame:
    return common.frame()


@pytest.fixture(scope="module")
def maps(text) -> common.Maps:
    return common.maps_of(two_discs.Discs.drawn(), text.types)


def test_the_cut_of_the_l_words_is_the_rule_of_the_earlier_probe():
    spec = importlib.util.spec_from_file_location("slovo_wordwise_null", EARLIER)
    earlier = importlib.util.module_from_spec(spec)
    sys.modules["slovo_wordwise_null"] = earlier
    spec.loader.exec_module(earlier)

    cut = 0
    for page in ("f57r", "f66r", "f75r", "f76v", "f103r", "f108v"):
        for word in sources.page(page)[0].words():
            units = tuple(word.readings()[0])
            assert common.cut_after_l(units) == earlier.cut_after_l(units), word.written
            cut += len(common.cut_after_l(units)) > 1
    assert cut > 50
    assert common.cut_after_l(("o", "l", "ch", "e", "d", "y")) == [("o", "l"), ("ch", "e", "d", "y")]
    assert common.cut_after_l(("o", "l", "k", "e", "d", "y")) == [("o", "l", "k", "e", "d", "y")]


def test_the_text_is_the_stretches_of_the_brief(text):
    assert text.stretch_names[:5] == ("f57r.1-5", "f57r.6-11", "f88v.6-10", "f88v.15-20", "f88v.21-26")
    assert text.stretch_names[5] == "f66r.50-51 rary" and text.stretch_names[7] == "f66r.54-56 qor"
    assert int((text.stretch == 0).sum()) == 41 and int((text.stretch == 7).sum()) == 19
    tutorial = text.select("tutorial")
    assert len(set(text.stretch[tutorial])) == 20 and text.held[tutorial].all()
    hand = text.select("hand 2")
    assert len(set(text.page[hand & text.held])) == 6 and len(set(text.page[hand & ~text.held])) == 6


def test_a_bench_is_read_without_it_or_as_e_sign_e(text):
    at = list(text.written).index("chockhy")

    assert text.types[text.kind[common.DROP][at]] == "choy"
    assert text.types[text.kind[common.SPLIT][at]] == "choekey"
    assert common.MARKS[text.mark[at]] == "k"
    assert [common.class_of(word) for word in ("qokeedy", "chedy", "sheol", "daiin", "ol", "y")] == [0, 1, 1, 2, 2, 2]


AXES = (
    common.Axes(),
    common.Axes(bench="step", order="searched"),
    common.Axes(bench="sign", order="given", flips=True, width=3, split=True),
    common.Axes(bench="skip", order="searched", flips=True, third="aside", width=2),
    common.Axes(bench="step", first=True, third="aside", order="given"),
)
BENCHES = {
    "none": two_beats.Bench(),
    "step": two_beats.Bench("step", (66,)),
    "sign": two_beats.Bench("sign", (3, 66, 10, 1)),
    "skip": two_beats.Bench("skip"),
}


@pytest.mark.parametrize("axes", AXES, ids=str)
def test_the_search_writes_what_the_component_writes_word_by_word(text, maps, axes):
    mask = np.isin(text.stretch, (0, 1, 7, 12))
    body = common.body_of(text, mask, axes)
    bench = BENCHES[axes.bench]
    anchor = 54
    cipher = two_beats.Cipher(two_discs.Discs.drawn(), two_beats.Window(anchor, axes.width, axes.third == "window"))
    beats = common.looked(body, *maps.beats(anchor, axes))
    found = common.written(body, beats, bench, axes)

    classes = text.class_of_type[body.kind]
    for start in (two_beats.Setting(65), two_beats.Setting(4, True), two_beats.Setting(30)):
        for stretch in range(len(body.stretch_starts)):
            mine = np.flatnonzero(body.stretch_of == stretch)
            signs = [common.MARKS[body.mark[word]] for word in mine]
            settings = two_beats.settings_along(start, signs, bench)
            expected = np.zeros(len(mine), dtype=bool)
            for line in np.unique(body.line_of[mine]):
                here = [at for at, word in enumerate(mine) if body.line_of[word] == line]
                counted = [axes.third == "window" or classes[mine[at]] != common.CLASS_A for at in here]
                benched = [bool(signs[at]) for at in here]
                by_start = []
                for first in two_beats.BEATS:
                    order = two_beats.beats_along(counted, first, benched, axes.flips)
                    ok = []
                    for at, beat in zip(here, order):
                        word = text.types[body.kind[mine[at]]]
                        either = [bool(cipher.read(one, word, settings[at])) for one in two_beats.BEATS]
                        ok.append(any(either) if beat is None or axes.order == "free" else either[beat])
                    by_start.append(ok)
                if axes.order == "given":
                    counted_at = [at for at, counts in zip(here, counted) if counts]
                    window_first = bool(counted_at) and classes[mine[counted_at[0]]] != common.CLASS_T
                    taken = by_start[int(window_first)]
                else:
                    taken = max(by_start, key=sum) if sum(by_start[0]) != sum(by_start[1]) else by_start[0]
                expected[here] = taken
            assert (found[start.turn, int(start.skip), mine] == expected).all(), (start, stretch)


def test_every_stretch_takes_its_best_setting(text, maps):
    axes = common.Axes()
    body, found = common.read(text, maps, axes, common.Book(54, two_beats.Bench()), text.select("tutorial"))
    qor = list(dict.fromkeys(text.stretch[body.words])).index(7)
    words = [text.written[word] for word in body.words[(body.stretch_of == qor) & found.covered]]

    assert found.turn[qor] == 65 and not found.skip[qor]
    assert {"qokeeody", "qokeody", "sheodaiin"} <= set(words) or {"qokeeody", "qokeody"} <= set(words)
    assert found.total == found.covered.sum() == found.counts.sum()


def test_a_whole_item_of_ring_1_is_a_word_only_on_its_axis(text, maps):
    qokar = text.types.index("qokar")

    assert not maps.beats(54, common.Axes())[0][65, :, qokar].any(), "at turn 65 the spoke of qokar writes qok + a tail"
    assert maps.beats(54, common.Axes(whole=True))[0][:, :, qokar].all()


def test_two_draws_of_a_null_give_different_texts(text):
    for kind in common.TEXT_NULLS:
        first, second = common.null_frame(text, kind, 0), common.null_frame(text, kind, 1)
        assert (first.kind != text.kind).any() or (first.mark != text.mark).any(), kind
        assert (first.kind != second.kind).any() or (first.mark != second.mark).any(), kind
        assert (first.line == text.line).all() and (first.stretch == text.stretch).all()
        again = common.null_frame(text, kind, 0)
        assert (again.kind == first.kind).all() and (again.mark == first.mark).all(), "a draw is its seed"


def test_the_nulls_keep_what_they_say_they_keep(text):
    lines = np.flatnonzero(np.diff(text.line, prepend=-1))
    ends = np.append(lines[1:], len(text.line)) - 1

    benches = common.null_frame(text, "benches", 3)
    assert (benches.kind == text.kind).all()
    assert (np.add.reduceat(benches.mark > 0, lines) == np.add.reduceat(text.mark > 0, lines)).all()

    order = common.null_frame(text, "order", 3)
    assert (order.kind[:, lines] == text.kind[:, lines]).all() and (order.kind[:, ends] == text.kind[:, ends]).all()
    assert (np.add.reduceat(order.kind[0], lines) == np.add.reduceat(text.kind[0], lines)).all()

    borders = common.null_frame(text, "borders", 3)
    for page in (0, 5, 20):
        mine = text.page == page
        assert sorted(borders.kind[0][mine]) == sorted(text.kind[0][mine])
        assert (borders.kind[0][mine] != text.kind[0][mine]).any()


def test_two_draws_of_a_null_of_wheels_are_different_wheels():
    for kind in common.WHEEL_NULLS:
        first, second = common.wheel(kind, 0), common.wheel(kind, 1)
        assert any(first.items(ring) != second.items(ring) for ring in (1, 3, 4)) or kind.endswith("slip"), kind
        assert first.items(2) == two_discs.Discs.drawn().items(2)
        if kind.startswith("inner"):
            assert first.items(1) == two_discs.Discs.drawn().items(1)
            assert first.items(4) != two_discs.Discs.drawn().items(4) or kind.endswith("slip")
    slipped = [common.wheel("inner slip", draw).atoms[4][0][0].start for draw in (0, 1)]
    assert slipped[0] != slipped[1]


def test_the_book_is_learned_on_the_learning_pages_only(text, maps):
    axes = common.Axes(bench="step")
    book = common.learned(text, maps, axes)
    changed = common.dataclass_replace(text, kind=np.where(text.held[None, :], 0, text.kind))

    assert common.learned(changed, maps, axes) == book
