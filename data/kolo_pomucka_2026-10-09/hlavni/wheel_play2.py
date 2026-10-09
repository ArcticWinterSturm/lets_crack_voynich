"""
Play, nothing measured: the first two lines of f66r through the wheel of f57v set on o and y (ring 4 turned by
four places: its o under the y of the row, its y under the o of the row). The beginning of every word is
taken off; of the rest every piece that stands on ring 4 (aiin, ar, dar whole, else single glyphs) is found
at its nearest place clockwise from the lock and the sign of the row above it is read.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import word_parts
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from q_marker import read_lines
from lines import GLYPHS

ROW, INNER, REACH = "prstenec2", "prstenec4", 3.2
WHOLE = ("teodar", "otodal", "oteeody", "sheky", "aiin", "dar", "ar")


def pieces(rest: str) -> list[str]:
    out, at = [], 0
    while at < len(rest):
        whole = next((item for item in WHOLE if rest.startswith(item, at)), None)
        if whole:
            out.append(whole)
            at += len(whole)
            continue
        glyph = GLYPHS.match(rest, at).group(0)
        out.append(glyph)
        at += len(glyph)
    return out


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    home = {item.text: [] for item in wheel.standing(INNER)}
    row = wheel.standing(ROW)
    for item in wheel.standing(INNER):
        above = min(row, key=lambda sign: virtual.apart(sign.middle, item.middle))
        home[item.text].append(above.shown if virtual.apart(above.middle, item.middle) <= REACH else "_")
    by = wheel.align(wheel.place("4:o#2"), wheel.place("2:y#2"))
    lock = 121.0
    inner = wheel.standing(INNER)
    print(f"ring 4 turned by {by:+.1f}")
    print("ring 4 item -> row sign above it: as drawn | set on o,y")
    seen = {}
    for item in inner:
        above = min(row, key=lambda sign: virtual.apart(sign.middle, item.middle))
        seen.setdefault(item.text, []).append(above.shown if virtual.apart(above.middle, item.middle) <= REACH else "_")
    for text in seen:
        print(f"  {text:<8} {' '.join(home[text]):<16} | {' '.join(seen[text])}")
    print()
    text = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")][:2]
    for number, line in enumerate(text, 1):
        print(f"line {number}")
        for place, word in enumerate(line.words):
            glyphs = tuple(GLYPHS.findall(word.replace(",", "")))
            off = ""
            if place == 0 and number == 1 and glyphs[0] in "ptkf":
                off, glyphs = glyphs[0] + " ", glyphs[1:]
            start, core, ending = word_parts.split(glyphs)
            rest = pieces("".join(core + ending))
            got = []
            for piece in rest:
                places = [item for item in inner if item.text == piece]
                if not places:
                    got.append(f"({piece})")
                    continue
                chosen = min(places, key=lambda item: (item.middle - lock) % 360)
                above = min(row, key=lambda sign: virtual.apart(sign.middle, chosen.middle))
                got.append(above.shown if virtual.apart(above.middle, chosen.middle) <= REACH else "_")
            print(f"  {word:<9} off: {off + ''.join(start) or '-':<5} rest: {' '.join(rest):<16} -> {' '.join(got)}")
        print()


if __name__ == "__main__":
    main()
