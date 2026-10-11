"""
Hypothesis 5 beside its own find: the cuts of rings 1 and 3 into quarters by count moved by one item at a time.
For every shift: the items right after the four cuts, and whether every word among them begins with d, s or q
(the set the report names) or with d y s t p q (the set its numbers use).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python i_cut_shifts.py
"""

from __future__ import annotations

import common

NAMED = ("d", "s", "q")
WIDE = ("d", "y", "s", "t", "p", "q")


def main() -> None:
    both = {}
    for name, sizes in (("prstenec1", (13, 13, 13, 12)), ("prstenec3", (8, 8, 8, 7))):
        items = [item.text for item in common.ring(name)]
        count = len(items)
        print(f"{name}: {count} items")
        for shift in range(sizes[0]):
            cuts = [shift, shift + sizes[0], shift + sizes[0] + sizes[1], shift + sizes[0] + sizes[1] + sizes[2]]
            after = []
            for cut in cuts:
                at = cut % count
                while not common.is_word(name, items[at]) and items[at] in common.NOT_WRITTEN:
                    at = (at + 1) % count
                after.append(items[at])
            words = [text for text in after if common.is_word(name, text)]
            named = sum(common.glyphs(word)[0] in NAMED for word in words)
            wide = sum(common.glyphs(word)[0] in WIDE for word in words)
            both[(name, shift)] = (len(words), named, wide, after)
            print(f"   shift {shift:>2}: after the cuts {' | '.join(after)}; words {len(words)}, on d s q {named}, on d y s t p q {wide}")
    for label, pick in (("d s q", 1), ("d y s t p q", 2)):
        whole1 = [shift for shift in range(13) if both[("prstenec1", shift)][0] == both[("prstenec1", shift)][pick] and both[("prstenec1", shift)][0] > 0]
        whole3 = [shift for shift in range(8) if both[("prstenec3", shift)][0] == both[("prstenec3", shift)][pick] and both[("prstenec3", shift)][0] > 0]
        print(f"{label}: ring 1 shifts where every word after a cut begins so: {whole1} of 13; ring 3: {whole3} of 8")
        four1 = [shift for shift in range(13) if both[("prstenec1", shift)][pick] == 4]
        print(f"   ring 1 shifts with four such words after the four cuts: {four1}")


if __name__ == "__main__":
    main()
