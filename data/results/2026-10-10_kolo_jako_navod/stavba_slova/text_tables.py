"""
The regularity 'how a word is built' written as the tables that are then looked for on the wheel of f57v.

Table A  what stands before the tall sign that opens the body of a word: nothing, o, qo, y, l, d, r, s, ch,
         sh, e (first glyph(s) of the word up to its first tall sign, when nothing else stands there).
Table B  for words that begin with l, d, r and a tall sign: the last glyph of the word before it on the line,
         next to the same for words that begin with o and a tall sign (is l/d/r before a tall sign what the
         text writes after a word in -o?).
Table C  count of e against the back piece (words that are one setting of the ten places).
Table D  the front piece with the start taken off (what is left to carry anything once the start is glue).

Hands 1 (wrote the wheel), 4 (circles and rays), 5 (wrote f66r), 2 and 3; text as written and cut into
standing words. Nothing is merged. Pages f57v and f66r are left out of the text.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/text_tables.py
"""

from __future__ import annotations

from collections import Counter

import corpus
from wheel import three

TALL = ("k", "t", "p", "f")
FORMS = (("as written", ()), ("standing words", ("noise", "letters", "standing")))
GROUPS = (("1", "P"), ("4", "CR"), ("5", "P"), ("23", "P"))
LEFT_OUT = {"f57v", "f66r"}
STARTS = ("qo", "o", "q", "d", "y", "s")


def lines_of(layers: tuple[str, ...], kind: str, hands: str) -> list[list[str]]:
    found: dict[tuple[str, str], list[str]] = {}
    for token in corpus.tokens():
        if token.page in LEFT_OUT or token.kind not in kind or token.hand not in hands:
            continue
        words = ["".join(word) for word in corpus.words_of(token, layers)]
        found.setdefault((token.page, token.locus), []).extend(word for word in words if word and "?" not in word)
    return list(found.values())


def glyphs(word: str) -> list[str]:
    out, at = [], 0
    while at < len(word):
        for piece in ("ckh", "cth", "cph", "cfh", "ch", "sh"):
            if word.startswith(piece, at):
                out.append(piece)
                at += len(piece)
                break
        else:
            out.append(word[at])
            at += 1
    return out


def before_tall(word: str) -> str | None:
    """
    What stands in the word before its first tall sign, when that is at most two glyphs; None otherwise.
    """
    cut = glyphs(word)
    for place, glyph in enumerate(cut[:3]):
        if glyph in TALL:
            return "".join(cut[:place]) or "-"
    return None


def main() -> None:
    for form, layers in FORMS:
        for hands, kind in GROUPS:
            lines = lines_of(layers, kind, hands)
            words = [word for line in lines for word in line]
            print(f"\n== {form}, hand {hands} ({'circles and rays' if kind == 'CR' else 'paragraphs'}): {len(words)} words on {len(lines)} lines")
            fronts = Counter(before_tall(word) for word in words)
            fronts.pop(None, None)
            total = sum(fronts.values())
            print(f"  A. before the first tall sign ({total} words whose body opens with a tall sign):")
            print("     " + "  ".join(f"{front} {count} ({100 * count / total:.1f} %)" for front, count in fronts.most_common(14)))
            for sign in ("l", "d", "r"):
                print(f"     {sign}: {fronts[sign]} words, e.g. " + ", ".join(f"{word} {count}" for word, count in Counter(word for word in words if before_tall(word) == sign).most_common(6)))
            ends: dict[str, Counter] = {front: Counter() for front in ("o", "qo", "y", "l", "d", "r", "-")}
            every = Counter()
            for line in lines:
                for before, word in zip(line, line[1:]):
                    last = glyphs(before)[-1]
                    every[last] += 1
                    front = before_tall(word)
                    if front in ends:
                        ends[front][last] += 1
            everything = sum(every.values())
            print("  B. last glyph of the word before (share, and times the share after any word):")
            for front, seen in ends.items():
                total = sum(seen.values())
                if total < 8:
                    print(f"     before {front}+tall: {total} words that follow a word")
                    continue
                print(f"     before {front}+tall ({total}): " + "  ".join(f"-{last} {count} ({100 * count / total:.0f} %, {(count / total) / (every[last] / everything):.1f}x)" for last, count in seen.most_common(6)))
            cut = [three(word) for word in words]
            fits = [c for c in cut if c]
            runs = Counter(len(c[1]) for c in fits)
            print(f"  C. one setting: {len(fits)} words ({100 * len(fits) / len(words):.1f} %); count of e 0/1/2/3: " + " / ".join(f"{100 * runs[n] / len(fits):.1f}" for n in range(4)))
            backs = Counter(c[2] or "-" for c in fits)
            shown = [back for back, _ in backs.most_common(12)]
            print("     back piece:      " + " ".join(f"{back:>6s}" for back in shown))
            for run in range(4):
                row = Counter(c[2] or "-" for c in fits if len(c[1]) == run)
                total = sum(row.values()) or 1
                print(f"     {run} e ({total:5d}):  " + " ".join(f"{100 * row[back] / total:6.1f}" for back in shown))
            bare = Counter()
            for c in fits:
                front = c[0]
                for start in STARTS:
                    if front.startswith(start) and len(front) > len(start):
                        front = front[len(start) :]
                        break
                else:
                    if front in STARTS:
                        front = ""
                bare[front or "-"] += 1
            total = sum(bare.values())
            print(f"  D. front piece with the start taken off: {len(bare)} different; " + "  ".join(f"{front} {100 * count / total:.1f}" for front, count in bare.most_common(14)))


if __name__ == "__main__":
    main()
