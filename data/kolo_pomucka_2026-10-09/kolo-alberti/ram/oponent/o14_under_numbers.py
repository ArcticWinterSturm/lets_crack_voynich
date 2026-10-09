"""
The candidate K2 (the edges of the words of the column of f66r are the letters of ring 4 under the numbered
signs of the row) counted under every reading of the disputed single signs and under two meanings of
"under", with two controls each time:

  places   the four numbered places of the row against every other choice of four of its seventeen places
           (the wheel as drawn, nothing dealt)
  deals    the 35 items of ring 4 dealt anew among their 35 places, the doubted sign dealt with the rest

Readings: the doubted sign of ring 4 (under the 170 of the second quarter) read r or left out; the five
hooks of ring 4 (the transliteration reads two r and three [s:r]) as transliterated, all s, or all r.
"Under": strictly (the middle of the sign of the row lies inside the ink of the item) or loosely (also
when the middles are within three degrees; so the task takes it when it says that the y of ring 4 stands
under the y of the row).

Counted: how many of the 11 words of the column that do not begin with q begin with a single sign that
stands under one of the four places, and how many of the 15 words are whole from one place (every glyph
but a, o and a final y is among the glyphs under that place, at least two such glyphs).

Nothing is merged. Nothing here is a test: it says "the real wheel k, others usually so many".

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import olib
import random
from itertools import combinations
from collections import Counter

DEALS = 400
SEED = 20261009
FREE = {"a", "o"}
NUMBERED = (9, 12, 13, 16)
REACH = 3.0
READINGS = {
    "r? is r, hooks as transliterated": {"doubted": "r", "hooks": None},
    "r? is r, hooks all s": {"doubted": "r", "hooks": "s"},
    "r? is r, hooks all r": {"doubted": "r", "hooks": "r"},
    "r? left out, hooks as transliterated": {"doubted": None, "hooks": None},
    "r? left out, hooks all s": {"doubted": None, "hooks": "s"},
    "r? left out, hooks all r": {"doubted": None, "hooks": "r"},
}
Sign = tuple[str, float, float]


def main() -> None:
    wheel = olib.new_wheel()
    row = [item.middle for item in wheel.standing(olib.ROW)]
    inner = [(item.shown, item.start, item.end) for item in wheel.standing(olib.INNER)]
    words = [word for word, _ in olib.T1]
    plain = [word for word in words if not word.startswith("q")]

    for reach in (0.0, REACH):
        print(f"== under: {'strictly' if not reach else f'within {reach:.0f} degrees'} ==")
        for said, reading in READINGS.items():
            rng = random.Random(SEED)
            first, made = counted(inner, row, plain, words, NUMBERED, reach, reading)
            firsts, wholes = Counter(), Counter()
            for places in combinations(range(17), 4):
                one, other = counted(inner, row, plain, words, places, reach, reading)
                firsts[len(one)] += 1
                wholes[len(other)] += 1
            dealt_firsts, dealt_wholes = Counter(), Counter()
            for _ in range(DEALS):
                one, other = counted(dealt_anew(inner, rng), row, plain, words, NUMBERED, reach, reading)
                dealt_firsts[len(one)] += 1
                dealt_wholes[len(other)] += 1
            print(said)
            print(f"  first glyph: {len(first)} of {len(plain)} (missing {' '.join(word for word in plain if word not in first) or '-'}); four other places: usually {usual(firsts)}, so many or more in {tail(firsts, len(first))} of {sum(firsts.values())}; ring 4 dealt anew: usually {usual(dealt_firsts)}, so many or more in {tail(dealt_firsts, len(first))} of {DEALS}")
            print(f"  whole words: {len(made)} of {len(words)} ({' '.join(made) or '-'}); four other places: usually {usual(wholes)}, so many or more in {tail(wholes, len(made))} of {sum(wholes.values())}; ring 4 dealt anew: usually {usual(dealt_wholes)}, so many or more in {tail(dealt_wholes, len(made))} of {DEALS}")
        print()


def counted(inner: list[Sign], row: list[float], plain: list[str], words: list[str], places, reach: float, reading: dict[str, str | None]) -> tuple[list[str], list[str]]:
    """
    The words that begin with a single sign standing under one of the places, and the words whole from one
    of the places.
    """
    single = set().union(*(letters_under(inner, row, place, reach, with_ar=False, **reading) for place in places))
    sets = [letters_under(inner, row, place, reach, with_ar=True, **reading) for place in places]
    first = [word for word in plain if olib.glyphs(word)[0] in single]
    made = [word for word in words if any(whole(word, letters) for letters in sets)]
    return first, made


def letters_under(inner: list[Sign], row: list[float], place: int, reach: float, with_ar: bool, doubted: str | None, hooks: str | None) -> set[str]:
    found: set[str] = set()
    for quarter in range(4):
        angle = row[place + 17 * quarter]
        for text, start, end in inner:
            if not stands_under(start, end, angle, reach):
                continue

            if text == "ar":
                found.update(("a", "r") if with_ar else ())
            elif text.endswith("?"):
                found.update((doubted,) if doubted else ())
            elif len(olib.glyphs(text)) == 1:
                found.add(hooks if hooks and text in ("r", "s") else text)
    return found


def stands_under(start: float, end: float, angle: float, reach: float) -> bool:
    wide = (end - start) % 360
    middle = (start + wide / 2) % 360
    return (angle - start) % 360 <= wide or abs((middle - angle + 180) % 360 - 180) <= reach and reach > 0


def whole(word: str, letters: set[str]) -> bool:
    glyphs = olib.glyphs(word)
    if glyphs[-1] == "y":
        glyphs = glyphs[:-1]
    rest = [glyph for glyph in glyphs if glyph not in FREE]
    return len(rest) >= 2 and all(glyph in letters for glyph in rest)


def dealt_anew(inner: list[Sign], rng: random.Random) -> list[Sign]:
    texts = [text for text, _, _ in inner]
    rng.shuffle(texts)
    return [(text, start, end) for text, (_, start, end) in zip(texts, inner)]


def usual(counts: Counter) -> str:
    """
    The middle half of the counts, as "a to b".
    """
    spread = sorted(counts.elements())
    low, high = spread[len(spread) // 4], spread[3 * len(spread) // 4]
    return str(low) if low == high else f"{low} to {high}"


def tail(counts: Counter, real: int) -> int:
    return sum(times for count, times in counts.items() if count >= real)


if __name__ == "__main__":
    main()
