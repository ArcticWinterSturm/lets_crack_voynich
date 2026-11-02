"""
The power curve of the blind reading's language measure (scripts/analysis/lang_power.py): its bigram ratio is the
blind reading's search.letters_ratio, the replacement keeps the share q, the floor's Gumbel quantile holds.
"""

from __future__ import annotations

import math
from types import SimpleNamespace

import numpy as np

from analysis import lang_power
from bruteforcers.f58r_blind import search
from bruteforcers.f58r_blind import languages


def test_bigram_ratio_is_letters_ratio():
    bundle = languages.load()
    pooled_uni, pooled_bi = bundle.pooled()
    size = len(bundle.names)
    models = lang_power.ModelSet(
        bundle.names,
        bundle.log_unigram - pooled_uni,
        (bundle.log_bigram - pooled_bi).reshape(size, -1),
        np.zeros((size, lang_power.NP**3)),
    )
    letters = np.random.default_rng(1).integers(0, lang_power.NP, 500)
    expected, n = search.letters_ratio([letters.tolist()], SimpleNamespace(pooled=(pooled_uni, pooled_bi), languages=bundle))

    assert n == 500
    np.testing.assert_allclose(lang_power.ratios(letters, models)[0], expected, atol=1e-6)


def test_corrupt_keeps_whole_words_and_the_share():
    rng = np.random.default_rng(2)
    words = np.repeat(np.arange(4_000), 5)
    letters = np.zeros(words.size, dtype=np.int16)
    out = lang_power.corrupt(letters, words, 0.6, rng)
    changed = (out != 0).reshape(-1, 5)

    assert abs(changed.any(1).mean() - 0.4) < 0.03
    np.testing.assert_array_equal(lang_power.corrupt(letters, words, 1.0, rng), letters)


def test_gumbel_quantile_matches_the_simulated_maximum():
    rng = np.random.default_rng(3)
    samples = rng.gumbel(10.0, 2.0, 20_000)
    got = lang_power.gumbel_quantiles(samples)[34]
    simulated = np.quantile(rng.gumbel(10.0, 2.0, (20_000, 34)).max(1), lang_power.QUANTILE)

    assert math.isclose(got, simulated, rel_tol=0.02)
