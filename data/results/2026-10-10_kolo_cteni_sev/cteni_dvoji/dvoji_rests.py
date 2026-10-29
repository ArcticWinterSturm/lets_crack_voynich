"""
What is left when the start (rule) and the classes of dress (setting, free forms) are taken off, and how many
different such rests does the book have?

1. For every level of classes (dvoji_base.LEVELS): the number of words, of different keys, of keys written once;
   bits per word; how many of the commonest keys cover half, 80 %, 90 % and 95 % of the words. Per hand.
2. The loose rest cut into front piece / e / back piece by the pattern of the project (slot_rings.PATTERN
   without its first place, in the classes of the loose level: bench ch, tall sign k or p, sign N):
   how many rests fit, how many different front and back pieces, what the 17 commonest of each cover.
3. Built on the pages with an even number in the order of the book, tried on the odd ones (never looked at):
   the 17 commonest front pieces and the 17 commonest back pieces of the even pages; the share of the words of
   the odd pages that are one of those front pieces, e or no e, and one of those back pieces; and of the rests
   that the odd pages write and the even pages never do, how many are such a combination. Beside it the same
   with the pieces of every rest dealt anew (front pieces among the rests, back pieces among the rests): what
   a vocabulary of the same pieces without any tie between front and back would give.

Text      form clean (bucket beside it for part 1); every hand; paragraph text and labels and circles.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_rests_run.txt
"""

from __future__ import annotations

import re
import math
import random
from collections import Counter

import dvoji_base as base

PIECES = re.compile(r"^(ch)?(ckh|cph|k|p)?(ch)?(e)?((?:o|a)?(?:i{1,3})?(?:d)?(?:N|n|r|l|m|s)?(?:y)?)$")
DISC = 17
SEED = 20261013
DEALS = 200
HANDS = {"hand 1": "1", "hands 2 and 3": "23", "hand 4": "4", "hand 5": "5", "all": "12345-"}


def main() -> None:
    for form in ("clean", "bucket"):
        lines = base.read(form)
        units = [unit for line in lines for unit in line if unit is not None and not unit.mark]
        print(f"\n########## form {form}")
        for name, hands in HANDS.items():
            mine = [unit for unit in units if unit.hand in hands]
            print(f"\n  {name}: {len(mine)} words")
            for level in base.LEVELS:
                counts = Counter(base.key(unit.text, level) for unit in mine)
                print(f"     {level:7} different {len(counts):5}, written once {sum(1 for times in counts.values() if times == 1):5}, {entropy(counts):5.2f} bit a word; half of the words in {needed(counts, 0.5):4} keys, 80 % in {needed(counts, 0.8):4}, 90 % in {needed(counts, 0.9):4}, 95 % in {needed(counts, 0.95):4}; the 17 commonest cover {covered(counts, DISC):5.1%}")
            starts = Counter(base.cut(unit.text)[0] or "-" for unit in mine)
            print(f"     the start alone: {entropy(starts):.2f} bit a word: " + ", ".join(f"{start} {times / len(mine):.0%}" for start, times in starts.most_common()))

    lines = base.read("clean")
    units = [unit for line in lines for unit in line if unit is not None and not unit.mark]
    pieces(units)
    held_out(units)


def pieces(units: list[base.Unit]) -> None:
    print("\n########## the loose rest as front piece / e / back piece (form clean, all hands)")
    rests = Counter(base.key(unit.text, "loose") for unit in units)
    cut = {rest: found for rest in rests if (found := in_pieces(rest)) is not None}
    fitting = sum(rests[rest] for rest in cut)
    print(f"  {fitting} of {sum(rests.values())} words ({fitting / sum(rests.values()):.1%}) and {len(cut)} of {len(rests)} different rests fit the pattern")
    fronts = Counter()
    backs = Counter()
    middle = Counter()
    for rest, (front, e, back) in cut.items():
        fronts[front] += rests[rest]
        backs[back] += rests[rest]
        middle[e] += rests[rest]
    print(f"  front pieces: {len(fronts)} different; the {DISC} commonest cover {covered(fronts, DISC):.1%}: " + " ".join(f"{front or '-'}:{times}" for front, times in fronts.most_common(DISC)))
    print(f"  back pieces: {len(backs)} different; the {DISC} commonest cover {covered(backs, DISC):.1%}: " + " ".join(f"{back or '-'}:{times}" for back, times in backs.most_common(DISC)))
    print(f"  e: " + " ".join(f"{e or '-'}:{times}" for e, times in middle.most_common()))
    print(f"  bits a word: front {entropy(fronts):.2f}, e {entropy(middle):.2f}, back {entropy(backs):.2f}, sum {entropy(fronts) + entropy(middle) + entropy(backs):.2f}; the rests that fit, as written together: {entropy(Counter({rest: rests[rest] for rest in cut})):.2f}")
    print(f"  different rests that fit: {len(cut)}; front pieces times 2 times back pieces: {len(fronts) * 2 * len(backs)}; the {DISC} commonest of each: {DISC * 2 * DISC} places, of which the book writes {sum(1 for front, e, back in cut.values() if front in dict(fronts.most_common(DISC)) and back in dict(backs.most_common(DISC)))}")
    outside = Counter({rest: times for rest, times in rests.items() if rest not in cut})
    print(f"  outside the pattern: {sum(outside.values())} words, {len(outside)} different; the commonest: " + " ".join(f"{rest}:{times}" for rest, times in outside.most_common(25)))


