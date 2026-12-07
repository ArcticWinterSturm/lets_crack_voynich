import random

import pytest

from box.wheel import rays
from box.wheel import dealt_items
from box.sources import wheel as data


def test_a_ray_goes_through_the_middle_of_its_item_of_the_row():
    angles = rays.ray_angles()
    assert angles.shape == (rays.QUARTERS, data.ROW_PLACES) == (4, 17)
    row = data.items(data.ROW_RING)
    assert angles[0, 0] == pytest.approx(row[0].middle)
    assert angles[2, 5] == pytest.approx(row[2 * 17 + 5].middle)


def test_under_reads_the_unit_whose_arc_holds_the_angle_and_the_nearer_one_in_a_gap():
    ring = data.glyphs(3)
    first, second = ring[0], ring[1]
    assert (first.text, second.text) == ("daiin", "otey")
    aiin = first.units[1]
    assert rays.under(ring, (aiin.start + aiin.end) / 2) == "aiin"
    gap = (second.start - first.end) % 360
    assert gap > 0
    assert rays.under(ring, first.end + gap * 0.25) == "aiin"
    assert rays.under(ring, first.end + gap * 0.75) == "o"
    with pytest.raises(ValueError):
        rays.under([], 10.0)


def test_the_table_has_the_row_itself_on_ring_two_and_the_drawn_signs_on_the_other_rings():
    table = rays.table()
    assert len(table) == rays.QUARTERS * data.ROW_PLACES * len(rays.RINGS)
    assert [table[quarter, 6, 2] for quarter in range(rays.QUARTERS)] == ["k"] * 4
    assert table[0, 0, 3] == "aiin"
    assert table[0, 2, 3] == "t"
    assert table[0, 1, 4] == "l"


def test_a_dealt_wheel_keeps_the_row_and_moves_signs_of_the_other_rings():
    drawn = rays.table()
    dealt = rays.table(dealt_items.dealt_rings(rays.drawn_rings(), random.Random(1), matched=True))
    moved = [key for key in drawn if drawn[key] != dealt[key]]
    assert moved and all(key[2] != data.ROW_RING for key in moved)
