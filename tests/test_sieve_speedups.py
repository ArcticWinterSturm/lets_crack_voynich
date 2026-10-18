"""
Differential tests of the two speedups of the sieve (study d, step 1): the memo of Wheel.run in lamac_sito.Pieces
against calling Wheel.run every time, and the NumPy grid of lm_gain.evaluate against the Python passes it
replaced (reference_evaluate below, verbatim). Both run on 200 programs of the list.
"""

import os
import json
import math
import random
from pathlib import Path
from collections import Counter
from collections import defaultdict

import pytest

import lm_gain
import lamac_sito as sito
import lamac_kolo as kolo
import wheel_programs as wp
from core_gain import cores
from language_model import Language

pytestmark = pytest.mark.integration

PROGRAMS = 200
LIST = Path(os.environ.get("VOYNICH_PROGRAMS", Path.home() / "voynich_tables" / "wheel_programs_list.jsonl")).with_name("wheel_programs_list.jsonl")


class UnmemoisedPieces(sito.Pieces):
    def glyphs(self, item: int, turn) -> tuple[str, ...] | None:
        piece = self.wheel.run(self.prog, item, turn)
        return sito.canon.wheel_glyphs(piece) if piece else None


@pytest.fixture(scope="module")
def enciphered():
    """(program, cuts, text) for 200 programs of the list, each checked memo against no memo on the way."""
    if not LIST.exists():
        pytest.skip(f"no list of programs at {LIST}")
    with LIST.open() as f:
        lines = f.readlines()
    wheel = wp.Wheel(kolo.load_rings())
    plain = sito.plain_words(Language("ofr", "medieval"), 800, random.Random(3))
    out = []
    for n, line in enumerate(random.Random(0).sample(lines, PROGRAMS)):
        d = json.loads(line)
        prog = wp.Program(d["start"], tuple(d["path1"]), d["emit1"], tuple(d["path2"]) if d.get("path2") is not None else None, d.get("emit2"), d.get("join", "cat"))
        cuts = sito.CUTS[("23", "23+12", "23+34")[n % 3]]
        homophones = 1 + n % 2
        fast, slow = sito.Pieces(wheel, prog), UnmemoisedPieces(wheel, prog)
        keys = sito.keys_for(wheel, prog, plain, 0, random.Random(n), homophones, pieces=fast)
        assert keys == sito.keys_for(wheel, prog, plain, 0, random.Random(n), homophones, pieces=slow), str(prog)
        choose = sito.CHOOSE[n % 3]
        for key in keys:
            text = sito.encipher(wheel, prog, cuts, plain, key, random.Random(n), choose, pieces=fast)
            assert text == sito.encipher(wheel, prog, cuts, plain, key, random.Random(n), choose, pieces=slow), str(prog)
        out.append((prog, cuts, text))
    return out


def test_memo_writes_the_same_text_as_wheel_run(enciphered):
    assert len(enciphered) == PROGRAMS
    assert sum(1 for _, _, text in enciphered if text) > PROGRAMS // 2


def test_memo_on_the_null_wheel_writes_the_same_text():
    wheel = wp.Wheel(kolo.load_rings())
    plain = sito.plain_words(Language("ofr", "medieval"), 1500, random.Random(3))
    for code in ("k2 below proj_below", "k1 below proj_above", "k4 facing prev whole | · half1"):
        prog = sito.parse_program(code)
        null = sito.shuffled_wheel(wheel, random.Random(5))
        key = sito.keys_for(wheel, prog, plain, 0, random.Random(1))[0]
        memo = sito.encipher(null, prog, sito.CUTS["23"], plain, key, random.Random(2))
        assert memo == sito.encipher(null, prog, sito.CUTS["23"], plain, key, random.Random(2), pieces=UnmemoisedPieces(null, prog))


