"""
Opponent's harder look at candidate K1 (words of the column of f66r as runs of neighbours of ring 4).

Orders    Three ways of putting ring 4 in another order, each keeping more of what the ring looks like:
          every item anywhere; the four long words (teodar, otodal, sheky, oteeody) left where they are;
          only the items a column word can use (single letters and aiin, ar, dar) dealt among their own
          places, the rest (v, m, c, 170, 171 and the words) left where they are.
Others    The seeker's rule on other words: the words of rings 1 and 3 of the wheel and the words of the
          text of f66r that are made of the same stock. Are they tight on the ring as drawn more often
          than on the ring in another order? If they are, a tight window is a property of the ring, not
          of the column.
Spots     Which runs of the ring carry the nine tight words, and how many different words of the shape of
          the column (consonant, a, l or r, consonant; consonants of the ring) the same rule would let a
          scribe make from the ring: the price of "the word can be made here".

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import oplib
import random
import k1_okna
from itertools import combinations

ORDERS = 300
SEED = 9102026
LONG_WORDS = {"teodar", "otodal", "sheky", "oteeody"}
USABLE = {"l", "r", "d", "f", "s", "y", "k", "x", "o", "t", "aiin", "ar", "dar"}
STOCK = set("oldrmfsyktxaq") | {"aiin", "dar", "ar"}
CONSONANTS = ("r", "s", "d", "f", "y", "l", "k", "t", "x", "o")


def main() -> None:
    wheel = oplib.build_wheel()
    drawn = [item.text for item in wheel.standing(oplib.INNER)]
    column = list(oplib.F66R_BESIDE)
    rng = random.Random(SEED)

    print("== the column on ring 4 in another order ==")
    real = tight(drawn, column)
    print(f"  as drawn: tight {len(real)} of {len(column)}")
    for name, fixed in (("every item anywhere", set()), ("long words stay", LONG_WORDS), ("only usable items move", set(drawn) - USABLE)):
        counts = sorted(len(tight(reordered(drawn, fixed, rng), column)) for _ in range(ORDERS))
        print(f"  {name:<24} {ORDERS} orders: from {counts[0]} to {counts[-1]}, middle {counts[len(counts) // 2]}; {len(real)} or more {sum(count >= len(real) for count in counts)} times")

    print("\n== the same rule on other words, ring as drawn against the ring with only usable items moved ==")
    wheel_words = sorted({item.text for name in (oplib.OUTER, oplib.THIRD) for item in wheel.standing(name) if made_of_stock(item.text)})
    text_words = sorted({piece for line in oplib.f66r() for piece in line.pieces if made_of_stock(piece)})
    for name, words in (("column of f66r", column), ("words of rings 1 and 3", wheel_words), ("words of the text of f66r", text_words)):
        for size in (2, 3, 4):
            sized = [word for word in words if len(set(k1_okna.pieces(word, k1_okna.WHOLE))) == size]
            if not sized:
                continue

            here = tight(drawn, sized)
            counts = sorted(len(tight(reordered(drawn, set(drawn) - USABLE, rng), sized)) for _ in range(ORDERS))
            print(f"  {name:<26} {size} pieces: tight {len(here):>2} of {len(sized):>2}; other order from {counts[0]} to {counts[-1]}, middle {counts[len(counts) // 2]}; as many or more {sum(count >= len(here) for count in counts)} of {ORDERS}")
            print(f"  {'':<26} tight: {' '.join(here) or '-'}")

    print("\n== what the rule would let a scribe make: consonant + a + (l | r as ar) + consonant ==")
    made = {}
    for first, last in combinations(CONSONANTS, 2):
        for middle in ("l", "ar"):
            wanted = {first, middle, last}
            if len(wanted) < 3:
                continue

            _, length = k1_okna.shortest_window(drawn, wanted)
            made[(first, middle, last)] = bool(length) and length <= 4

    can = [key for key, fits in made.items() if fits]
    print(f"  sets of two consonants and l or ar: {len(made)}; tight on the ring as drawn: {len(can)}")
    print("  " + "  ".join(f"{first}+{middle}+{last}" for first, middle, last in can))
    for name, fixed in (("every item anywhere", set()), ("only usable items move", set(drawn) - USABLE)):
        counts = sorted(makeable(reordered(drawn, fixed, rng), list(made)) for _ in range(ORDERS))
        print(f"  ring in another order ({name}): from {counts[0]} to {counts[-1]}, middle {counts[len(counts) // 2]}; {len(can)} or more {sum(count >= len(can) for count in counts)} of {ORDERS}")


def tight(texts: list[str], words: list[str]) -> list[str]:
    out = []
    for word in words:
        wanted = set(k1_okna.pieces(word, k1_okna.WHOLE))
        _, length = k1_okna.shortest_window(texts, wanted)
        if length and length <= len(wanted) + 1:
            out.append(word)

    return out


def reordered(texts: list[str], fixed: set[str], rng: random.Random) -> list[str]:
    moved = [text for text in texts if text not in fixed]
    rng.shuffle(moved)
    dealt = iter(moved)
    return [text if text in fixed else next(dealt) for text in texts]


def makeable(texts: list[str], keys: list[tuple[str, str, str]]) -> int:
    count = 0
    for key in keys:
        _, length = k1_okna.shortest_window(texts, set(key))
        count += bool(length) and length <= 4

    return count


def made_of_stock(word: str) -> bool:
    kept = k1_okna.pieces(word, k1_okna.WHOLE)
    return len(set(kept)) >= 2 and all(piece in STOCK for piece in kept) and all(glyph in STOCK | {"e", "n"} or glyph.startswith("i") for glyph in oplib.glyphs(word))


if __name__ == "__main__":
    main()
