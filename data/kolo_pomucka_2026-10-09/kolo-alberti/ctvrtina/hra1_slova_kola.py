"""
Play, nothing measured: does a word of rings 1, 3 and 4 of the wheel of f57v stand in the quarter that a
mark inside it would name? For every candidate mark (number of e, core class, bench, a or o in the ending,
q, the gallows, the first and the last glyph, the start and the ending of word_parts) the words are listed
by the value of the mark and the quarter they stand in, and the best single assignment value -> quarter is
counted: "fits k of n". The same for halves of the wheel (quarters 1+2 against 3+4, and 1+4 against 2+3).

A word stands in the quarter of the sign of the row nearest to its middle; a word that lies across a
boundary of quarters (its ink covers signs of two quarters) is listed with both and counted as fitting
either. Nothing is merged: k, t, p, f and ch, sh are kept apart.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import itertools
import kolo
import word_parts
import f57v_reading as reading
from lines import GLYPHS
from collections import defaultdict

GALLOWS = {"k": "k", "t": "t", "p": "p", "f": "f", "ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
RINGS = (kolo.OUTER, kolo.THIRD, kolo.INNER)


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def is_word(ring: str, text: str) -> bool:
    return len(glyphs(text)) > 1 and (ring, text) not in reading.RED and not text.rstrip("v").isdigit()


def marks(word: str) -> dict[str, str]:
    found = glyphs(word)
    start, core, ending = word_parts.split(found)
    gallows = [GALLOWS[glyph] for glyph in found if glyph in GALLOWS]
    bench = [glyph for glyph in found if glyph in ("ch", "sh")] + ["ch" for glyph in found if glyph in ("ckh", "cth", "cph", "cfh")]
    vowel = next((glyph for glyph in reversed(found[:-1]) if glyph in ("a", "o")), "-") if found[-1] in ("l", "r", "m", "n") else "-"
    return {
        "e_count": str(sum(glyph == "e" for glyph in found)),
        "core_class": ("G" if gallows else "-") + ("B" if bench else "-"),
        "bench": bench[0] if bench else "-",
        "a_or_o_before_last": vowel,
        "q": "q" if found[0] == "q" else "-",
        "gallows": gallows[0] if gallows else "-",
        "loops": {"k": "1", "f": "1", "t": "2", "p": "2"}[gallows[0]] if gallows else "-",
        "legs": {"k": "2", "t": "2", "f": "1", "p": "1"}[gallows[0]] if gallows else "-",
        "first": found[0],
        "last": found[-1],
        "start": "".join(start) or "-",
        "ending": "".join(ending) or "-",
    }


def standing_words(wheel) -> list[tuple[str, str, tuple[int, ...]]]:
    out = []
    for ring in RINGS:
        for shown, middle, above in kolo.over(wheel, ring):
            shown = shown.rstrip("?")
            if not is_word(ring, shown):
                continue
            quarters = tuple(dict.fromkeys(cell.quarter for cell in above)) or (kolo.quarter_of(wheel, middle),)
            out.append((ring, shown, quarters))
    return out


def best(table: dict[str, list[tuple[int, ...]]], groups: tuple[tuple[int, ...], ...]) -> tuple[int, int, dict[str, int]]:
    """
    The best assignment of the values of a mark to the groups of quarters (each value one group, two values
    may not share a group unless there are more values than groups): how many words stand where assigned.
    """
    values = sorted(table, key=lambda value: -len(table[value]))
    total = sum(len(found) for found in table.values())
    top = (-1, {})
    slots = range(len(groups))
    for chosen in itertools.product(slots, repeat=len(values)):
        if len(values) <= len(groups) and len(set(chosen)) < len(values):
            continue

        hits = sum(sum(1 for quarters in table[value] if set(quarters) & set(groups[slot])) for value, slot in zip(values, chosen))
        if hits > top[0]:
            top = (hits, dict(zip(values, chosen)))
    return top[0], total, top[1]


def main() -> None:
    wheel = kolo.build()
    words = standing_words(wheel)
    print(f"words of rings 1, 3 and 4: {len(words)}")
    for ring in RINGS:
        print(f"  {ring}: " + " ".join(f"{text}[{'/'.join(map(str, quarters))}]" for name, text, quarters in words if name == ring))
    print()

    names = list(marks("okeeod"))
    for name in names:
        print(f"## {name}")
        table: dict[str, list[tuple[int, ...]]] = defaultdict(list)
        listed: dict[str, list[str]] = defaultdict(list)
        for ring, text, quarters in words:
            value = marks(text)[name]
            table[value].append(quarters)
            listed[value].append(f"{text}({ring[-1]}:Q{'/'.join(map(str, quarters))})")
        for value in sorted(listed, key=lambda value: -len(listed[value])):
            counts = [sum(1 for quarters in table[value] if quarter in quarters) for quarter in (1, 2, 3, 4)]
            print(f"  {value:<5} Q1..Q4 {counts}  " + " ".join(listed[value]))

        if len(table) <= 6:
            for said, groups in (("quarters", ((1,), (2,), (3,), (4,))), ("halves 12|34", ((1, 2), (3, 4))), ("halves 41|23", ((4, 1), (2, 3)))):
                hits, total, how = best(dict(table), groups)
                print(f"  best by {said}: fits {hits} of {total}  " + ", ".join(f"{value}->{'+'.join(map(str, groups[slot]))}" for value, slot in how.items()))

        marked = {value: found for value, found in table.items() if value != "-"}
        if marked and len(marked) < len(table) and len(marked) <= 6:
            for said, groups in (("quarters", ((1,), (2,), (3,), (4,))), ("halves 12|34", ((1, 2), (3, 4))), ("halves 41|23", ((4, 1), (2, 3)))):
                hits, total, how = best(marked, groups)
                print(f"  only words that carry it, by {said}: fits {hits} of {total}  " + ", ".join(f"{value}->{'+'.join(map(str, groups[slot]))}" for value, slot in how.items()))
        print()


if __name__ == "__main__":
    main()
