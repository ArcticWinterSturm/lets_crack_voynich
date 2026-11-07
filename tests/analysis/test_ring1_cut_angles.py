import numpy as np

from box.sources import wheel
from analysis.kolo import ring1_cut_angles as rca


def test_ring1_has_113_glyph_boundaries_that_touch() -> None:
    found = rca.glyph_boundaries()
    starts = [item.glyphs[k + 1].start for item in wheel.glyphs(1) for k in range(len(item.glyphs) - 1)]

    assert len(found) == 113
    assert found == starts


def test_every_cut_of_the_envelope_on_ring1_is_a_glyph_boundary() -> None:
    cuts = rca.envelope_cut_angles()

    assert len(cuts) == 106
    assert set(cuts) <= set(rca.glyph_boundaries())


def test_statistics_on_a_row_of_two_signs() -> None:
    row = rca.Row(np.array([5.0, 15.0]), np.array([0.0, 10.0, 10.0, 20.0]))
    angles = np.array([10.2, 5.1, 0.0, 359.9])
    weights = np.array([1.0, 1.0, 1.0, 1.0])

    got = rca.statistics(angles, weights, row)

    assert got["within_0.5_of_edge"] == 0.75
    assert got["within_0.5_of_middle"] == 0.25
    turned = rca.statistics(angles, weights, row.turned(5.0))
    assert turned["within_0.5_of_middle"] == 0.25
    assert turned["within_0.5_of_edge"] == 0.25
