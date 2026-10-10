"""
The two-legged tall signs that are free to be k or t, and whether a line holds one of them.

Forced places (left out): the sign right after l, r, d, s, sh or after the start qo inside the word, and a
sign that starts a word standing after a word that ends in l. The rest is free: after o, y, e, ch, a, and a
sign that starts a word after any other end or starts the line.

1  The share of t by the glyph before the sign inside the word, every glyph with FLOOR places or more.
2  Lines (not first lines of paragraphs) with ENOUGH free signs or more that hold only k or only t, against
   the free signs of the page dealt anew among its free places (DEALS times); and neighbouring lines with the
   same majority of free signs, against the same deals.
3  Lines that hold p and no f: the t among their free signs against the other lines of the page.
4  Runs: going through the free signs of a page in reading order, how often the next free sign is the same as
   the one before it, by how far apart they stand (same word is impossible; same line; next line; two lines
   on), against the deals.

Form written; hands 1, 2, 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import random
import corpus
import metrics
import statistics
from collections import Counter
from collections import defaultdict

FORCING = ("l", "r", "d", "s", "sh")
FLOOR = 15
ENOUGH = 4
DEALS = 200

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(1)
    for hand in ("1", "2", "3"):
        pages = defaultdict(list)
        before = Counter()
        for paragraph in corpus.paragraph_tokens(hands=hand):
            for line in paragraph[1:]:
                words = [word for token in line for word in corpus.words_of(token, metrics.LAYERS["written"])]
                if words:
                    pages[line[0].page].append(words)
                    for word in words:
                        for place, glyph in enumerate(word):
                            if glyph in ("k", "t") and place:
                                before[word[place - 1], glyph] += 1
        print(f"\n########## hand {hand}: {sum(len(lines) for lines in pages.values())} lines on {len(pages)} pages")
        keys = Counter()
        for (key, _), times in before.items():
            keys[key] += times
        print("  share of t by the glyph before the sign inside the word: " + "  ".join(f"{key} {before[key, 't']}/{times}" for key, times in keys.most_common() if times >= FLOOR))

        free = {page: [free_signs(words) for words in lines] for page, lines in pages.items()}
        kinds = {page: [kind(words) for words in lines] for page, lines in pages.items()}
        total = [sign for lines in free.values() for line in lines for sign in line]
        print(f"  free signs: {len(total)}, t {total.count('t')} ({total.count('t') / len(total):.3f})")
        seen = measured(free, kinds)
        dealt = []
        for _ in range(DEALS):
            again = {}
            for page, lines in free.items():
                pool = [sign for line in lines for sign in line]
                rng.shuffle(pool)
                taken = iter(pool)
                again[page] = [[next(taken) for _ in line] for line in lines]
            dealt.append(measured(again, kinds))
        for name in seen:
            others = [deal[name] for deal in dealt]
            print(f"  {name}: {seen[name]}; dealt anew within the page: mean {statistics.mean(others):.1f}, least {min(others)}, most {max(others)}")


def kind(words: list[Word]) -> str:
    glyphs = {glyph for word in words for glyph in word}
    p, f = bool(glyphs & {"p", "cph"}), bool(glyphs & {"f", "cfh"})
    return "p" if p and not f else "f" if f and not p else "both" if p else "plain"


def free_signs(words: list[Word]) -> list[str]:
    found = []
    for number, word in enumerate(words):
        for place, glyph in enumerate(word):
            if glyph not in ("k", "t"):
                continue

            if place == 0:
                if number and words[number - 1][-1] == "l":
                    continue
            elif word[place - 1] in FORCING or word[:place] == ("q", "o"):
                continue
            found.append(glyph)
    return found


def measured(free: dict[str, list[list[str]]], kinds: dict[str, list[str]]) -> dict[str, int]:
    out = Counter()
    for page, lines in free.items():
        for line, own in zip(lines, kinds[page]):
            if len(line) >= ENOUGH:
                out[f"lines with {ENOUGH}+ free signs"] += 1
                out[f"lines with {ENOUGH}+ free signs that hold one sign only"] += len(set(line)) == 1
            if own == "p":
                out["free signs in lines with p and no f"] += len(line)
                out["t among the free signs of lines with p and no f"] += line.count("t")
            if own == "f":
                out["free signs in lines with f and no p"] += len(line)
                out["t among the free signs of lines with f and no p"] += line.count("t")
            for one, other in zip(line, line[1:]):
                out["next free sign in the same line"] += 1
                out["next free sign in the same line is the same"] += one == other
        for one, other in zip(lines, lines[1:]):
            if one and other:
                out["last free sign of a line and first of the next"] += 1
                out["last free sign of a line and first of the next are the same"] += one[-1] == other[0]
            first, second = majority(one), majority(other)
            if len(one) >= 2 and len(other) >= 2 and "even" not in (first, second):
                out["neighbouring lines with a majority each"] += 1
                out["neighbouring lines with the same majority"] += first == second
        for one, other in zip(lines, lines[2:]):
            first, second = majority(one), majority(other)
            if len(one) >= 2 and len(other) >= 2 and "even" not in (first, second):
                out["lines two apart with a majority each"] += 1
                out["lines two apart with the same majority"] += first == second
    return dict(sorted(out.items()))


def majority(signs: list[str]) -> str:
    k, t = signs.count("k"), signs.count("t")
    return "k" if k > t else "t" if t > k else "even"


if __name__ == "__main__":
    main()
