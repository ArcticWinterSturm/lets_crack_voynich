"""
Rings 3 and 1 of f57v written out as entries under the premise: the last mark of a group is the end of what
stands, the words after it follow, each with its start (the glue) taken off.

For every word: the end it follows (the last mark for the first word of an entry, the last glyph of the word
before it for the others), its start, its rest, what the text gives in that place, and whether the written
start is the commonest one. Then the same with every word of an entry read after the END OF THE ENTRY'S MARK
(a list of examples for one end), to see which of the two readings of a long entry fits.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > entries_run.txt
"""

from __future__ import annotations

import common


def main() -> None:
    for hands in ("123", "1"):
        starts = common.seam_table(hands)
        print(f"\n################ hands {hands}")
        for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1), ("ring 4", common.RING4)):
            print(f"\n== {name}")
            chain = [0, 0]
            listed = [0, 0]
            bare_line = []
            before = None
            for marks, words in common.entries(written):
                end = common.glyphs(marks[-1])[-1] if marks else None
                shown = []
                for place, word in enumerate(words):
                    start, rest = common.cut(word)
                    bare_line.append(rest)
                    previous = end if place == 0 else common.glyphs(words[place - 1])[-1]
                    if previous is None:
                        previous = before
                    note = ""
                    if previous is not None:
                        _, first, total, top, fits = common.told(starts, previous, word)
                        note = f"after -{previous} before {first}: {top} [{total}] {'FITS' if fits else '?' if fits is None else 'no'}"
                        if place > 0 and fits is not None:
                            chain[0] += fits
                            chain[1] += 1
                    extra = ""
                    if place > 0 and end is not None:
                        _, first, total, top, fits = common.told(starts, end, word)
                        extra = f" || as a second example after -{end}: {top} [{total}] {'FITS' if fits else '?' if fits is None else 'no'}"
                        if fits is not None:
                            listed[0] += fits
                            listed[1] += 1
                    shown.append(f"      {word:10} = {start or '·':2} + {rest:9} {note}{extra}")
                    before = common.glyphs(word)[-1]
                print(f"   [{' '.join(marks)}]" if marks else "   (no mark)")
                print("\n".join(shown))
                bare_line.append("|")
            print(f"   later words of an entry: after the word before them {chain[0]} of {chain[1]}; after the entry's mark {listed[0]} of {listed[1]}")
            print("   rests in order: " + " ".join(bare_line))


if __name__ == "__main__":
    main()
