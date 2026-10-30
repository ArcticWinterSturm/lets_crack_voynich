"""
Tables of the grammar of the words of two hands, as plain text: what the starts, the cores and the endings
are, and what follows what at the seam (RemoteFox, 9. 10. 2026: "give me grammar tables ... I want to see
what the prefixes are, what the roots, what the endings; at those seams what can follow what. First give me
an ascii version"; and: "can it be done from the hand that wrote the wheel and the leaf opposite?")

Text      The paragraphs of each hand of HANDS in the bucket form of the text (metrics.STACKS["bucket"], the
          last split of the words). The wheel of f57v is hand 1 in the transliteration and the leaf f66r
          hand 5, so the two are shown side by side; hand 5 has under a thousand words.
Parts     Every word by word_parts.split: start, core, ending. The share of words with each start and each
          ending, the commonest cores, and for every start what its cores begin with.
Seam      For every two words side by side on a line: the last glyph of the first and the first glyph of
          the second, as the share of the pairs with that last glyph; and the same by parts, the ending of
          the first word and the start of the second. A cell is marked + when the pair stands at least MORE
          times as often as the counts of its two sides give and - when at most LESS times (only where at
          least EXPECTED pairs are expected).

Nothing is tested: counts of the text laid out to be read. The other five forms of the text are not shown.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/grammar_tables.py > grammar_tables_run.txt
"""

from __future__ import annotations

import corpus
import metrics
import word_parts
from collections import Counter

HANDS = ("1", "5")
FORM = "bucket"
CORES = 24
AFTER_START = 6
LASTS = ("y", "n", "r", "l", "o", "s", "d", "m")
FIRSTS = ("q", "o", "ch", "sh", "d", "a", "k", "t", "y", "s", "l", "p", "c")
ENDINGS_SHOWN = 12
MORE = 1.5
LESS = 0.5
EXPECTED = 8
NONE = "–"

Word = tuple[str, ...]


def main() -> None:
    texts = {hand: corpus.lines(metrics.STACKS[FORM], kind="P", hands=hand) for hand in HANDS}
    split = {hand: [[word_parts.split(word) for word in line] for line in lines] for hand, lines in texts.items()}
    counts = {hand: sum(len(line) for line in lines) for hand, lines in texts.items()}

    print("GRAMATICKÉ TABULKY: ruka 1 (psala kolo f57v) a ruka 5 (psala list f66r)")
    print(f"text odstavců v posledním rozdělení slov; ruka 1: {counts['1']} slov, ruka 5: {counts['5']} slov")
    print("slovo = začátek + jádro + koncovka; čísla jsou podíly v procentech\n")

    for said, which in (("ZAČÁTKY (podíl slov, která tak začínají)", 0), ("KONCOVKY (podíl slov, která tak končí)", 2)):
        shares = {hand: Counter(join(parts[which]) for line in split[hand] for parts in line) for hand in HANDS}
        print(said)
        print(f"  {'':<8}{'ruka 1':>8}{'ruka 5':>8}")
        for part, _ in shares["1"].most_common():
            print(f"  {part:<8}" + "".join(f"{czech(shares[hand][part] / counts[hand] * 100):>8}" for hand in HANDS))
        print()

    print(f"JÁDRA (nejčastějších {CORES}; podíl slov s tím jádrem)")
    cores = {hand: Counter(join(parts[1]) for line in split[hand] for parts in line) for hand in HANDS}
    columns = [[f"{core:<9}{czech(count / counts[hand] * 100):>5}" for core, count in cores[hand].most_common(CORES)] for hand in HANDS]
    print(f"  {'ruka 1':<18}{'ruka 5':<18}")
    for one, other in zip(*columns):
        print(f"  {one:<18}{other:<18}")
    for hand in HANDS:
        print(f"  ruka {hand}: různých jader {len(cores[hand])}, těchhle {CORES} pokryje {sum(count for _, count in cores[hand].most_common(CORES)) / counts[hand] * 100:.0f} % slov")
    print()

    print("ZAČÁTEK → ČÍM ZAČÍNÁ JÁDRO (ruka 1; podíl slov s tím začátkem)")
    after: dict[str, Counter[str]] = {}
    for line in split["1"]:
        for start, core, ending in line:
            after.setdefault(join(start), Counter())[core[0] if core else f"koncovka {join(ending)}" if ending else NONE] += 1
    for start, found in sorted(after.items(), key=lambda item: -sum(item[1].values())):
        total = sum(found.values())
        print(f"  {start:<4} " + "  ".join(f"{first} {count / total * 100:.0f}" for first, count in found.most_common(AFTER_START)))
    print()

    for hand in HANDS:
        pairs = Counter((one[-1], other[0]) for line in texts[hand] for one, other in zip(line, line[1:]))
        print(f"ŠEV, RUKA {hand}: poslední znak slova → první znak dalšího slova na řádku ({sum(pairs.values())} dvojic)")
        print("podíl v řádku tabulky; + je víc, než by dala náhoda, - míň, . nikdy")
        seam_table(pairs, LASTS, FIRSTS)
        print()

    by_parts = Counter((join(one[2]), join(other[0])) for line in split["1"] for one, other in zip(line, line[1:]))
    endings = [ending for ending, _ in Counter(join(parts[2]) for line in split["1"] for parts in line).most_common(ENDINGS_SHOWN)]
    starts = [start for start, _ in Counter(join(parts[0]) for line in split["1"] for parts in line).most_common()]
    print(f"ŠEV PO ČÁSTECH, RUKA 1: koncovka slova → začátek dalšího slova ({sum(by_parts.values())} dvojic)")
    print("podíl v řádku tabulky; + víc než náhoda, - míň, . nikdy")
    seam_table(by_parts, endings, starts)


def seam_table(pairs: Counter[tuple[str, str]], rows: tuple[str, ...] | list[str], columns: tuple[str, ...] | list[str]) -> None:
    total = sum(pairs.values())
    lasts, firsts = Counter(), Counter()
    for (last, first), count in pairs.items():
        lasts[last] += count
        firsts[first] += count
    print(f"  {'':<6}" + "".join(f"{column:>6}" for column in columns) + f"{'dvojic':>8}")
    for row in rows:
        cells = []
        for column in columns:
            count = pairs[row, column]
            expected = lasts[row] * firsts[column] / total if total else 0
            mark = " "
            if expected >= EXPECTED:
                mark = "+" if count >= MORE * expected else "-" if count <= LESS * expected else " "
            cells.append(f"{'.' if not count else round(count / lasts[row] * 100):>5}{mark}" if lasts[row] else f"{'':>6}")
        print(f"  {'-' + row if row != NONE else NONE:<6}" + "".join(cells) + f"{lasts[row]:>8}")
    print(f"  {'vše':<6}" + "".join(f"{round(firsts[column] / total * 100):>5} " for column in columns) + f"{total:>8}")


def czech(number: float) -> str:
    return f"{number:.1f}".replace(".", ",")


def join(part: Word) -> str:
    return "".join(part) or NONE


if __name__ == "__main__":
    main()
