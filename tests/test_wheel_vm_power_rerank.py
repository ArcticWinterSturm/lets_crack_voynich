import random

import numpy as np
import pytest
from box.plaintext import latin17
import wheel_vm_power_rerank as rerank


def uniform_model(with_trigram: bool) -> latin17.LatinModel:
    n = latin17.NPLACE
    kwargs = {"trigram": np.log2(np.full((n, n, n), 1 / n))} if with_trigram else {}
    return latin17.LatinModel(
        np.log2(np.full(n, 1 / n)),
        np.log2(np.full((n, n), 1 / n)),
        ((1, 1.0),),
        1000,
        1,
        **kwargs,
    )


def test_the_trigram_of_a_uniform_model_costs_log2_17_a_letter():
    lm = uniform_model(True)
    assert lm.log2_trigram([0, 1, 2, 3]) == pytest.approx(4 * np.log2(1 / latin17.NPLACE))
    assert lm.log2_trigram([5]) == pytest.approx(np.log2(1 / latin17.NPLACE))
    assert lm.log2_trigram([]) == 0.0


def test_a_model_built_by_hand_without_a_trigram_refuses():
    with pytest.raises(ValueError):
        uniform_model(False).log2_trigram([1, 2, 3])


def test_a_slipped_word_breaks_the_stream():
    assert rerank.segments([(1, 2), None, (3,), 4, None, None]) == [[1, 2], [3, 4]]
    assert rerank.segments([None]) == []


def test_corruption_keeps_the_length_and_a_full_share_changes_most_letters():
    plain = [0] * 2000
    rng = random.Random(1)
    assert rerank.corrupted(plain, 0.0, rng) == plain
    full = rerank.corrupted(plain, 1.0, rng)
    assert len(full) == len(plain)
    assert 0.9 < sum(c != 0 for c in full) / len(full) < 0.98


def test_the_measure_of_a_stream_is_per_letter():
    lm = uniform_model(True)
    out = rerank.measure_stream((lm, [1, 2, 3, 4, 5]), None)
    assert out["letters"] == 5
    assert out["value"] == pytest.approx(np.log2(1 / latin17.NPLACE))
