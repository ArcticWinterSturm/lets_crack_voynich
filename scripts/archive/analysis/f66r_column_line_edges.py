"""
Are the words of the column of f66r words of the edges of lines? (theory 23 of
remotefox_analyza_spojeni_dokumentu.md; seen when looking where saly stands elsewhere in the book: at the
end of a ring, of a paragraph, of a line)

Words     Every word of the column that stands in the paragraphs of the book (every page but f57v and
          f66r): how often it is the last word of its line and how often the first, in lines of LONG words
          or more. Pooled over the words of the column that stand there RARE times or fewer (saiin and
          qokal are common and are shown apart).
Null      For every such word another word of the same text as frequent as it (from half its count to
          double) and no more than one glyph longer or shorter; DRAWS such sets; the pooled share of
          occurrences at the end of a line, and at its start.
Shape     The words of the book of the shape of seven words of the column (four glyphs: a consonant, a or
          o, r or l, a consonant): the share standing last in a line and first, against all words of four
          glyphs.
Wheel     The same as Words for the words of rings 1, 3 and 4 of the wheel of f57v (items of two glyphs or
          more) that stand in the paragraphs of the book.

All six forms of the text (metrics.STACKS); in the forms that cut words a word of the column is looked for
as it is written, so fewer of them are found there. Nothing is merged. No planted control: the measure is
a count of places, and the null says what words as rare do.

Seen in a quick count before this script (the text as written, lines of every kind): the rare words of the
column stand last in a line 17 times of 66 where 7,4 is expected, first 14 times; words of the shape stand
last in 53 % of their occurrences; saiin stands first 54 times of 122. Predicted before the first run for
what was not counted: it holds in all six forms; against words as rare the share at the end is reached by
less than 1 % of the drawn sets; for the words of the wheel I guess the same direction, weaker.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_column_line_edges.py > f66r_column_line_edges_run.txt
"""

from __future__ import annotations

import corpus
import random
import metrics
import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
from collections import Counter
from f57v_reading import joined
from theory_page_figures import code

LONG = 3
RARE = 30
DRAWS = 20000
RINGS = ("prstenec1", "prstenec3", "prstenec4")
SKIPPED = ("f57v", "f66r")
VOWELS = ("a", "o")
LIQUIDS = ("r", "l")

Word = tuple[str, ...]


def main() -> None:
    written = [row.text for row in leaf.read_rows()["slovo"]]
    column = [match.glyphs(text) for text in written]
    items = joined(wheel.ring_items())
    on_wheel = sorted({match.glyphs(item[0]) for name in RINGS for item in items[name] if "@" not in item[0] and len(match.glyphs(item[0])) > 1})
    table = [token for token in corpus.tokens() if token.kind == "P" and token.page not in SKIPPED]
    dealer = random.Random(0)

    rows_of_words, rows_pooled, rows_shape = [], [], []
    for form, layers in metrics.STACKS.items():
        lines: dict[tuple[str, str], list[Word]] = {}
        for token in table:
            lines.setdefault((token.page, token.locus), []).extend(corpus.words_of(token, layers))
        long_lines = [line for line in lines.values() if len(line) >= LONG]
        every = Counter(word for line in long_lines for word in line)
        last = Counter(line[-1] for line in long_lines)
        first = Counter(line[0] for line in long_lines)
        base = len(long_lines) / sum(every.values())

        if form == "written":
            for text, word in zip(written, column):
                if every[word]:
                    rows_of_words.append(f"| {code(text)} | {every[word]} | {last[word]} ({czech(last[word] / every[word] * 100, 0)} %) | {first[word]} ({czech(first[word] / every[word] * 100, 0)} %) |")
            absent = [text for text, word in zip(written, column) if not every[word]]

        for said, chosen in (("slova sloupce", column), ("slova kola", on_wheel)):
            rare = [word for word in dict.fromkeys(chosen) if 0 < every[word] <= RARE]
            if not rare:
                rows_pooled.append(f"| {form} | {said} | 0 | | | | | | |")
                continue

            groups = [[other for other, count in every.items() if other != word and abs(len(other) - len(word)) <= 1 and every[word] / 2 <= count <= every[word] * 2] for word in rare]
            total = sum(every[word] for word in rare)
            at_end, at_start = sum(last[word] for word in rare), sum(first[word] for word in rare)
            ends, starts = [], []
            for _ in range(DRAWS):
                drawn = [dealer.choice(group) for group in groups]
                count = sum(every[word] for word in drawn)
                ends.append(sum(last[word] for word in drawn) / count)
                starts.append(sum(first[word] for word in drawn) / count)
            rows_pooled.append(
                f"| {form} | {said} | {len(rare)} | {total} | {at_end} ({czech(at_end / total * 100, 1)} %) | {czech(sum(ends) / DRAWS * 100, 1)} % | {czech(sum(1 for other in ends if other >= at_end / total) / DRAWS * 100, 2)} % | "
                f"{at_start} ({czech(at_start / total * 100, 1)} %) | {czech(sum(starts) / DRAWS * 100, 1)} % | {czech(sum(1 for other in starts if other >= at_start / total) / DRAWS * 100, 2)} % |"
            )

        shaped = [word for word in every if len(word) == 4 and word[1] in VOWELS and word[2] in LIQUIDS and word[0] not in VOWELS and word[3] not in VOWELS]
        four = [word for word in every if len(word) == 4]
        count, of_four = sum(every[word] for word in shaped), sum(every[word] for word in four)
        rows_shape.append(
            f"| {form} | {len(shaped)} | {count} | {sum(last[word] for word in shaped)} ({czech(sum(last[word] for word in shaped) / count * 100, 1)} %) | {sum(first[word] for word in shaped)} ({czech(sum(first[word] for word in shaped) / count * 100, 1)} %) | "
            f"{czech(sum(last[word] for word in four) / of_four * 100, 1)} % | {czech(sum(first[word] for word in four) / of_four * 100, 1)} % | {czech(base * 100, 1)} % |"
        )

    print("### Slova sloupce v odstavcích knihy (text, jak je psán)\n")
    print("| slovo | výskytů | poslední v řádku | první v řádku |")
    print("|---|---|---|---|")
    print("\n".join(rows_of_words))
    print(f"\nV odstavcích knihy nestojí: {', '.join(code(text) for text in absent)}.\n")
    print(f"### Vzácná slova (do {RARE} výskytů) dohromady, proti stejně vzácným a stejně dlouhým slovům\n")
    print("| podoba | čí slova | slov | výskytů | poslední v řádku | u tažených slov | tolik nebo víc | první v řádku | u tažených slov | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    print("\n".join(rows_pooled) + "\n")
    print("### Slova tvaru souhláska, `a` nebo `o`, `r` nebo `l`, souhláska (čtyři glyfy)\n")
    print("| podoba | různých slov | výskytů | poslední v řádku | první v řádku | všechna slova o čtyřech glyfech: poslední | první | jakékoli slovo |")
    print("|---|---|---|---|---|---|---|---|")
    print("\n".join(rows_shape))


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
