"""
Second count, the places where my numbers and the numbers of the report differ: the same counts under the
definitions of the first agent, written anew (not its code), to see that the definition is the whole
difference.

  one run     what stands before and after the run, only words with exactly one run of e
  descents    a descent that may start with three or more, lines of four words and more
  joined      two curves after the tall sign, ee not followed by e against a bench, in paragraph loci and in
              all loci of the hand
  line        mean curves along the line in lines of six words and more
  circles     circular texts of eight words and more
  p, f        the words where p or f stands right before e
  in a page   a-forms of one line agreeing in their strokes, against the forms of the page dealt anew

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import random
import label_pages
import wheel_common as common
from collections import Counter
from collections import defaultdict

HANDS = ("1", "2", "3", "4", "5")
DEALS = 200
WINDOW = 6

Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    rng = random.Random(27)
    text = {hand: [list(line.words) for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith("P") and line.words] for hand in HANDS}
    everything = {hand: [list(line.words) for page in pages.values() if page.hand == hand for line in page.lines if line.words] for hand in HANDS}

    print("## one run: only words with exactly one run of e (e / ee / eee)")
    for name, lines in (("2+3", text["2"] + text["3"]), ("1", text["1"])):
        before, after = defaultdict(Counter), defaultdict(Counter)
        for line in lines:
            for word in line:
                runs = [(place, length) for place, length in runs_of(word)]
                if len(runs) != 1:
                    continue

                place, length = runs[0]
                before[word[place - 1] if place else "(start)"][length] += 1
                after["".join(word[place + length :])][length] += 1
        print(f"  hands {name}: " + "; ".join(f"after {sign} {before[sign][1]}/{before[sign][2]}/{before[sign][3]}" for sign in ("k", "t", "ch", "sh")))
        print(f"  hands {name}: " + "; ".join(f"before -{rest} {after[rest][1]}/{after[rest][2]}/{after[rest][3]}" for rest in ("y", "dy", "ol", "or", "s")))
    print()

    print("## descents that may start with three or more, lines of four words and more")
    for hand in ("1", "2", "3", "5"):
        lines = [line for line in text[hand] if len(line) >= 4]
        found = sum(descends(line) for line in lines)
        dealt = [sum(descends(rng.sample(line, len(line))) for line in lines) for _ in range(DEALS)]
        print(f"  hand {hand}: {found} of {len(lines)} lines; words of every line in a new order: mean {sum(dealt) / DEALS:.1f}, as many or more in {sum(d >= found for d in dealt)} of {DEALS}")
    print()

    print("## joined against loose after the tall sign (bench against ee not followed by e)")
    for hand in HANDS:
        told = []
        for label, lines in (("paragraph loci", text[hand]), ("all loci", everything[hand])):
            counts = Counter()
            for line in lines:
                for word in line:
                    joined = "".join(word)
                    for tall in "kt":
                        counts[tall, "ee"] += len(re.findall(tall + r"ee(?!e)", joined))
                        counts[tall, "bench"] += len(re.findall(tall + r"(?:ch|sh)", joined))
            told.append(f"{label}: after t {counts['t', 'bench']} of {counts['t', 'bench'] + counts['t', 'ee']} ({share(counts['t', 'bench'], counts['t', 'ee'])}), after k {counts['k', 'bench']} of {counts['k', 'bench'] + counts['k', 'ee']} ({share(counts['k', 'bench'], counts['k', 'ee'])})")
        print(f"  hand {hand}: " + "; ".join(told))
    print()

    print("## mean curves along the line, lines of six words and more (1 to 6 | the last two)")
    for hand in ("1", "2", "3", "5"):
        lines = [[common.curves(word, 2, 2) for word in line] for line in text[hand] if len(line) >= 6]
        print(f"  hand {hand} ({len(lines)} lines): " + " ".join(f"{sum(line[i] for line in lines) / len(lines):.2f}" for i in range(6)) + " ... " + " ".join(f"{sum(line[-i] for line in lines) / len(lines):.2f}" for i in (2, 1)))
    print()

    print("## circles of eight words and more (kind C, f57v left out)")
    down = up = pairs = texts = 0
    for page in pages.values():
        if page.name == "f57v":
            continue

        for line in page.lines:
            if line.kind[0] != "C" or len(line.words) < 8:
                continue

            counts = [common.curves(word, 2, 2) for word in line.words]
            texts += 1
            pairs += len(counts) - 1
            down += sum(b - a == -1 for a, b in zip(counts, counts[1:]))
            up += sum(b - a == 1 for a, b in zip(counts, counts[1:]))
    print(f"  texts {texts}, pairs {pairs}, one down {down}, one up {up}")
    print()

    print("## words where p or f stands right before e (paragraph loci, every hand)")
    for hand in HANDS:
        found = Counter("".join(word) for line in text[hand] for word in line if re.search(r"(?<!c)[pf]e", "".join(word)))
        print(f"  hand {hand}: {dict(found) or '-'}")
    print()

    print("## in a page: ain / aiin of one line agreeing, against the forms of the page dealt anew among their places")
    for hand in ("1", "2", "3"):
        by_page = defaultdict(list)
        for page in pages.values():
            if page.hand != hand:
                continue

            for line in page.lines:
                if not line.kind.startswith("P"):
                    continue

                forms = [len(word[-2]) for word in line.words if len(word) >= 3 and word[-3] == "a" and word[-1] == "n" and word[-2] in ("i", "ii")]
                by_page[page.name].append(forms)
        found = agreeing(by_page)
        dealt = []
        for _ in range(100):
            mixed = {}
            for name, lines in by_page.items():
                pool = [form for line in lines for form in line]
                rng.shuffle(pool)
                mixed[name] = [[pool.pop() for _ in line] for line in lines]
            dealt.append(agreeing(mixed)[1])
        print(f"  hand {hand}: pairs in one line {found[0]}, agreeing {found[1]} ({found[1] / found[0]:.1%}); dealt anew inside the page {sum(dealt) / len(dealt):.1f} ({sum(dealt) / len(dealt) / found[0]:.1%})")


def runs_of(word: Word) -> list[tuple[int, int]]:
    out, place = [], 0
    while place < len(word):
        if word[place] != "e":
            place += 1
            continue

        end = place
        while end < len(word) and word[end] == "e":
            end += 1
        out.append((place, end - place))
        place = end
    return out


def descends(line: list[Word]) -> bool:
    counts = [min(common.curves(word, 2, 2), 3) for word in line]
    raw = [common.curves(word, 2, 2) for word in line]
    for start in range(len(counts)):
        if counts[start] < 3:
            continue

        seen = {3}
        for place in range(start + 1, min(start + WINDOW, len(counts))):
            if raw[place] > raw[place - 1]:
                break

            seen.add(counts[place])
            if seen == {0, 1, 2, 3}:
                return True
    return False


def share(one: int, other: int) -> str:
    return f"{one / (one + other):.1%}" if one + other else "-"


def agreeing(by_page: dict[str, list[list[int]]]) -> tuple[int, int]:
    pairs = same = 0
    for lines in by_page.values():
        for forms in lines:
            for i, a in enumerate(forms):
                for b in forms[i + 1 :]:
                    pairs += 1
                    same += a == b
    return pairs, same


if __name__ == "__main__":
    main()
