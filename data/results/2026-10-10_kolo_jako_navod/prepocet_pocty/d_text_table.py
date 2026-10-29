"""
Second count of the table from the text of the report 'pocty': what stands before and after the run of e,
the strokes of i, the count along the line, the tall sign of neighbours, joined against loose curves after
k and t, the commonest count of every back, and the last sign of the word before.

Text: paragraph loci of the raw transcription (label_pages.read), by hand. Nothing is merged. A run is a
maximal row of e glyphs; curves of a word: e one, bench (ch, sh, and the benches with a tall sign inside) two.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import label_pages
import wheel_common as common
from collections import Counter
from collections import defaultdict

HANDS = ("1", "2", "3", "4", "5")
BEFORE = ("k", "t", "ch", "sh", "p", "f", "ckh", "cth")
AFTER = ("y", "dy", "ol", "or", "s")
SERIES_WORDS = ("ofchey", "shes", "okeeod", "lkeeol", "dkedar", "aros", "chedaiin", "eeety", "deeodal", "tchor", "kedar", "dal")

Word = tuple[str, ...]


def main() -> None:
    hands = read()
    groups = {"2+3": hands["2"] + hands["3"], "1": hands["1"], "2": hands["2"], "3": hands["3"], "4": hands["4"], "5": hands["5"]}

    print("## what stands before the run (runs of e, ee, eee, longer; share of ee among e and ee)")
    for name in ("2+3", "1"):
        table = runs_by(groups[name], before=True)
        for sign in BEFORE:
            print(f"  hands {name}, after {sign:<4}: {told(table[sign])}")
    print()

    print("## what stands after the run (the rest of the word after the run)")
    for name in ("2+3", "1"):
        table = runs_by(groups[name], before=False)
        for rest in AFTER:
            print(f"  hands {name}, before -{rest:<3}: {told(table[rest])}")
    print()

    print("## strokes of i: a, run of i, then n / r / l / m (none, i, ii, iii)")
    for name in ("1", "2", "3", "2+3"):
        table = strokes(groups[name])
        print(f"  hand {name}: " + "; ".join(f"a..{end} {' / '.join(str(table[end, n]) for n in range(4))}" for end in "nrlm"))
    print()

    print("## the commonest count of curves of every back (what follows the last curve), hand 1")
    backs = defaultdict(Counter)
    for line in groups["1"]:
        for word in line:
            back = back_of(word)
            if back is not None:
                backs[back][common.curves(word, 2, 2)] += 1
    for text in SERIES_WORDS:
        word = common.glyphs(text)
        back = back_of(word)
        if back is None:
            print(f"  {text}: no curve")
            continue

        found = backs[back]
        total = sum(found.values())
        own = common.curves(word, 2, 2)
        top = found.most_common(1)[0] if found else (None, 0)
        print(f"  {text}: back -{''.join(back) or '(nothing)'}, {own} curves; hand 1 has {total} words with that back, counts {dict(sorted(found.items()))}; commonest {top[0]} ({top[1] / max(total, 1):.0%}); own count is the commonest: {top[0] == own}; share of own count {found[own] / max(total, 1):.0%}")
    print()

    print("## mean curves along the line (words 1 to 6, the last but one, the last; lines of 8 words and more)")
    for name in ("1", "2", "3", "5"):
        sums, counts = Counter(), Counter()
        for line in groups[name]:
            if len(line) < 8:
                continue

            for place, word in enumerate(line):
                key = place if place < 6 else "last" if place == len(line) - 1 else "before last" if place == len(line) - 2 else None
                if key is not None:
                    sums[key] += common.curves(word, 2, 2)
                    counts[key] += 1
        print(f"  hand {name}: " + " ".join(f"{sums[key] / counts[key]:.2f}" for key in (0, 1, 2, 3, 4, 5)) + f" ... {sums['before last'] / counts['before last']:.2f} {sums['last'] / counts['last']:.2f}")
    print("  (all lines of 2 words and more)")
    for name in ("1", "2", "3", "5"):
        sums, counts = Counter(), Counter()
        for line in groups[name]:
            for place, word in enumerate(line):
                keys = [place] if place < 6 else []
                if place == len(line) - 1:
                    keys.append("last")
                if place == len(line) - 2:
                    keys.append("before last")
                for key in keys:
                    sums[key] += common.curves(word, 2, 2)
                    counts[key] += 1
        print(f"  hand {name}: " + " ".join(f"{sums[key] / counts[key]:.2f}" for key in (0, 1, 2, 3, 4, 5)) + f" ... {sums['before last'] / counts['before last']:.2f} {sums['last'] / counts['last']:.2f}")
    print()

    print("## the tall sign of neighbours (both words have k or t as their first tall sign)")
    for name in ("2+3", "1", "5", "4"):
        same = pairs = 0
        firsts, seconds = Counter(), Counter()
        for line in groups[name]:
            talls = [first_tall(word) for word in line]
            for a, b in zip(talls, talls[1:]):
                if a in ("k", "t") and b in ("k", "t"):
                    pairs += 1
                    same += a == b
                    firsts[a] += 1
                    seconds[b] += 1
        chance = sum(firsts[s] / pairs * seconds[s] / pairs for s in ("k", "t")) if pairs else 0
        print(f"  hands {name}: the same tall sign in {same} of {pairs} pairs ({same / max(pairs, 1):.1%}); from the shares {chance:.1%}")
    print()

    print("## two curves right after the tall sign: joined (a bench) or loose (ee)")
    for name in ("1", "2", "3", "4", "5"):
        told_hand = []
        for sign in ("k", "t"):
            for label, strict in (("exactly two curves", True), ("bench or ee, whatever follows", False)):
                joined, loose = two_after(groups[name], sign, strict)
                told_hand.append(f"{sign} {label}: joined {joined}, loose {loose} ({joined / max(joined + loose, 1):.1%})")
        print(f"  hand {name}: " + "; ".join(told_hand))
    print()

    print("## ee among e and ee by the last sign of the word before (hands 2+3), raw and with the kind of word held")
    raw = defaultdict(Counter)
    held = defaultdict(lambda: defaultdict(Counter))
    for line in groups["2+3"]:
        for before, word in zip(line, line[1:]):
            for sign, length in runs_of(word):
                if length in (1, 2):
                    raw[before[-1]][length] += 1
                    held[kind_of(word)][before[-1]][length] += 1
    overall = sum(c[2] for c in raw.values()) / sum(c[1] + c[2] for c in raw.values())
    for last in ("y", "n", "l", "r", "o", "s", "d"):
        expected = share = 0.0
        for kind, by_last in held.items():
            total_kind = sum(c[1] + c[2] for c in by_last.values())
            ee_kind = sum(c[2] for c in by_last.values())
            here = by_last[last][1] + by_last[last][2]
            expected += here * ee_kind / total_kind
            share += by_last[last][2]
        print(f"  after -{last}: ee in {raw[last][2]} of {raw[last][1] + raw[last][2]} runs ({raw[last][2] / (raw[last][1] + raw[last][2]):.1%}; any word {overall:.1%}; ratio {raw[last][2] / (raw[last][1] + raw[last][2]) / overall:.2f}); with the kind of word held: {share / expected:.2f}")


def read() -> dict[str, list[list[Word]]]:
    hands: dict[str, list[list[Word]]] = {hand: [] for hand in HANDS}
    for page in label_pages.read().values():
        if page.hand not in hands:
            continue

        for line in page.lines:
            if line.kind.startswith("P") and line.words:
                hands[page.hand].append(list(line.words))
    return hands


def runs_of(word: Word) -> list[tuple[int, int]]:
    """
    Every run of e in the word as (place of its first e, length).
    """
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


def runs_by(lines: list[list[Word]], before: bool) -> dict[str, Counter]:
    table: dict[str, Counter] = defaultdict(Counter)
    for line in lines:
        for word in line:
            for place, length in runs_of(word):
                if before:
                    key = word[place - 1] if place else "(start)"
                else:
                    key = "".join(word[place + length :])
                table[key][min(length, 4)] += 1
    return table


def told(found: Counter) -> str:
    return f"{found[1]} / {found[2]} / {found[3]}" + (f" / longer {found[4]}" if found[4] else "") + f"  (ee among e and ee {found[2] / max(found[1] + found[2], 1):.0%}; eee among all {found[3] / max(sum(found.values()), 1):.0%})"


def strokes(lines: list[list[Word]]) -> Counter:
    table = Counter()
    for line in lines:
        for word in line:
            for place, glyph in enumerate(word):
                if glyph != "a":
                    continue

                following = word[place + 1 : place + 3]
                if following and following[0] in "nrlm":
                    table[following[0], 0] += 1
                elif len(following) == 2 and set(following[0]) == {"i"} and following[1] in "nrlm":
                    table[following[1], min(len(following[0]), 3)] += 1
    return table


def back_of(word: Word) -> Word | None:
    """
    What follows the last curve of the word; None when the word has no curve.
    """
    places = [place for place, glyph in enumerate(word) if glyph == "e" or glyph in common.BENCHES or glyph in common.INSET]
    return word[places[-1] + 1 :] if places else None


def first_tall(word: Word) -> str:
    for glyph in word:
        if glyph in ("k", "t", "p", "f"):
            return glyph

        if glyph in common.INSET:
            return "inset"

    return ""


def two_after(lines: list[list[Word]], sign: str, strict: bool) -> tuple[int, int]:
    joined = loose = 0
    for line in lines:
        for word in line:
            for place, glyph in enumerate(word):
                if glyph != sign:
                    continue

                rest = word[place + 1 :]
                if rest[:1] and rest[0] in common.BENCHES and (not strict or rest[1:2] != ("e",)):
                    joined += 1
                if rest[:2] == ("e", "e") and (not strict or rest[2:3] != ("e",)):
                    loose += 1
    return joined, loose


def kind_of(word: Word) -> str:
    """
    The word with its runs of e taken as one e: the kind of word that is held when the last sign before is asked.
    """
    out = []
    for glyph in word:
        if glyph == "e" and out and out[-1] == "e":
            continue

        out.append(glyph)
    return "".join(out)


if __name__ == "__main__":
    main()
