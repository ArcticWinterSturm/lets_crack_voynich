"""
Is the column of words of f66r near the wheel of f57v, or near any circular text of the book? (theory 22 of
remotefox_analyza_spojeni_dokumentu.md, the question f66r_words_from_wheel.py leaves: lists of labels of
other pages are near the wheel too)

Wheels    The wheel of f57v (the items of rings 1, 3 and 4, as f66r_words_from_wheel.py takes them) and
          every other page with WORDS words or more in loci of circles and rays: its items are the words
          of those loci in their order. The forms of a wheel are its items and every run of two to RUN
          items of one ring or locus side by side, either way round.
Score     For a word the likeness to the form of the wheel most like it; for the column the mean over its
          fifteen words. Against it the same for words of the book as frequent and as long as the words of
          the column (SAMPLE of them for every word, the same sample for every wheel): how far the column
          lies above the mean of its words to compare, and in what share of DRAWS columns drawn from them
          the mean is as high.
Rank      Where f57v stands among the wheels by how far the column lies above its words to compare.
Stricter  Added after the first run (kept as _run_first), because f57v alone has signs standing by
          themselves and runs of them among its forms: the same with whole items only and no runs, for
          every wheel; and f57v from its words alone, without the signs standing by themselves, with runs.

Order     Added on seeing Stricter (without runs f57v is ninth of 26, so the runs of signs carry it): is
          it the order in which the items stand on the wheel, or only that the column is written in the
          letters the wheel has as signs? The items of every ring of f57v dealt anew among its places
          (ORDERS times): the mean likeness of the column to the dealt wheel, the words spelled exactly,
          and for every word of the column how often a dealt wheel has a form as like it.

The book for the counts of words is every locus outside f57v and f66r; nothing is merged. No control with
a known answer: the other wheels are the control.

Predicted before the first run: f57v is among the three wheels the column lies highest above, not
necessarily the first; the pages of the zodiac and of the rosettes come near it.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_words_from_circles.py > f66r_words_from_circles_run.txt
"""

from __future__ import annotations

import random
import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
import f66r_words_from_wheel as near
from collections import Counter
from f57v_reading import joined
from f57v_words import lines_elsewhere

WHEEL = "f57v"
WORDS = 48
SAMPLE = 150
DRAWS = 5000
ORDERS = 1000

Word = tuple[str, ...]


def main() -> None:
    written = [row.text for row in leaf.read_rows()["slovo"]]
    words = [match.glyphs(text) for text in written]
    lines, sections = lines_elsewhere()
    counts = Counter(word for line in lines if line.page != "f66r" for word in (match.glyphs(text) for text in line.words) if word)
    dealer = random.Random(0)
    sampled = []
    for word in words:
        group = near.comparable(word, counts)
        sampled.append(dealer.sample(group, min(SAMPLE, len(group))))
    draws = [[dealer.choice(group) for group in sampled] for _ in range(DRAWS)]

    items = joined(wheel.ring_items())
    wheels: dict[str, tuple[int, tuple[Word, ...]]] = {WHEEL: (sum(len(items[name]) for name in near.RINGS), tuple(form for name in near.RINGS for form in near.forms_of(items[name])))}
    loci: dict[str, list[list[Word]]] = {}
    for line in lines:
        if line.kind in ("C", "R") and line.page != "f66r":
            loci.setdefault(line.page, []).append([word for word in (match.glyphs(text) for text in line.words) if word])
    for page, rings in loci.items():
        if sum(len(ring) for ring in rings) >= WORDS:
            wheels[page] = (sum(len(ring) for ring in rings), tuple({form for ring in rings for form in runs_of(ring)}))

    order_of_items(items, written, words, dealer)

    worded = [[match.glyphs(item[0]) for item in items[name] if "@" not in item[0] and len(match.glyphs(item[0])) > 1] for name in near.RINGS]
    alone = {WHEEL: (sum(len(ring) for ring in worded), tuple({form for ring in worded for form in runs_of(ring)}))}
    whole = {page: (size, tuple({form for form in single(page, items, loci)})) for page, (size, _) in wheels.items()}
    shown(ranked(wheels, words, sampled, draws), sections, "Sloupec slov f66r proti kruhovým textům knihy")
    shown(ranked(whole, words, sampled, draws), sections, "Totéž jen s celými položkami, bez běhů")
    above, _, size, forms, mean, expected, share = ranked(alone, words, sampled, draws)[0]
    print("### Kolo f57v jen ze slov, bez samostatných značek, s běhy\n")
    print(f"Slov {size}, tvarů {forms}; průměrná podoba slov sloupce {near.czech(mean, 3)}, u slov k porovnání {near.czech(expected, 3)}, o {near.czech(above, 3)} výš; tažené sloupce stejně nebo výš v {near.czech(share * 100, 2)} %.")


