"""
The lines of f66r taken through the wheel of f57v, with the signs beside them as its setting (the chapter
"Hra s písmenky" of remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8. 10. 2026: "let us suppose that
dary and the letter beside it are some setting, or that the two letters are a setting together (line up two
letters on rings 2 and 4, something like that), try to decode the words in the sentence after it, split by
those buckets, say the first three words, or the first five. Rewrite rules for the endings, what is left of
it, or what is left by the table when it is set like this?")

Lines     Every sign of the second column of the leaf with the line it stands at (f66r_figure.paired_off)
          and the first FIRST words of the line in the bucket form of the text, each split into start, core
          and ending (word_parts.split).
Items     The words of the whole line (as written and in the bucket form) that are an item of rings 1, 3 or
          4 of the wheel, or two or three single signs standing side by side on a ring read together
          (d o l is dol): where the item stands and the signs of the row on its ray. Marked when the sign of
          the line is among them, and when a sign of the block of the line is (the block is the lines of one
          word of the column). Beside it how many of the seventeen signs of the row stand over that item,
          to see what a hit is worth.
Inward    The wheel as drawn read from ring 4 out to the row: for every sign beside a word of the column
          that stands by itself on ring 4 (or 3), the signs of the row on its ray; which of them are glyphs
          of the word, and what of the word is left.
Set       The try as asked: for a word with two signs, one of which stands in the row and the other on ring
          4, ring 4 turned so that the second stands under the first (the place of each that asks for the
          least turn). Then the first FIRST words of the line of each sign glyph by glyph: a glyph that
          stands by itself on ring 4 is replaced by the sign of the row over it (the nearest such place
          clockwise from where the finger is, starting on the ray of the setting); a glyph ring 4 does not
          have stays as it is.

Nothing is counted against chance and nothing is tested. 169 of the leaf is 169v of the row; 195 is looked
for as 172 and f as f or p (guesses of the chapter).

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_line_decoding.py > f66r_line_decoding_run.txt
"""

from __future__ import annotations

import corpus
import metrics
import itertools
import word_parts
import f66r_figure as leaf
import f57v_reading as reading
import f66r_wheel_match as match
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from dataclasses import dataclass
from theory_page_figures import code

FIRST = 5
SIDE_BY_SIDE = 3
INNER = ("prstenec4", "prstenec3")
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
RING_4 = "prstenec4"

Glyphs = tuple[str, ...]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    blocks = blocks_of_leaf()

    print("### Řádky listu: znak a první slova po částech\n")
    print("| slovo sloupce | znak | řádek | první slova řádku (začátek, jádro, koncovka) |")
    print("|---|---|---|---|")
    for block in blocks:
        for line in block.lines:
            split = "  ".join("·".join("".join(part) or "–" for part in word_parts.split(word)) for word in line.bucket[:FIRST])
            print(f"| {code(block.word)} | {code(line.sign)} | {line.locus or 'bez řádku'} | {code(split) if split else ''} |")

    print("\n### Slova řádku, která jsou položkou kola\n")
    print("| slovo sloupce | znak řádku | řádek | slovo řádku | kde je na kole | znaky řady nad tím | znak řádku mezi nimi | znak bloku mezi nimi |")
    print("|---|---|---|---|---|---|---|---|")
    places = items_as_words(wheel)
    own = of_block = found = 0
    worth = 0.0
    for block in blocks:
        for line in block.lines:
            for word in dict.fromkeys(line.written + line.bucket):
                for name, item in places.get(word, []):
                    over = [sign.text for sign in wheel.standing(virtual.ROW) if virtual.on_one_ray(sign, item)]
                    is_own = any(sign in over for sign in virtual.LOOKED_FOR.get(line.sign, (line.sign,)))
                    is_block = any(sign in over for other in block.signs for sign in virtual.LOOKED_FOR.get(other, (other,)))
                    found += 1
                    own += is_own
                    of_block += is_block
                    worth += len(set(over)) / turntable_row_signs(wheel)
                    print(f"| {code(block.word)} | {code(line.sign)} | {line.locus} | {code(''.join(word))} | {virtual.SAID[name]} {item.start:.0f}° až {item.end:.0f}° | {' '.join(code(sign) for sign in over) or '–'} | {'ano' if is_own else ''} | {'ano' if is_block else ''} |")
    print(f"\nPoložek kola ve slovech řádků: {found}. Znak řádku stojí nad položkou {own}krát, znak bloku {of_block}krát; kdyby na znaku nezáleželo, vyšel by znak řádku asi {czech(worth)}krát (podíl znaků řady, které nad položkou stojí, sečtený přes položky).")

    print("\n### Kolo zevnitř ven: znak vedle slova na čtvrtém nebo třetím prstenci, znak řady nad ním\n")
    print("| slovo | po částech | znaky | znak na vnitřním prstenci → znaky řady nad ním | co z toho je písmeno slova | co ze slova zbude |")
    print("|---|---|---|---|---|---|")
    for block in blocks:
        glyphs = match.glyphs(block.word)
        said, given = [], set()
        for sign in dict.fromkeys(block.signs):
            for name in INNER:
                for item in wheel.standing(name):
                    if item.text != sign:
                        continue

                    over = list(dict.fromkeys(row.text for row in wheel.standing(virtual.ROW) if virtual.on_one_ray(row, item)))
                    said.append(f"{code(sign)} ({name[-1]}., {item.middle:.0f}°) → {' '.join(code(row) for row in over) or '–'}")
                    given.update((sign, row) for row in over if row in glyphs)
        left = list(glyphs)
        for _, row in sorted(given):
            if row in left:
                left.remove(row)
        parts = "·".join("".join(part) or "–" for part in word_parts.split(glyphs))
        print(f"| {code(block.word)} | {code(parts)} | {' '.join(code(sign) for sign in block.signs)} | {'; '.join(said) or '–'} | {', '.join(f'{code(sign)} → {code(row)}' for sign, row in sorted(given)) or '–'} | {code(''.join(left)) if given else ''} |")

    print("\n### Pokus: dva znaky srovnané na řadě a čtvrtém prstenci, slova řádku písmeno po písmenu\n")
    for block in blocks:
        setting = least_turn(wheel, block.signs)
        if setting is None:
            continue

        on_row, on_ring, by, ray = setting
        set_wheel = wheel.copy()
        set_wheel.turn(RING_4, by)
        print(f"**{code(block.word)}**: {code(on_ring)} čtvrtého prstence pod {code(on_row)} řady na {ray:.0f}°, čtvrtý prstenec o {by:+.1f}°\n")
        for line in block.lines:
            if not line.locus:
                continue

            finger = ray
            read = []
            for word in line.bucket[:FIRST]:
                out = []
                for glyph in word:
                    step = next_place(set_wheel, glyph, finger)
                    if step is None:
                        out.append(glyph)
                        continue

                    finger, over = step
                    out.append(f"[{over}]")
                read.append("".join(out))
            print(f"- {line.locus}, znak {code(line.sign)}: {code(' '.join(''.join(word) for word in line.bucket[:FIRST]))} → {code(' '.join(read))}")
        print()


