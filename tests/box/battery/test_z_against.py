import numpy as np

from box.battery import decrypt


def test_z_is_in_units_of_the_nulls_sigma():
    for seed in range(5):
        nulls = np.random.default_rng(seed).normal(10.0, 2.0, 400)
        plain = (16.0 - np.median(nulls)) / np.std(nulls)
        assert abs(decrypt.z_against(16.0, nulls) / plain - 1) < 0.1


def test_z_does_not_depend_on_the_order_of_the_nulls():
    nulls = np.random.default_rng(11).exponential(1.0, 60)
    assert decrypt.z_against(4.0, nulls) == decrypt.z_against(4.0, nulls[::-1])
    assert decrypt.z_against(4.0, nulls) == decrypt.z_against(4.0, np.random.default_rng(3).permutation(nulls))


def test_z_of_too_few_or_flat_nulls_is_nan():
    assert np.isnan(decrypt.z_against(1.0, np.array([0.5])))
    assert np.isnan(decrypt.z_against(1.0, np.full(10, 0.5)))
