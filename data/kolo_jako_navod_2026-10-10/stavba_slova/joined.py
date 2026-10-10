"""
Is a mark (or a group of marks) of rings 1 and 3 of the wheel of f57v a piece of the word next to it, written apart?

For every group of marks: the group, its last mark and its first mark written together with the word that
follows, and the word before written together with the group, its first mark and its last mark. A joined form
counts when the book (every locus but f57v) writes it as a word: as written, and with the free shapes folded
(t as k, f as p, sh as ch, cth as ckh, cfh as cph, runs of i as one). Beside every count: how often the same
count comes when the marks keep their places and the words of the ring are dealt anew over the word places.

Second look: a word that the book writes nowhere else, with its first glyph taken off, or its last: is the
rest a word of the book (ddal > dal)? Beside it the same for words the book writes once (hand 1, hand 4).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/joined.py
"""

from __future__ import annotations

import random
import re
from collections import Counter

import corpus
from wheel import pack

DEALS = 5000
SPECIAL = re.compile(r"\d")


def folded(word: str) -> str:
    word = word.replace("cth", "ckh").replace("cfh", "cph").replace("sh", "ch").replace("t", "k").replace("f", "p")
    return re.sub(r"i+", "i", word)


def book() -> tuple[Counter, Counter, dict[str, list[str]]]:
    seen, seen_folded, where = Counter(), Counter(), {}
    for token in corpus.tokens():
        if token.page == "f57v":
            continue
        for word in corpus.words_of(token, ()):
            text = "".join(word)
            if not text or "?" in text:
                continue
            seen[text] += 1
            seen_folded[folded(text)] += 1
            where.setdefault(text, []).append(f"{token.page}.{token.locus}")
    return seen, seen_folded, where


def entries(ring: list[dict]) -> list[tuple[str | None, list[str], str | None]]:
    """
    Every group of marks with the word before it and the word after it (None at another group or at the bar).
    """
    out, at = [], 0
    while at < len(ring):
        if ring[at]["kind"] != "mark":
            at += 1
            continue
        end = at
        while end + 1 < len(ring) and ring[end + 1]["kind"] == "mark":
            end += 1
        before = ring[at - 1]["text"] if at > 0 else None
        after = ring[end + 1]["text"] if end + 1 < len(ring) else None
        out.append((before, [item["text"] for item in ring[at : end + 1]], after))
        at = end + 1
    return out


def main() -> None:
    rng = random.Random(1757)
    seen, seen_folded, where = book()
    wheel = pack()
    views = (
        ("group + word after", lambda b, g, a: "".join(g) + a if a else None),
        ("last mark + word after", lambda b, g, a: g[-1] + a if a else None),
        ("first mark + word after", lambda b, g, a: g[0] + a if a and len(g) > 1 else None),
        ("word before + group", lambda b, g, a: b + "".join(g) if b else None),
        ("word before + first mark", lambda b, g, a: b + g[0] if b else None),
        ("word before + last mark", lambda b, g, a: b + g[-1] if b and len(g) > 1 else None),
    )
    for name, view in views:
        print(f"\n== {name}")
        total = hits = hits_folded = 0
        for ring_name in ("ring1", "ring3"):
            for before, group, after in entries(wheel[ring_name]):
                if any(SPECIAL.search(mark) or "v" in mark or "x" in mark for mark in group):
                    continue
                joined = view(before, group, after)
                if joined is None:
                    continue
                total += 1
                plain, fold = seen[joined], seen_folded[folded(joined)]
                hits += plain > 0
                hits_folded += fold > 0
                place = ", ".join(where.get(joined, [])[:4])
                print(f"  {ring_name} {before or '|':10s} [{' '.join(group):6s}] {after or '|':10s} -> {joined:14s} as written {plain:3d}   folded {fold:3d}   {place}")
        dealt_plain, dealt_folded = [], []
        for _ in range(DEALS):
            count_plain = count_folded = 0
            for ring_name in ("ring1", "ring3"):
                ring = [dict(item) for item in wheel[ring_name]]
                places = [n for n, item in enumerate(ring) if item["kind"] == "word"]
                texts = [ring[n]["text"] for n in places]
                rng.shuffle(texts)
                for n, text in zip(places, texts):
                    ring[n]["text"] = text
                for before, group, after in entries(ring):
                    if any(SPECIAL.search(mark) or "v" in mark or "x" in mark for mark in group):
                        continue
                    joined = view(before, group, after)
                    if joined is None:
                        continue
                    count_plain += seen[joined] > 0
                    count_folded += seen_folded[folded(joined)] > 0
            dealt_plain.append(count_plain)
            dealt_folded.append(count_folded)
        print(f"  in the book: {hits} of {total} as written (words dealt anew: mean {sum(dealt_plain) / DEALS:.2f}, at least {hits} in {sum(d >= hits for d in dealt_plain)} of {DEALS}); folded {hits_folded} of {total} (mean {sum(dealt_folded) / DEALS:.2f}, at least {hits_folded} in {sum(d >= hits_folded for d in dealt_folded)} of {DEALS})")

    print("\n== words of the wheel the book writes nowhere else: first glyph off, last glyph off")
    own = [item["text"] for ring_name in ("ring1", "ring3", "ring4") for item in wheel[ring_name] if item["kind"] == "word" and not seen[item["text"]]]
    report(own, seen, show=True)
    for hands, kind in (("1", "P"), ("4", "CR"), ("23", "P")):
        counts = Counter()
        for token in corpus.tokens():
            if token.page != "f57v" and token.kind in kind and token.hand in hands:
                for word in corpus.words_of(token, ()):
                    text = "".join(word)
                    if text and "?" not in text:
                        counts[text] += 1
        once = [word for word, count in counts.items() if count == 1 and seen[word] == 1 and len(word) >= 4]
        print(f"  words written once in the book, hand {hands} ({'circles and rays' if kind == 'CR' else 'paragraphs'}):")
        report(once, seen, show=False)


def first_off(word: str) -> str:
    for piece in ("ckh", "cth", "cph", "cfh", "ch", "sh"):
        if word.startswith(piece):
            return word[len(piece) :]
    return word[1:]


def last_off(word: str) -> str:
    return word[:-1]


def report(words: list[str], seen: Counter, show: bool) -> None:
    front = [(word, first_off(word)) for word in words if seen[first_off(word)] >= 2]
    back = [(word, last_off(word)) for word in words if seen[last_off(word)] >= 2]
    print(f"     {len(words)} words; without the first glyph a word the book writes at least twice: {len(front)} ({100 * len(front) / len(words):.0f} %); without the last glyph: {len(back)} ({100 * len(back) / len(words):.0f} %)")
    if show:
        print("     first off: " + ", ".join(f"{word} > {rest} ({seen[rest]})" for word, rest in front))
        print("     last off:  " + ", ".join(f"{word} > {rest} ({seen[rest]})" for word, rest in back))
        print("     neither:   " + ", ".join(word for word in words if seen[first_off(word)] < 2 and seen[last_off(word)] < 2))


if __name__ == "__main__":
    main()
