"""
Second count, hypothesis key vysoky_znak: every tall sign of the wheel of f57v with what stands right before it.

Source: the project's reading of the wheel (f57v_virtual_wheel.Wheel over f57v_reading.joined) and the
inscriptions of the centre (f57v_drawing.ALONG for the four written as arcs, virtual.SPOKES for the four written
as rays). The angle of a tall sign inside an item is the item's ink span divided evenly among its glyphs (the
middle of the glyph's share); the measured legs are in wheel_legs.py.

What stands before: the glyph before it in the item; for the first glyph of an item the last glyph of the item
before it clockwise (a mark or a word alike), and for the first item of a ring the start bar.

Nothing is merged. Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import f57v_drawing as drawing
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from lines import GLYPHS

OUT = Path(__file__).with_name("wheel_inventory.json")
TWO_LEGS = {"k": "plain", "t": "looped"}
ONE_LEG = {"f": "plain", "p": "looped"}
BENCHED = {"ckh": ("k", "plain"), "cth": ("t", "looped"), "cfh": ("f", "plain"), "cph": ("p", "looped")}
RINGS = ("prstenec1", "prstenec3", "prstenec4")
NUMBERED = ("169v", "169", "170", "171", "172", "195")


def glyphs(text: str) -> tuple[str, ...]:
    if text in NUMBERED or text == "r?":
        return (text,)
    return tuple(GLYPHS.findall(text))


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    found = []
    for name in RINGS + (virtual.ROW,):
        ring = wheel.standing(name)
        print(f"== {name}: {len(ring)} items")
        print("   " + " ".join(item.shown for item in ring))
        for place, item in enumerate(ring):
            signs = glyphs(item.text)
            span = (item.end - item.start) % 360
            for index, sign in enumerate(signs):
                kind = tall(sign)
                if not kind:
                    continue

                if index:
                    before, how = signs[index - 1], "inside"
                elif place == 0 and name != virtual.ROW:
                    before, how = "|", "start bar"
                else:
                    previous = ring[place - 1]
                    before, how = glyphs(previous.text)[-1], f"after item {previous.shown}"
                angle = (item.start + span * (index + 0.5) / len(signs)) % 360
                found.append({"band": name, "place": place, "item": item.text, "glyphs": len(signs), "index": index, "sign": sign, "legs": kind[0], "loop": kind[1], "benched": kind[2], "before": before, "how": how, "angle": round(angle, 1), "item_start": round(item.start, 1), "item_end": round(item.end, 1), "marks": len(signs) == 1 or item.text in ("yf", "vs", "vo", "ar")})

    print("\n== centre")
    for text, start, end, *_ in drawing.ALONG:
        shown = reading.CENTRE.get(text, text)
        print(f"   arc {shown} {start:.1f} to {end:.1f}")
        for word in shown.split():
            signs = glyphs(word)
            for index, sign in enumerate(signs):
                kind = tall(sign)
                if kind:
                    angle = (start + (end - start) % 360 * (index + 0.5) / len(signs)) % 360
                    found.append({"band": "centre arc", "place": -1, "item": shown, "glyphs": len(signs), "index": index, "sign": sign, "legs": kind[0], "loop": kind[1], "benched": kind[2], "before": signs[index - 1] if index else "|", "how": "inside" if index else "start", "angle": round(angle, 1), "item_start": round(start, 1), "item_end": round(end, 1), "marks": False})
    for text, heading in virtual.SPOKES.items():
        print(f"   ray {text} heads to {heading:.1f}")
        for word in text.split():
            signs = glyphs(word)
            for index, sign in enumerate(signs):
                kind = tall(sign)
                if kind:
                    found.append({"band": "centre ray", "place": -1, "item": word, "glyphs": len(signs), "index": index, "sign": sign, "legs": kind[0], "loop": kind[1], "benched": kind[2], "before": signs[index - 1] if index else "|", "how": "inside" if index else "start", "angle": round(heading, 1), "item_start": round(heading, 1), "item_end": round(heading, 1), "marks": False})

    print(f"\n{'band':<11} {'item':<11} {'sign':<4} {'legs':>4} {'loop':<7} {'before':<6} {'how':<22} {'angle':>6}")
    for sign in found:
        print(f"{sign['band']:<11} {sign['item']:<11} {sign['sign']:<4} {sign['legs']:>4} {sign['loop']:<7} {sign['before']:<6} {sign['how']:<22} {sign['angle']:>6.1f}")

    print("\ncounts by band:")
    for band in dict.fromkeys(sign["band"] for sign in found):
        here = [sign for sign in found if sign["band"] == band]
        print(f"  {band:<11} tall {len(here):>2}  two legs {sum(s['legs'] == 2 for s in here)} (k {sum(s['sign'] == 'k' for s in here)}, t {sum(s['sign'] == 't' for s in here)})  one leg {sum(s['legs'] == 1 for s in here)} (f {sum(s['sign'] in ('f', 'cfh') for s in here)}, p {sum(s['sign'] in ('p', 'cph') for s in here)})  benched {sum(s['benched'] for s in here)}")
    print(f"  all {len(found)}")
    OUT.write_text(json.dumps(found, ensure_ascii=False, indent=1))


def tall(sign: str) -> tuple[int, str, bool] | None:
    if sign in TWO_LEGS:
        return 2, TWO_LEGS[sign], False
    if sign in ONE_LEG:
        return 1, ONE_LEG[sign], False
    if sign in BENCHED:
        base, loop = BENCHED[sign]
        return (2 if base in TWO_LEGS else 1), loop, True
    return None


if __name__ == "__main__":
    main()
