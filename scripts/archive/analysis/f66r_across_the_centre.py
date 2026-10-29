"""
The sign before a line of f66r, a line from it through the centre of the wheel of f57v, and reading on from
where the line lands (the chapter "Kolo je dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md,
trial 13). RemoteFox drew the line from the s of ring 4 and it ended on sh; a finder of the night drew it from
the y of ring 4 and it ended on the v that closes ring 3, after which stand daiin otey ofchey, the first
words of the line whose sign is y.

Landing   For every sign of the leaf that stands by itself on ring 4: where the line through the centre
          lands, what stands there on rings 1 and 3, and the next AHEAD words of that ring from there on,
          clockwise.
Lines     Every line whose sign has such a place, with the words it shares with the words read on from the
          landing: the same merged (k/t, p/f, ch/sh, runs of e and i, edy as ey), the same once a start is
          taken off the word of the line, or a word of the wheel of at least RUN glyphs standing inside the
          word of the line. The best landing of the sign is taken.
Against   The same count for the line with every other sign of ring 4 in the place of its own. If the sign
          is where to start, the own sign should give more.

Nothing is tested beyond that comparison; the measure is loose on purpose and the comparison says how loose.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_across_the_centre.py > f66r_across_the_centre_run.txt
"""

from __future__ import annotations

import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
import f66r_lines_from_wheel as from_wheel
from lines import GLYPHS
from dataclasses import dataclass

INNER = "prstenec4"
READ_ON = ("prstenec1", "prstenec3")
AHEAD = 6
WORD = 3
RUN = 4


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    lines = [line for block in decoding.blocks_of_leaf() for line in block.lines if line.locus]
    signs = sorted({item.text for item in wheel.standing(INNER) if len(GLYPHS.findall(item.text)) == 1 and not item.text.isdigit()})

    print(f"== where the line through the centre lands, and the next {AHEAD} words from there ==")
    for sign in signs:
        for landing in landings(wheel, sign):
            print(f"  {sign:<3} at {landing.start:5.0f}°  lands at {landing.angle:5.0f}°  ring {landing.ring[-1]}: on {landing.on:<10} then {' '.join(landing.words)}")
    print()

    print("== the lines and the words they share with what is read on from the landing of their sign ==")
    counted = []
    for number, line in enumerate(lines, 1):
        written = ["".join(glyphs) for glyphs in line.written]
        if line.sign not in signs:
            continue

        own, landing, pairs = best(wheel, line.sign, written)
        others = sorted((best(wheel, sign, written)[0] for sign in signs if sign != line.sign), reverse=True)
        counted.append((number, line.sign, own, others))
        print(f"line {number:>2}  sign {line.sign:<3} {' '.join(written)}")
        if landing:
            print(f"      from {landing.on} on ring {landing.ring[-1]} ({landing.angle:.0f}°): {' '.join(landing.words)}")
            print(f"      shared: {'  '.join(f'{word}~{item}' for word, item in pairs) or '-'}")
    print()

    print("== words shared with the own sign's landing, and with the landing of every other sign of ring 4 ==")
    for number, sign, own, others in counted:
        print(f"  line {number:>2}  sign {sign:<3} own {own}   others {' '.join(str(count) for count in others)}")
    ahead = sum(own > others[0] for _, _, own, others in counted)
    level = sum(own == others[0] and own > 0 for _, _, own, others in counted)
    print(f"  the own sign alone the best: {ahead} of {len(counted)} lines; level with the best: {level}")


def landings(wheel: virtual.Wheel, sign: str) -> list[Landing]:
    """
    For every place of a sign on ring 4 and each ring read on: where the line through the centre lands, the
    item standing there and the words from it on.
    """
    found = []
    for item in wheel.standing(INNER):
        if item.text != sign:
            continue

        angle = (item.middle + 180) % 360
        for name in READ_ON:
            ring = sorted(wheel.standing(name), key=lambda other: (other.end - angle) % 360)
            words = [other.text for other in ring if len(GLYPHS.findall(other.text)) >= WORD and not other.text.isdigit()][:AHEAD]
            found.append(Landing(item.middle, angle, name, ring[0].shown, tuple(words)))

    return found


def best(wheel: virtual.Wheel, sign: str, written: list[str]) -> tuple[int, Landing | None, list[tuple[str, str]]]:
    scored = [(shared(written, landing.words), landing) for landing in landings(wheel, sign)]
    if not scored:
        return 0, None, []

    pairs, landing = max(scored, key=lambda found: len({word for word, _ in found[0]}))
    return len({word for word, _ in pairs}), landing, pairs


def shared(written: list[str], words: tuple[str, ...]) -> list[tuple[str, str]]:
    pairs = []
    for word in written:
        forms = from_wheel.forms_of(word)
        whole = along.merged(word)
        for item in words:
            wanted = along.merged(item)
            if wanted in forms or (len(wanted) >= RUN and inside(wanted, whole)):
                pairs.append((word, item))

    return pairs


def inside(wanted: tuple[str, ...], whole: tuple[str, ...]) -> bool:
    return any(whole[at : at + len(wanted)] == wanted for at in range(len(whole) - len(wanted) + 1))


@dataclass(frozen=True)
class Landing:
    start: float
    angle: float
    ring: str
    on: str
    words: tuple[str, ...]


if __name__ == "__main__":
    main()