def blocks_of_leaf() -> list[Block]:
    rows = leaf.read_rows()
    written = leaf.read_lines()
    bucket: dict[str, list[Glyphs]] = {}
    for token in corpus.tokens():
        if token.page == "f66r" and token.kind == "P":
            bucket.setdefault(token.locus, []).extend(corpus.words_of(token, metrics.STACKS["bucket"]))

    line_of = {sign: line for sign, line in leaf.paired_off(rows) if sign is not None}
    blocks, place = [], 0
    for word, group in zip(rows["slovo"], match.groups_of_signs(rows)):
        lines = []
        for sign in group:
            line = line_of.get(place)
            place += 1
            if line is None:
                lines.append(Line(match.shown(sign), "", [], []))
                continue

            locus, words = written[line]
            lines.append(Line(match.shown(sign), locus, [match.glyphs(text) for text in words], bucket[locus.split(".")[-1]]))
        blocks.append(Block(word.text, [match.shown(sign) for sign in group], lines))
    return blocks


def items_as_words(wheel: virtual.Wheel) -> dict[Glyphs, list[tuple[str, virtual.Standing]]]:
    """
    The items of rings 1, 3 and 4 of two glyphs or more, and two or three single signs side by side on a
    ring read together, by their glyphs.
    """
    found: dict[Glyphs, list[tuple[str, virtual.Standing]]] = {}
    for name in TEXT_RINGS:
        ring = wheel.standing(name)
        for place, item in enumerate(ring):
            if len(match.glyphs(item.text)) > 1 and not item.text[0].isdigit():
                found.setdefault(match.glyphs(item.text), []).append((name, item))
            for size in range(2, SIDE_BY_SIDE + 1):
                run = [ring[(place + step) % len(ring)] for step in range(size)]
                if all(len(match.glyphs(other.text)) == 1 and not other.text[0].isdigit() for other in run):
                    together = virtual.Standing("".join(other.text for other in run), run[0].start, run[-1].end)
                    found.setdefault(match.glyphs(together.text), []).append((name, together))
    return found


def turntable_row_signs(wheel: virtual.Wheel) -> int:
    return len({sign.text for sign in wheel.standing(virtual.ROW)})


def least_turn(wheel: virtual.Wheel, signs: list[str]) -> tuple[str, str, float, float] | None:
    """
    For two signs, one in the row and the other on ring 4: which is which, the least turn of ring 4 that
    puts the second under the first, and the ray they then stand on.
    """
    if len(signs) != 2:
        return None

    tried = []
    for on_row, on_ring in itertools.permutations(signs):
        for row in wheel.standing(virtual.ROW):
            for item in wheel.standing(RING_4):
                if row.text in virtual.LOOKED_FOR.get(on_row, (on_row,)) and item.text == on_ring:
                    by = (row.middle - item.middle + 180) % 360 - 180
                    tried.append((abs(by), on_row, on_ring, by, row.middle))
    if not tried:
        return None

    _, on_row, on_ring, by, ray = min(tried)
    return on_row, on_ring, by, ray


def next_place(wheel: virtual.Wheel, glyph: str, finger: float) -> tuple[float, str] | None:
    """
    The nearest place clockwise from the finger where the glyph stands by itself on ring 4: the ray, and the
    sign of the row over it.
    """
    places = [item for item in wheel.standing(RING_4) if item.text == glyph]
    if not places:
        return None

    item = min(places, key=lambda found: (found.middle - finger) % 360)
    over = min(wheel.standing(virtual.ROW), key=lambda row: virtual.apart(row.middle, item.middle))
    return item.middle, over.text


def czech(number: float) -> str:
    return f"{number:.1f}".replace(".", ",")


@dataclass
class Block:
    word: str
    signs: list[str]
    lines: list[Line]


@dataclass
class Line:
    sign: str
    locus: str
    written: list[Glyphs]
    bucket: list[Glyphs]


if __name__ == "__main__":
    main()
