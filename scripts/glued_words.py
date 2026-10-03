"""
Are the words written together a slip of the scribe, or a way of spacing? (RemoteFox, 3 Oct 2026)

A quarter of the words do not fit the pattern front piece + count of e + back piece, and most of them can be
cut into two words that do (FAKTA A16). A slip would glue anything to anything, whatever it is; a habit of
spacing would glue certain pieces and leave others apart. On the paragraph text of hands 2 and 3 as
transcribed, with the two kinds of space of the transliteration kept apart (sure "." and uncertain ","):

pieces    For the short pieces that stand before a word of the pattern (l, ol, r, or, ar, al...): how often the
          piece is written together with the word, how often apart with a sure space and with an uncertain one.
length    The shorter of the two pieces of the words that can be cut, in glyphs.
full      Two common words of three glyphs and more next to each other: how often they are written as one.
resplit   The vocabulary of the first SIZE words as written, and with every word outside the pattern cut back
          into its two pieces: different words, share written once, length. This is what a machine that writes
          one setting a word should be compared with if the gluing is spacing.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glued_words.py > glued_words_run.txt
"""

from __future__ import annotations

import re
import statistics
from pathlib import Path
from lines import GLYPHS
from slot_rings import cut
from q_marker import LOCUS
from q_marker import PAGE_VAR
from collections import Counter
from q_marker import PAGE_HEADER

HANDS = ("2", "3")
SIZE = 20000
PIECES = ("l", "ol", "r", "or", "s", "ar", "al", "o", "y", "d", "ch", "sh")
COMMON = 20
FULL = 3

Word = tuple[str, ...]
Line = tuple[list[Word], list[str]]


def main() -> None:
    lines = paragraph_lines()
    words = [w for line, _ in lines for w in line if w]
    counts = Counter(words)
    outside = [w for w in words if not fits(w)]
    spaces = [s for _, seps in lines for s in seps]
    print(f"hands {' and '.join(HANDS)}: {len(words)} words, {len(outside)} outside the pattern ({len(outside) / len(words):.0%}); uncertain spaces {spaces.count(',') / len(spaces):.1%}")
    pieces(lines, counts)
    length(outside)
    full(lines, counts)
    resplit(words[:SIZE])


def paragraph_lines() -> list[Line]:
    out, hand = [], None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H")
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or hand not in HANDS:
            continue

        body = re.sub(r"<[^>]*>|\{[^}]*\}|\[[^\]]*\]|[!%@*=-]", "", locus.group(6))
        parts = re.split(r"([.,])", body)
        out.append(([tuple(GLYPHS.findall(w)) for w in parts[0::2]], parts[1::2]))
    return out


def fits(word: Word) -> bool:
    return bool(word) and cut(word) is not None


def pieces(lines: list[Line], counts: Counter) -> None:
    print("\n  pieces: a short piece before a word of the pattern, written together / apart with a sure space / apart with an uncertain space")
    for name in PIECES:
        piece = tuple(GLYPHS.findall(name))
        together = sum(n for w, n in counts.items() if not fits(w) and w[: len(piece)] == piece and fits(w[len(piece) :]))
        sure = unsure = 0
        for words, seps in lines:
            for a, b, space in zip(words, words[1:], seps):
                if a == piece and fits(b) and not fits(piece + b):
                    sure += space == "."
                    unsure += space == ","
        whole = together + sure + unsure
        print(f"    {name:<3} {together:>5} / {sure:>4} / {unsure:>4}   together {together / whole:.0%}; of the spaces uncertain {unsure / max(sure + unsure, 1):.0%}")


def cuts_of(word: Word) -> list[int]:
    return [k for k in range(1, len(word)) if fits(word[:k]) and fits(word[k:])]


def best_cut(word: Word) -> int | None:
    found = cuts_of(word)
    return min(found, key=lambda k: min(k, len(word) - k)) if found else None


def length(outside: list[Word]) -> None:
    shorter = Counter()
    for word in set(outside):
        k = best_cut(word)
        if k is not None:
            shorter[min(min(k, len(word) - k), 4)] += 1
    total = sum(shorter.values())
    print(f"\n  length: {total} of the {len(set(outside))} different words outside the pattern can be cut; the shorter piece has " + ", ".join(f"{n}{'+' if n == 4 else ''} glyphs {c / total:.0%}" for n, c in sorted(shorter.items())))


def full(lines: list[Line], counts: Counter) -> None:
    common = {w for w, n in counts.items() if n >= COMMON and len(w) >= FULL and fits(w)}
    together = sum(n for w, n in counts.items() if any(w[:k] in common and w[k:] in common for k in range(FULL, len(w) - FULL + 1)))
    apart = sum(1 for words, _ in lines for a, b in zip(words, words[1:]) if a in common and b in common)
    print(f"\n  full: two common words ({FULL}+ glyphs, {COMMON}+ times) next to each other {apart} times, written as one {together} times ({together / (apart + together):.1%})")


def resplit(words: list[Word]) -> None:
    cut_back, left = [], 0
    for word in words:
        k = None if fits(word) else best_cut(word)
        if k is None:
            cut_back.append(word)
            left += not fits(word)
        else:
            cut_back += [word[:k], word[k:]]
    print(f"\n  resplit: first {len(words)} words; {left} words ({left / len(words):.1%}) are outside the pattern and cannot be cut")
    for label, text in (("as written", words), ("words outside the pattern cut back", cut_back[: len(words)]), ("the same without the words that cannot be cut", [w for w in cut_back if fits(w)][: len(words)])):
        seen = Counter(text)
        lengths = [len(w) for w in text]
        print(f"    {label:<46} {len(text):>6} words, {len(seen):>5} different, {sum(1 for n in seen.values() if n == 1) / len(seen):.0%} once, length {statistics.fmean(lengths):.2f} ± {statistics.pstdev(lengths):.2f}")


if __name__ == "__main__":
    main()