def order_of_items(items: dict, written: list[str], words: list[Word], dealer: random.Random) -> None:
    def column(rings: dict) -> list[tuple[float, Word]]:
        forms = tuple(form for name in near.RINGS for form in near.forms_of(rings[name]))
        return [max((near.likeness(word, form), form) for form in forms) for word in words]

    seen = column(items)
    mean = sum(alike for alike, _ in seen) / len(seen)
    exact = sum(1 for alike, _ in seen if alike == 1.0)
    dealt = [[alike for alike, _ in column({name: dealer.sample(items[name], len(items[name])) for name in near.RINGS})] for _ in range(ORDERS)]
    means = [sum(other) / len(other) for other in dealt]
    exacts = [sum(1 for alike in other if alike == 1.0) for other in dealt]
    print("### Pořadí položek na kole f57v: skutečné proti přeházenému\n")
    print(f"Průměrná podoba slov sloupce se skutečným kolem {near.czech(mean, 3)}; s položkami každého prstence přeházenými v průměru {near.czech(sum(means) / ORDERS, 3)}, nejvíc {near.czech(max(means), 3)}; stejně nebo víc v {near.czech(sum(1 for other in means if other >= mean) / ORDERS * 100, 1)} % přeházení. Slov psaných přesně: {exact}, při přeházení v průměru {near.czech(sum(exacts) / ORDERS, 2)}, tolik nebo víc v {near.czech(sum(1 for other in exacts if other >= exact) / ORDERS * 100, 1)} %.\n")
    print("| slovo sloupce | nejpodobnější tvar skutečného kola | podoba | při přeházení v průměru | stejně nebo víc |")
    print("|---|---|---|---|---|")
    for place, (text, (alike, form)) in enumerate(zip(written, seen)):
        others = [other[place] for other in dealt]
        print(f"| {near.code(text)} | {near.code(''.join(form))} | {near.czech(alike, 2)} | {near.czech(sum(others) / ORDERS, 2)} | {near.czech(sum(1 for other in others if other >= alike) / ORDERS * 100, 1)} % |")
    print()
    near.likeness.cache_clear()


def ranked(wheels: dict, words: list[Word], sampled: list[list[Word]], draws: list[list[Word]]) -> list[tuple]:
    """
    For every wheel how far the column lies above its words to compare, with the page, its size, the count
    of its forms, the two means and the share of drawn columns as high; the highest first.
    """
    found = []
    for page, (size, forms) in wheels.items():
        score = {word: max(near.likeness(word, form) for form in forms) for word in set(words) | {other for group in sampled for other in group}}
        mean = sum(score[word] for word in words) / len(words)
        expected = sum(sum(score[other] for other in group) / len(group) for group in sampled) / len(sampled)
        means = [sum(score[word] for word in draw) / len(draw) for draw in draws]
        found.append((mean - expected, page, size, len(forms), mean, expected, sum(1 for other in means if other >= mean) / DRAWS))
        near.likeness.cache_clear()
    return sorted(found, reverse=True)


def shown(found: list[tuple], sections: dict[str, str], said: str) -> None:
    print(f"### {said}\n")
    print("| pořadí | stránka | oddíl | položek | tvarů | průměrná podoba slov sloupce | u slov k porovnání | o kolik výš | tažené sloupce stejně nebo výš |")
    print("|---|---|---|---|---|---|---|---|---|")
    for place, (above, page, size, forms, mean, expected, share) in enumerate(found, 1):
        print(f"| {place}. | {page} | {sections.get(page, 'C') if page != WHEEL else 'C'} | {size} | {forms} | {near.czech(mean, 3)} | {near.czech(expected, 3)} | {near.czech(above, 3)} | {near.czech(share * 100, 2)} % |")
    place = next(number for number, row in enumerate(found, 1) if row[1] == WHEEL)
    rest = [row[0] for row in found if row[1] != WHEEL]
    spread = (sum((value - sum(rest) / len(rest)) ** 2 for value in rest) / len(rest)) ** 0.5
    print(f"\nKolo f57v je {place}. z {len(found)}. Ostatní kruhové texty mají průměr {near.czech(sum(rest) / len(rest), 3)} a rozptyl {near.czech(spread, 3)}; f57v leží {near.czech((found[place - 1][0] - sum(rest) / len(rest)) / spread, 1)} rozptylu nad nimi.\n")


def single(page: str, items: dict, loci: dict[str, list[list[Word]]]) -> set[Word]:
    """
    The items of the wheel as they stand, with no runs: for f57v the items of rings 1, 3 and 4 without the
    numbered signs, for another page the words of its circles and rays.
    """
    if page == WHEEL:
        return {match.glyphs(item[0]) for name in near.RINGS for item in items[name] if "@" not in item[0]}

    return {word for ring in loci[page] for word in ring}


def runs_of(ring: list[Word]) -> set[Word]:
    """
    The words of a ring or a ray and every run of two to RUN of them side by side, either way; a ring is
    not closed here, a ray is not one.
    """
    forms = set()
    for start in range(len(ring)):
        for length in range(1, near.RUN + 1):
            if start + length <= len(ring):
                run = ring[start : start + length]
                forms.add(tuple(glyph for word in run for glyph in word))
                forms.add(tuple(glyph for word in reversed(run) for glyph in word))
    return forms


if __name__ == "__main__":
    main()
