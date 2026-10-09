"""
The opponent against "the seam across the centre", second part.

  1  the four steps against the strong seams (the starts that come at least 1.3 times more often after an end
     than in general; copied from hra0_cil_run.txt of the direction "sev"), index signs of ring 4 only;
  2  the control with dealt wheels again, five seeds of forty wheels each, to see how much the count moves;
  3  the same rule with every other place of the row as the index: on how many of the seventeen places some
     step wins as clearly as the step across wins under 171;
  4  the finder's play "marks as a setting of the disc" with the right daiin for the item (172) daiin.

Run from data/ with PYTHONPATH=../scripts:<this folder>:<the finder's folder> and PYTHONDONTWRITEBYTECODE=1
"""

from __future__ import annotations

import random
import op_sev
import opwheel
import f57v_virtual_wheel as virtual
from lines import GLYPHS

SEEDS = (1, 2, 3, 4, 5)
WHEELS = 40


def main() -> None:
    wheel = opwheel.drawn_wheel()
    bounds = opwheel.quarter_bounds(wheel)
    starts = op_sev.starts_by_quarter(wheel, bounds)
    ring4 = op_sev.index_signs(wheel, "middle")[opwheel.INNER]

    print("## 1 ring 4 signs under 171 (s Q1+4, y Q2, l Q4) against four tables, the four steps")
    for whose, table in (("text B top 3", op_sev.TOP_B), ("text B strong", op_sev.STRONG_B), ("hand 1 top 3", op_sev.TOP_ONE), ("hand 1 strong", op_sev.STRONG_ONE)):
        chosen = {text: quarters for text, quarters in ring4.items() if text in table}
        print(f"  {whose:<14} " + "  ".join(f"{said} {op_sev.count(chosen, starts, table, step)[0]}/{op_sev.count(chosen, starts, table, step)[1]}" for said, step in op_sev.STEPS.items()))

    print()
    print(f"## 2 dealt wheels, {len(SEEDS)} seeds of {WHEELS} wheels; the drawn wheel: across 8/9, the next best step 6/9")
    drawn = op_sev.verdict(wheel, op_sev.TOP_B)
    for title, rings in (("rings 1, 3, 4 dealt", opwheel.TEXT_RINGS), ("rings 1 and 3 dealt, ring 4 as drawn", (opwheel.OUTER, opwheel.THIRD))):
        clear, both, tried = [], [], []
        for seed in SEEDS:
            rng = random.Random(seed)
            found = [(op_sev.verdict(dealt, op_sev.TOP_B), op_sev.q_and_ch(dealt)) for dealt in (opwheel.shuffled_wheel(rng, rings) for _ in range(WHEELS))]
            clear.append(sum(one["tried"] > 0 and one["gap"] >= drawn["gap"] and one["best"] / one["tried"] >= drawn["best"] / drawn["tried"] for one, _ in found))
            both.append(sum(reached for _, reached in found))
            tried.append(sorted(one["tried"] for one, _ in found)[WHEELS // 2])
        print(f"  {title}: a step wins as clearly on {clear} wheels of {WHEELS}; one step reaches q after y and ch after l on {both}; pairs counted on the middle wheel {tried}")

    print()
    print("## 3 every place of the row as the index (single signs of ring 4 under that place in the four quarters)")
    row = wheel.standing(opwheel.ROW)
    for place in range(17):
        signs: dict[str, list[int]] = {}
        for quarter in range(4):
            for item in opwheel.under(wheel, opwheel.INNER, row[quarter * 17 + place], "middle"):
                if opwheel.is_single(item.text) and item.text in op_sev.TOP_B and quarter not in signs.setdefault(item.text, []):
                    signs[item.text].append(quarter)
        found = sorted(((op_sev.count(signs, starts, op_sev.TOP_B, step)[0], said) for said, step in op_sev.STEPS.items()), reverse=True)
        tried = op_sev.count(signs, starts, op_sev.TOP_B, 0)[1]
        shown = " ".join(f"{text}{''.join(str(quarter + 1) for quarter in quarters)}" for text, quarters in signs.items()) or "none"
        print(f"  place {place + 1:>2} {row[place].shown:<5} signs {shown:<14} " + (f"best {found[0][1]} {found[0][0]}/{tried}, the second {found[1][0]}/{tried}" if tried else "nothing to count"))

    print()
    print("## 4 the finder's play 'marks as a setting' for (172) daiin, with the first daiin (as his script takes it) and with the one after 172")
    import latlib
    import v4_telo_konec as fourth

    index = wheel.standing(opwheel.ROW)[0].middle
    third = wheel.standing(opwheel.THIRD)
    for said, target in (("the first daiin (305.6)", third[0]), ("the daiin after 172 (242.2)", third[26])):
        places = [place for place, sign in enumerate(row) if target.covers(sign.middle)]
        wanted = {fourth.cut("daiin")[1], GLYPHS.findall("daiin")[-1]} - {""}
        hits = []
        for item in wheel.standing(opwheel.INNER):
            if item.text != "172":
                continue

            turned = wheel.copy()
            turned.turn(opwheel.INNER, (index - item.middle + 180) % 360 - 180)
            under = [latlib.served(turned)[place] for place in places]
            hits.append({fourth.end_of(one.text) for one in under if one and latlib.writable(one.text)} & wanted)
        print(f"  {said} ({target.text}): ring 4 carries the mark 172 on {len(hits)} places; a hit on {sum(bool(hit) for hit in hits)}")
    carried = sum(item.text == "172" for item in wheel.standing(opwheel.INNER))
    print(f"  ring 4 carries 172 {carried} times" + (": the item cannot be set either way and the count of the finder does not move" if not carried else ""))


if __name__ == "__main__":
    main()
