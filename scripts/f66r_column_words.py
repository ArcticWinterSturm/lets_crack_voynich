"""
What are the fifteen words of the column of f66r made of, once each lies on its item of ring 4 of the wheel?
(theories 4 and 5 of remotefox_analyza_spojeni_dokumentu.md)

The column of words lies on fifteen items of ring 4 read anticlockwise (f66r_wheel_match.py, FAKTA I70): eight
words start or end with their item. Here the seven that do not are looked at, and where on the wheel the
fifteen items stand.

Letters   An item of ring 4 is a letter of the edge of a word when words of the book start or end with it:
          the share of the words of the book (every locus but those of f57v and f66r, glyph by glyph) that
          start with it, and that end with it; a letter is an item that EDGE of the words of the book or more start or
          end with. Counted: how many of the places with a letter have a word that carries it at an
          edge, and where the words with the beginning qo stand. Null for the qo words: the fifteen words
          dealt anew among the fifteen places (exact, from the counts).
Shape     The words of the column as a consonant, a or o, r or l, and a consonant; which slot the item of
          ring 4 fills and which the first sign standing beside the word on the leaf.
Parts     Every word as a beginning, a core and an ending (word_parts.parts).
Where     Every item with the quarter of the row it stands in (the bounds of f57v_quarters) and the
          inscription of the centre it stands at (the inscriptions written along the circle, by the angles
          of their ink in theory_page_figures.CENTRE_INK).

The wheel is read as RemoteFox reads it (f57v_reading.py), the column as data/f66r_sloupce.tsv has it.
Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_column_words.py > f66r_column_words_run.txt
"""

from __future__ import annotations

import math
import word_parts
import f57v_quarters
import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
import theory_page_figures as figures
from collections import Counter
from f57v_reading import joined
from f57v_words import lines_elsewhere
from theory_page_figures import code

RING = "prstenec4"
FIRST = 16
EDGE = 0.0005
BEGINNING = ("q", "o")
VOWELS = ("a", "o")
LIQUIDS = ("r", "l")


