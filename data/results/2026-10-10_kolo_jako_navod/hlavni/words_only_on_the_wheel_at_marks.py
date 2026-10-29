"""
Where on rings 1 and 3 of the wheel of f57v the words stand that the book writes nowhere else: next to
which groups of marks, and which groups of marks have such a word right beside them.

A word is an item of three glyphs or more that is no numbered sign; a group of marks is a run of items
that are no words. A word stands nowhere else when no locus of the transliteration outside f57v holds it
as a whole word (label_pages.read(), every kind of locus). A look and counts, no null.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python kolo_jako_navod_2026-10-10/hlavni/words_only_on_the_wheel_at_marks.py > kolo_jako_navod_2026-10-10/hlavni/words_only_on_the_wheel_at_marks_run.txt
"""

from __future__ import annotations

import label_pages
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS

RINGS = ("prstenec1", "prstenec3")
WHEEL_PAGE = "f57v"


def main() -> None:
    elsewhere = {"".join(word) for page in label_pages.read().values() if page.name != WHEEL_PAGE for line in page.lines for word in line.words}
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    only_here = at_marks = groups = groups_with = 0
    for name in RINGS:
        items = [item.text for item in wheel.standing(name)]
        print(name)
        for place, text in enumerate(items):
            if is_word(text) and text not in elsewhere:
                before, after = items[place - 1], items[(place + 1) % len(items)]
                beside = [side for side, other in (("after", before), ("before", after)) if not is_word(other)]
                only_here += 1
                at_marks += bool(beside)
                print(f"   {text}: {' and '.join(f'right {side} marks' for side in beside) or 'between two words'} ({before} | {after})")
        for place, text in enumerate(items):
            if is_word(text) or not is_word(items[place - 1]):
                continue

            end = place
            while not is_word(items[end % len(items)]):
                end += 1
            marks = " ".join(items[at % len(items)] for at in range(place, end))
            sides = [word for word in (items[place - 1], items[end % len(items)]) if word not in elsewhere]
            groups += 1
            groups_with += bool(sides)
            print(f"   group {marks}: {items[place - 1]} | {items[end % len(items)]}; written nowhere else: {' '.join(sides) or 'neither'}")
    print(f"words written nowhere else: {only_here}, of them right beside a group of marks {at_marks}")
    print(f"groups of marks: {groups}, of them with such a word right beside {groups_with}")


def is_word(text: str) -> bool:
    return len(GLYPHS.findall(text)) >= 3 and not text[0].isdigit()


if __name__ == "__main__":
    main()
