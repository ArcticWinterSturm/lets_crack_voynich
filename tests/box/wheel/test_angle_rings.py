import numpy as np

from box.wheel import angle_rings
from box.wheel import geometry_vm as geo


def test_the_bundled_arrays_are_of_this_geometry():
    rings = angle_rings.load()
    assert sorted(rings) == list(geo.RINGS)
    assert all(len(r.item) == angle_rings.CELLS for r in rings.values())


def test_no_item_disappears_and_gaps_narrower_than_a_cell_are_the_only_ones_that_may():
    rings = angle_rings.load()
    width = 360 / angle_rings.CELLS
    for k in geo.RINGS:
        items = geo.wheel_items()[k]
        assert set(rings[k].item[rings[k].item >= 0].tolist()) == set(range(len(items)))
        for p, it in enumerate(items):
            gap = (items[(p + 1) % len(items)].start - it.end) % 360
            if gap >= 2 * width:
                cell = angle_rings.to_cell(it.end + gap / 2)
                assert rings[k].item[cell] == -1, (k, p, gap)


def test_the_arrays_agree_with_the_exact_crossing_away_from_the_edges():
    rng = np.random.default_rng(0)
    rings = angle_rings.load()
    for k in geo.RINGS:
        angles = rng.uniform(0, 360, 2000)
        item, _, through, clearance, *_ = geo.cross_angles(k, angles)
        cells = angle_rings.to_cell(angles)
        far = np.abs(clearance) > 360 / angle_rings.CELLS
        exact = np.where(clearance < 0, -1, item)
        assert (rings[k].item[cells][far] == exact[far]).all()
        inside = far & (clearance >= 0)
        assert (rings[k].sign[cells][inside] == through[inside]).mean() > 0.97


def test_a_dealt_wheel_keeps_the_items_and_the_arcs_and_moves_where_they_stand():
    rings = angle_rings.load()
    dealt = angle_rings.dealt(rings, 5)
    assert dealt[2] is rings[2]
    for k in (1, 3, 4):
        a, b = rings[k], dealt[k]
        assert np.array_equal(a.item, b.item)
        assert sorted(a.signs) == sorted(b.signs)
        assert a.signs != b.signs
        assert (b.run == -1).all() and b.run_signs == ()
        for place, middles in enumerate(b.middles):
            assert len(middles) == len(b.signs[place])
            assert all(b.item[m] == place and b.sign[m] == i for i, m in enumerate(middles))
    assert angle_rings.dealt(rings, 5)[3].texts == dealt[3].texts
    assert angle_rings.dealt(rings, 6)[3].texts != dealt[3].texts
