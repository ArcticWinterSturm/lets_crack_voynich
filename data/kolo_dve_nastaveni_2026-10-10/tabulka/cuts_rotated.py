"""
Second null for the shared cuts of ring1 and ring3: the order of the items is kept and each ring is only begun at another item
(all 51 x 31 pairs of beginnings), so groups of marks and words stay as they are. Each ring keeps its own start angle.
"""

from __future__ import annotations

import cuts
import tab_common as tc


def main() -> None:
    data = {name: cuts.spans(name) for name in ("ring1", "ring3", "ring4", "row")}
    for one, two in (("ring1", "ring3"), ("ring1", "ring4"), ("ring3", "ring4")):
        for bar in (False, True):
            real = sum(cuts.apart(a, b) for a, b in zip(cuts.cut_angles(*data[one], tc.CELLS[one], bar), cuts.cut_angles(*data[two], tc.CELLS[two], bar)))
            values = []
            for first in range(len(data[one][1])):
                turned_one = data[one][1][first:] + data[one][1][:first]
                cut_one = cuts.cut_angles(data[one][0], turned_one, tc.CELLS[one], bar)
                for second in range(len(data[two][1])):
                    turned_two = data[two][1][second:] + data[two][1][:second]
                    values.append((sum(cuts.apart(a, b) for a, b in zip(cut_one, cuts.cut_angles(data[two][0], turned_two, tc.CELLS[two], bar))), first, second))
            closer = sum(value <= real + 1e-9 for value, _, _ in values)
            values.sort()
            print(f"{one} with {two}, cut {'B' if bar else 'N'}: real {real:.1f} deg; {closer} of {len(values)} pairs of beginnings as close or closer ({closer / len(values):.4f}); mean {sum(value for value, _, _ in values) / len(values):.1f}; the closest: " + ", ".join(f"{value:.1f} (ring begun at items {first}, {second})" for value, first, second in values[:4]))


if __name__ == "__main__":
    main()
