"""
The first line of a paragraph written as tables "what where" (key prvni_radek).

Nothing is merged: raw EVA glyphs (lines.GLYPHS). Text of paragraphs, all hands unless said.
Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import corpus
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

TALL = ("p", "f", "t", "k")
BENCHED = ("cph", "cfh", "cth", "ckh")
NEXT = ("ch", "sh", "o", "a", "e", "y", "d", "s", "l", "r", "q", "k", "t", "p", "f", "other", "end")


def main() -> None:
    paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    print(f"paragraphs that open with the paragraph mark of the transliteration: {len(paragraphs)}")
    first_glyph_table(paragraphs)
    sign_and_what_follows(paragraphs)
    tall_by_place(paragraphs)
    tall_before(paragraphs)
    along_first_line(paragraphs)
    by_line_number(paragraphs)
    p_or_f(paragraphs)
    twins(paragraphs)


def glyphs(word: str) -> list[str]:
    return GLYPHS.findall(word)


def bucket(glyph: str | None) -> str:
    if glyph is None:
        return "end"
    return glyph if glyph in NEXT else "other"


def first_glyph_table(paragraphs) -> None:
    print("\n== A. first glyph of the first word of a paragraph, by hand")
    by_hand: dict[str, Counter] = defaultdict(Counter)
    for paragraph in paragraphs:
        token = paragraph[0][0]
        by_hand[token.hand][glyphs(token.written)[0]] += 1
        by_hand["all"][glyphs(token.written)[0]] += 1
    order = [g for g, _ in by_hand["all"].most_common()]
    print("hand   n   " + " ".join(f"{g:>4}" for g in order))
    for hand in ("all", "1", "2", "3", "4", "5", "-"):
        row = by_hand[hand]
        print(f"{hand:>4} {sum(row.values()):>4}  " + " ".join(f"{row[g]:>4}" for g in order))


def sign_and_what_follows(paragraphs) -> None:
    print("\n== B. first word of a paragraph: first glyph (row) x glyph right behind it (column)")
    table: dict[str, Counter] = defaultdict(Counter)
    for paragraph in paragraphs:
        word = glyphs(paragraph[0][0].written)
        table[word[0]][bucket(word[1] if len(word) > 1 else None)] += 1
    show(table, [g for g in ("p", "t", "k", "f", "cph", "cth", "ckh", "cfh", "o", "d", "y", "s", "q", "ch", "sh") if g in table])

    print("\n== B2. first word of a line that does not open a paragraph: first glyph x glyph behind it")
    table = defaultdict(Counter)
    for paragraph in paragraphs:
        for line in paragraph[1:]:
            word = glyphs(line[0].written)
            table[word[0]][bucket(word[1] if len(word) > 1 else None)] += 1
    show(table, [g for g in ("y", "d", "s", "t", "p", "k", "f", "o", "q", "ch", "sh", "l", "r") if g in table])

    print("\n== B3. the sign the corpus takes off the first word of a paragraph (rest is a common word) x first glyph of the rest")
    table = defaultdict(Counter)
    for paragraph in paragraphs:
        token = paragraph[0][0]
        if token.letter.startswith("P:"):
            table[token.letter[2:]][bucket(glyphs(token.stem)[0])] += 1
    show(table, [g for g in TALL if g in table])


def show(table: dict[str, Counter], rows: list[str]) -> None:
    columns = [c for c in NEXT if any(table[r][c] for r in rows)]
    print("        n  " + " ".join(f"{c:>5}" for c in columns))
    for r in rows:
        n = sum(table[r].values())
        print(f"{r:>5} {n:>4}  " + " ".join(f"{table[r][c]:>5}" for c in columns))
        print("        %  " + " ".join(f"{100 * table[r][c] / n:>5.0f}" for c in columns))


def places(paragraphs):
    """
    Every word of the text with where it stands: (first line?, first word of its line?).
    """
    for paragraph in paragraphs:
        for number, line in enumerate(paragraph):
            for index, token in enumerate(line):
                yield number == 0, index == 0, token


def tall_by_place(paragraphs) -> None:
    print("\n== C. tall signs per 1000 glyphs by where the word stands")
    counts: dict[tuple[bool, bool], Counter] = defaultdict(Counter)
    for first_line, first_word, token in places(paragraphs):
        for g in glyphs(token.written):
            counts[(first_line, first_word)][g] += 1
            counts[(first_line, first_word)]["n"] += 1
    names = {(True, True): "first line, first word", (True, False): "first line, other words", (False, True): "other lines, first word", (False, False): "other lines, other words"}
    print(f"{'':28} glyphs  " + " ".join(f"{g:>6}" for g in TALL + BENCHED) + "   p+f share of plain tall")
    for key, name in names.items():
        c = counts[key]
        share = (c["p"] + c["f"]) / max(1, sum(c[g] for g in TALL))
        print(f"{name:28} {c['n']:>6}  " + " ".join(f"{1000 * c[g] / c['n']:>6.1f}" for g in TALL + BENCHED) + f"   {share:.2f}")
        print(f"{'  counts':28} {'':>6}  " + " ".join(f"{c[g]:>6}" for g in TALL + BENCHED))


def tall_before(paragraphs) -> None:
    print("\n== D. which tall sign stands before what, first lines against other lines (first word of line left out)")
    table: dict[tuple[bool, str], Counter] = defaultdict(Counter)
    for first_line, first_word, token in places(paragraphs):
        if first_word:
            continue
        word = glyphs(token.written)
        for i, g in enumerate(word):
            if g in TALL:
                table[(first_line, bucket(word[i + 1] if i + 1 < len(word) else None))][g] += 1
    print(f"{'behind the tall sign':>22}   first lines: p f t k (share p+f)      other lines: p f t k (share p+f)")
    for column in NEXT:
        a, b = table[(True, column)], table[(False, column)]
        if sum(a.values()) + sum(b.values()) < 15:
            continue
        print(f"{column:>22}   " + line_of(a) + "      " + line_of(b))

    print("\n== D2. the same with the benched tall signs (cph cfh cth ckh), whatever follows")
    counts: dict[bool, Counter] = defaultdict(Counter)
    for first_line, first_word, token in places(paragraphs):
        for g in glyphs(token.written):
            if g in BENCHED:
                counts[first_line][g] += 1
    for first_line in (True, False):
        c = counts[first_line]
        n = sum(c.values())
        print(f"{'first lines' if first_line else 'other lines':>12}: " + " ".join(f"{g} {c[g]}" for g in BENCHED) + f"   share cph+cfh {(c['cph'] + c['cfh']) / n:.2f}")


def line_of(c: Counter) -> str:
    n = sum(c.values())
    return " ".join(f"{c[g]:>5}" for g in TALL) + (f"  ({(c['p'] + c['f']) / n:.2f})" if n else "  ( -- )")


def along_first_line(paragraphs) -> None:
    print("\n== E. along the first line: plain tall signs by the place of the word (1 = first word)")
    by_place: dict[int, Counter] = defaultdict(Counter)
    from_end: dict[int, Counter] = defaultdict(Counter)
    for paragraph in paragraphs:
        line = paragraph[0]
        for index, token in enumerate(line):
            for g in glyphs(token.written):
                if g in TALL:
                    by_place[min(index + 1, 12)][g] += 1
                    from_end[min(len(line) - index, 12)][g] += 1
            by_place[min(index + 1, 12)]["words"] += 1
            from_end[min(len(line) - index, 12)]["words"] += 1
    print("place  words     p     f     t     k   p+f per word   share p+f")
    for place in sorted(by_place):
        c = by_place[place]
        print(f"{place:>5} {c['words']:>6} " + " ".join(f"{c[g]:>5}" for g in TALL) + f"   {(c['p'] + c['f']) / c['words']:>8.2f}      {(c['p'] + c['f']) / max(1, sum(c[g] for g in TALL)):.2f}")
    print("counted from the end of the first line (1 = last word)")
    for place in sorted(from_end):
        c = from_end[place]
        print(f"{place:>5} {c['words']:>6} " + " ".join(f"{c[g]:>5}" for g in TALL) + f"   {(c['p'] + c['f']) / c['words']:>8.2f}      {(c['p'] + c['f']) / max(1, sum(c[g] for g in TALL)):.2f}")


def by_line_number(paragraphs) -> None:
    print("\n== F. by the number of the line in its paragraph: p+f per word (first word of the line left out)")
    by_line: dict[int, Counter] = defaultdict(Counter)
    for paragraph in paragraphs:
        for number, line in enumerate(paragraph):
            for token in line[1:]:
                for g in glyphs(token.written):
                    if g in TALL:
                        by_line[min(number + 1, 8)][g] += 1
                by_line[min(number + 1, 8)]["words"] += 1
    print("line   words     p     f     t     k   p+f per word   share p+f")
    for number in sorted(by_line):
        c = by_line[number]
        print(f"{number:>4} {c['words']:>7} " + " ".join(f"{c[g]:>5}" for g in TALL) + f"   {(c['p'] + c['f']) / c['words']:>8.3f}      {(c['p'] + c['f']) / max(1, sum(c[g] for g in TALL)):.2f}")
    print("last line of the paragraph (when it is not the first):")
    c = Counter()
    for paragraph in paragraphs:
        if len(paragraph) > 1:
            for token in paragraph[-1][1:]:
                for g in glyphs(token.written):
                    if g in TALL:
                        c[g] += 1
                c["words"] += 1
    print(f"     {c['words']:>7} " + " ".join(f"{c[g]:>5}" for g in TALL) + f"   {(c['p'] + c['f']) / c['words']:>8.3f}      {(c['p'] + c['f']) / max(1, sum(c[g] for g in TALL)):.2f}")


def p_or_f(paragraphs) -> None:
    print("\n== G. p or f: first lines, by hand and by what stands before and behind the sign")
    by_hand: dict[str, Counter] = defaultdict(Counter)
    before: dict[str, Counter] = defaultdict(Counter)
    behind: dict[str, Counter] = defaultdict(Counter)
    for paragraph in paragraphs:
        for index, token in enumerate(paragraph[0]):
            word = glyphs(token.written)
            for i, g in enumerate(word):
                if g in ("p", "f"):
                    by_hand[token.hand][g] += 1
                    by_hand[token.hand]["first word" if index == 0 else "inside"] += 0
                    before[word[i - 1] if i else ("^par" if index == 0 else "^")][g] += 1
                    behind[bucket(word[i + 1] if i + 1 < len(word) else None)][g] += 1
    for hand in sorted(by_hand):
        c = by_hand[hand]
        print(f"  hand {hand}: p {c['p']:>4}  f {c['f']:>4}   share f {c['f'] / (c['p'] + c['f']):.2f}")
    print("  before the sign (^par = opens the paragraph, ^ = opens a word):")
    for key, c in sorted(before.items(), key=lambda item: -sum(item[1].values())):
        if c["p"] + c["f"] >= 10:
            print(f"    {key:>5}: p {c['p']:>4}  f {c['f']:>4}   share f {c['f'] / (c['p'] + c['f']):.2f}")
    print("  behind the sign:")
    for key, c in sorted(behind.items(), key=lambda item: -sum(item[1].values())):
        if c["p"] + c["f"] >= 10:
            print(f"    {key:>5}: p {c['p']:>4}  f {c['f']:>4}   share f {c['f'] / (c['p'] + c['f']):.2f}")


def twins(paragraphs) -> None:
    print("\n== H. words of first lines with p or f (not the first word): which twin does the rest of the book write, with k or with t?")
    inside = Counter()
    for first_line, first_word, token in places(paragraphs):
        if not first_line and not first_word:
            inside[token.written] += 1
    table: dict[str, Counter] = defaultdict(Counter)
    for paragraph in paragraphs:
        for token in paragraph[0][1:]:
            word = glyphs(token.written)
            marks = [i for i, g in enumerate(word) if g in ("p", "f")]
            if len(marks) != 1:
                continue
            i = marks[0]
            with_k = inside["".join(word[:i] + ["k"] + word[i + 1 :])]
            with_t = inside["".join(word[:i] + ["t"] + word[i + 1 :])]
            without = inside["".join(word[:i] + word[i + 1 :])]
            table[word[i]]["words"] += 1
            table[word[i]]["k twin commoner"] += with_k > with_t
            table[word[i]]["t twin commoner"] += with_t > with_k
            table[word[i]]["no twin with k or t"] += with_k + with_t == 0
            table[word[i]]["stands without the sign"] += without > 0
            table[word[i]]["k occurrences"] += with_k
            table[word[i]]["t occurrences"] += with_t
    for sign in ("p", "f"):
        print(f"  {sign}: " + ", ".join(f"{k} {v}" for k, v in table[sign].items()))


if __name__ == "__main__":
    main()
