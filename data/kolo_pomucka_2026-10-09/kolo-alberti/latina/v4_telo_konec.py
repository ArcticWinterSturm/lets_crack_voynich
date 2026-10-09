"""
Variant 4, my own and wilful: "the body from the third ring, the end from the fourth".

Entry     as in variant 1: a syllable is a cell of the wheel, the consonant its place in the row (17 consonants in
          their order), the vowel its quarter (a 1, e 2, i 3, o and u 4); a bare vowel is spelled with h, a
          consonant without a vowel borrows one.
Body      under the cell stands a word of ring 3 (if only a mark stands there, the word of ring 1; if no word
          at all, the mark). Its ending is taken off; what is left is the body.
End       under the same cell ring 4 carries an item, as the ring stands just now. A single sign is the end
          itself; of a word of ring 4 its own ending is taken (teodar -> ar, otodal -> al, sheky -> y,
          oteeody -> dy). If nothing the book writes stands there, the word is written as it is drawn.
Disc      Alberti's second method: the line sign under the index o, and after every word the nearest item of
          ring 4 clockwise that is, or ends in, the last sign written.
Back      the reader knows the setting; the body tells him the word of ring 3 or 1 and so a run of cells, the
          end tells which cell of the run.

The pieces are all read from the drawn wheel; the cut between body and ending is that of scripts/word_parts.py,
with the endings od, os, s, m, d, o added for the words of the wheel that have none of the sixteen.

Nothing is measured against the manuscript.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import sys
import latlib
import word_parts
import f57v_virtual_wheel as virtual
from lines import GLYPHS

QUARTER = {"a": 0, "e": 1, "i": 2, "o": 3, "u": 3}
EXTRA = ("od", "os", "s", "m", "d", "o")
MARKS = ("vs", "ar", "yf", "vo")
LINE_SIGNS = ("y", "d", "s")


def main() -> None:
    home = latlib.new_wheel()
    static = latlib.table(home)

    print("## the bodies: every word of rings 3 and 1 cut into body and ending")
    for name in (latlib.THIRD, latlib.OUTER):
        seen = dict.fromkeys(item.text for item in home.standing(name) if is_word(item.text))
        print(f"  {name}: " + "  ".join(f"{text}={'+'.join(part or '-' for part in cut(text))}" for text in seen))
    print("  the endings of the words of ring 4: " + "  ".join(f"{text}->{end_of(text)}" for text in ("aiin", "ar", "dar", "teodar", "otodal", "sheky", "oteeody")))
    print()

    print("## aqua step by step, line sign y")
    told(home, static, ["aqua"], "y", loud=True)
    print()

    for sign in LINE_SIGNS:
        print(f"## a few words, line sign {sign}")
        told(home, static, latlib.WORDS.split(), sign)
        print()

    print("## the paragraph of the herbal, a new line (sign y, d, s in turn) every ten words")
    words = latlib.herbal_paragraph()
    right = unsure = plain = 0
    for number, at in enumerate(range(0, len(words), 10)):
        sign = LINE_SIGNS[number % len(LINE_SIGNS)]
        out, counts = told(home, static, words[at : at + 10], sign, quiet=True)
        print("  " + sign + " | " + " ".join(out))
        right, unsure, plain = right + counts[0], unsure + counts[1], plain + counts[2]
    print(f"  read back: {right} syllables alone and right, {unsure} among several ({right + unsure} syllables); {plain} of them were written as the word is drawn, with no end from ring 4")


def is_word(text: str) -> bool:
    return not any(sign.isdigit() for sign in text) and len(GLYPHS.findall(text)) > 1 and text not in MARKS


def cut(word: str) -> tuple[str, str]:
    """
    A word of the wheel as body and ending.
    """
    prefix, core, ending = word_parts.split(tuple(GLYPHS.findall(word)))
    if ending:
        return "".join(prefix + core), "".join(ending)

    for extra in EXTRA:
        if word.endswith(extra) and len(word) > len(extra):
            return word[: -len(extra)], extra
    return word, ""


def end_of(item: str) -> str:
    """
    The end an item of ring 4 gives: a single sign itself, of a word its ending.
    """
    return cut(item)[1] if is_word(item) or item == "ar" else item


def body_under(static: dict, quarter: int, place: int) -> tuple[str, str, str]:
    """
    The word under a cell that gives the body (ring 3, else ring 1, else the mark), its body and its ending.
    """
    cell = static[quarter + 1, place + 1]
    for name in (latlib.THIRD, latlib.OUTER):
        found = cell[name]
        if found and is_word(found.text):
            return (found.text,) + cut(found.text)
    for name in (latlib.THIRD, latlib.OUTER):
        found = cell[name]
        if found and latlib.writable(found.text):
            return found.text, found.text, ""
    return "", "", ""


def put_under_index(wheel: virtual.Wheel, sign: str) -> float | None:
    """
    Turns ring 4 so that the nearest item clockwise from the index that is, or ends in, a sign stands under
    the index; None if ring 4 has no such item.
    """
    index = wheel.standing(latlib.ROW)[0].middle
    inner = wheel.standing(latlib.INNER)
    places = [place for place, item in enumerate(inner) if GLYPHS.findall(item.text)[-1:] == [sign] or item.text == sign]
    if not places:
        return None

    chosen = min(places, key=lambda place: (inner[place].middle - index) % 360)
    by = (index - inner[chosen].middle + 180) % 360 - 180
    wheel.turn(latlib.INNER, by)
    return by


def written(wheel: virtual.Wheel, static: dict, quarter: int, place: int) -> tuple[str, str, str, bool]:
    """
    The word written for a cell: the word that gives the body, the body, the end, and whether the end is from
    ring 4.
    """
    word, body, own = body_under(static, quarter, place)
    under = latlib.served(wheel)[place + 17 * quarter]
    if under and latlib.writable(under.text) and end_of(under.text):
        return word, body, end_of(under.text), True
    return word, body, own, False


def told(home: virtual.Wheel, static: dict, words: list[str], line_sign: str, loud: bool = False, quiet: bool = False) -> tuple[list[str], tuple[int, int, int]]:
    wheel = home.copy()
    by = put_under_index(wheel, line_sign)
    if loud:
        print(f"  line sign {line_sign}: ring 4 turned by {by:+.1f} so that its nearest {line_sign} clockwise stands under the index o")
    out = []
    right = unsure = plain = 0
    for word in words:
        said, back = [], []
        for consonant, vowel, how in latlib.syllables(word):
            quarter, place = QUARTER[vowel], latlib.CONSONANTS.index(consonant)
            source, body, end, turned = written(wheel, static, quarter, place)
            text = body + end
            same = [
                latlib.CONSONANTS[other_place] + "aeio"[other_quarter]
                for other_quarter in range(4)
                for other_place in range(17)
                if "".join(written(wheel, static, other_quarter, other_place)[1:3]) == text
            ]
            mine = consonant + "aeio"[quarter]
            back.append(mine if same == [mine] else "(" + " ".join(same) + ")")
            right, unsure, plain = right + (same == [mine]), unsure + (same != [mine]), plain + (not turned)
            said.append(text)
            glyphs = GLYPHS.findall(text)
            moved = put_under_index(wheel, glyphs[-1]) if glyphs else None
            if loud:
                sign = static[quarter + 1, place + 1][latlib.ROW].shown
                print(f"    {consonant}{vowel} ({how}): place {place + 1} of the row (sign {sign}), quarter {quarter + 1}; the word under the cell is {source or 'none'}, body {body or '-'}; the end {'from ring 4' if turned else 'its own (nothing to write on ring 4 there)'}: {end or '-'}  ->  {text}")
                print(f"       then the nearest item ending in {glyphs[-1]} clockwise under the index" + (f" (ring 4 by {moved:+.1f})" if moved is not None else " (ring 4 has none: the wheel stays)"))
        out += said
        if not quiet and not loud:
            print(f"  {word:<8} {' '.join(c + v for c, v, _ in latlib.syllables(word)):<14} -> {' '.join(said):<34} read back: {' '.join(back)}")
    if not quiet:
        print("  as written: " + line_sign + " | " + " ".join(out))
    return out, (right, unsure, plain)


if __name__ == "__main__":
    sys.exit(main())