def test_numpy_evaluate_matches_the_python_passes_on_200_programs(enciphered):
    core_class = lambda s: "ch" if s.startswith(("ch", "sh")) else s[:1]
    compared = 0
    for prog, _, text in enciphered:
        lines = cores(text)
        blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
        train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
        test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
        if not any(len(line) for line in test):
            continue
        for context in (lambda w: w, lambda w: w[:1]):
            new = lm_gain.evaluate(train, test, core_class, context)
            old = reference_evaluate(train, test, core_class, context)
            assert new == pytest.approx(old, abs=1e-9), str(prog)
        compared += 1
    assert compared >= PROGRAMS * 3 // 4


def test_numpy_evaluate_matches_on_the_manuscript_and_period_texts():
    b = [["".join(w) for w in line] for p in lm_gain.voynich_paragraphs("B") for line in p]
    cases = [(b, lm_gain.voynich_class)] + [(lm_gain.chunked(lm_gain.read_text(name)[:20_000], 10), lm_gain.letter_class) for name in lm_gain.TEXTS[:3]]
    for lines, cls in cases:
        train, test = lines[0::2], lines[1::2]
        assert lm_gain.evaluate(train, test, cls) == pytest.approx(reference_evaluate(train, test, cls), abs=1e-9)


def test_numpy_evaluate_fails_like_the_python_passes_without_test_words():
    with pytest.raises(ZeroDivisionError):
        lm_gain.evaluate([["a", "b"]], [], lm_gain.letter_class)


def reference_evaluate(train, test, cls, context=lambda w: w) -> tuple[float, float, float]:
    """lm_gain.evaluate before the NumPy grid (commit e4050267), verbatim."""
    words = Counter(w for line in train for w in line)
    total = sum(words.values())
    in_class = defaultdict(Counter)
    for w, c in words.items():
        in_class[cls(w)][w] += c
    class_count = {k: sum(v.values()) for k, v in in_class.items()}
    transitions = defaultdict(Counter)
    successors = defaultdict(Counter)
    for line in train:
        for a, b in zip(line, line[1:]):
            transitions[cls(a)][cls(b)] += 1
            successors[context(a)][b] += 1
    classes = Counter(cls(w) for line in train for w in line)
    class_total = sum(classes.values())
    vocabulary = len(words) + 1

    def p_unigram(w: str) -> float:
        return (words[w] + 0.5) / (total + 0.5 * vocabulary)

    def p_in_class(w: str) -> float:
        k = cls(w)
        size = len(in_class[k]) + 1
        return (in_class[k][w] + 0.5) / (class_count.get(k, 0) + 0.5 * size)

    def p_class(k: str, previous: str | None, mu: float) -> float:
        base = (classes[k] + 0.5) / (class_total + 0.5 * (len(classes) + 1))
        row = transitions[cls(previous)] if previous else None
        if not row:
            return base
        return mu * row[k] / sum(row.values()) + (1 - mu) * base

    def p_word(w: str, previous: str | None, mu: float, lam: float) -> float:
        backoff = p_class(cls(w), previous, mu) * p_in_class(w)
        row = successors.get(context(previous)) if previous else None
        if not row or not lam:
            return backoff
        return lam * row[w] / sum(row.values()) + (1 - lam) * backoff

    events = [(previous, w) for line in test for previous, w in zip([None] + line[:-1], line)]
    bits = lambda f: -sum(math.log2(f(prev, w)) for prev, w in events) / len(events)
    grid = [0, 0.005, 0.01, 0.02, 0.03] + [i / 20 for i in range(1, 20)]
    unigram = bits(lambda prev, w: p_unigram(w))
    mu = min(grid, key=lambda m: bits(lambda prev, w: p_word(w, prev, m, 0)))
    class_bigram = bits(lambda prev, w: p_word(w, prev, mu, 0))
    word_bigram = min(bits(lambda prev, w: p_word(w, prev, mu, lam)) for lam in grid)
    return unigram, class_bigram, word_bigram
