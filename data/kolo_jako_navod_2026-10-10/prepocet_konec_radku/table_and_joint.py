"""
Second count of the table from the text and of 'the joint' of the report 'konec_radku'.

Text: corpus.paragraph_tokens(), the word as written, nothing merged. A line is one locus of paragraph text.
Table: lines of 3+ words; ending classes by the end of the EVA string, each word in the first class that
fits (am, om, g, ry, ly, al, ar, ol, or, ey with eey, edy, dy, aiin with ain, o). 'Inside' is shown twice:
every word that is not the last, and every word that is neither first nor last.
Joint: lines that neither open nor close a paragraph; the deal moves the last words (their end class) among
such lines of the same page and keeps the first words where they are.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import random
import corpus
from collections import Counter
from collections import defaultdict

CLASSES = (("am", ("am",)), ("om", ("om",)), ("g", ("g",)), ("ry", ("ry",)), ("ly", ("ly",)), ("al", ("al",)), ("ar", ("ar",)), ("ol", ("ol",)), ("or", ("or",)), ("ey, eey", ("ey",)), ("edy", ("edy",)), ("dy", ("dy",)), ("aiin, ain", ("aiin", "ain")), ("o", ("o",)))
DEALS = 2000


def main() -> None:
    paragraphs = corpus.paragraph_tokens()
    lines = [(line[0].hand, line[0].page, [token.written for token in line], line, place, len(paragraph)) for paragraph in paragraphs for place, line in enumerate(paragraph)]
    print(f"paragraphs {len(paragraphs)}, lines {len(lines)}")
    table(lines)
    joint(lines)
    down(lines, paragraphs)
    margins(lines)
    across(paragraphs)


def ending(word: str) -> str:
    for name, ends in CLASSES:
        if word.endswith(ends):
            return name
    return "other"


def table(lines) -> None:
    print("\n== table: last word of a line / word inside, per thousand (lines of 3+ words)")
    for name, hands in (("hand 1", "1"), ("hands 2 and 3", "23"), ("hand 5", "5")):
        chosen = [words for hand, _, words, _, _, _ in lines if hand in hands and len(words) >= 3]
        last = Counter(ending(words[-1]) for words in chosen)
        not_last = Counter(ending(word) for words in chosen for word in words[:-1])
        inner = Counter(ending(word) for words in chosen for word in words[1:-1])
        print(f"-- {name}: {len(chosen)} lines, {sum(not_last.values())} words that are not last, {sum(inner.values())} neither first nor last")
        for kind, _ in CLASSES:
            at_end = 1000 * last[kind] / len(chosen)
            before = 1000 * not_last[kind] / sum(not_last.values())
            within = 1000 * inner[kind] / sum(inner.values())
            print(f"-{kind:10} last {last[kind]:4} = {at_end:6.1f} | not last {before:6.1f} -> {at_end / before if before else float('inf'):5.2f}x | neither first nor last {within:6.1f} -> {at_end / within if within else float('inf'):5.2f}x")
        m_last = sum(1 for words in chosen if words[-1].endswith("m")) / len(chosen)
        m_in = sum(1 for words in chosen for word in words[:-1] if word.endswith("m")) / sum(not_last.values())
        g_last = sum(1 for words in chosen if words[-1].endswith("g")) / len(chosen)
        g_in = sum(1 for words in chosen for word in words[:-1] if word.endswith("g")) / sum(not_last.values())
        print(f"   every word in -m: last {1000 * m_last:.1f}, not last {1000 * m_in:.1f} -> {m_last / m_in:.1f}x; -g: {1000 * g_last:.1f}, {1000 * g_in:.1f} -> {g_last / g_in if g_in else float('inf'):.1f}x")
        liquid_o = ("ol", "or", "om", "ly", "ry")
        liquid_a = ("al", "ar", "am")
        print(f"   o + liquid (ol, or, om, ly, ry): last {1000 * sum(last[k] for k in liquid_o) / len(chosen):.0f}, not last {1000 * sum(not_last[k] for k in liquid_o) / sum(not_last.values()):.0f}; a + liquid (al, ar, am): last {1000 * sum(last[k] for k in liquid_a) / len(chosen):.0f}, not last {1000 * sum(not_last[k] for k in liquid_a) / sum(not_last.values()):.0f}")


def joint(lines) -> None:
    print("\n== the joint inside one line: lines that neither open nor close a paragraph")
    inner = [(hand, page, words, line) for hand, page, words, line, place, length in lines if 0 < place < length - 1]
    print(f"such lines: {len(inner)}; of hand 1 {sum(1 for l in inner if l[0] == '1')}, of hands 2 and 3 {sum(1 for l in inner if l[0] in '23')}")
    starts = {"begins with q": lambda words, line: words[0].startswith("q"), "extra p taken off the first word": lambda words, line: line[0].letter == "p", "begins with p": lambda words, line: words[0].startswith("p"), "begins with s (not sh)": lambda words, line: words[0].startswith("s") and not words[0].startswith("sh"), "begins with o": lambda words, line: words[0].startswith("o"), "begins with y": lambda words, line: words[0].startswith("y"), "extra y taken off": lambda words, line: line[0].letter == "y", "begins with d": lambda words, line: words[0].startswith("d")}
    ends = {"-m": lambda word: word.endswith("m"), "-ly, -ry": lambda word: word.endswith(("ly", "ry"))}
    rng = random.Random(81)
    for group, hands in (("all hands", "12345"), ("hand 1", "1"), ("hands 2 and 3", "23")):
        chosen = [l for l in inner if l[0] in hands]
        by_page = defaultdict(list)
        for index, (_, page, _, _) in enumerate(chosen):
            by_page[page].append(index)
        for end_name, ends_so in ends.items():
            flags = [ends_so(words[-1]) for _, _, words, _ in chosen]
            begun = {name: [so(words, line) for _, _, words, line in chosen] for name, so in starts.items()}
            seen = {name: sum(1 for a, b in zip(marks, flags) if a and b) for name, marks in begun.items()}
            total = {name: 0 for name in starts}
            reach = {name: 0 for name in starts}
            low = {name: 0 for name in starts}
            for _ in range(DEALS):
                dealt = flags[:]
                for places in by_page.values():
                    values = [flags[i] for i in places]
                    rng.shuffle(values)
                    for i, value in zip(places, values):
                        dealt[i] = value
                for name, marks in begun.items():
                    count = sum(1 for a, b in zip(marks, dealt) if a and b)
                    total[name] += count
                    reach[name] += count >= seen[name]
                    low[name] += count <= seen[name]
            for name in starts:
                print(f"{group:14} {name:32} ends in {end_name:8}: {seen[name]:3} lines of {sum(begun[name]):4}, dealt inside pages {total[name] / DEALS:5.1f}; reach it {1000 * reach[name] / DEALS:5.0f} of 1000, as low {1000 * low[name] / DEALS:5.0f} of 1000")


def down(lines, paragraphs) -> None:
    print("\n== down a paragraph: share of lines whose last word ends in -m, and in -ly or -ry")
    slots = defaultdict(list)
    for paragraph in paragraphs:
        size = len(paragraph)
        for place, line in enumerate(paragraph):
            word = line[-1].written
            if size >= 6:
                slot = "first" if place == 0 else "second" if place == 1 else "third" if place == 2 else "last" if place == size - 1 else "last but one" if place == size - 2 else "inner"
                slots[slot].append(word)
    for slot in ("first", "second", "third", "inner", "last but one", "last"):
        words = slots[slot]
        print(f"paragraphs of 6+ lines, {slot:13} {len(words):4} lines: -m {sum(w.endswith('m') for w in words) / len(words):6.1%}, -ly -ry {sum(w.endswith(('ly', 'ry')) for w in words) / len(words):6.1%}")
    slots = defaultdict(list)
    for paragraph in paragraphs:
        size = len(paragraph)
        for place, line in enumerate(paragraph):
            word = line[-1].written
            names = []
            if place == 0:
                names.append("first")
            if place == 1 and size > 1:
                names.append("second")
            if place == 2 and size > 2:
                names.append("third")
            if place == size - 1:
                names.append("last")
            if place == size - 2 and size > 1:
                names.append("last but one")
            if 2 < place < size - 2:
                names.append("inner")
            for name in names:
                slots[name].append(word)
    for slot in ("first", "second", "third", "inner", "last but one", "last"):
        words = slots[slot]
        print(f"every paragraph, {slot:13} {len(words):4} lines: -m {sum(w.endswith('m') for w in words) / len(words):6.1%}, -ly -ry {sum(w.endswith(('ly', 'ry')) for w in words) / len(words):6.1%}")

    odd = sum(1 for paragraph in paragraphs for place, line in enumerate(paragraph) if place % 2 == 0)
    every = sum(len(paragraph) for paragraph in paragraphs)
    m_odd = sum(1 for paragraph in paragraphs for place, line in enumerate(paragraph) if place % 2 == 0 and line[-1].written.endswith("m"))
    m_all = sum(1 for paragraph in paragraphs for line in paragraph if line[-1].written.endswith("m"))
    print(f"parity: lines in -m on odd lines of the paragraph {m_odd} of {m_all} = {m_odd / m_all:.1%}; odd lines are {odd / every:.1%}")

    rng = random.Random(28)
    kinds = [["m" if line[-1].written.endswith("m") else "y" if line[-1].written.endswith(("ly", "ry")) else "-" for line in paragraph] for paragraph in paragraphs]
    def followed(rows, gap, one, other):
        return sum(1 for row in rows for a, b in zip(row, row[gap:]) if a == one and b == other)
    for label, gap, one, other in (("-m then -ly/-ry on the next line", 1, "m", "y"), ("-ly/-ry then -m on the next line", 1, "y", "m"), ("-m again on the next line", 1, "m", "m"), ("-m again four lines on", 4, "m", "m"), ("-m again two lines on", 2, "m", "m")):
        seen = followed(kinds, gap, one, other)
        total = 0
        for _ in range(DEALS):
            dealt = [rng.sample(row, len(row)) for row in kinds]
            total += followed(dealt, gap, one, other)
        print(f"{label}: {seen} times; with the lines dealt anew inside paragraphs {total / DEALS:.1f}")


def margins(lines) -> None:
    print("\n== where a word in -m and in -ly, -ry stands: per thousand words at that place")
    places = defaultdict(list)
    for hand, page, words, line, place, length in lines:
        for index, token in enumerate(line):
            last_of_line = index == len(line) - 1
            before_drawing = not last_of_line and line[index + 1].part != token.part
            if last_of_line and place == length - 1:
                places["end of a paragraph"].append(token.written)
            elif last_of_line:
                places["right margin, not end of a paragraph"].append(token.written)
            elif before_drawing:
                places["before a drawing"].append(token.written)
            else:
                places["inside"].append(token.written)
    for name, words in places.items():
        print(f"{name:38} {len(words):6} words: -m {1000 * sum(w.endswith('m') for w in words) / len(words):6.1f}, -ly -ry {1000 * sum(w.endswith(('ly', 'ry')) for w in words) / len(words):6.1f}")


def across(paragraphs) -> None:
    print("\n== over the line break inside a paragraph: last glyph of a line, first glyph of the next line")
    for group, hands in (("hands 2 and 3", "23"), ("hand 1", "1")):
        pairs = [(line[-1].written[-1], following[0].written[0]) for paragraph in paragraphs for line, following in zip(paragraph, paragraph[1:]) if line[0].hand in hands]
        firsts = Counter(b for _, b in pairs)
        lasts = Counter(a for a, _ in pairs)
        cells = Counter(pairs)
        shown = []
        for (a, b), count in cells.items():
            expected = lasts[a] * firsts[b] / len(pairs)
            if count >= 20 or expected >= 20:
                shown.append((count / expected, a, b, count, expected))
        shown.sort()
        print(f"{group}: {len(pairs)} pairs of lines; cells with 20+ lines seen or expected: {len(shown)}; lowest and highest ratios:")
        for ratio, a, b, count, expected in shown[:4] + shown[-4:]:
            print(f"   -{a} then {b}-: {count} lines, by the shares {expected:.1f}, ratio {ratio:.2f}")
        m_q = cells[("m", "q")]
        print(f"   -m then q-: {m_q} lines, by the shares {lasts['m'] * firsts['q'] / len(pairs):.1f}")


if __name__ == "__main__":
    main()
