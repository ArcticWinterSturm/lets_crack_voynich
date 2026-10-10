"""
The frozen procedure on the wheel as the project measures it, before the pack rounds every angle to 0.1 degree.

Run from data/: PYTHONPATH=../scripts:<this directory> uv run --offline --frozen --project .. --with quickjs --with cairosvg python <this file>
Reads only; writes nothing.
"""

from __future__ import annotations

import random
import core
import attack_mechanism
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS

QUARTER = 17


def measured() -> tuple[list[dict], dict[str, list[dict]]]:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    signs = sorted(wheel.standing(virtual.ROW), key=lambda sign: (sign.middle - along.DRAWN_START) % 360)
    row = [{"index": at, "place": at % QUARTER, "quarter": at // QUARTER, "sign": sign.shown, "start": sign.start, "middle": sign.middle, "end": sign.end} for at, sign in enumerate(signs)]
    rings = {}
    for name, key in (("prstenec3", "ring3"), ("prstenec4", "ring4")):
        rings[key] = [{"index": at, "text": item.shown, "kind": "word" if len(GLYPHS.findall(item.text)) >= 3 and not item.text[0].isdigit() else "mark", "start": item.start, "middle": item.middle, "end": item.end} for at, item in enumerate(wheel.standing(name))]
    return row, rings


def main() -> None:
    row, rings = measured()
    worst = 0.0
    for name, mine, theirs in (("row", row, core.PACK["row"]), ("ring3", rings["ring3"], core.PACK["ring3"]), ("ring4", rings["ring4"], core.PACK["ring4"])):
        assert len(mine) == len(theirs), name
        for one, other in zip(mine, theirs):
            assert one.get("sign", one.get("text")) == other.get("sign", other.get("text")), (name, one, other)
            worst = max(worst, abs((one["middle"] - other["middle"] + 180) % 360 - 180))
    print(f"the unrounded wheel has the same items as the pack; largest difference of a middle {worst:.3f} degrees")

    held = core.project_only_blocks()
    design = core.transcript_blocks(core.DESIGN)
    for title, wheel in (("pack (rounded to 0.1)", core.Wheel()), ("unrounded", core.Wheel(ring3=rings["ring3"], ring4=rings["ring4"], row=row))):
        result = core.score_blocks(wheel, held)
        print(f"== {title}: held-out pairs {result['pairs']}, columns {result['columns']}, agree {result['agree']}, expected {result['expected']:.3f}, excess {result['excess']:.3f}; design agree {core.score_blocks(wheel, design)['agree']}")
        for pair in result["detail"]:
            if pair["block"] != "qolsa":
                continue
            print(f"   {pair['lines']} turns {pair['turns'][0]:.3f} / {pair['turns'][1]:.3f} agree {pair['agree']}: " + " | ".join(" ".join(f"{sign or '-':>4}" for sign in read) for read in pair["read"]))
        turns = core.turns_of(wheel, ["o", "x", "p"])
        for locus, word, turn in (("f66r.78", "lshedy", turns[0]), ("f66r.79", "pchedy", turns[1]), ("f66r.80", "raiin", turns[2])):
            item = wheel.best_word(word)
            angle = (item["middle"] + turn) % 360
            nearest = min(wheel.row, key=lambda cell: core.distance(cell["middle"], angle))
            inside = any((angle - cell["start"]) % 360 <= (cell["end"] - cell["start"]) % 360 for cell in wheel.row)
            print(f"   {locus} column 4 {word} as {item['text']}: angle {angle:.3f}; nearest cell {nearest['sign']} of quarter {nearest['quarter'] + 1} ({nearest['start']:.3f} to {nearest['end']:.3f}, middle {nearest['middle']:.3f}); {'inside the cell' if inside else f'outside every cell, {core.distance(nearest['middle'], angle):.3f} from the middle (limit 2.650; half a pitch is {360 / 68 / 2:.3f})'}")
    print("== unrounded wheel, the fallback tolerance changed")
    for tolerance in (0.0, 2.5, 2.6, 2.647, 2.65, 2.7, 3.0):
        wheel = attack_mechanism.Loose(tolerance=tolerance, ring3=rings["ring3"], ring4=rings["ring4"], row=row)
        result = core.score_blocks(wheel, held)
        print(f"   tolerance {tolerance:5.3f}: agree {result['agree']}, expected {result['expected']:.2f}, excess {result['excess']:.2f}")
    print("== unrounded wheel shaken: every row cell and every item of ring3 and ring4 moved by its own error (normal, sd in degrees), 2000 trials")
    for spread in (0.1, 0.2, 0.3, 0.5, 1.0):
        rng = random.Random(int(spread * 1000) + 7)
        counts, excesses = [], []
        for _ in range(2000):
            moved_row = []
            for cell in row:
                move = rng.gauss(0, spread)
                moved_row.append({**cell, "start": cell["start"] + move, "middle": cell["middle"] + move, "end": cell["end"] + move})
            moved3 = [{**item, "middle": item["middle"] + rng.gauss(0, spread)} for item in rings["ring3"]]
            moved4 = [{**item, "middle": item["middle"] + rng.gauss(0, spread)} for item in rings["ring4"]]
            result = core.score_blocks(core.Wheel(ring3=moved3, ring4=moved4, row=moved_row), held)
            counts.append(result["agree"])
            excesses.append(result["excess"])
        print(f"   sd {spread:4.2f}: agree 5 or more in {sum(count >= 5 for count in counts) / 2000:.3f}, excess 3.27 or more in {sum(excess >= 3.27 - 1e-9 for excess in excesses) / 2000:.3f}, mean agree {sum(counts) / 2000:.2f}, mean excess {sum(excesses) / 2000:.2f}")
    widths = [(cell["end"] - cell["start"]) % 360 for cell in row]
    print(f"== size of things: a row cell is {min(widths):.2f} to {max(widths):.2f} degrees wide (mean {sum(widths) / len(widths):.2f}), the pitch is {360 / 68:.2f}; ring3 words are {min((item['end'] - item['start']) % 360 for item in rings['ring3'] if item['kind'] == 'word'):.1f} to {max((item['end'] - item['start']) % 360 for item in rings['ring3'] if item['kind'] == 'word'):.1f} degrees long")


if __name__ == "__main__":
    main()
