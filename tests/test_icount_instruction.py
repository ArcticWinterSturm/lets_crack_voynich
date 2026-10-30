import random
from types import SimpleNamespace

import numpy as np
import pytest

from box.wheel import icount
from box.plaintext import latin17
from box.wheel import machine_spaces
from analysis.slovo import icount_instruction as ic


def word(written: str, letters: tuple[str, ...]) -> SimpleNamespace:
    return SimpleNamespace(written=written, readings=lambda: (letters,))


def page(name: str, lines: list[list[SimpleNamespace]]) -> SimpleNamespace:
    return SimpleNamespace(name=name, paragraphs=[lines])


def test_tokens_take_count_ending_stem_and_the_next_word():
    line = [word("okal", ("o", "k", "al")), word("daiin", ("d", "aiin")), word("qokair", ("q", "o", "k", "air")), word("chol", ("e", "e", "o", "l")), word("ais", ("a", "i", "s"))]
    got = [(t.stem, t.count, t.end, t.inner, t.after) for t in ic.tokens_of([page("f1r", [line])])]
    assert got == [("d.", 2, "n", True, (("q", "o", "k", "air"),)), ("qok.", 1, "r", True, (("e", "e", "o", "l"),))]
    rs = [(t.stem, t.end) for t in ic.tokens_of([page("f1r", [line])], rs_hook=True)]
    assert rs == [("d.", "n"), ("qok.", "r|s"), (".", "r|s")]


def test_within_moves_values_only_inside_their_label():
    labels = np.array([0, 0, 0, 1, 1, 2])
    values = np.array([1, 2, 3, 10, 20, 99])
    rng = np.random.default_rng(1)
    for _ in range(20):
        moved = values[icount.within(labels, rng)]
        for label in (0, 1, 2):
            assert sorted(moved[labels == label]) == sorted(values[labels == label])


def test_plug_in_mi_one_bit_and_zero():
    x = np.array([0, 0, 1, 1] * 10)
    assert icount.plug_in_mi(x, x) == pytest.approx(1.0)
    assert icount.plug_in_mi(x, np.array([0, 1] * 20)) == pytest.approx(0.0)


def test_anchor_puts_the_a_family_back_to_the_wheel_form():
    fit = icount.Fit()
    for count in ("ain", "aiin", "aiiin"):
        assert fit.anchor((("d", count),)) == (("d", "aiin"),)
    assert fit.anchor((("d", "air"),)) == (("d", "aiir"),)
    assert fit.pair((("d", "ain"),), (("o", "t", "e", "y"),)) == fit.pair((("d", "aiiin"),), (("o", "t", "e", "y"),))


def test_k_plant_keeps_every_stem_s_pairs():
    joint = ic.Joint(np.array([0, 0, 1, 1, 2, 2] * 5), np.array([0, 1, 0, 1, 0, 1] * 5), np.array([1, 2, 1, 2, 2, 1] * 5), np.array([0, 0, 1, 0, 0, 1] * 5))
    pairs = {s: {(c, e) for s2, c, e in zip(joint.stem, joint.count, joint.end) if s2 == s} for s in (0, 1)}
    for candidate in ic.K_CANDIDATES:
        out = ic.k_plant(joint, candidate, random.Random(3))
        for s, c, e in zip(out.stem, out.count, out.end):
            assert (c, e) in pairs[s]


def test_shifts_weight_and_centre_the_pages():
    joint = ic.Joint(np.repeat(np.arange(4), 6), np.zeros(24, dtype=np.int64), np.tile([1, 2], 12), np.tile([0, 1, 0], 8))
    x, y, w = ic.shifts(joint)
    assert len(x) == 4 and np.average(x, weights=w) == pytest.approx(0.0) and (w == 6).all()


def layout(pages: int = 24, lines: int = 18, words: int = 8) -> list[tuple[str, list[int]]]:
    return [(f"p{k}", [words] * lines) for k in range(pages)]


def test_ring_plant_writes_the_next_word_from_the_ring_its_i_says(monkeypatch):
    monkeypatch.setattr(ic, "SLIPS", 0.0)
    monkeypatch.setattr(ic, "FOREIGN", 0.0)
    cells = machine_spaces.real_wheel()
    ring1 = {cells.written(ic.BATCHES[1], 1, s, o)[0] for s in range(68) for o in range(17)}
    ring3 = {cells.written(ic.BATCHES[3], 3, s, o)[0] for s in range(68) for o in range(17)}
    shim = icount.Shim([("o", "k", "y"), ("d", "aiin")])
    letters = [random.Random(k).randrange(17) for k in range(5000)]
    pages = ic.write_plant(layout(4), "ring", letters, shim, random.Random(2))
    hits = total = 0
    for _, lines in pages:
        for line in lines:
            for a, b in zip(line, line[1:]):
                k = ic.family_count(a)
                if k and (b in ring1) != (b in ring3):
                    total += 1
                    hits += (b in ring1) == bool(k % 2)
    assert total > 20 and hits == total


@pytest.mark.integration
def test_ring_plant_passes_and_the_negative_does_not():
    fit = icount.Fit()
    shim = icount.Shim([("o", "k", "y"), ("d", "aiin"), ("e", "e", "d", "y")])
    letters = latin17.LatinModel.letters_of(latin17.PLANT_TEXT, 20_000, skip=2000)
    rng = random.Random(11)
    shape = layout(pages=16, lines=30, words=10)
    ring = ic.placed(ic.plant_tokens(ic.write_plant(shape, "ring", letters, shim, rng)), fit)
    neg = ic.placed(ic.plant_tokens(ic.write_plant(shape, "neg", letters, shim, rng)), fit)
    assert ic.measure_ring(ring, rng)["z"] >= 3
    assert ic.measure_ring(neg, rng)["z"] < 3
