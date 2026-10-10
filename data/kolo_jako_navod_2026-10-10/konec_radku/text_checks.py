"""
Looks into the text that the wheel asks for: do the two kinds of closing form of a line (M: last word ends
in m or g; Y: last word ends in ly or ry) take turns down the lines of a paragraph, as they take turns round
the wheel, and on which line of a paragraph do they stand?

Counted   1  the line of the paragraph (first, second ... and last, last but one) on which M and Y stand
          2  parity of the line number in the paragraph
          3  for lag 1 to 6: how often line n+lag is M or Y when line n is M or Y; beside it the same with the
             lines of every paragraph dealt anew SHUFFLES times (mean, and how many deals reach the count)
          4  families of the words of the wheel that stand at its seams: every word of the text with the rest
             edam / edar / edal and aram / arar / aral, with how often it is last in its line
Text      paragraphs as written, unreadable words dropped, lines of at least two words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import random
import corpus
from collections import Counter

SHUFFLES = 500
LAGS = range(1, 7)
HANDS = (("1", "hand 1"), ("23", "hands 2 3"), (None, "all hands"))
FAMILIES = ("edam", "edar", "edal", "aram", "arar", "aral", "kedam", "kedar", "odam", "odar", "odal")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(57)
    for hands, name in HANDS:
        paragraphs = [[line for line in paragraph if len(line) >= 2] for paragraph in corpus.paragraphs(("unreadable",), hands=hands)]
        kinds = [[kind_of(line[-1]) for line in paragraph] for paragraph in paragraphs if len(paragraph) >= 2]
        flat = [kind for paragraph in kinds for kind in paragraph]
        print(f"\n########## {name}: {len(kinds)} paragraphs of at least two lines, {len(flat)} lines; M {flat.count('M')} ({flat.count('M') / len(flat):.1%}), Y {flat.count('Y')} ({flat.count('Y') / len(flat):.1%})")

        print("\n  1  share of lines that are M / Y by the place of the line in its paragraph (paragraphs of at least four lines)")
        long = [paragraph for paragraph in kinds if len(paragraph) >= 4]
        for label, pick in (("first", lambda p: [p[0]]), ("second", lambda p: [p[1]]), ("third", lambda p: [p[2]]), ("inner", lambda p: p[3:-2]), ("last but one", lambda p: [p[-2]]), ("last", lambda p: [p[-1]])):
            taken = [kind for paragraph in long for kind in pick(paragraph)]
            print(f"     {label:13} {len(taken):5} lines   M {taken.count('M') / len(taken):6.1%}   Y {taken.count('Y') / len(taken):6.1%}")

        print("\n  2  parity of the line number in the paragraph (1 = first line): M and Y on odd lines / all M and Y; share of odd lines among all lines")
        odd = [kind for paragraph in kinds for number, kind in enumerate(paragraph, 1) if number % 2]
        print(f"     odd lines {len(odd)} of {len(flat)} ({len(odd) / len(flat):.1%});  M on odd {odd.count('M')} of {flat.count('M')} ({odd.count('M') / flat.count('M'):.1%});  Y on odd {odd.count('Y')} of {flat.count('Y')} ({odd.count('Y') / flat.count('Y'):.1%})")

        print(f"\n  3  line n is A, line n+lag is B: count | mean of {SHUFFLES} deals of the lines inside their paragraphs | deals with at least the count")
        dealt = []
        for _ in range(SHUFFLES):
            again = [rng.sample(paragraph, len(paragraph)) for paragraph in kinds]
            dealt.append({(a, b, lag): followed(again, a, b, lag) for a in "MY" for b in "MY" for lag in LAGS})
        for a in "MY":
            for b in "MY":
                cells = []
                for lag in LAGS:
                    seen = followed(kinds, a, b, lag)
                    deals = [deal[a, b, lag] for deal in dealt]
                    cells.append(f"lag {lag}: {seen:4} | {sum(deals) / len(deals):6.1f} | {sum(deal >= seen for deal in deals):3}")
                print(f"     {a} then {b}   " + "   ".join(cells))

    print("\n########## 4  families of the wheel words at the seams, all hands, every locus of paragraphs")
    lines = [line for paragraph in corpus.paragraphs(("unreadable",)) for line in paragraph if len(line) >= 2]
    for family in FAMILIES:
        found = Counter()
        last = Counter()
        for line in lines:
            for place, word in enumerate(line):
                text = "".join(word)
                if text.endswith(family):
                    found[text] += 1
                    last[text] += place == len(line) - 1
        total, at_end = sum(found.values()), sum(last.values())
        shown = "  ".join(f"{word} {last[word]}/{times}" for word, times in found.most_common(14))
        print(f"     -{family:6} {at_end:3} last of {total:3} ({at_end / total:.0%})   {shown}" if total else f"     -{family:6} none")


def kind_of(word: Word) -> str:
    if word[-1] in ("m", "g"):
        return "M"

    if word[-1] == "y" and len(word) > 1 and word[-2] in ("l", "r"):
        return "Y"

    return "o"


def followed(paragraphs: list[list[str]], first: str, second: str, lag: int) -> int:
    return sum(a == first and b == second for paragraph in paragraphs for a, b in zip(paragraph, paragraph[lag:]))


if __name__ == "__main__":
    main()
