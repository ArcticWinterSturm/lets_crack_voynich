"""
Point (b) of the second count of procedure 4 (the address and the two discs): the inner disc (rings 3 and 4)
turned so that its start bar stands under the y of the group s y of ring 1, read ray by ray.

Question: with the bar under that y, which item of ring 3 and of ring 1 stands on the ray of every word of
f66r.50, f86v5.7 and f43r.7, and how many first lines of paragraphs of the book carry three and more items of
rings 1 and 3 in a row?
Measure: a station is an item of ring 3 from the bar clockwise (a group of marks is one station) with the
items of ring 1 over it (their ink overlaps its ink after the turn). A word is compared with an item four
ways: the same as written ("celé"); the same undressed ("svlečené": the letter of the paragraph off the first
word, the beginning of word_parts off, a run of e as one e, d before the last y off, f as p); the same glyphs
in another order ("přeházené"); and the distance in glyphs between the undressed forms.
The count over the book: a word carries an item when it is the same as a word of ring 1 or 3 as written, or
undressed. Lines are the lines of paragraphs of corpus.paragraph_tokens, words as written.
Null for the count: none here; the same count on the lines that are not first is printed next to it.
Nothing is merged except f as p inside "undressed".

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import telo
import corpus
import word_parts
import f57v_virtual_wheel as virtual
from burst_structure import edit_distance

BAR = 304.3
INNER = ("prstenec3", "prstenec4", virtual.CENTRE)
READ = ("f66r.50", "f86v5.7", "f43r.7")
OTHER_TURNS = (155.8, 157.1, 64.0, 107.8)
STATIONS = 14
RUN = 3
LETTERS = ("p", "f", "t", "k")


def main() -> None:
    wheel = telo.wheel()
    ring1 = wheel.standing("prstenec1")
    sign = [item for place, item in enumerate(ring1) if item.text == "y" and ring1[place - 1].text == "s"][0]
    by = (sign.middle - BAR) % 360
    print(f"značka y skupiny s y prvního prstence: {sign.start:.1f}° až {sign.end:.1f}°, střed {sign.middle:.1f}°")
    print(f"čára začátku vnitřního kotouče (hranice první kopie řady): {BAR}°; otočení o {by:.1f}°\n")
    singles = [(name, item) for name in wheel.rings for item in wheel.standing(name) if item.text == "y"]
    print(f"samostatné y na kole: {len(singles)}krát: " + ", ".join(f"{virtual.SAID[name]} {item.middle:.0f}°" for name, item in singles) + "\n")

    for turn in (by,) + OTHER_TURNS:
        print(f"## vnitřní kotouč o {turn:.1f}°: stanice třetího prstence od čáry a co je nad nimi v prvním")
        for number, (group, start, end, above) in enumerate(stations(wheel, turn)[:STATIONS], 1):
            print(f"{number:>3} {start:6.1f}° až {end:6.1f}°  3: {' '.join(group):<10} | 1: {' '.join(above) or '·'}")
        print()

    lines = telo.raw_lines(joined=True)
    items = word_items(wheel)
    for locus in READ:
        words = lines[locus][3]
        print(f"## {locus}: {' '.join(map(telo.text_of, words))}")
        print(f"    obloučky {' '.join(str(telo.arcs(word)) for word in words)}")
        placed = stations(wheel, by)
        for place, word in enumerate(words):
            said = compared(word, place == 0, items, wheel, by)
            group, start, end, above = placed[place] if place < len(placed) else ((), 0.0, 0.0, [])
            print(f"{place + 1:>3} {telo.text_of(word):<12} svlečené {telo.text_of(undressed(word, place == 0)) or '-':<8} | stanice {place + 1}: 3: {' '.join(group):<9} 1: {' '.join(above) or '·':<14} | {said}")
        print()

    counted(items)


def stations(wheel: virtual.Wheel, turn: float) -> list[tuple[tuple[str, ...], float, float, list[str]]]:
    """
    The items of ring 3 from the bar clockwise, a group of marks as one station, with where they stand after
    the turn and the items of ring 1 whose ink overlaps theirs.
    """
    ring3 = wheel.standing("prstenec3")
    ring1 = wheel.standing("prstenec1")
    grouped: list[list] = []
    for item in ring3:
        mark = is_mark(item.text)
        if mark and grouped and grouped[-1][0] and is_mark(grouped[-1][-1].text) and gap(grouped[-1][-1], item) < 4.0:
            grouped[-1].append(item)
        else:
            grouped.append([item])
    out = []
    for group in grouped:
        start, end = (group[0].start + turn) % 360, (group[-1].end + turn) % 360
        above = [item.shown for item in ring1 if overlap(start, end, item.start, item.end) > 0.3]
        out.append((tuple(item.shown for item in group), start, end, above))
    return out


def gap(before, after) -> float:
    return (after.start - before.end) % 360


def overlap(start: float, end: float, other_start: float, other_end: float) -> float:
    """
    The degrees two arcs share; arcs run clockwise from start to end.
    """
    length = (end - start) % 360
    shift = (other_start - start) % 360
    other_length = (other_end - other_start) % 360
    shared = max(0.0, min(length, shift + other_length) - shift) if shift <= length else 0.0
    wrapped = max(0.0, min(length, shift + other_length - 360)) if shift + other_length > 360 else 0.0
    return shared + wrapped


def is_mark(text: str) -> bool:
    return len(telo.glyphs(text)) == 1 or text in ("vs", "ar", "yf", "vo", "172", "170", "171", "169v")


def word_items(wheel: virtual.Wheel) -> list[tuple[str, int, telo.Word, float]]:
    """
    The words of rings 1 and 3: ring, place among the words of the ring from its start, glyphs, middle as drawn.
    """
    out = []
    for name in telo.RING_WORDS:
        place = 0
        for position, item in enumerate(wheel.standing(name)):
            if is_mark(item.text) and not (item.text == "ar" and name == "prstenec4"):
                continue
            place += 1
            out.append((name, place, telo.glyphs(item.text), item.middle))
    return out


def undressed(word: telo.Word, first: bool = False) -> telo.Word:
    """
    The word without its clothes as procedure 4 says them: the letter of the paragraph off the first word, the
    beginning off, a run of e as one e, d before the last y off, f as p.
    """
    if first and len(word) > 2 and word[0] in LETTERS:
        word = word[1:]
    start, middle, ending = word_parts.split(word)
    rest = list(middle + ending)
    out: list[str] = []
    for glyph in rest:
        if glyph == "e" and out and out[-1] == "e":
            continue
        out.append("p" if glyph == "f" else glyph)
    if len(out) >= 2 and out[-1] == "y" and out[-2] == "d":
        del out[-2]
    return tuple(out)


def compared(word: telo.Word, first: bool, items: list, wheel: virtual.Wheel, by: float) -> str:
    bare = undressed(word, first)
    found = []
    for name, place, item, middle in items:
        ray = (middle + by) % 360 if name == "prstenec3" else middle
        where = f"{name[-1]}:{telo.text_of(item)} ({place}. slovo, paprsek {ray:.0f}°)"
        if item == word:
            found.append((0, f"celé {where}"))
        elif bare and bare == undressed(item):
            found.append((1, f"svlečené {where}"))
        elif sorted(word[1:] if first and word[0] in LETTERS else word) == sorted(item):
            found.append((2, f"přeházené {where}"))
    if found:
        return "; ".join(text for _, text in sorted(found))
    nearest = sorted((edit_distance(bare, undressed(item)), name[-1], telo.text_of(item), place) for name, place, item, _ in items if undressed(item))[:2]
    return "nic celého; nejblíž svlečené " + ", ".join(f"{ring}:{text} ({place}. slovo, o {distance})" for distance, ring, text, place in nearest)


def counted(items: list) -> None:
    whole = {item for _, _, item, _ in items}
    bare = {undressed(item) for _, _, item, _ in items if len(undressed(item)) >= 2}
    paragraphs = corpus.paragraph_tokens()
    first_lines = [paragraph[0] for paragraph in paragraphs if paragraph[0]]
    other_lines = [line for paragraph in paragraphs for line in paragraph[1:] if line]
    print(f"## kolik řádků nese {RUN} a víc položek prstenců 1 a 3 za sebou")
    print(f"slov prstenců 1 a 3: {len(items)}, různých {len(whole)}; různých svlečených o dvou a víc glyfech {len(bare)}: {' '.join(sorted(map(telo.text_of, bare)))}")
    print(f"odstavců {len(paragraphs)}, prvních řádků {len(first_lines)}, ostatních řádků {len(other_lines)}\n")
    for name, test in (("celé", lambda word, first: word in whole), ("celé nebo svlečené", lambda word, first: word in whole or undressed(word, first) in bare)):
        for said, lines in (("první řádky odstavců", first_lines), ("ostatní řádky", other_lines)):
            runs = []
            carried = 0
            words = 0
            for line in lines:
                found = [test(telo.glyphs(token.written), place == 0 and said.startswith("první")) for place, token in enumerate(line)]
                carried += sum(found)
                words += len(found)
                longest = best_run(found)
                if longest[1] - longest[0] >= RUN:
                    runs.append((line[0].page, line[0].locus, " ".join(token.written for token in line[longest[0] : longest[1]])))
            print(f"{name}, {said}: {len(runs)} z {len(lines)} ({100 * len(runs) / len(lines):.1f} %); slov, která nesou položku, {carried} z {words} ({100 * carried / words:.1f} %)")
            for page, locus, text in runs[:40]:
                print(f"    {page}.{locus}: {text}")
        print()


def best_run(found: list[bool]) -> tuple[int, int]:
    best = (0, 0)
    start = None
    for place, value in enumerate(found + [False]):
        if value and start is None:
            start = place
        if not value and start is not None:
            if place - start > best[1] - best[0]:
                best = (start, place)
            start = None
    return best


if __name__ == "__main__":
    main()
