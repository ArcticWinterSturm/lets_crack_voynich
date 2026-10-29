"""
Second count of the ledgers of the hypotheses of the report 'pocty' (the parts not covered by a, b, c, d).

  descents    lines that hold a whole descent 3 .. 2 .. 1 .. 0 with no rise, inside six neighbouring words,
              by hand, against the words of every line in a new order
  leaf        f66r line by line: the counts of the words, lines with a whole descent, first words with a long
              run against the other words
  circles     the texts of the book written in a circle (loci of kind C), every one a ring: steps one down
              and one up between neighbours
  zero        is the tall sign of neighbours changed more often across a word with no curve
  e-only      the steps when only the run of e is counted
  strokes     forms of the a family on the wheel; strokes at the end of the word by hand; the share of aiin
              against the share of air and aiir by sheet and by page; the forms on f66r paragraph by paragraph
  variants    counts of the table of the text under other definitions (to find the definition of the report)

Text: raw transcription (label_pages.read). Curves: e one, a bench two, a bench with a tall sign inside two.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import math
import random
import label_pages
import wheel_common as common
from collections import Counter
from collections import defaultdict

DEALS = 200
WINDOW = 6
HANDS = ("1", "2", "3", "4", "5")
LEAF_PARAGRAPHS = {"1": range(50, 57), "2": range(57, 63), "3": range(63, 67), "4": range(67, 70), "5": range(70, 82)}

Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    hands = {hand: [list(line.words) for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith("P") and line.words] for hand in HANDS}
    rng = random.Random(66)

    print("## descents: lines with a whole descent 3 .. 2 .. 1 .. 0 and no rise inside six neighbouring words")
    for hand in ("1", "2", "3", "5"):
        lines = hands[hand]
        found = sum(has_descent(line) for line in lines)
        dealt = [sum(has_descent(rng.sample(line, len(line))) for line in lines) for _ in range(DEALS)]
        print(f"  hand {hand}: {found} of {len(lines)} lines; words of every line in a new order: mean {sum(dealt) / DEALS:.1f}, as many or more in {sum(d >= found for d in dealt)} of {DEALS} deals")
    print()

    print("## leaf f66r: counts of the words line by line")
    leaf = [line for line in pages["f66r"].lines if line.kind.startswith("P") and line.words]
    long_first = long_other = other = 0
    for line in leaf:
        counts = [count(word) for word in line.words]
        first = line.words[0]
        long_first += common.run_of_e(first) >= 2
        long_other += sum(common.run_of_e(word) >= 2 for word in line.words[1:])
        other += len(line.words) - 1
        mark = "  DESCENT" if has_descent(list(line.words)) else ""
        print(f"  {line.locus}: {' '.join(''.join(word) for word in line.words)}\n      {' '.join(map(str, counts))}{mark}")
    print(f"  lines {len(leaf)}; first word with ee or eee in {long_first}; other words with ee or eee {long_other} of {other}")
    print(f"  first words with a long run: {[''.join(line.words[0]) for line in leaf if common.run_of_e(line.words[0]) >= 2]}")
    print()

    print("## circles: every locus written in a circle as one ring of words")
    for kinds, label in (("C", "kind C"), ("CR", "kinds C and R")):
        down = up = pairs = texts = 0
        by_hand = defaultdict(lambda: [0, 0, 0, 0])
        for page in pages.values():
            if page.name == "f57v":
                continue

            for line in page.lines:
                if line.kind[0] not in kinds or len(line.words) < 2:
                    continue

                counts = [count(word) for word in line.words]
                steps = list(zip(counts, counts[1:]))
                texts += 1
                pairs += len(steps)
                down += sum(b - a == -1 for a, b in steps)
                up += sum(b - a == 1 for a, b in steps)
                tally = by_hand[page.hand]
                tally[0] += 1
                tally[1] += len(steps)
                tally[2] += sum(b - a == -1 for a, b in steps)
                tally[3] += sum(b - a == 1 for a, b in steps)
        print(f"  {label} without f57v: texts {texts}, pairs {pairs}, one down {down}, one up {up}; by hand (texts, pairs, down, up): {dict(sorted(by_hand.items()))}")
    kinds = Counter(line.kind for page in pages.values() for line in page.lines)
    print(f"  kinds of loci in the transcription: {dict(sorted(kinds.items()))}")
    print()

    print("## zero: the tall sign of the words on both sides of a word, by the count of the word between")
    for hand in ("1", "2", "3"):
        table = defaultdict(lambda: [0, 0])
        direct = [0, 0]
        for line in hands[hand]:
            talls = [first_kt(word) for word in line]
            for a, b in zip(talls, talls[1:]):
                if a and b:
                    direct[0] += 1
                    direct[1] += a != b
            for (a, middle, b) in zip(line, line[1:], line[2:]):
                ta, tb = first_kt(a), first_kt(b)
                if ta and tb and not first_kt(middle):
                    key = "no curve" if count(middle) == 0 else "with curves"
                    table[key][0] += 1
                    table[key][1] += ta != tb
        told = "; ".join(f"across a word {key} (and no k or t): changed in {v[1]} of {v[0]} ({v[1] / max(v[0], 1):.1%})" for key, v in sorted(table.items()))
        print(f"  hand {hand}: neighbours changed in {direct[1]} of {direct[0]} ({direct[1] / direct[0]:.1%}); {told}")
    print()

    print("## e-only: steps between neighbours when only the run of e is counted (all e of the word; the longest run)")
    for hand in ("1", "2", "3"):
        for label, measure in (("all e", lambda word: sum(g == "e" for g in word)), ("longest run", common.run_of_e)):
            down = up = pairs = 0
            for line in hands[hand]:
                counts = [measure(word) for word in line]
                for a, b in zip(counts, counts[1:]):
                    pairs += 1
                    down += b - a == -1
                    up += b - a == 1
            print(f"  hand {hand}, {label}: pairs {pairs}, one down {down} ({down / pairs:.1%}), one up {up} ({up / pairs:.1%})")
    print()

    print("## strokes: the a family on the wheel")
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in common.items_of(name):
            forms = family(item.glyphs)
            if forms:
                print(f"  {name} {item.text} ({'word' if item.word else 'mark'}, {item.start:.1f}-{item.end:.1f}): {' '.join(forms)}")
    for text in ("dairal", "otodaram", "oparairdly", "otardaly", "aralarar", "okeely", "ocfhor", "okear", "arkaldy", "olkeedal"):
        print(f"  centre or outside {text}: {' '.join(family(common.glyphs(text))) or '-'}")
    print()

    print("## strokes at the end of the word, by hand (none / i / ii / iii)")
    for hand in HANDS:
        table = Counter()
        for line in hands[hand]:
            for word in line:
                form = final_form(word)
                if form:
                    table[form] += 1
        print(f"  hand {hand}: " + "; ".join(f"a..{end} {' / '.join(str(table[end, n]) for n in range(4))}" for end in "nrlm"))
    print()

    print("## strokes by sheet and by page: share of aiin among ain and aiin against share of air and aiir among ar, air, aiir")
    for where, final in (("at the end of the word", True), ("anywhere in the word", False)):
        for floor in (10, 20):
            told = []
            for hand_set in ("2", "3", "23", "1"):
                for unit in ("sheet", "page"):
                    xs, ys = shares(pages, hand_set, unit, final, floor)
                    told.append(f"hands {hand_set} by {unit}: r {pearson(xs, ys):+.2f} ({len(xs)})")
            print(f"  {where}, at least {floor} forms of each family: " + "; ".join(told))
    print()

    print("## strokes on f66r, paragraph by paragraph")
    for name, numbers in LEAF_PARAGRAPHS.items():
        found = Counter()
        words = defaultdict(list)
        for line in leaf:
            if int(line.locus.split(".")[1]) not in numbers:
                continue

            for word in line.words:
                for form in family(word):
                    found[form] += 1
                    words[form].append("".join(word))
        print(f"  paragraph {name} (lines {numbers.start} to {numbers.stop - 1}): " + ", ".join(f"{form} {n} ({' '.join(words[form])})" for form, n in sorted(found.items()) if form in ("air", "aiir", "ar", "ain", "aiin", "aiiin")))
    print()

    print("## strokes inside a page: do two a-forms with n in one line (one paragraph) agree in their strokes")
    for hand in ("1", "2", "3"):
        same_line = [0, 0]
        counts = Counter()
        for line in hands[hand]:
            forms = [form[1] for word in line for form in [final_form(word)] if form and form[0] == "n" and form[1] in (1, 2)]
            counts.update(forms)
            for i, a in enumerate(forms):
                for b in forms[i + 1 :]:
                    same_line[0] += 1
                    same_line[1] += a == b
        total = sum(counts.values())
        chance = sum((c / total) ** 2 for c in counts.values())
        print(f"  hand {hand}: ain / aiin pairs in one line agree in {same_line[1]} of {same_line[0]} ({same_line[1] / max(same_line[0], 1):.1%}); from the share of the hand {chance:.1%}")


def count(word: Word) -> int:
    return common.curves(word, 2, 2)


def has_descent(line: list[Word]) -> bool:
    """
    Whether a stretch of at most six neighbouring words starts with 3, never goes up, passes 2 and 1 and reaches 0.
    """
    counts = [count(word) for word in line]
    for start, value in enumerate(counts):
        if value != 3:
            continue

        window = counts[start : start + WINDOW]
        seen = {3}
        for a, b in zip(window, window[1:]):
            if b > a:
                break

            seen.add(b)
            if b == 0:
                break

        if seen >= {3, 2, 1, 0}:
            return True

    return False


def first_kt(word: Word) -> str:
    for glyph in word:
        if glyph in ("k", "t"):
            return glyph

        if glyph in ("ckh", "cth"):
            return glyph[1]

    return ""


def family(word: Word) -> list[str]:
    """
    Every form of the a family in the word: a, a run of i or none, and n, r, l or m.
    """
    out = []
    for place, glyph in enumerate(word):
        if glyph != "a":
            continue

        following = word[place + 1 : place + 3]
        if following and following[0] in ("n", "r", "l", "m"):
            out.append("a" + following[0])
        elif len(following) == 2 and set(following[0]) == {"i"} and following[1] in ("n", "r", "l", "m"):
            out.append("a" + following[0] + following[1])
    return out


def final_form(word: Word) -> tuple[str, int] | None:
    if len(word) >= 2 and word[-2] == "a" and word[-1] in ("n", "r", "l", "m"):
        return word[-1], 0

    if len(word) >= 3 and word[-3] == "a" and set(word[-2]) == {"i"} and word[-1] in ("n", "r", "l", "m"):
        return word[-1], min(len(word[-2]), 3)

    return None


def shares(pages: dict, hand_set: str, unit: str, final: bool, floor: int) -> tuple[list[float], list[float]]:
    tallies: dict[str, Counter] = defaultdict(Counter)
    for page in pages.values():
        if page.hand not in hand_set:
            continue

        key = page.sheet if unit == "sheet" else page.name
        for line in page.lines:
            if not line.kind.startswith("P"):
                continue

            for word in line.words:
                if final:
                    form = final_form(word)
                    forms = ["a" + "i" * form[1] + form[0]] if form else []
                else:
                    forms = family(word)
                for form in forms:
                    tallies[key][form] += 1
    xs, ys = [], []
    for tally in tallies.values():
        with_n = tally["ain"] + tally["aiin"]
        with_r = tally["ar"] + tally["air"] + tally["aiir"]
        if with_n < floor or with_r < floor:
            continue

        xs.append(tally["aiin"] / with_n)
        ys.append((tally["air"] + tally["aiir"]) / with_r)
    return xs, ys


def pearson(xs: list[float], ys: list[float]) -> float:
    if len(xs) < 3:
        return float("nan")

    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else float("nan")


if __name__ == "__main__":
    main()
