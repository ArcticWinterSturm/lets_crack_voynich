"""
The main analyses separately for every scribe.

Hands 1, 2 and 3 wrote more than ten thousand words of paragraph text each; hand 5 under a thousand; hand 4
almost only circular text and labels (zodiac, astronomy, cosmology), so its circles and rays are taken as lines.

1. How much each hand wrote, in what kind of text.
2. Large hands at full size: the fact sieve of Voynich B (facts.py) with the values, the two gains of
   lm_gain.py, order asymmetry, space predictability, share of the ending left free by the rest of the word.
3. All hands in windows of WINDOW words (median over windows): the measures that work on little text.
4. Sheet effect inside one hand (sheet_test.py) where the hand has enough pages.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/hands_full.py
"""

from __future__ import annotations

import random
import statistics
from facts import FACTS
from facts import score
from lm_gain import evaluate
from collections import Counter
from pages import voynich_pages
from order_null import split
from lm_gain import voynich_class
from collections import defaultdict
from ending_typology import features
from space_info import measure as space
from small_texts import measure as small
from small_texts import NAMES as SMALL_NAMES
from order_asymmetry import measure as asymmetry

WINDOW = 500
LARGE = 8000


def main() -> None:
    pages = voynich_pages()
    hands = sorted({p.hand for p in pages if p.hand != "?"})

    print("  1. words written by each hand")
    print(f"  {'hand':<6}{'pages':>6}{'paragraph':>11}{'circles and rays':>18}{'labels':>8}   sections (paragraph words)                         languages")
    texts = {}
    for hand in hands:
        own = [p for p in pages if p.hand == hand]
        paragraph = [line for p in own for line in p.lines]
        circles = [line for p in own for line in p.other]
        sections = Counter()
        languages = Counter()
        for p in own:
            sections[p.section] += len(p.words) + sum(map(len, p.other))
            languages[p.language] += len(p.words) + sum(map(len, p.other))
        print(f"  {hand:<6}{len(own):>6}{sum(map(len, paragraph)):>11}{sum(map(len, circles)):>18}{sum(len(l) for p in own for l in p.labels):>8}   {' '.join(f'{s}:{n}' for s, n in sections.most_common()):<50} {' '.join(f'{l}:{n}' for l, n in languages.most_common())}")
        texts[hand] = paragraph if sum(map(len, paragraph)) >= 800 else paragraph + circles

    large = {hand: lines for hand, lines in texts.items() if sum(map(len, lines)) >= LARGE}
    print(f"\n  2. large hands at full size (fact ranges are those of Voynich B; NO = outside)")
    results = {}
    for hand, lines in large.items():
        paragraphs = [lines[i : i + 8] for i in range(0, len(lines), 8)]
        results[hand] = score(paragraphs)
    print(f"  {'':<34}{'range':>14}" + "".join(f"{'hand ' + h:>16}" for h in large))
    for fact in FACTS:
        cells = "".join(f"{results[h][fact.name][0]:>12.3f} {'ok ' if results[h][fact.name][1] else 'NO '}" for h in large)
        print(f"  {fact.name:<34}{f'{fact.low:g}–{fact.high:g}':>14}{cells}")
    print(f"  {'facts passed':<48}" + "".join(f"{sum(ok for _, ok in results[h].values()):>13}/{len(FACTS)}" for h in large))
    extras = defaultdict(dict)
    for hand, lines in large.items():
        strings = [["".join(w) for w in line] for line in lines if len(line) >= 2]
        blocks = [strings[i : i + 20] for i in range(0, len(strings), 20)]
        train = [l for i, b in enumerate(blocks) if i % 2 == 0 for l in b]
        test = [l for i, b in enumerate(blocks) if i % 2 == 1 for l in b]
        unigram, class_bigram, word_bigram = evaluate(train, test, voynich_class)
        words = [w for line in lines for w in line]
        typology = features(words[:10_000])
        order = asymmetry([[split(w)[1] for w in line] for line in lines], random.Random(1))
        extras["class gain (bits)"][hand] = unigram - class_bigram
        extras["word gain (bits)"][hand] = class_bigram - word_bigram
        extras["order asymmetry"][hand] = order[1]
        extras["space restored from neighbours"][hand] = space(lines)[3]
        extras["ending left free by the stem"][hand] = typology[4] / typology[1]
        extras["endings for 90 % of words"][hand] = typology[0]
        extras["endings per stem"][hand] = typology[3]
    for name, values in extras.items():
        print(f"  {name:<48}" + "".join(f"{values[h]:>16.3f}" for h in large))

    print(f"\n  3. all hands in windows of {WINDOW} words (median; for hands with several windows also minimum–maximum)")
    print(f"  {'':<10}{'windows':>8}" + "".join(f"{n:>22}" for n in SMALL_NAMES))
    for hand, lines in texts.items():
        words = [w for line in lines for w in line]
        windows = [small(words[i : i + WINDOW]) for i in range(0, len(words) - WINDOW + 1, WINDOW)]
        if not windows:
            continue
        cells = ""
        for k in range(len(SMALL_NAMES)):
            column = [w[k] for w in windows]
            spread = f" ({min(column):.2f}–{max(column):.2f})" if len(windows) > 2 else ""
            cells += f"{f'{statistics.median(column):.2f}{spread}':>22}"
        print(f"  {'hand ' + hand:<10}{len(windows):>8}{cells}")

    print("\n  4. where the hands meet: pages of two hands on one sheet")
    sheets = defaultdict(set)
    for p in pages:
        if p.hand != "?" and (p.words or p.other):
            sheets[p.quire, p.sheet].add(p.hand)
    mixed = {k: v for k, v in sheets.items() if len(v) > 1}
    print(f"  sheets written by one hand: {len(sheets) - len(mixed)}; by two or more: {len(mixed)}: " + ", ".join(f"{q}{s} ({'+'.join(sorted(h))})" for (q, s), h in sorted(mixed.items())))


if __name__ == "__main__":
    main()
