"""
Point (c) of the second count of procedure 4: "a line carries a whole rarer item of the wheel within 12 degrees
of a copy of its margin sign" (the report: 7 lines of 21, signs dealt anew 6.9).

Question: on how many lines of f66r does a word item of the wheel that the line carries stand near a place of
the sign written in front of the line?
Measure: the report does not say which rings, what "rarer" and what "carries whole" mean, so every reading is
counted: items of rings 1 and 3, or 1, 3 and 4; rarer than RARE places in the text of paragraphs (as written),
or any word item; the line carries the item as one of its words, or inside one of its words (a run of glyphs),
or undressed (b_paprsky.undressed). A copy of the sign is its place in the row (four copies; 169 is 169v, 195
is 172, f and p are the ninth place), or the row and the same single mark on ring 1. Near is REACH degrees
from the middle of the sign to the ink of the item, the wheel as drawn. n is the lines whose sign has a place
and that carry an item of the kind at all; k is those where one stands near.
Null: the signs dealt anew among the lines that have a sign (DEALS times); it keeps the lines, the items they
carry and how often every sign stands, and loses which sign stands at which line. The lines counted are fixed
by the rule before the look; the rule itself (12 degrees, rarer, whole) was chosen by the first agent.
Signs and lines: the pairing of the project (pack.json, leaf_project).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import telo
import corpus
import random
import b_paprsky
from pathlib import Path
from collections import Counter

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
REACH = 12.0
DEALS = 5000
SEED = 20261011
RARE = (20, 60, 200, 10**9)
ROW_AS = {"169": ("169v",), "195": ("172",), "f": ("f", "p"), "p": ("f", "p")}
SHOWN = (20, 10**9)


def main() -> None:
    wheel = telo.wheel()
    written = Counter(token.written for token in corpus.tokens() if token.kind == "P")
    leaf = [(line["sign"], line["locus"], [telo.glyphs(word) for word in line["words"]]) for block in json.loads(PACK.read_text())["leaf_project"] for line in block["lines"] if line.get("locus")]
    print(f"řádků listu se znakem: {len(leaf)}; znaky: {' '.join(sign for sign, _, _ in leaf)}\n")

    items = {}
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in wheel.standing(name):
            if not b_paprsky.is_mark(item.text) or (name == "prstenec4" and item.text == "ar"):
                items.setdefault(name, []).append((telo.glyphs(item.text), item, written[item.text]))
    for name, found in items.items():
        print(f"{name}: " + ", ".join(f"{telo.text_of(word)} {count}" for word, _, count in found))
    print()

    places = {"řada": row_places(wheel), "řada a značka 1. prstence": row_places(wheel, True)}
    print("místa znaků v řadě: " + "; ".join(f"{sign}: {' '.join(f'{angle:.0f}°' for angle in angles) or 'není'}" for sign, angles in sorted(places["řada"].items())) + "\n")

    for rings in (("prstenec1", "prstenec3"), ("prstenec1", "prstenec3", "prstenec4")):
        for rare in RARE:
            for carry in ("slovo", "uvnitř slova", "svlečené"):
                for where, of_sign in places.items():
                    kept = [(word, item) for name in rings for word, item, count in items[name] if count <= rare]
                    k, n, lines, dealt, share = counted(leaf, kept, carry, of_sign)
                    print(f"{'+'.join(name[-1] for name in rings)} | nejvýš {rare if rare < 10**9 else 'cokoli':>6} | {carry:<12} | {where:<26} | {k:>2} z {n:>2} | rozdané znaky {dealt:4.1f}, tolik nebo víc {share:5.1f} % | {' '.join(lines)}")
        print()

    print("## řádek po řádku: slova prstenců 1, 3 a 4, která řádek nese (jako slovo nebo uvnitř slova), a jak daleko jsou od nejbližší kopie znaku v řadě")
    every = [(word, item) for name in items for word, item, _ in items[name]]
    for sign, locus, words in leaf:
        found = []
        for word, item in every:
            how = carried(words, word, "slovo") and "slovo" or carried(words, word, "uvnitř slova") and "uvnitř" or ""
            if how and len(word) >= 3:
                away = min((distance(angle, item) for angle in places["řada"].get(sign, [])), default=None)
                found.append(f"{telo.text_of(word)} ({how}, {item.middle:.0f}°, {'znak v řadě není' if away is None else f'{away:.0f}° od znaku'})")
        print(f"{locus} [{sign}] {' '.join(map(telo.text_of, words))}\n      " + ("; ".join(found) or "nic"))


def row_places(wheel, with_marks: bool = False) -> dict[str, list[float]]:
    out: dict[str, list[float]] = {}
    signs = ["y", "o", "s", "sh", "d", "f", "169", "x", "air", "c", "172", "t", "195", "l", "r", "p"]
    for sign in signs:
        wanted = ROW_AS.get(sign, (sign,))
        out[sign] = [item.middle for item in wheel.standing("prstenec2") if item.text in wanted]
        if with_marks:
            out[sign] += [item.middle for item in wheel.standing("prstenec1") if item.text == sign]
    return out


def distance(angle: float, item) -> float:
    if item.covers(angle):
        return 0.0
    return min(abs((angle - item.start + 180) % 360 - 180), abs((angle - item.end + 180) % 360 - 180))


def carried(words: list[telo.Word], item: telo.Word, carry: str) -> bool:
    if carry == "slovo":
        return item in words
    if carry == "svlečené":
        bare = b_paprsky.undressed(item)
        return len(bare) >= 2 and any(b_paprsky.undressed(word, place == 0) == bare for place, word in enumerate(words))
    return any(word[start : start + len(item)] == item for word in words for start in range(len(word) - len(item) + 1))


def counted(leaf: list, kept: list, carry: str, of_sign: dict[str, list[float]]) -> tuple[int, int, list[str], float, float]:
    """
    k of n, the lines that fit, the mean of k with the signs dealt anew and the share of deals with k or more.
    n is fixed by the lines and the signs as they stand.
    """
    carrying = [(sign, locus, [item for word, item in kept if carried(words, word, carry)]) for sign, locus, words in leaf]
    counted_lines = [(sign, locus, found) for sign, locus, found in carrying if found and of_sign.get(sign)]
    fits = [locus.split(".")[1] for sign, locus, found in counted_lines if near(sign, found, of_sign)]

    rng = random.Random(SEED)
    signs = [sign for sign, _, _ in carrying]
    dealt = []
    for _ in range(DEALS):
        rng.shuffle(signs)
        dealt.append(sum(1 for sign, (_, _, found) in zip(signs, carrying) if found and of_sign.get(sign) and near(sign, found, of_sign)))
    return len(fits), len(counted_lines), fits, sum(dealt) / len(dealt), 100 * sum(1 for value in dealt if value >= len(fits)) / len(dealt)


def near(sign: str, found: list, of_sign: dict[str, list[float]]) -> bool:
    return any(distance(angle, item) <= REACH for angle in of_sign[sign] for item in found)


if __name__ == "__main__":
    main()
