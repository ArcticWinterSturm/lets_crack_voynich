"""
Point 1 of the opponent: trial 7 counted again from the positions of the items.

Under     What stands under each of the four 171 of the row, with the ring, the angles and how far the middle
          of the sign lies from the middle of 171; by the meaning of "under" trial 7 uses and by the strict
          one (the ray through the middle of 171 crosses the ink of the sign).
Words     The words of the column that have two different signs under 171 in different quarters, and which
          quarters; the same over all four numbered signs of the row.
Straight  For every such word the two signs as a line through the centre: how many degrees the second sign
          lies off the point straight across from the first.
Ambiguous Which signs under 171 stand in more than one quarter, and what the word saiin needs.
Lineless  Where trial 7 puts the signs that have no line when it deals inside paragraphs.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/recount.py
"""

from __future__ import annotations

import kolo
import itertools
import f66r_figure as leaf_figure
import f66r_line_decoding as decoding

NUMBER = "171"


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    windows = kolo.places_of(wheel, NUMBER)
    blocks = kolo.leaf_blocks()

    print("== the four 171 of the row ==")
    for quarter, window in windows:
        print(f"  quarter {quarter}: {window.start:.2f} to {window.end:.2f}, middle {window.middle:.2f}, wide {window.wide:.2f}")
    middles = [window.middle for _, window in windows]
    print("  from one 171 to the next: " + ", ".join(f"{(after - before) % 360:.2f}" for before, after in zip(middles, middles[1:] + middles[:1])))
    print(f"  straight across: quarter 1 to 3 off by {off_straight(middles[0], middles[2]):.2f}, quarter 2 to 4 off by {off_straight(middles[1], middles[3]):.2f}\n")

    print("== the width of every kind of sign of the row (mean of its four places) ==")
    widths: dict[str, list[float]] = {}
    for _, item in kolo.row_by_quarters(wheel):
        widths.setdefault(item.text, []).append(item.wide)
    for text, found in sorted(widths.items(), key=lambda entry: -sum(entry[1]) / len(entry[1])):
        print(f"  {text:<5} {sum(found) / len(found):5.2f}   ({' '.join(f'{wide:.2f}' for wide in found)})")
    print()

    for said in ("either of the two above (as trial 7 has it)", "ray through the middle of the row sign crosses the ink"):
        under = kolo.UNDER[said]
        print(f"== under 171: {said} ==")
        for quarter, window in windows:
            for item in signs:
                if under(item, window):
                    print(f"  quarter {quarter}  {item.ring}  {item.text:<3} {item.start:7.2f} to {item.end:7.2f}  middle off {signed(item.middle - window.middle):+5.2f}   crosses the ray: {'yes' if item.covers(window.middle) else 'no'}")
        quarters = kolo.quarters_under(windows, signs, under)
        print("  by sign: " + "   ".join(f"{text}: {' '.join(str(quarter) for quarter in sorted(found))}" for text, found in sorted(quarters.items())))
        print(f"  places {len(kolo.standing_under(windows, signs, under))}, different signs {len(quarters)}")
        for block in blocks:
            print(f"    {block.word:<8} {block.said:<10} {said_of(block, quarters)}")
        print(f"  words {kolo.count_words(blocks, quarters)} of {len(blocks)}, opposite {kolo.count_words(blocks, quarters, kolo.OPPOSITE)}, sets of signs {kolo.count_groups(blocks, quarters)}\n")

    print("== near misses: single signs whose ink ends within 3 degrees of a 171 but that trial 7 does not count ==")
    for quarter, window in windows:
        for item in signs:
            if not kolo.either_middle(item, window) and kolo.gap_between(item, window) <= 3:
                print(f"  quarter {quarter}  {item.ring}  {item.text:<3} {item.start:7.2f} to {item.end:7.2f}  ink {kolo.gap_between(item, window):+5.2f} from the ink of 171, middle off {signed(item.middle - window.middle):+5.2f}")
    print()

    print("== the same rule over all four numbered signs of the row (the measure of trial 7) ==")
    counted = [block.word for block in blocks if any(kolo.crosses(block.letters, kolo.quarters_under(kolo.places_of(wheel, kind), signs, kolo.either_middle)) for kind in kolo.NUMBERED_OF_ROW)]
    opposite = [block.word for block in blocks if any(kolo.crosses(block.letters, kolo.quarters_under(kolo.places_of(wheel, kind), signs, kolo.either_middle), kolo.OPPOSITE) for kind in kolo.NUMBERED_OF_ROW)]
    print(f"  words {len(counted)}: {' '.join(counted)}\n  opposite {len(opposite)}: {' '.join(opposite)}\n")

    print("== the two signs of each word as a line through the centre ==")
    quarters = kolo.quarters_under(windows, signs, kolo.either_middle)
    under = kolo.standing_under(windows, signs, kolo.either_middle)
    for block in kolo.crossing_words(blocks, quarters):
        for one, other in itertools.combinations(sorted(set(block.letters)), 2):
            for (quarter, item), (other_quarter, facing) in itertools.product(under, under):
                if item.text == one and facing.text == other and quarter != other_quarter:
                    off = off_straight(item.middle, facing.middle)
                    lands = "the ink of the other sign" if facing.covers((item.middle + 180) % 360) else f"{off:.1f} degrees beside its middle"
                    print(f"  {block.word:<6} {one} (quarter {quarter}, {item.ring[-1]}., {item.middle:.1f}) and {other} (quarter {other_quarter}, {facing.ring[-1]}., {facing.middle:.1f}): {(facing.middle - item.middle) % 360:.1f} apart; the line from the first through the centre lands on {lands}")
    print()

    print("== signs under 171 that stand in more than one quarter ==")
    for text, found in sorted(quarters.items()):
        if len(found) > 1:
            print(f"  {text}: quarters {' '.join(str(quarter) for quarter in sorted(found))}")
    print("  saiin (o 195 l): o stands in quarter", sorted(quarters["o"]), "and l in", sorted(quarters["l"]), "- it counts only with the l of quarter 1\n")

    print("== where trial 7 puts a sign with no line when dealing inside paragraphs ==")
    ends = leaf_figure.paragraph_ends()
    paragraph = 0
    for block in decoding.blocks_of_leaf():
        for line in block.lines:
            if not line.locus:
                print(f"  {block.word} {line.sign}: its script gives paragraph {paragraph + 1}; the line before it is of paragraph {before_of(block.word, line.sign) + 1}")
            paragraph += line.locus in ends


def said_of(block: kolo.Block, quarters: kolo.Quarters) -> str:
    places = "  ".join(f"{text}:{''.join(str(quarter) for quarter in sorted(quarters[text]))}" for text in dict.fromkeys(block.letters) if text in quarters)
    if kolo.crosses(block.letters, quarters, kolo.OPPOSITE):
        return f"opposite       {places}"

    if kolo.crosses(block.letters, quarters):
        return f"other quarter  {places}"

    return f"-              {places}"


def before_of(word: str, text: str) -> int:
    for block in kolo.leaf_blocks():
        for sign in block.signs:
            if block.word == word and sign.text == text and not sign.has_line:
                return sign.paragraph

    raise ValueError(f"{word} {text}: no such sign without a line")


def off_straight(one: float, other: float) -> float:
    return kolo.apart((one + 180) % 360, other)


def signed(degrees: float) -> float:
    return (degrees + 180) % 360 - 180


if __name__ == "__main__":
    main()
