"""
Play, nothing measured: the seam read as "the last sign of the word names a quarter". Seen on the way in the
second run of the direction "latina" (9 Oct 2026).

The wheel does not turn. The place 171 of the row is the index (trial 7 of the working page): under it stands in
every quarter another sign. Rule tried: find the last sign of the word under 171, go to a quarter by a fixed step
(the same one, the next, the one across the centre, the one before), and begin the next word with something that
begins an item of that quarter (rings 1, 3 and 4, words and marks).

Against it: the starts the text of the manuscript takes after each end, copied from the table of the repository
(data/f57v_seam_on_wheel_run.txt, text B as written, the three most frequent starts with their shares), the same
for hand 1, who wrote the wheel (copied from the listing hra0_cil_run.txt of the direction "sev": after y ch 17,
d 17, q 14; after l ch 25, d 22, o 16; after s o 24, ch 24, a 13; after r ch 28, o 20, sh 13; after o ch 13,
d 13, k 13; after n ch 22, o 17, d 16), and the six pairs named in the task. A hit is a start that begins at least one item of the quarter reached. Nothing is
compared with chance; beside every count stands the same count for the three other steps.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib
from lines import GLYPHS

AFTER = {
    "y": ("q", "o", "ch"),
    "n": ("o", "ch", "sh"),
    "r": ("o", "a", "ch"),
    "l": ("o", "ch", "sh"),
    "o": ("l", "r", "d"),
    "s": ("a", "o", "ch"),
    "d": ("q", "o", "ch"),
}
HAND_ONE = {
    "y": ("ch", "d", "q"),
    "n": ("ch", "o", "d"),
    "r": ("ch", "o", "sh"),
    "l": ("ch", "d", "o"),
    "o": ("ch", "d", "k"),
    "s": ("o", "ch", "a"),
}
TASK = (("y", "q"), ("n", "o"), ("n", "ch"), ("s", "a"), ("r", "a"), ("o", "l"))
STEPS = {"the same quarter": 0, "the next quarter": 1, "across the centre": 2, "the quarter before": 3}
RINGS = (latlib.OUTER, latlib.THIRD, latlib.INNER)
SAID = {latlib.OUTER: "ring 1", latlib.THIRD: "ring 3", latlib.INNER: "ring 4"}


def main() -> None:
    wheel = latlib.new_wheel()
    row = wheel.standing(latlib.ROW)
    bounds = [((row[index * 17 - 1].end + row[index * 17].start) / 2 if index else (row[-1].end + row[0].start) / 2) % 360 for index in range(4)]
    print("## the quarters begin at " + ", ".join(f"{bound:.1f}" for bound in bounds) + " degrees")

    def quarter_of(angle: float) -> int:
        return max(range(4), key=lambda index: -((angle - bounds[index]) % 360))

    print()
    print("## what stands under the sign 171 of the row (place 14) in every quarter; an item counts when its middle lies in the ink of 171 or the middle of 171 in its ink")
    index_signs: dict[str, dict[str, list[int]]] = {name: {} for name in RINGS}
    for quarter in range(4):
        sign = row[quarter * 17 + 13]
        parts = []
        for name in RINGS:
            here = [item for item in wheel.standing(name) if sign.covers(item.middle) or item.covers(sign.middle)]
            parts.append(f"{SAID[name]}: " + (" ".join(item.shown for item in here) or "nothing"))
            for item in here:
                if len(GLYPHS.findall(item.text)) == 1 or item.text in ("sh",):
                    index_signs[name].setdefault(item.text, []).append(quarter)
        print(f"  quarter {quarter + 1}, 171 at {sign.start:.1f} to {sign.end:.1f}:  " + "   ".join(parts))
    print("  single signs under 171: " + "; ".join(f"{SAID[name]}: " + ", ".join(f"{text} in quarter {' and '.join(str(quarter + 1) for quarter in quarters)}" for text, quarters in found.items()) for name, found in index_signs.items() if found))

    print()
    print("## the first signs of the items of every quarter (rings 1, 3 and 4; an item belongs to the quarter of its middle)")
    starts: list[dict[str, list[str]]] = [{} for _ in range(4)]
    for name in RINGS:
        for item in wheel.standing(name):
            first = GLYPHS.findall(item.text)[0] if not item.text[0].isdigit() else item.text
            starts[quarter_of(item.middle)].setdefault(first, []).append(item.text)
    for quarter in range(4):
        print(f"  quarter {quarter + 1}: " + "  ".join(f"{first}({len(found)})" for first, found in sorted(starts[quarter].items(), key=lambda pair: -len(pair[1]))))
    everywhere = [first for first in starts[0] if all(first in starts[quarter] for quarter in range(4))]
    print("  starts that stand in all four quarters (they cannot tell the rules apart): " + " ".join(everywhere))
    print("  starts that stand in one quarter only: " + "  ".join(f"{first} (quarter {quarter + 1}: {' '.join(starts[quarter][first])})" for quarter in range(4) for first in starts[quarter] if sum(first in starts[other] for other in range(4)) == 1 and first in ("q", "ch", "p", "e", "g", "m", "f")))

    for title, signs in (("ring 4 only (s, y, l)", {text: quarters for text, quarters in index_signs[latlib.INNER].items() if text in AFTER}), ("rings 4, 3 and 1 (s, y, l, r, o)", merged(index_signs))):
        print()
        print(f"## the rule against the seam of the text, index signs of {title}")
        for whose, table in (("text B", AFTER), ("hand 1", HAND_ONE)):
            for said, step in STEPS.items():
                hits, tried, shown = 0, 0, []
                for last, quarters in signs.items():
                    if last not in table:
                        continue
                    for first in table[last]:
                        tried += 1
                        reached = [(quarter + step) % 4 for quarter in quarters]
                        found = [quarter for quarter in reached if first in starts[quarter]]
                        hits += bool(found)
                        shown.append(f"{last}->{first} {'yes' if found else 'no'}")
                print(f"  {whose}, {said:<20} {hits} of {tried}   " + ", ".join(shown))
        for said, step in STEPS.items():
            hits, tried, shown = 0, 0, []
            for last, first in TASK:
                if last not in signs:
                    shown.append(f"{last}->{first} no index sign")
                    continue
                tried += 1
                found = [quarter for quarter in ((one + step) % 4 for one in signs[last]) if first in starts[quarter]]
                hits += bool(found)
                shown.append(f"{last}->{first} {'yes' if found else 'no'}")
            print(f"  pairs of the task, {said:<20} {hits} of {tried}   " + ", ".join(shown))


def merged(index_signs: dict[str, dict[str, list[int]]]) -> dict[str, list[int]]:
    """
    The single signs under 171 of all three rings; where ring 4 has the sign, its quarter is taken alone.
    """
    out: dict[str, list[int]] = {}
    for name in (latlib.INNER, latlib.THIRD, latlib.OUTER):
        for text, quarters in index_signs[name].items():
            if text in AFTER and text not in out:
                out[text] = quarters
    return out


if __name__ == "__main__":
    main()