def main() -> None:
    items = joined(wheel.ring_items())
    rows = leaf.read_rows()
    beside = match.groups_of_signs(rows)
    written = [row.text for row in rows["slovo"]]
    words = [match.glyphs(text) for text in written]
    places = [items[RING][(FIRST - place) % len(items[RING])] for place in range(len(words))]
    pieces = [match.token(item[0]) for item in places]

    lines, _ = lines_elsewhere()
    book = [match.glyphs(word) for line in lines if line.page != "f66r" for word in line.words]
    starts = Counter(word[0] for word in book if word)
    ends = Counter(word[-1] for word in book if word)

    print("### Slova sloupce, jejich části a položka čtvrtého prstence\n")
    print("| slovo | začátek, jádro, koncovka | položka | slov knihy jí začíná | slov knihy jí končí | slova knihy jí začínají nebo končí | jak slovo sedí | znaky vedle slova |")
    print("|---|---|---|---|---|---|---|---|")
    letters = []
    fitting = []
    for text, word, item, piece, signs in zip(written, words, places, pieces, beside):
        first = starts[piece[0]] / len(book) if len(piece) == 1 else sum(1 for other in book if other[: len(piece)] == piece) / len(book)
        last = ends[piece[0]] / len(book) if len(piece) == 1 else sum(1 for other in book if other[-len(piece) :] == piece) / len(book)
        letter = max(first, last) >= EDGE
        how = "začíná" if word[: len(piece)] == piece else "končí" if word[-len(piece) :] == piece else "obsahuje" if match.held(piece, word) else "–"
        letters.append(letter)
        fitting.append(how in ("začíná", "končí"))
        print(f"| {code(text)} | {' + '.join(word_parts.parts(word))} | {code(item[0])} | {czech(first * 100, 1)} % | {czech(last * 100, 1)} % | {'ano' if letter else 'ne'} | {how} | {' '.join(code(sign) for sign in signs)} |")
    print()

    with_letter = sum(letters)
    print(f"Míst, kde je položka znak z kraje slov knihy, je {with_letter} z {len(words)}; slovo ji nese na kraji u {sum(1 for letter, fits in zip(letters, fitting) if letter and fits)} z nich. Na zbylých {len(words) - with_letter} místech (položkou slova knihy nezačínají ani nekončí) sedí {sum(1 for letter, fits in zip(letters, fitting) if not letter and fits)}.\n")

    prefixed = [word[:2] == BEGINNING for word in words]
    apart = sum(1 for letter, has in zip(letters, prefixed) if has and not letter)
    print(f"Slov na `qo-` je {sum(prefixed)}; na těch {len(words) - with_letter} místech jich stojí {apart}. Při novém rozdání slov mezi místa tolik nebo víc v {czech(tail(len(words), len(words) - with_letter, sum(prefixed), apart) * 100, 1)} %.\n")

    print("### Šablona souhláska, `a` nebo `o`, `r` nebo `l`, souhláska\n")
    print("| slovo | 1. souhláska | samohláska | `r` nebo `l` | 2. souhláska | položka 4. prstence je | první znak vedle slova je |")
    print("|---|---|---|---|---|---|---|")
    shaped = 0
    for text, word, piece, signs in zip(written, words, pieces, beside):
        if len(word) == 4 and word[1] in VOWELS and word[2] in LIQUIDS:
            shaped += 1
            slots = ("1. souhláska", "samohláska", "`r` nebo `l`", "2. souhláska")
            of_item = [slot for slot, glyph in zip(slots, word) if (glyph,) == piece] or ["–"]
            of_sign = [slot for slot, glyph in zip(slots, word) if glyph == signs[0]] or ["–"]
            print(f"| {code(text)} | {code(word[0])} | {code(word[1])} | {code(word[2])} | {code(word[3])} | {', '.join(of_item)} | {', '.join(of_sign)} |")
    print(f"\nŠablonu má {shaped} slov z {len(words)}. V knize ji má {czech(sum(1 for word in book if len(word) == 4 and word[1] in VOWELS and word[2] in LIQUIDS) / len(book) * 100, 1)} % slov.\n")

    bounds = [(end + ((start - end) % 360) / 2) % 360 for end, start in f57v_quarters.gaps_between_repetitions(items["prstenec2"])]
    along = [(text, ink[0][0], ink[-1][0]) for text, ink, written, _ in figures.CENTRE_INK if written == "in"]
    print("### Kde na kole těch patnáct položek stojí\n")
    print("| slovo | položka | od | do | čtvrtina řady | u nápisu středu |")
    print("|---|---|---|---|---|---|")
    for text, item in zip(written, places):
        middle = match.middle(item)
        quarter = f57v_quarters.quarter_at(middle, bounds) + 1
        at = [name for name, start, end in along if (middle - start) % 360 <= (end - start) % 360]
        print(f"| {code(text)} | {code(item[0])} | {czech(item[1], 1)}° | {czech(item[2], 1)}° | {quarter}. | {', '.join(code(name) for name in at) or '–'} |")
    print()
    print("Hranice čtvrtin: " + ", ".join(czech(bound, 1) + "°" for bound in bounds) + ". Nápisy středu psané po kruhu: " + ", ".join(f"{code(name)} {czech(start, 0)}° až {czech(end, 0)}°" for name, start, end in along) + ".\n")
    ring = items[RING]
    before = [ring[(FIRST + step) % len(ring)] for step in (1, 2)]
    after = [ring[(FIRST - len(words) - step) % len(ring)] for step in (0, 1)]
    print(f"Položky čtvrtého prstence hned za úsekem po směru hodin: {', '.join(code(item[0]) + ' ' + czech(match.middle(item), 0) + '°' for item in before)}; hned před ním: {', '.join(code(item[0]) + ' ' + czech(match.middle(item), 0) + '°' for item in after)}.")


def tail(everything: int, marked: int, drawn: int, seen: int) -> float:
    """
    The chance that of `drawn` things dealt among `everything` places at least `seen` land on the `marked`
    places.
    """
    return sum(math.comb(marked, count) * math.comb(everything - marked, drawn - count) for count in range(seen, min(marked, drawn) + 1)) / math.comb(everything, drawn)


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
