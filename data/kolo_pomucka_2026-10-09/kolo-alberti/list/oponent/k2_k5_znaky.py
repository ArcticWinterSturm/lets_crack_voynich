"""
Opponent's recount of candidates K2 to K5: what goes with the sign that stands before a line of f66r and
f49v.

K2   The sign r (and the "2" of f49v) goes with t and cth, the sign o with k and ckh. Counted per place of
     the six of f49v (f/p o r/2 y e ɔ, three lines each) and per sign of f66r. Control: the lines dealt
     anew among the signs; how often some place of the six has a benched gallows of one kind in all three
     of its lines.
K3   A numbered sign before the line and a first word in -aiin or -aiir. Control: which lines begin so, and
     how many of them are second lines of paragraphs (known before as I82).
K4   Two signs at one line and a word o...od(y) in the line. Control: every pair of lines.
K5   The two signs t bound the stretch where t prevails. Control: every pair of places of the column of 34
     signs taken as "on" and "off"; and the same switch tried with the other signs that stand twice or more.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import oplib
import random
from itertools import combinations

DEALS = 2000
SEED = 271828
SIX = ("f/p", "o", "r/2", "y", "e", "ɔ")
SIX_LINES = {"f/p": (1, 9, 16), "o": (2, 10, 17), "r/2": (3, 11, 18), "y": (4, 12, 19), "e": (5, 13, 20), "ɔ": (6, 14, 21)}
NUMBERED = {"169", "172", "195", "164"}
SHAPED = re.compile(r"^q?o.*ody?$")
COLUMN_LINES = list(range(1, 18)) + [18] + list(range(18, 24)) + [24] + list(range(24, 33))


def main() -> None:
    leaf, herbal = oplib.f66r(), oplib.f49v()
    rng = random.Random(SEED)
    k2(leaf, herbal, rng)
    k3(leaf, herbal)
    k4(leaf)
    k5(leaf, herbal)


def k2(leaf: list[oplib.LeafLine], herbal: list[oplib.LeafLine], rng: random.Random) -> None:
    print("== K2: f49v by the place in the six ==")
    by = {line.number: line for line in herbal}
    has = {kind: {line.number for line in herbal if oplib.gallows_of(line.words)[kind]} for kind in ("cth", "ckh")}
    total = {kind: sum(oplib.gallows_of(line.words)[kind] for line in herbal) for kind in ("cth", "ckh")}
    print(f"  lines with cth: {sorted(has['cth'])} ({total['cth']} cth on the page); lines with ckh: {sorted(has['ckh'])} ({total['ckh']} ckh)")
    for place in SIX:
        lines = SIX_LINES[place]
        k = sum(oplib.gallows_of(by[n].words)["k"] for n in lines)
        t = sum(oplib.gallows_of(by[n].words)["t"] for n in lines)
        cth = sum(n in has["cth"] for n in lines)
        ckh = sum(n in has["ckh"] for n in lines)
        print(f"  place {place:<4} lines {lines}: cth in {cth} of 3 lines, ckh in {ckh} of 3 lines, plain t {t} of {k + t} plain gallows")

    plain_k = sum(oplib.gallows_of(line.words)["k"] for line in herbal)
    plain_t = sum(oplib.gallows_of(line.words)["t"] for line in herbal)
    print(f"  whole page: plain t {plain_t} of {plain_k + plain_t}")

    numbers = [line.number for line in herbal]
    full = {"cth": 0, "ckh": 0, "either": 0}
    for _ in range(DEALS):
        dealt = numbers[:]
        rng.shuffle(dealt)
        triples = [tuple(dealt[at:at + 3]) for at in range(0, 18, 3)]
        hit = {kind: any(set(triple) <= has[kind] for triple in triples) for kind in ("cth", "ckh")}
        full["cth"] += hit["cth"]
        full["ckh"] += hit["ckh"]
        full["either"] += hit["cth"] or hit["ckh"]

    print(f"  lines dealt anew among the signs, {DEALS} deals: some place of the six has cth in all three lines {full['cth']} times, ckh {full['ckh']} times, either {full['either']} times")

    print("\n== K2: f66r by sign ==")
    with_cth = [line.number for line in leaf if oplib.gallows_of(line.words)["cth"]]
    with_ckh = [line.number for line in leaf if oplib.gallows_of(line.words)["ckh"]]
    print(f"  lines with cth: {with_cth}; lines with ckh: {with_ckh}")
    for name, signs in (("r", {"r"}), ("s", {"s"}), ("hooks r and s together", {"r", "s"}), ("o as the page puts it", {"o"})):
        lines = [line for line in leaf if line.sign in signs]
        k = sum(oplib.k_and_t(line.words)[0] for line in lines)
        t = sum(oplib.k_and_t(line.words)[1] for line in lines)
        print(f"  sign {name:<24} lines {[line.number for line in lines]}: cth in {sum(line.number in with_cth for line in lines)} of {len(lines)} lines, ckh in {sum(line.number in with_ckh for line in lines)}, t {t} of {k + t} gallows")

    k_all = sum(oplib.k_and_t(line.words)[0] for line in leaf)
    t_all = sum(oplib.k_and_t(line.words)[1] for line in leaf)
    print(f"  whole leaf: t {t_all} of {k_all + t_all} gallows; cth in {len(with_cth)} of {len(leaf)} lines")


def k3(leaf: list[oplib.LeafLine], herbal: list[oplib.LeafLine]) -> None:
    print("\n== K3: numbered sign and the first word of the line ==")
    for title, lines in (("f66r", leaf), ("f49v", herbal)):
        strict = [line.number for line in lines if ends_aiin(line.words[0])]
        loose = [line.number for line in lines if ends_aiin(line.words[0]) or line.words[0].endswith("air")]
        numbered = [line for line in lines if line.sign in NUMBERED]
        print(f"  {title}: lines whose first word ends in aiin or aiir: {strict}; with air as well: {loose}")
        for line in numbered:
            print(f"    line {line.number:>2} sign {line.sign:<4} paragraph {line.paragraph} line {line.place:<2} first word {line.words[0]:<11} {'YES' if ends_aiin(line.words[0]) else 'no'}")

    second = [line for line in leaf if line.place == 2]
    print("  second lines of the paragraphs of f66r: " + "; ".join(f"line {line.number} sign {line.sign} {line.words[0]}" for line in second))
    rest = [line for line in leaf if line.place > 2]
    print(f"  lines of f66r that are neither first nor second in their paragraph: {len(rest)}; first word ends in aiin or aiir: {[line.number for line in rest if ends_aiin(line.words[0])]}")


def k4(leaf: list[oplib.LeafLine]) -> None:
    print("\n== K4: two signs at one line and a word o...od(y) ==")
    shaped = {line.number: [word for word in line.words if SHAPED.match(word)] for line in leaf}
    with_word = [number for number, words in shaped.items() if words]
    print(f"  lines with a word o...od(y): {with_word} ({len(with_word)} of {len(leaf)})")
    for number in (17, 18, 23, 24, 25):
        print(f"    line {number}: {' '.join(shaped[number]) or '-'}")

    pairs = list(combinations(range(1, len(leaf) + 1), 2))
    both = sum(first in with_word and second in with_word for first, second in pairs)
    print(f"  two lines picked anyhow both carry such a word in {both} of {len(pairs)} pairs")
    print("  words ending in eeod: " + ", ".join(f"{word} (line {line.number})" for line in leaf for word in line.words if word.endswith("eeod")))


def k5(leaf: list[oplib.LeafLine], herbal: list[oplib.LeafLine]) -> None:
    print("\n== K5: the two signs t as a switch between k and t ==")
    counts = {line.number: oplib.k_and_t(line.words) for line in leaf}
    real_in, real_out = stretch_share(counts, 24, 28)
    print(f"  between the two t (lines 24 to 27): t {real_in[0]} of {real_in[1]}; the rest of the leaf: t {real_out[0]} of {real_out[1]}")
    real_gap = real_in[0] / real_in[1] - real_out[0] / real_out[1]

    as_good, judged = [], 0
    for first, second in combinations(range(len(COLUMN_LINES)), 2):
        on, off = COLUMN_LINES[first], COLUMN_LINES[second]
        if on == off:
            continue

        judged += 1
        inside, outside = stretch_share(counts, on, off)
        if inside[1] >= 10 and inside[0] / inside[1] - outside[0] / outside[1] >= real_gap:
            as_good.append((on, off - 1))

    print(f"  every pair of places of the column as on and off: {judged} pairs; a stretch at least as much richer in t (ten gallows or more inside): {len(as_good)} pairs, lines {sorted(set(as_good))}")

    print("  the same switch with the other signs of f66r that stand twice or more (on, off, on, ...):")
    places = {}
    for place, line in enumerate(COLUMN_LINES):
        places.setdefault(sign_at(leaf, place), []).append(line)

    for sign, lines in places.items():
        if len(lines) < 2:
            continue

        inside_t = inside_all = 0
        for on, off in zip(lines[::2], lines[1::2]):
            share, _ = stretch_share(counts, on, off) if on != off else ((0, 0), (0, 0))
            inside_t += share[0]
            inside_all += share[1]

        print(f"    {sign:<4} at lines {lines}: inside the stretches t {inside_t} of {inside_all}")

    print("  f49v, the sign k as a switch (lines 7 and 25):")
    herbal_counts = {line.number: oplib.k_and_t(line.words) for line in herbal}
    inside, outside = stretch_share(herbal_counts, 7, 25)
    print(f"    between them t {inside[0]} of {inside[1]}; the rest t {outside[0]} of {outside[1]}")

    print("  t among the gallows by paragraph of f66r: " + "; ".join(f"P{paragraph} {sum(counts[line.number][1] for line in leaf if line.paragraph == paragraph)} of {sum(sum(counts[line.number]) for line in leaf if line.paragraph == paragraph)}" for paragraph in range(1, 6)))


def ends_aiin(word: str) -> bool:
    return word.endswith("aiin") or word.endswith("aiir")


def stretch_share(counts: dict[int, tuple[int, int]], on: int, off: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """
    t and all gallows in the lines on..off-1, and the same in the other lines.
    """
    inside_t = sum(counts[number][1] for number in counts if on <= number < off)
    inside_all = sum(sum(counts[number]) for number in counts if on <= number < off)
    all_t = sum(pair[1] for pair in counts.values())
    every = sum(sum(pair) for pair in counts.values())
    return (inside_t, inside_all), (all_t - inside_t, every - inside_all)


def sign_at(leaf: list[oplib.LeafLine], place: int) -> str:
    lone = {17: "o", 24: "t"}
    if place in lone:
        return lone[place]

    line = COLUMN_LINES[place]
    return {"195": "172"}.get(leaf[line - 1].sign, leaf[line - 1].sign)


if __name__ == "__main__":
    main()
