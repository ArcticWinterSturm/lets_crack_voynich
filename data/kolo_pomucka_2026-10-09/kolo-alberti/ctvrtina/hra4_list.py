"""
Play, nothing measured: the fifteen words of the column of f66r, the signs beside them taken as places of
the row of f57v, and the quarter in which pieces of the word stand under those places.

For every word and every sign beside it that is a sign of the row (169 is 169v, 195 is read 172, f and p
are the ninth place) the four cells of the sign are read on rings 1, 3 and 4 (ink overlapping or middles
within 3 degrees). A piece is a whole item of the wheel that is a run of glyphs of the word: "strong" when
it has two glyphs or more, or when two single signs standing one after another in the cell are a run of the
word; "weak" a single sign. The word itself standing there whole is marked WHOLE.

Then, for every candidate mark of the word (number of e, core class, bench, a or o, q, gallows, first glyph)
the quarters where the strong pieces stand are listed by the value of the mark: a mark of the quarter would
give every value one quarter.

The second part reads the other way (from inside out): the sign beside the word is found as a single sign on
rings 1, 3 and 4, and the sign of the row over it is read; fits are the first and the last glyph of the word.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import kolo
import hra1_slova_kola as marks_of
import hra2_kroky_e as steps
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from collections import defaultdict

LEAF = (
    ("rary", "y o"), ("sals", "s sh"), ("qor", "y d o"), ("dary", "f 169"), ("ykeol", "x air d"), ("saly", "sh y"), ("salf", "f f"), ("fary", "y o"),
    ("qotesy", "d s f"), ("ykaly", "c 172"), ("doly", "x t"), ("saiin", "o 172 l"), ("qokal", "r t"), ("qolsa", "o x p"), ("raral", "d"),
)
IN_ROW = {"169": ("169v",), "f": ("f", "p"), "p": ("f", "p")}
RINGS = (kolo.OUTER, kolo.THIRD, kolo.INNER)


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def is_run(word: tuple[str, ...], piece: tuple[str, ...]) -> bool:
    return any(word[start : start + len(piece)] == piece for start in range(len(word) - len(piece) + 1))


def pieces(wheel, word: str, sign: str) -> dict[int, list[tuple[int, str]]]:
    """
    By quarter: the pieces of the word under the sign, as (number of glyphs, what and where).
    """
    found = glyphs(word)
    out: dict[int, list[tuple[int, str]]] = defaultdict(list)
    for cell in kolo.cells(wheel):
        if cell.text.rstrip("?") not in IN_ROW.get(sign, (sign,)):
            continue

        for ring in RINGS:
            here = steps.touching(wheel, cell, ring)
            for first, item in enumerate(here):
                read = glyphs(item.text)
                names = [item.shown]
                if item.text == word:
                    out[cell.quarter].append((99, f"WHOLE {word} (ring {ring[-1]})"))
                    continue

                if not is_run(found, read):
                    continue

                for later in here[first + 1 :]:
                    more = glyphs(later.text)
                    if len(read) == len(names) and len(more) == 1 and is_run(found, read + more):
                        read, names = read + more, names + [later.shown]
                    else:
                        break
                out[cell.quarter].append((len(read), f"{' '.join(names)} (ring {ring[-1]})"))
    return out


def over_single(wheel, sign: str) -> list[tuple[str, int, str]]:
    """
    Every place where the sign stands alone on rings 1, 3 and 4: the sign of the row over it, the quarter,
    the ring.
    """
    row = kolo.cells(wheel)
    out = []
    for ring in RINGS:
        for item in wheel.standing(ring):
            if item.text != sign:
                continue

            nearest = min(row, key=lambda cell: virtual.apart(cell.middle, item.middle))
            if virtual.apart(nearest.middle, item.middle) <= 3.5:
                out.append((nearest.text.rstrip("?").rstrip("v") if nearest.text != "v" else "v", nearest.quarter, ring[-1]))
    return out


def main() -> None:
    wheel = kolo.build()
    strong_at: dict[str, set[int]] = {}
    print("## signs beside the word as places of the row: pieces of the word under them, by quarter")
    for word, beside in LEAF:
        print(f"{word} ({beside})")
        quarters: set[int] = set()
        for sign in dict.fromkeys(beside.split()):
            sign = "172" if sign == "195" else sign
            got = pieces(wheel, word, sign)
            if not any(cell.text.rstrip("?") in IN_ROW.get(sign, (sign,)) for cell in kolo.cells(wheel)):
                print(f"   {sign}: not a sign of the row")
                continue

            line = []
            for quarter in (1, 2, 3, 4):
                best = sorted(got.get(quarter, []), reverse=True)
                if best:
                    line.append(f"Q{quarter}: " + ", ".join(("STRONG " if size >= 2 else "weak ") + what for size, what in best))
                    if best[0][0] >= 2:
                        quarters.add(quarter)
            print(f"   {sign}: " + (" | ".join(line) or "nothing"))
        strong_at[word] = quarters
    print()

    with_strong = {word: quarters for word, quarters in strong_at.items() if quarters}
    print(f"words with a strong piece under a sign beside them: {len(with_strong)} of {len(LEAF)}: " + ", ".join(f"{word} Q{'+'.join(map(str, sorted(quarters)))}" for word, quarters in with_strong.items()))
    print()
    print("## would a mark of the word name the quarter of its strong pieces?")
    for name in ("e_count", "core_class", "bench", "a_or_o_before_last", "q", "gallows", "first", "last"):
        by_value: dict[str, list[str]] = defaultdict(list)
        for word, quarters in with_strong.items():
            by_value[marks_of.marks(word)[name]].append(f"{word}:Q{'+'.join(map(str, sorted(quarters)))}")
        print(f"  {name:<20} " + " | ".join(f"{value}: {' '.join(found)}" for value, found in by_value.items()))
    print()

    print("## from inside out: the sign beside the word found alone on rings 1, 3, 4, the sign of the row over it")
    hits = 0
    for word, beside in LEAF:
        found = glyphs(word)
        told = []
        ends = set()
        for sign in dict.fromkeys(beside.split()):
            sign = "172" if sign == "195" else sign
            over = over_single(wheel, sign)
            told.append(f"{sign} -> " + (", ".join(f"{row}(Q{quarter},r{ring})" for row, quarter, ring in over) or "stands nowhere alone"))
            for row, _, _ in over:
                if row == found[0]:
                    ends.add("first")
                if row == found[-1]:
                    ends.add("last")
        hits += ends == {"first", "last"}
        print(f"{word:<7} {' ; '.join(told)}   => {', '.join(sorted(ends)) or '-'}")
    print(f"\nwords whose first and last glyph both come out: {hits} of {len(LEAF)}")


if __name__ == "__main__":
    main()
