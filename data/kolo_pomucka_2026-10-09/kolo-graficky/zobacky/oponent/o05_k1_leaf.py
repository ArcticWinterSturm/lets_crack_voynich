"""
Opponent, K1 on T1: "every word of the column of f66r with a sign beside it that the book does not write
carries the piece that stands at that sign on the wheel". The finder's six reasons written as rules that a
script can apply to any word and any sign, then the signs dealt again among the words.

Pool of a sign: every item of rings 1, 3 and 4 that stands on the ray of that sign of the row in any of the
four quarters (covers the middle of the sign or has its middle within REACH degrees of it).
Rules (a word fits a sign when):
  whole   the word is an item of the pool                                         (saiin over 172)
  run     the word and an item of the pool share a run of two glyphs as written   (dary: ar under 169)
  class   the same after a and o are read as one sign and r and l as one          (ol of the list for ar)
  two     the word has two different single-sign items of the pool in it          (ykaly: k and l under c)
"""

from __future__ import annotations

import random
import opp
import f66r_figure as leaf
import f66r_wheel_match as match

REACH = 3.0
SIGNS = {"x": ("x",), "169": ("169v",), "c": ("c",), "172": ("172",), "195": ("172",)}
FOLD = {"a": "V", "o": "V", "r": "L", "l": "L"}
DEALS = 2000


def pool(wheel, sign: str) -> list[str]:
    found: list[str] = []
    for place in wheel.standing(opp.ROW):
        if place.text not in SIGNS[sign]:
            continue
        for name in ("prstenec1", "prstenec3", "prstenec4"):
            for item in wheel.standing(name):
                if item.covers(place.middle) or opp.apart(item.middle, place.middle) <= REACH:
                    found.append(item.text)
    return found


def runs(glyphs: tuple[str, ...]) -> set[tuple[str, ...]]:
    return {glyphs[start : start + 2] for start in range(len(glyphs) - 1)}


def folded(glyphs: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(FOLD.get(glyph, glyph) for glyph in glyphs)


def fits(word: str, items: list[str]) -> dict[str, bool]:
    glyphs = match.glyphs(word)
    words = [match.glyphs(item) for item in items if not item.isdigit()]
    singles = {item[0] for item in words if len(item) == 1}
    return {
        "whole": glyphs in words,
        "run": any(runs(glyphs) & runs(item) for item in words),
        "class": any(runs(folded(glyphs)) & runs(folded(item)) for item in words),
        "two": len(singles & set(glyphs)) >= 2,
    }


def main() -> None:
    wheel = opp.wheel()
    rows = leaf.read_rows()
    words = [row.text for row in rows["slovo"]]
    groups = match.groups_of_signs(rows)
    pools = {sign: pool(wheel, sign) for sign in SIGNS}
    for sign in ("x", "169", "c", "172"):
        print(f"pool of {sign}: {' '.join(pools[sign])}")

    print("\n== every word of the column against every one of the four signs (W whole, R run, C class, T two)")
    table = {}
    for word in words:
        cells = []
        for sign in ("x", "169", "c", "172"):
            found = fits(word, pools[sign])
            table[word, sign] = found
            cells.append(f"{sign}:" + "".join(letter if found[rule] else "." for letter, rule in zip("WRCT", ("whole", "run", "class", "two"))))
        print(f"   {word:<7} {' '.join(groups[words.index(word)]):<10} | " + "  ".join(cells))
    for rule in ("whole", "run", "class", "two", "any"):
        share = [sum(1 for word in words if (any(table[word, sign].values()) if rule == "any" else table[word, sign][rule])) for sign in ("x", "169", "c", "172")]
        print(f"   words of 15 that fit by {rule:<5}: x {share[0]}, 169 {share[1]}, c {share[2]}, 172 {share[3]}")

    def score(dealt: list[list[str]]) -> dict[str, int]:
        out = {"whole": 0, "run": 0, "class": 0, "two": 0, "any": 0, "with a sign": 0}
        for word, group in zip(words, dealt):
            special = [sign for sign in group if sign in SIGNS]
            if not special:
                continue
            out["with a sign"] += 1
            found = [fits(word, pools[sign]) for sign in special]
            for rule in ("whole", "run", "class", "two"):
                out[rule] += any(one[rule] for one in found)
            out["any"] += any(any(one.values()) for one in found)
        return out

    real = score(groups)
    print("\n== as the leaf stands:", real)
    rng = random.Random(66)
    dealt_scores = []
    for _ in range(DEALS):
        dealt = list(groups)
        rng.shuffle(dealt)
        dealt_scores.append(score(dealt))
    for rule in ("whole", "run", "class", "two", "any"):
        found = sorted(one[rule] for one in dealt_scores)
        print(f"   {rule:<5} real {real[rule]} of {real['with a sign']}; groups of signs dealt again among the words: median {found[len(found) // 2]}, 5th to 95th percentile {found[len(found) // 20]} to {found[-len(found) // 20]}, as many or more {sum(1 for one in found if one >= real[rule])} of {DEALS}")


if __name__ == "__main__":
    main()
