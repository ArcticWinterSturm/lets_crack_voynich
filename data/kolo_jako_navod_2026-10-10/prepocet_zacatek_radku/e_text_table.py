"""
The table from the text of the report and the rates of the text it sets beside the wheel: how often the rule
of the corpus takes a sign off the first word of a line and of a paragraph, which sign before which start of
the stem, the first two glyphs of first words of lines, how often a word with two given glyphs stands first in
a line, the same stem under different signs, the hands, and the share of words that begin with d y s t p (f)
first in a line, inside a line, in circular texts and in labels.

Text: the corpus table (corpus.tokens), loci P, as written (no layer); a word with a rare or unreadable glyph
and a line of one word are left out the way corpus.mark_letters leaves them out, and both counts (with and
without them) are printed where they differ. Nothing is merged.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python e_text_table.py
"""

from __future__ import annotations

import corpus
import common
import statistics
from collections import Counter
from collections import defaultdict

SIX = ("d", "y", "s", "t", "p", "f")
FIVE = ("d", "y", "s", "t", "p")
THREE = ("d", "s", "q")


def main() -> None:
    rows = [row for row in corpus.tokens() if row.kind == "P"]
    clean = [row for row in rows if row.noise == "-" and row.length > 1]
    print(f"rows of paragraph text {len(rows)}; without noise and one-word lines {len(clean)}")

    lines = [row for row in clean if row.place == 1 and not row.opens]
    paragraphs = [row for row in clean if row.place == 1 and row.opens]
    taken_lines = [row for row in lines if row.letter.startswith("L:")]
    taken_paragraphs = [row for row in paragraphs if row.letter.startswith("P:")]
    print(f"\nfirst words of lines {len(lines)}, sign taken off {len(taken_lines)}: " + ", ".join(f"{g} {n}" for g, n in Counter(row.letter[2:] for row in taken_lines).most_common()))
    print(f"first words of paragraphs {len(paragraphs)}, sign taken off {len(taken_paragraphs)}: " + ", ".join(f"{g} {n}" for g, n in Counter(row.letter[2:] for row in taken_paragraphs).most_common()))
    any_letter = Counter(row.letter for row in rows if row.letter != "-")
    print("every mark of the column letter in the table: " + ", ".join(f"{g} {n}" for g, n in any_letter.most_common()))

    for label, group in (("lines", taken_lines), ("paragraphs", taken_paragraphs)):
        print(f"\nsign taken off x first glyph of the stem, {label} ({len(group)}):")
        table = defaultdict(Counter)
        for row in group:
            table[common.glyphs(row.stem)[0]][row.letter[2:]] += 1
        for start, signs in sorted(table.items(), key=lambda item: -sum(item[1].values())):
            whole = sum(signs.values())
            print(f"  before {start} ({whole}): " + ", ".join(f"{g} {n} ({n / whole:.0%})" for g, n in signs.most_common()))
    stems = defaultdict(Counter)
    for row in taken_lines + taken_paragraphs:
        stems[row.stem][row.letter[2:]] += 1
    print("\nthe same stem under different signs (lines and paragraphs together):")
    for stem in ("ol", "or", "shedy", "chedy", "chor", "cheey", "aiin", "daiin", "sheol"):
        print(f"  {stem}: " + ", ".join(f"{g} {n}" for g, n in stems[stem].most_common()))
    stems_lines = defaultdict(Counter)
    for row in taken_lines:
        stems_lines[row.stem][row.letter[2:]] += 1
    print("the same, lines only:")
    for stem in ("ol", "or", "shedy", "chedy", "chor", "cheey", "aiin", "daiin", "sheol"):
        print(f"  {stem}: " + ", ".join(f"{g} {n}" for g, n in stems_lines[stem].most_common()))
    kinds = Counter((row.letter[2:], row.stem) for row in taken_lines if common.glyphs(row.stem)[0] == "o" and row.stem in ("ol", "or"))
    print("  stems ol and or under signs, lines: " + ", ".join(f"{g}+{s} {n}" for (g, s), n in kinds.most_common()))

    print("\nby hand, lines: sign x first glyph of the stem")
    for hand in "123":
        table = defaultdict(Counter)
        for row in taken_lines:
            if row.hand == hand:
                table[common.glyphs(row.stem)[0]][row.letter[2:]] += 1
        for start in ("ch", "sh", "o"):
            whole = sum(table[start].values())
            print(f"  hand {hand} before {start} ({whole}): " + ", ".join(f"{g} {n / whole:.0%}" for g, n in table[start].most_common(4)))

    print(f"\nfirst two glyphs of the first words of lines ({len(lines)}), without the rule:")
    two = defaultdict(Counter)
    for row in lines:
        word = common.glyphs(row.written)
        if len(word) >= 2:
            two[word[1]][word[0]] += 1
    for second in ("ch", "sh", "a", "o", "k", "t", "l", "r"):
        whole = sum(two[second].values())
        print(f"  before {second} ({whole}): " + ", ".join(f"{g} {n} ({n / whole:.0%})" for g, n in two[second].most_common(4)))
    both = Counter()
    for second in ("l", "r"):
        both.update(two[second])
    print(f"  before l and r together ({sum(both.values())}): " + ", ".join(f"{g} {n / sum(both.values()):.0%}" for g, n in both.most_common(3)))

    print("\nhow often a word with these two first glyphs stands first in a line and inside (all rows of paragraph text, clean):")
    inside = [row for row in clean if row.place > 1]
    firsts_all = [row for row in clean if row.place == 1]
    print(f"  all words: first {len(firsts_all)}, inside {len(inside)}, share first {len(firsts_all) / len(clean):.1%}; lines only (not opening a paragraph) {len(lines) / (len(lines) + len(inside)):.1%}")
    for pair in (("d", "sh"), ("s", "o"), ("s", "a"), ("t", "ch"), ("y", "k"), ("y", "t"), ("d", "a"), ("o", "k")):
        first = sum(1 for row in lines if common.glyphs(row.written)[:2] == pair)
        first_all = sum(1 for row in firsts_all if common.glyphs(row.written)[:2] == pair)
        within = sum(1 for row in inside if common.glyphs(row.written)[:2] == pair)
        print(f"  {pair[0]}+{pair[1]}: first in a line {first} (with paragraph openings {first_all}), inside {within}, share {first / (first + within):.0%}")
    a_first = sum(1 for row in lines if common.glyphs(row.written)[0] == "a" and len(common.glyphs(row.written)) > 1 and common.glyphs(row.written)[1].startswith("i"))
    a_inside = sum(1 for row in inside if common.glyphs(row.written)[0] == "a" and len(common.glyphs(row.written)) > 1 and common.glyphs(row.written)[1].startswith("i"))
    print(f"  a + strokes: first {a_first}, inside {a_inside}")
    dk_first = [row.written for row in firsts_all if common.glyphs(row.written)[:2] == ("d", "k")]
    dk_all = [row.written for row in rows if common.glyphs(row.written)[:2] == ("d", "k")]
    print(f"  words on dk in paragraph text {len(dk_all)}, first in a line {len(dk_first)}: {' '.join(sorted(set(dk_all)))}")
    for start in (("d", "d"), ("d", "e")):
        every = [row for row in rows if common.glyphs(row.written)[:2] == start]
        first = [row for row in every if row.place == 1]
        print(f"  words on {''.join(start)} in paragraph text {len(every)}, first in a line {len(first)}")

    print("\nshare of words that begin with a sign of the line:")
    for label, signs in (("d y s t p f", SIX), ("d y s t p", FIVE), ("d s q", THREE)):
        for name, group in (("first words of lines", lines), ("first words of lines and paragraphs", firsts_all), ("words inside lines", inside), ("hand 1 inside lines", [row for row in inside if row.hand == "1"]), ("hand 1 first words of lines", [row for row in lines if row.hand == "1"])):
            hits = sum(1 for row in group if common.glyphs(row.written)[0] in signs)
            print(f"  {label}: {name}: {hits} of {len(group)} ({hits / len(group):.1%})")
    for kind, name in (("C", "circular texts"), ("R", "texts on rays"), ("L", "labels")):
        group = [row for row in corpus.tokens() if row.kind == kind and row.noise == "-" and row.page != "f57v"]
        hits = sum(1 for row in group if common.glyphs(row.written)[0] in FIVE)
        firsts = [row for row in group if row.place == 1]
        first_hits = sum(1 for row in firsts if common.glyphs(row.written)[0] in FIVE)
        print(f"  {name} outside f57v: all words {hits} of {len(group)} ({hits / len(group):.1%}); first word of the locus {first_hits} of {len(firsts)} ({first_hits / max(1, len(firsts)):.1%})")
    group = [row for row in corpus.tokens() if row.kind in "CR" and row.noise == "-" and row.page != "f57v"]
    hits = sum(1 for row in group if common.glyphs(row.written)[0] in FIVE)
    print(f"  circles and rays together outside f57v: {hits} of {len(group)} ({hits / len(group):.1%})")
    kinds = Counter(row.kind for row in corpus.tokens())
    print("  kinds of loci in the table: " + ", ".join(f"{kind} {count}" for kind, count in kinds.most_common()))

    print("\nown sign of the line by page (first words of lines that do not open a paragraph, begin with d y s t p):")
    by_page = defaultdict(list)
    for row in rows:
        if row.place == 1 and not row.opens:
            by_page[(row.hand, row.page)].append(common.glyphs(row.written)[0] in FIVE)
    for hand in "12345":
        shares = sorted((sum(found) / len(found), page, sum(found), len(found)) for (h, page), found in by_page.items() if h == hand and len(found) >= 5)
        if not shares:
            continue

        print(f"  hand {hand}: {len(shares)} pages with five lines and more, median {statistics.median(share for share, *_ in shares):.0%}; lowest: " + ", ".join(f"{page} {hits}/{total}" for _, page, hits, total in shares[:8]))
    for page in ("f49v", "f66r", "f76r"):
        found = by_page[next(key for key in by_page if key[1] == page)]
        hand = next(key for key in by_page if key[1] == page)[0]
        same = [(sum(other) / len(other)) for (h, name), other in by_page.items() if h == hand and len(other) >= 5]
        as_low = sum(1 for share in same if share <= sum(found) / len(found))
        print(f"  {page} (hand {hand}): {sum(found)} of {len(found)} ({sum(found) / len(found):.0%}); as low or lower {as_low} pages of {len(same)}")

    print("\nlines that begin with a bare bench (ch, sh) and with a + strokes, first words of lines that do not open a paragraph:")
    bench = sum(1 for row in rows if row.place == 1 and not row.opens and common.glyphs(row.written)[0] in ("ch", "sh"))
    whole = sum(1 for row in rows if row.place == 1 and not row.opens)
    aiin = [f"{row.page}.{row.locus} {row.written}" for row in rows if row.place == 1 and common.glyphs(row.written)[:2] in (("a", "i"), ("a", "ii"), ("a", "iii"))]
    oaiin = [f"{row.page}.{row.locus} {row.written}" for row in rows if row.place == 1 and row.written.startswith("oai")]
    print(f"  bare bench {bench} of {whole} ({bench / whole:.1%}); lines beginning with a + strokes: {len(aiin)} {aiin[:12]}; beginning with oai: {len(oaiin)} {oaiin[:12]}")


if __name__ == "__main__":
    main()
