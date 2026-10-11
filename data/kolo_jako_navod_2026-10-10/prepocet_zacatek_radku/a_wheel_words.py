"""
Claim (a) of the report: words of the wheel with no written mark before them begin like the first word of a
line (d, y, s, t, p) in 22 of 37, words after a written mark in 4 of 18, after the start bar or after a sign
the book does not write 6 of 6, and the words of a ring dealt anew among its places give as much 272 times of
20 000.

Counted from the project's reading of the wheel (f57v_virtual_wheel). A word is an item of two glyphs and
more that is not read as a mark. What stands before a word is the item before it in its ring, clockwise; for
the first word of a ring it is the start bar. Variants printed: ar of ring 4 as a mark or as a word; the signs
the book does not write (v, x, 172, vo) taken as "nothing" or as marks; the division of the transliteration.

Deals: (1) the words of each ring dealt among the word places of that ring (a mark stays a mark, the places
keep their class), exact by the hypergeometric law and by 20 000 deals; (2) the groups of marks dealt among
the gaps between the words of the ring, the order of the words kept.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python a_wheel_words.py
"""

from __future__ import annotations

import math
import random
import common
import itertools
from collections import Counter

DEALS = 20000
OUTSIDE = "dairal"


def main() -> None:
    for ar_word, unwritten_is_nothing in ((False, True), (True, True), (False, False), (True, False)):
        print(f"\n=== ar of ring 4 is a {'word' if ar_word else 'mark'}; signs the book does not write count as {'nothing' if unwritten_is_nothing else 'marks'} ===")
        account(ar_word, unwritten_is_nothing)
    transliteration_division()


def classes(ar_word: bool, unwritten_is_nothing: bool) -> dict[str, list[tuple[str, str, str]]]:
    """
    For every ring the words in order with the item before each and the class of the place: 'free' (a word,
    the start bar or a sign the book does not write stands before it) or 'marked'.
    """
    out = {}
    for name in common.RING_NAMES:
        items = [item.text for item in common.ring(name)]
        found = []
        for at, text in enumerate(items):
            if not common.is_word(name, text, ar_word):
                continue

            before = items[at - 1] if at else "|"
            if before == "|" or common.is_word(name, before, ar_word):
                kind = "free"
            elif before in common.NOT_WRITTEN and unwritten_is_nothing:
                kind = "free"
            else:
                kind = "marked"
            found.append((text, before, kind))
        out[name] = found
    out["outside"] = [(OUTSIDE, "|", "free")]
    return out


def starts_as_line(word: str) -> bool:
    return common.glyphs(word)[0] in common.LINE_SIGNS


def account(ar_word: bool, unwritten_is_nothing: bool) -> None:
    found = classes(ar_word, unwritten_is_nothing)
    free = [(name, word, before) for name, words in found.items() for word, before, kind in words if kind == "free"]
    marked = [(name, word, before) for name, words in found.items() for word, before, kind in words if kind == "marked"]
    hits = [word for _, word, _ in free if starts_as_line(word)]
    print(f"words {len(free) + len(marked)}; no written mark before: {len(hits)} of {len(free)} begin with d y s t p; after a written mark: {sum(starts_as_line(word) for _, word, _ in marked)} of {len(marked)}")
    for name, words in found.items():
        here_free = [word for word, _, kind in words if kind == "free"]
        here_marked = [word for word, _, kind in words if kind == "marked"]
        print(f"  {name}: free {sum(map(starts_as_line, here_free))} of {len(here_free)}; marked {sum(map(starts_as_line, here_marked))} of {len(here_marked)}")
        print("     free, fits:    " + " ".join(word for word in here_free if starts_as_line(word)))
        print("     free, other:   " + " ".join(word for word in here_free if not starts_as_line(word)))
        print("     marked, fits:  " + " ".join(f"{word}(after {before})" for word, before, kind in words if kind == "marked" and starts_as_line(word)))
        print("     marked, other: " + " ".join(f"{word}(after {before})" for word, before, kind in words if kind == "marked" and not starts_as_line(word)))
    after_nothing = [(name, word, before) for name, word, before in free if before == "|" or before in common.NOT_WRITTEN]
    print(f"  after the start bar or after a sign the book does not write: {sum(starts_as_line(word) for _, word, _ in after_nothing)} of {len(after_nothing)}: " + " ".join(f"{word}(after {before})" for _, word, before in after_nothing))
    after_word = [(name, word, before) for name, word, before in free if before != "|" and before not in common.NOT_WRITTEN]
    print(f"  after a word: {sum(starts_as_line(word) for _, word, _ in after_word)} of {len(after_word)}")

    exact, at_least = exact_deal(found, len(hits))
    print(f"  deal 1 (words of a ring among its word places), exact: P(free hits >= {len(hits)}) = {exact:.5f} = {exact * DEALS:.0f} of {DEALS}; mean {at_least:.2f}")
    print(f"  deal 1 by {DEALS} deals: {dealt(found, len(hits), random.Random(1))} of {DEALS}")
    if unwritten_is_nothing:
        print(f"  deal 2 (groups of marks among the gaps, word order kept): {gaps_dealt(ar_word, len(hits), len(free), random.Random(2))}")