def held_out(units: list[base.Unit]) -> None:
    print("\n########## built on the even pages, tried on the odd pages (form clean, all hands)")
    order = {page: at for at, page in enumerate(dict.fromkeys(unit.page for unit in units))}
    even = Counter(base.key(unit.text, "loose") for unit in units if order[unit.page] % 2 == 0)
    odd = Counter(base.key(unit.text, "loose") for unit in units if order[unit.page] % 2 == 1)
    for name, built, tried in (("even > odd", even, odd), ("odd > even", odd, even)):
        real = judged(built, tried)
        rng = random.Random(SEED)
        dealt = [judged(redealt(built, rng), tried) for _ in range(DEALS)]
        print(f"  {name}: built on {sum(built.values())} words ({len(built)} rests), tried on {sum(tried.values())} words ({len(tried)} rests)")
        for at, label in enumerate(("words of the tried half that are a known front piece, e or none, a known back piece", "words of the tried half whose rest the built half also writes", "rests new in the tried half", "of the new rests: a known front piece and a known back piece", "of the new rests: fit the pattern at all")):
            values = [deal[at] for deal in dealt]
            mean = sum(values) / len(values)
            print(f"     {label:86} {shown(real[at])} | pieces dealt anew: {shown(mean)} (at least as many in {sum(value >= real[at] for value in values)} of {DEALS})")


def judged(built: Counter, tried: Counter) -> tuple[float, float, int, float, float]:
    fronts, backs = Counter(), Counter()
    for rest, times in built.items():
        found = in_pieces(rest)
        if found is not None:
            fronts[found[0]] += times
            backs[found[2]] += times
    known_fronts, known_backs = {front for front, _ in fronts.most_common(DISC)}, {back for back, _ in backs.most_common(DISC)}
    total = sum(tried.values())
    combined = sum(times for rest, times in tried.items() if (found := in_pieces(rest)) is not None and found[0] in known_fronts and found[2] in known_backs)
    seen = sum(times for rest, times in tried.items() if rest in built)
    new = [rest for rest in tried if rest not in built]
    new_combined = sum(1 for rest in new if (found := in_pieces(rest)) is not None and found[0] in known_fronts and found[2] in known_backs)
    new_fitting = sum(1 for rest in new if in_pieces(rest) is not None)
    return combined / total, seen / total, len(new), new_combined / len(new) if new else 0.0, new_fitting / len(new) if new else 0.0


def redealt(built: Counter, rng: random.Random) -> Counter:
    """
    The rests that fit the pattern with their front pieces dealt anew among them, word by word; the rests
    outside the pattern stay as they are.
    """
    words = [(found, rest) for rest, times in built.items() for found in [in_pieces(rest)] for _ in range(times)]
    fitting = [found for found, _ in words if found is not None]
    fronts = [found[0] for found in fitting]
    rng.shuffle(fronts)
    out = Counter(rest for found, rest in words if found is None)
    out.update(front + e + back for front, (_, e, back) in zip(fronts, fitting))
    return out


def in_pieces(rest: str) -> tuple[str, str, str] | None:
    found = PIECES.match(rest)
    if found is None:
        return None

    return (found.group(1) or "") + (found.group(2) or "") + (found.group(3) or ""), found.group(4) or "", found.group(5)


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(times / total * math.log2(times / total) for times in counts.values())


def needed(counts: Counter, share: float) -> int:
    total, running = sum(counts.values()), 0
    for at, (_, times) in enumerate(counts.most_common(), 1):
        running += times
        if running >= share * total:
            return at
    return len(counts)


def covered(counts: Counter, top: int) -> float:
    return sum(times for _, times in counts.most_common(top)) / sum(counts.values())


def shown(value: float) -> str:
    return f"{value:6.1%}" if value <= 1 else f"{value:6.0f}"


if __name__ == "__main__":
    main()
