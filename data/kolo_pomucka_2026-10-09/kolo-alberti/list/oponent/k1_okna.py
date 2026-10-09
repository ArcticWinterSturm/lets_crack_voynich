"""
Opponent's recount of candidate K1: is a word of the left column of f66r a run of neighbouring items of
ring 4 of f57v, and are the signs beside the word what is left of that spot?

Windows   A word is cut into the pieces ring 4 can carry (aiin, dar, ar whole, else single glyphs; a, e,
          q, n and runs of i are left out, the seeker's rule). Its window is the shortest run of items of
          ring 4, going round, that holds every piece. "Tight" is the seeker's bar: the window is at most
          one item longer than the number of different pieces.
Readings  The same count when ring 4 is read otherwise: the doubted hook at 104-108 not taken for r; all
          six hooks of the ring read as one sign (r, or s; the blind sheet I79 found them one shape); dary
          cut like rary and fary (d + ar + y); the bar without the item of slack.
Orders    Ring 4 with its items in a random order (the stock stays, only what stands next to what
          changes): how many words are tight then.
Signs     The signs beside a word that stand in its window or over it in the row, split into those that
          are a letter of the word (they are in the window by the way the window is built) and the rest;
          and the rest again when the groups of signs are dealt anew among the words.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import oplib
import random
import f57v_virtual_wheel as virtual
from collections import Counter

WHOLE = ("aiin", "dar", "ar")
LEFT_OUT = {"a", "e", "q", "n"}
HOOKS = (323, 24, 70, 106, 137, 282)
FIVE_HOOKS = (323, 24, 70, 137, 282)
ORDERS = 300
DEALS = 300
SEED = 20261009
ROW_NAME = {"169": "169v"}


def main() -> None:
    wheel = oplib.build_wheel()
    ring = wheel.standing(oplib.INNER)
    row = wheel.standing(oplib.ROW)
    drawn = [item.text for item in ring]
    print("ring 4 as read:", " ".join(item.shown for item in ring))

    print("\n== windows, the reading as it stands (the doubted hook counts as r) ==")
    for word in oplib.F66R_BESIDE:
        wanted = pieces(word, WHOLE)
        start, length = shortest_window(drawn, set(wanted))
        run = [ring[(start + step) % len(ring)] for step in range(length)] if length else []
        bar = len(set(wanted)) + 1
        print(f"  {word:<7} pieces {' '.join(wanted):<10} window {length or '-':<2} {'TIGHT' if length and length <= bar else '     '} {' '.join(item.shown for item in run)}")

    print("\n== the same count under other readings; beside it the ring in a random order ==")
    readings = {
        "as read (hook at 104-108 = r)": (drawn, WHOLE, 1),
        "hook at 104-108 is not r": ([item.shown for item in ring], WHOLE, 1),
        "all six hooks read r": (hooks_as(ring, "r", HOOKS), WHOLE, 1),
        "all six hooks read s": (hooks_as(ring, "s", HOOKS), WHOLE, 1),
        "five hooks one sign r, 106 its own": (hooks_as(ring, "r", FIVE_HOOKS), WHOLE, 1),
        "five hooks one sign s, 106 its own": (hooks_as(ring, "s", FIVE_HOOKS), WHOLE, 1),
        "dary cut d + ar + y like rary, fary": (drawn, ("aiin", "ar"), 1),
        "no item of slack (window = pieces)": (drawn, WHOLE, 0),
    }
    rng = random.Random(SEED)
    for name, (texts, whole, slack) in readings.items():
        real, real3, of3 = tight_words(texts, whole, slack)
        counts, threes = [], []
        for _ in range(ORDERS):
            order = texts[:]
            rng.shuffle(order)
            tight, three, _ = tight_words(order, whole, slack)
            counts.append(len(tight))
            threes.append(three)

        as_good = sum(count >= len(real) for count in counts)
        as_good3 = sum(three >= real3 for three in threes)
        counts.sort()
        threes.sort()
        print(f"  {name:<38} tight {len(real):>2} of 15 ({' '.join(real)}); three pieces {real3} of {of3}")
        print(f"  {'':<38} random order, {ORDERS} times: from {counts[0]} to {counts[-1]}, middle {counts[len(counts) // 2]}; as many or more {as_good} times; three pieces middle {threes[len(threes) // 2]}, most {threes[-1]}, as many or more {as_good3} times")

    print("\n== signs beside the words ==")
    told = signs_told(ring, row, drawn, oplib.F66R_BESIDE)
    for word, (length, letter, other, over, neither) in told.items():
        print(f"  {word:<7} window {length:<2} letter of the word: {' '.join(letter) or '-':<6} other item of the window: {' '.join(other) or '-':<4} over it in the row: {' '.join(over) or '-':<5} neither: {' '.join(neither) or '-'}")

    tally = signs_tally(told)
    print(f"  all words: letter of the word {tally['letter']}, other item of the window {tally['other']}, over it {tally['over']}, neither {tally['neither']}")
    print(f"  tight windows only: other item {tally['tight other']}, over it {tally['tight over']}")

    words = list(oplib.F66R_BESIDE)
    groups = list(oplib.F66R_BESIDE.values())
    seen = []
    for _ in range(DEALS):
        rng.shuffle(groups)
        dealt_tally = signs_tally(signs_told(ring, row, drawn, dict(zip(words, groups))))
        seen.append((dealt_tally["other"] + dealt_tally["over"], dealt_tally["tight other"] + dealt_tally["tight over"], dealt_tally["letter"]))

    real_all = tally["other"] + tally["over"]
    real_tight = tally["tight other"] + tally["tight over"]
    every = sorted(one[0] for one in seen)
    tight = sorted(one[1] for one in seen)
    letters = sorted(one[2] for one in seen)
    print(f"  groups of signs dealt anew among the words, {DEALS} times:")
    print(f"    signs that are not a letter of the word, in the window or over it: real {real_all}; dealt from {every[0]} to {every[-1]}, middle {every[len(every) // 2]}; as many or more {sum(one >= real_all for one in every)} times")
    print(f"    the same in tight windows only: real {real_tight}; dealt from {tight[0]} to {tight[-1]}, middle {tight[len(tight) // 2]}; as many or more {sum(one >= real_tight for one in tight)} times")
    print(f"    signs that are a letter of the word: real {tally['letter']}; dealt from {letters[0]} to {letters[-1]}, middle {letters[len(letters) // 2]}; as many or more {sum(one >= tally['letter'] for one in letters)} times")


def pieces(word: str, whole: tuple[str, ...]) -> list[str]:
    out, at = [], 0
    while at < len(word):
        item = next((one for one in whole if word.startswith(one, at)), None)
        if item:
            out.append(item)
            at += len(item)
            continue

        glyph = oplib.GLYPHS.match(word, at).group(0)
        at += len(glyph)
        if glyph not in LEFT_OUT and not glyph.startswith("i"):
            out.append(glyph)

    return out


def shortest_window(texts: list[str], wanted: set[str]) -> tuple[int, int]:
    """
    Start and length of the shortest run of the ring, going round, that holds every wanted piece; (0, 0)
    when the ring does not carry them all.
    """
    if not wanted <= set(texts):
        return 0, 0

    count = len(texts)
    for length in range(len(wanted), count + 1):
        for start in range(count):
            if wanted <= {texts[(start + step) % count] for step in range(length)}:
                return start, length

    return 0, 0


def tight_words(texts: list[str], whole: tuple[str, ...], slack: int) -> tuple[list[str], int, int]:
    tight, three, three_tight = [], 0, 0
    for word in oplib.F66R_BESIDE:
        wanted = set(pieces(word, whole))
        _, length = shortest_window(texts, wanted)
        fits = bool(length) and length <= len(wanted) + slack
        if fits:
            tight.append(word)

        if len(wanted) == 3:
            three += 1
            three_tight += fits

    return tight, three_tight, three


def hooks_as(ring: list[virtual.Standing], sign: str, hooks: tuple[int, ...]) -> list[str]:
    """
    The texts of the ring with the hooks at the given angles read as one sign; a doubted item that is not
    among them keeps its question mark and so is no r.
    """
    return [sign if any(item.covers(angle) for angle in hooks) else item.shown for item in ring]


def signs_told(ring: list[virtual.Standing], row: list[virtual.Standing], texts: list[str], beside: dict[str, str]) -> dict[str, tuple[int, list[str], list[str], list[str], list[str]]]:
    out = {}
    for word, group in beside.items():
        wanted = set(pieces(word, WHOLE))
        start, length = shortest_window(texts, wanted)
        run = [ring[(start + step) % len(ring)] for step in range(length)]
        in_window = {item.text for item in run}
        over_window = {sign.text for item in run for sign in row if item.covers(sign.middle) or virtual.apart(sign.middle, item.middle) <= oplib.REACH}
        letters = set(oplib.glyphs(word))
        letter, other, over, neither = [], [], [], []
        for sign in group.split():
            in_row = {ROW_NAME.get(sign, sign)} | ({"f", "p"} if sign in "fp" else set())
            if sign in in_window and sign in letters:
                letter.append(sign)
            elif sign in in_window:
                other.append(sign)
            elif in_row & over_window:
                over.append(sign)
            else:
                neither.append(sign)

        out[word] = (length, letter, other, over, neither)

    return out


def signs_tally(told: dict[str, tuple[int, list[str], list[str], list[str], list[str]]]) -> Counter:
    tally = Counter()
    for word, (length, letter, other, over, neither) in told.items():
        tally.update({"letter": len(letter), "other": len(other), "over": len(over), "neither": len(neither)})
        if length and length <= len(set(pieces(word, WHOLE))) + 1:
            tally.update({"tight other": len(other), "tight over": len(over)})

    return tally


if __name__ == "__main__":
    main()