def exact_deal(found: dict, seen: int) -> tuple[float, float]:
    """
    Every ring by itself: K of its N words begin as a line start, n of its places are free; the number of
    line-start words on free places is hypergeometric, and the rings are independent.
    """
    law = {0: 1.0}
    for words in found.values():
        total = len(words)
        good = sum(starts_as_line(word) for word, _, _ in words)
        free = sum(kind == "free" for _, _, kind in words)
        here = {k: math.comb(good, k) * math.comb(total - good, free - k) / math.comb(total, free) for k in range(max(0, free - (total - good)), min(good, free) + 1)}
        joined: Counter = Counter()
        for (a, p), (b, q) in itertools.product(law.items(), here.items()):
            joined[a + b] += p * q
        law = dict(joined)
    return sum(p for k, p in law.items() if k >= seen), sum(k * p for k, p in law.items())


def dealt(found: dict, seen: int, rng: random.Random) -> int:
    count = 0
    for _ in range(DEALS):
        hits = 0
        for words in found.values():
            texts = [word for word, _, _ in words]
            rng.shuffle(texts)
            hits += sum(starts_as_line(text) for text, (_, _, kind) in zip(texts, words) if kind == "free")
        count += hits >= seen
    return count


def gaps_dealt(ar_word: bool, seen: int, free_seen: int, rng: random.Random) -> str:
    """
    Rings 1 and 3 only (ring 4 is mostly marks): the words keep their order round the ring, the groups of
    written marks are dealt among the gaps between the words. A word is free when its gap got no group.
    Counted: line-start words on free places, and the same as a share of the free places.
    """
    rings = {}
    for name in ("prstenec1", "prstenec3"):
        items = [item.text for item in common.ring(name)]
        words = [text for text in items if common.is_word(name, text, ar_word)]
        gaps = []
        group: list[str] = []
        for text in items:
            if common.is_word(name, text, ar_word):
                gaps.append(tuple(group))
                group = []
            else:
                group.append(text)
        gaps[0] = tuple(group) + gaps[0]
        written = [bool([mark for mark in gap if mark not in common.NOT_WRITTEN]) for gap in gaps]
        rings[name] = (words, written)
    real_hits = sum(starts_as_line(word) for words, written in rings.values() for word, has in zip(words, written) if not has)
    real_free = sum(not has for _, written in rings.values() for has in written)
    real_marked_hits = sum(starts_as_line(word) for words, written in rings.values() for word, has in zip(words, written) if has)
    as_many = 0
    for _ in range(DEALS):
        hits = 0
        for words, written in rings.values():
            dealt_gaps = written[:]
            rng.shuffle(dealt_gaps)
            hits += sum(starts_as_line(word) for word, has in zip(words, dealt_gaps) if not has)
        as_many += hits >= real_hits
    return f"rings 1 and 3: real {real_hits} of {real_free} free, {real_marked_hits} after a written mark; as many or more free hits in {as_many} of {DEALS} deals"


def transliteration_division() -> None:
    """
    The same count with the items as the transliteration divides them: sal y, dy das, s aiin apart, and
    vs, ar, yf, vo as words.
    """
    import f57v_turntable as turntable

    raw = turntable.ring_items()
    read = {("prstenec3", "ch'"): "sh", ("prstenec2", "I"): "c", ("prstenec4", "a"): "y", ("prstenec1", "g"): "m"}
    for ar_word in (False, True):
        print(f"\n=== division of the transliteration (sal y, dy das, s aiin; vs ar yf vo as words); ar of ring 4 a {'word' if ar_word else 'mark'} ===")
        found = {}
        for name in common.RING_NAMES:
            items = [read.get((name, text), text).strip("@;") for text, _, _ in raw[name]]

            def word(text: str) -> bool:
                return len(common.glyphs(text)) >= 2 and not text[0].isdigit() and (ar_word or not (name == "prstenec4" and text == "ar"))

            words = []
            for at, text in enumerate(items):
                if not word(text):
                    continue

                before = items[at - 1] if at else "|"
                kind = "free" if before == "|" or word(before) or before in common.NOT_WRITTEN else "marked"
                words.append((text, before, kind))
            found[name] = words
            print(f"  {name}: " + " ".join(f"{text}[{kind[0]}]" for text, _, kind in words))
        found["outside"] = [(OUTSIDE, "|", "free")]
        free = [word for words in found.values() for word, _, kind in words if kind == "free"]
        marked = [word for words in found.values() for word, _, kind in words if kind == "marked"]
        hits = sum(map(starts_as_line, free))
        print(f"  free {hits} of {len(free)}; marked {sum(map(starts_as_line, marked))} of {len(marked)}")
        exact, mean = exact_deal(found, hits)
        print(f"  deal 1 exact: P(>= {hits}) = {exact:.4f} ({exact * DEALS:.0f} of {DEALS}); mean {mean:.2f}")
        print(f"  deal 1 by {DEALS} deals: {dealt(found, hits, random.Random(3))} of {DEALS}")


if __name__ == "__main__":
    main()
