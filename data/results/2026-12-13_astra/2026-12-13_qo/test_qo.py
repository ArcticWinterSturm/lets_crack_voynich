"""Small regression cases for the f57v two-pointer experiment."""

import unittest

from box.wheel.two_discs import Discs
from qo import Machine, compare, tie_choices


def portion(device, ring, pointer, place, head, delta=0.0):
    """Count spokes directly on measured arcs, without Standing or Lying."""
    degrees = 0.0 if ring == 1 else device.place_angles[pointer] - device.dial_angle(f"v{ring}") + delta
    angles = (device.place_angles - degrees) % 360
    for span in device.atoms[ring]:
        width = (span[-1].end - span[0].start) % 360
        offsets = (angles - span[0].start) % 360
        here = offsets[place]
        if here > width:
            continue
        n = sum((offsets <= here) if head else ((offsets >= here) & (offsets <= width)))
        return "".join(atom.text for atom in (span[:n] if head else span[-n:]))
    return ""


def replay(device, start, places, delta=0.0):
    a = b = start
    output = []
    for p in places:
        da = min((a - p) % 68, (p - a) % 68)
        db = min((b - p) % 68, (p - b) % 68)
        ring = 3 if da > db else 4
        outer = portion(device, 1, 0, p, True)
        inner = portion(device, ring, a if ring == 3 else b, p, not outer, delta)
        output.append(outer + inner)
        if ring == 3:
            a = p
        else:
            b = p
    return output, (a, b)


class WheelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.device = Discs.drawn()
        cls.m = Machine(cls.device)

    def test_equal_input_and_final_state(self):
        for start, first, glyph in [(2, 20, "k"), (65, 54, "qok")]:
            places = (first, 33, 32, 49)
            self.assertEqual(replay(self.device, start, places), ([glyph, "ch", "d", "y"], (33, 49)))
            found = [
                t
                for t in self.m.traces(glyph + "chdy")
                if t.start == (start, start) and tuple(s.place for s in t.steps) == places and tie_choices(t) & 2
            ]
            self.assertEqual(len(found), 1)
            self.assertEqual(tuple(found[0].text), (3, 16, 15, 15))
            self.assertEqual(found[0].steps[-1].after, (33, 49))

    def test_convergence_does_not_imply_equal_input(self):
        for x, n1, n2 in [("keey", 85, 148), ("keedy", 402, 692)]:
            short = list(self.m.traces(x, independent=True))
            long = list(self.m.traces("qo" + x, independent=True))
            self.assertEqual((len(short), len(long)), (n1, n2))
            self.assertFalse(compare(short, long)["input"])

    def test_kol_requires_flexible_ties_for_equal_input_and_end(self):
        a, b = [list(self.m.traces(x)) for x in ("kol", "qokol")]
        self.assertTrue(compare(a, b)["input_end"])
        for mask in [1, 2]:
            aa = [t for t in a if tie_choices(t) & mask]
            bb = [t for t in b if tie_choices(t) & mask]
            self.assertFalse(compare(aa, bb)["input_end"])


if __name__ == "__main__":
    unittest.main()
