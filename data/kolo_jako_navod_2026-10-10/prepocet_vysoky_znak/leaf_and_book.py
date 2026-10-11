"""
Second count, key vysoky_znak: the leaf f66r line by line, the column of f49v, the line f86v5.7, words of the
book, and the rest of the counts of the report about the text (my own definitions, the first agent's scripts
not opened).

The leaves and the book are read with label_pages.read() (raw EVA, every locus, a word with ? dropped). The
text of paragraphs by hands comes from the corpus table, written form. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import corpus
import label_pages
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

HANDS = ("1", "2", "3")
PLAIN = ("k", "t", "p", "f")
BENCHED = ("ckh", "cth", "cph", "cfh")
LOOPED = ("t", "p", "cth", "cph")
COLUMN = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()
PAIRED = "y o s sh y d o f 169 x air d sh y f f y - d s f c 172 x - o 195 l r t o x p d".split()
WORDS = "okey otey oky oty okeey oteey okal otal kchor tchor qokar qotar sheky shety lkeeol lteeol okeeod oteeod ofchey opchey opchedy fchedyr fchedy pchedy karody kchody kaody otalor okedals oteedy qoteedy okeedy teodar keodar otodal okodal oteeody okeeody tedar kedar dkedar dtedar".split()
Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    leaf = pages["f66r"]
    lines = {line.locus: line.words for line in leaf.lines}

    print("# f66r, line by line: sign before the line, plain k / t, p, f, benched")
    signs = [sign for sign in PAIRED if sign != "-"]
    per_line = {}
    for number, sign in zip(range(50, 82), signs):
        words = lines[f"f66r.{number}"]
        seen = Counter(glyph for word in words for glyph in word)
        per_line[number] = seen
        benched = " ".join(f"{glyph}" for glyph in BENCHED for _ in range(seen[glyph]))
        print(f"  {number} {sign:<4} k {seen['k']} t {seen['t']} p {seen['p']} f {seen['f']} {benched:<12} | {' '.join(''.join(word) for word in words)}")

    def summed(numbers) -> Counter:
        out = Counter()
        for number in numbers:
            out.update({glyph: per_line[number][glyph] for glyph in PLAIN + BENCHED})
        return out

    for name, numbers in (("lines 50 to 72 (before the lone t)", range(50, 73)), ("lines 73 to 81 (after the lone t)", range(73, 82)), ("lines 73 to 76", range(73, 77)), ("line 77", (77,)), ("lines 77 to 81", range(77, 82)), ("lines 50 to 60", range(50, 61)), ("lines 61 to 62", range(61, 63)), ("lines 63 to 70", range(63, 71)), ("lines 71 to 81", range(71, 82)), ("all", range(50, 82))):
        seen = summed(numbers)
        tall = sum(seen.values())
        looped = sum(seen[glyph] for glyph in LOOPED)
        print(f"  {name}: k {seen['k']} t {seen['t']} p {seen['p']} f {seen['f']} ckh {seen['ckh']} cth {seen['cth']} cph {seen['cph']} cfh {seen['cfh']}; tall {tall}, looped (t p cth cph) {looped}; plain two-legged looped {seen['t']} of {seen['k'] + seen['t']}")
    print("  tall signs of the column in order:", " ".join(sign for sign in COLUMN if sign in PLAIN))
    print("  words of lines 73 to 76 with t after qo or after l:", " ".join("".join(word) for number in range(73, 77) for word in lines[f"f66r.{number}"] if any(word[i] == "t" and (word[:i] == ("q", "o") or word[i - 1] == "l") for i in range(1, len(word)))))
    print("  words of lines 73 to 76 with k after qo or after l:", " ".join("".join(word) for number in range(73, 77) for word in lines[f"f66r.{number}"] if any(word[i] == "k" and (word[:i] == ("q", "o") or word[i - 1] == "l") for i in range(1, len(word)))))
    print("  one-legged signs by line:", "; ".join(f"{number}: " + " ".join("".join(word) for word in lines[f"f66r.{number}"] if any(glyph in ("p", "f", "cph", "cfh") for glyph in word)) for number in range(50, 82) if per_line[number]["p"] + per_line[number]["f"] + per_line[number]["cph"] + per_line[number]["cfh"]))

    print("\n# f49v: the sign before every line and the tall signs of the line")
    column = [line for line in pages["f49v"].lines]
    for sign, line in zip(column[::2], column[1::2]):
        seen = Counter(glyph for word in line.words for glyph in word)
        print(f"  {sign.locus:<9} {'/'.join(''.join(word) for word in sign.words) or '(numbered)':<10} {line.locus:<9} k {seen['k']} t {seen['t']} p {seen['p']} f {seen['f']} " + " ".join(glyph for glyph in BENCHED for _ in range(seen[glyph])) + " | " + " ".join("".join(word) for word in line.words))

    print("\n# f86v5.7 and f66r.50, f66r.63, f66r.57, f66r.58")
    for locus in ("f86v5.7", "f66r.50", "f66r.63", "f66r.57", "f66r.58", "f66r.51"):
        page = pages[locus.split(".")[0]]
        print(f"  {locus}: " + " ".join("".join(word) for line in page.lines if line.locus == locus for word in line.words))

    print("\n# words in the book outside f57v (all loci), and in paragraphs only")
    everywhere, text, where = Counter(), Counter(), defaultdict(list)
    for page in pages.values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            for word in line.words:
                name = "".join(word)
                everywhere[name] += 1
                text[name] += line.kind.startswith("P")
                where[name].append(line.locus)
    for word in WORDS:
        print(f"  {word:<9} {everywhere[word]:>4} (paragraphs {text[word]})" + (f"  {' '.join(where[word])}" if 0 < everywhere[word] <= 6 else ""))

    written = {hand: [[[None if "?" in token.written else tuple(GLYPHS.findall(token.written)) for token in line] for line in paragraph] for paragraph in corpus.paragraph_tokens(hands=hand)] for hand in HANDS}
    paged = {hand: [(paragraph[0][0].page, [[None if "?" in token.written else tuple(GLYPHS.findall(token.written)) for token in line] for line in paragraph]) for paragraph in corpus.paragraph_tokens(hands=hand)] for hand in HANDS}

    print("\n# words that start with olk and with olt; ol + sign anywhere (lines not first, first word left out)")
    for hand in HANDS:
        seen = Counter()
        for paragraph in written[hand]:
            for line in paragraph[1:]:
                for word in line[1:]:
                    if word is None:
                        continue
                    seen["olk start"] += word[:3] == ("o", "l", "k")
                    seen["olt start"] += word[:3] == ("o", "l", "t")
                    for i in range(2, len(word)):
                        if word[i] in ("k", "t") and word[i - 2 : i] == ("o", "l"):
                            seen[f"ol{word[i]} anywhere"] += 1
                    for i in range(1, len(word)):
                        if word[i] in ("k", "t") and word[i - 1] == "l":
                            seen[f"l{word[i]} anywhere"] += 1
                        if word[i] in ("k", "t") and word[i - 1] == "sh":
                            seen[f"sh{word[i]}"] += 1
                        if word[i] in ("k", "t") and word[i - 1] == "ch":
                            seen[f"ch{word[i]}"] += 1
                        if word[i] in ("k", "t") and i == 2 and word[0] in ("ch", "sh") and word[1] == "e":
                            seen[f"start che/she + {word[i]}"] += 1
                        if word[i] in ("k", "t") and i >= 2 and word[i - 2] == "sh" and word[i - 1] == "e":
                            seen[f"she{word[i]} anywhere"] += 1
                        if word[i] in ("k", "t") and i >= 2 and word[i - 2] == "ch" and word[i - 1] == "e":
                            seen[f"che{word[i]} anywhere"] += 1
        print(f"  hand {hand}: " + ", ".join(f"{key} {seen[key]}" for key in sorted(seen)))

    print("\n# cth of cth + ckh over all lines and all words")
    for hand in HANDS:
        seen = Counter(glyph for paragraph in written[hand] for line in paragraph for word in line if word for glyph in word if glyph in BENCHED)
        print(f"  hand {hand}: cth {seen['cth']} of {seen['cth'] + seen['ckh']} ({100 * seen['cth'] / (seen['cth'] + seen['ckh']):.0f} %); cph {seen['cph']} cfh {seen['cfh']}")

    print("\n# lines with p and no f, with f and no p (lines not first of a paragraph, hands 1, 2, 3 together)")
    company(paged)

    print("\n# the two-legged sign next before or after a one-legged sign")
    neighbours("paragraph lines not first, hands 1 2 3", [line for hand in HANDS for paragraph in written[hand] for line in paragraph[1:]])
    neighbours("paragraph lines, all, hands 1 2 3", [line for hand in HANDS for paragraph in written[hand] for line in paragraph])
    circles = [(page.name, line.locus, line.words) for page in pages.values() if page.name != "f57v" for line in page.lines if line.kind.startswith("C")]
    print(f"  circles outside f57v: {len(circles)} loci on {len({name for name, _, _ in circles})} pages")
    neighbours("circles of the book outside f57v", [words for _, _, words in circles])
    rays = [line.words for page in pages.values() if page.name != "f57v" for line in page.lines if line.kind.startswith("R")]
    neighbours("rays of the book outside f57v", rays)

    print("\n# a line that starts with a bare t, with a bare k (lines not first of a paragraph)")
    starts(paged)

    print("\n# ot and qok after a word on -y (lines not first, first word left out)")
    for hand in HANDS:
        seen = Counter()
        for paragraph in written[hand]:
            for line in paragraph[1:]:
                for before, word in zip(line, line[1:]):
                    if word is None or before is None:
                        continue
                    for name, test in (("ot", word[:2] == ("o", "t")), ("ok", word[:2] == ("o", "k")), ("qok", word[:3] == ("q", "o", "k")), ("qot", word[:3] == ("q", "o", "t"))):
                        if test:
                            seen[name] += 1
                            seen[name + " after y"] += before[-1] == "y"
        print(f"  hand {hand}: " + ", ".join(f"{name} after -y {seen[name + ' after y']} of {seen[name]} ({100 * seen[name + ' after y'] / seen[name]:.0f} %)" for name in ("ot", "ok", "qok", "qot")))

    print("\n# words that start with s: the two-legged sign in them (lines not first; first word left out, and kept)")
    for skip in (True, False):
        seen = Counter()
        whole = Counter()
        for hand in HANDS:
            for paragraph in written[hand]:
                for line in paragraph[1:]:
                    for word in line[1 if skip else 0 :]:
                        if word is None:
                            continue
                        for glyph in word:
                            if glyph in ("k", "t"):
                                whole[(hand, glyph)] += 1
                                if word[0] == "s":
                                    seen[(hand, glyph)] += 1
        got = sum(seen[(hand, "t")] for hand in HANDS)
        total = sum(seen.values())
        expected = sum((seen[(hand, "t")] + seen[(hand, "k")]) * whole[(hand, "t")] / (whole[(hand, "t")] + whole[(hand, "k")]) for hand in HANDS)
        print(f"  first word {'left out' if skip else 'kept'}: t {got} of {total}; expected from the share of the hand {expected:.0f}")

    print("\n# runs of 15 open tall signs of the paragraphs of hand 1 (plain and looped, one and two legs)")
    runs(written["1"])

    print("\n# circles of the book: the tall signs of every circle text as a ring")
    rings(circles)


def company(paged: dict) -> None:
    for name, has, lacks in (("p and no f", ("p",), ("f",)), ("f and no p", ("f",), ("p",)), ("p or cph, no f, no cfh", ("p", "cph"), ("f", "cfh")), ("f or cfh, no p, no cph", ("f", "cfh"), ("p", "cph"))):
        got = Counter()
        expected = 0.0
        others = Counter()
        lines_with = 0
        for hand in HANDS:
            by_page: dict[str, list] = defaultdict(list)
            for page, paragraph in paged[hand]:
                by_page[page] += paragraph[1:]
            for page, lines in by_page.items():
                rest = Counter()
                chosen = []
                for line in lines:
                    seen = Counter(glyph for word in line if word for glyph in word)
                    if any(seen[glyph] for glyph in has) and not any(seen[glyph] for glyph in lacks):
                        chosen.append(seen)
                    else:
                        rest.update({"k": seen["k"], "t": seen["t"]})
                for seen in chosen:
                    lines_with += 1
                    got.update({"k": seen["k"], "t": seen["t"]})
                    if rest["k"] + rest["t"]:
                        expected += (seen["k"] + seen["t"]) * rest["t"] / (rest["k"] + rest["t"])
                if chosen:
                    others.update(rest)
        total = got["k"] + got["t"]
        print(f"  lines with {name}: {lines_with} lines, t {got['t']} of {total} ({100 * got['t'] / total:.0f} %); the other lines of the same pages t {others['t']} of {others['k'] + others['t']} ({100 * others['t'] / (others['k'] + others['t']):.0f} %); expected page by page {expected:.0f} ({100 * expected / total:.0f} %)")


def neighbours(name: str, lines: list) -> None:
    for leg in ("p", "f"):
        beside = Counter()
        base = Counter()
        for line in lines:
            signs = [glyph for word in line if word for glyph in word if glyph in PLAIN]
            base.update(glyph for glyph in signs if glyph in ("k", "t"))
            two = [(place, glyph) for place, glyph in enumerate(signs)]
            for place, glyph in two:
                if glyph != leg:
                    continue
                before = next((signs[i] for i in range(place - 1, -1, -1) if signs[i] in ("k", "t")), None)
                after = next((signs[i] for i in range(place + 1, len(signs)) if signs[i] in ("k", "t")), None)
                at_once = [signs[i] for i in (place - 1, place + 1) if 0 <= i < len(signs) and signs[i] in ("k", "t")]
                beside.update(f"nearest {sign}" for sign in (before, after) if sign)
                beside.update(f"at once {sign}" for sign in at_once)
        nearest = beside["nearest k"] + beside["nearest t"]
        at_once = beside["at once k"] + beside["at once t"]
        share = 100 * base["t"] / max(1, base["k"] + base["t"])
        print(f"  {name}, next to {leg}: nearest two-legged sign on each side t {beside['nearest t']} of {nearest} ({100 * beside['nearest t'] / max(1, nearest):.0f} %); the tall sign right before or after it when it is two-legged t {beside['at once t']} of {at_once} ({100 * beside['at once t'] / max(1, at_once):.0f} %); base t {base['t']} of {base['k'] + base['t']} ({share:.0f} %)")


def starts(paged: dict) -> None:
    for first in ("t", "k"):
        got, expected, lines_with = Counter(), 0.0, 0
        for hand in HANDS:
            by_page: dict[str, list] = defaultdict(list)
            for page, paragraph in paged[hand]:
                by_page[page] += paragraph[1:]
            for page, lines in by_page.items():
                whole = Counter(glyph for line in lines for word in line if word for glyph in word if glyph in ("k", "t"))
                for line in lines:
                    if not line or line[0] is None or line[0][0] != first:
                        continue
                    rest = Counter(glyph for word in line[1:] if word for glyph in word if glyph in ("k", "t"))
                    lines_with += 1
                    got.update(rest)
                    expected += (rest["k"] + rest["t"]) * whole["t"] / (whole["k"] + whole["t"])
        total = got["k"] + got["t"]
        print(f"  lines that start with a word on {first}-: {lines_with}; rest of the line t {got['t']} of {total} ({100 * got['t'] / total:.0f} %); from its page {100 * expected / total:.0f} %")


def runs(paragraphs: list) -> None:
    signs = []
    two_only = []
    for paragraph in paragraphs:
        for line in paragraph:
            for number, word in enumerate(line):
                if word is None:
                    continue
                previous = line[number - 1] if number else None
                for index, glyph in enumerate(word):
                    if glyph not in PLAIN:
                        continue
                    inside = word[index - 1] if index else None
                    across = previous[-1] if not index and previous else None
                    forced = glyph in ("k", "t") and (inside in ("l", "r", "d", "s", "sh") or (word[:2] == ("q", "o") and index == 2) or across == "l")
                    if not forced:
                        signs.append(glyph in ("t", "p"))
                        if glyph in ("k", "t"):
                            two_only.append(glyph == "t")
    for name, row in (("one and two legs", signs), ("two legs only", two_only)):
        windows = [row[start : start + 15] for start in range(len(row) - 14)]
        linear = sum(changes(window, False) <= 2 for window in windows)
        circular = sum(changes(window, True) <= 2 for window in windows)
        alike = [window for window in windows if 4 <= sum(window) <= 6]
        print(f"  {name}: open signs {len(row)}, looped {sum(row)} ({100 * sum(row) / len(row):.0f} %); windows of 15: {len(windows)}; two changes or fewer in a row {linear} ({100 * linear / len(windows):.1f} %); as a ring {circular} ({100 * circular / len(windows):.1f} %); windows with 4 to 6 looped: {len(alike)}, of them a ring of two arcs {sum(changes(w, True) <= 2 for w in alike)} ({100 * sum(changes(w, True) <= 2 for w in alike) / len(alike):.1f} %)")
        rng = random.Random(15)
        sample = [windows[rng.randrange(len(windows))] for _ in range(200)]
        print(f"     200 windows drawn at random: two changes or fewer in a row {sum(changes(w, False) <= 2 for w in sample)}, as a ring {sum(changes(w, True) <= 2 for w in sample)}")
        shuffled = 0
        for _ in range(5000):
            window = [True] * 5 + [False] * 10
            rng.shuffle(window)
            shuffled += changes(window, True) <= 2
        print(f"     5 looped among 15 dealt anew: a ring of two arcs in {shuffled} of 5000")


def changes(row: list[bool], ring: bool) -> int:
    pairs = list(zip(row, row[1:])) + ([(row[-1], row[0])] if ring else [])
    return sum(one != other for one, other in pairs)


def misfits(row: list[bool]) -> int:
    """
    The fewest signs to take out so that the ring is two arcs (one run of each kind).
    """
    size = len(row)
    best = size
    for start in range(size):
        for length in range(size + 1):
            wrong = sum(row[(start + i) % size] is not True for i in range(length)) + sum(row[(start + i) % size] is not False for i in range(length, size))
            best = min(best, wrong)
    return best


def rings(circles: list) -> None:
    shown = []
    for page, locus, words in circles:
        row = [glyph in ("t", "p") for word in words for glyph in word if glyph in PLAIN]
        text = "".join(glyph for word in words for glyph in word if glyph in PLAIN)
        if len(row) >= 12 and 3 <= sum(row) <= len(row) - 3:
            shown.append((misfits(row), len(row), locus, text))
    print(f"  circle texts with 12 or more plain tall signs and 3 or more of each kind: {len(shown)}")
    for wrong, size, locus, text in sorted(shown):
        print(f"    {locus:<10} tall {size:>3}, outside two arcs {wrong}  {text}")
    for most in (0, 1, 2):
        print(f"  with {most} or fewer signs outside two arcs: {sum(wrong <= most for wrong, _, _, _ in shown)} of {len(shown)}")


if __name__ == "__main__":
    main()
