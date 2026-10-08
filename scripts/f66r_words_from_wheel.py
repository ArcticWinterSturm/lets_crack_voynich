"""
Are the words of the column of f66r nearer to what is written on the wheel of f57v than words of the book
as rare and as long as they are? (theory 22 of remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8. 10.
2026: "in the circle we have 'sa l y' too", and: "don't tell me it is not there when it is the same leaf of
parchment and the signs occur only here")

Theory 18 (f66r_column_alone.py) counted words spelled exactly by items of one ring standing side by side:
three of fifteen where words as rare give 0,68. Here the same with likeness in place of sameness.

Forms     The items of rings 1, 3 and 4, and every run of two to RUN items of one ring standing side by
          side, read with the writing or against it (a run with a numbered sign is left out).
Score     For a word the likeness to the form most like it (one minus the edit distance in glyphs over the
          longer length); for the column the mean over its fifteen words, and the count of words alike by
          NEAR or more. For all three rings together and for every ring alone.
Null      For every word of the column a different word of the book drawn from those as frequent as it
          (from half its count to double; for a word the book does not have, the words standing once) and
          no more than one glyph longer or shorter; DRAWS such columns.

Labels    The words of the column look like labels, and so do the words of the wheel; words as rare
          drawn from the whole book are mostly words of paragraphs. So the same is asked of every run of
          fifteen labels standing one after another on another page (not overlapping): how far its mean
          likeness lies above what its own words as rare and as long would give. The leaf is laid among
          them. Added after the first run, before it was looked at.

Families  The column has two families of words that differ by one glyph (rary dary fary; sals saly
          salf); when one of a family is on the wheel the other two are near it, and the drawn words are
          independent. So the same once more with one word of each family, the one least like the wheel
          and first in the column (rary, sals). Added on seeing the first table. And, after that, with
          the families kept in the drawn columns: for a family one word is drawn (as rare and as long as
          its first word) and its two fellows are made from it by putting the same glyph in the same
          place as in the column (d and f for the first glyph; y and f for the last), DRAWS_KEPT times.

Narrower  After the third review of 8. 10. 2026, which counted them first: the same with the forms read
          with the writing only (a run "against it" here is the items in the opposite order, each read
          forward: y dar gives dary, which the wheel has in neither direction of reading); with whole
          items only; and for the eight words outside the two families and saiin (OUTSIDE).

The book is every locus outside f57v and f66r, glyph by glyph, nothing merged. There is no control with a
known answer; the null says what words of that kind do by themselves, and the labels what lists of labels
do.

Predicted before the first run: for the three rings together the mean is above the drawn columns in 1 to
10 % of draws; ring 1 alone carries it; rings 3 and 4 alone are inside the middle nine tenths. Seen
beforehand: saiin, sa l y and dar y are spelled exactly, and qokar and shkeal stand in ring 1.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_words_from_wheel.py > f66r_words_from_wheel_run.txt
"""

from __future__ import annotations

import random
import functools
import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
from collections import Counter
from f57v_reading import joined
from f57v_words import lines_elsewhere
from theory_page_figures import code

RINGS = ("prstenec1", "prstenec3", "prstenec4")
RUN = 4
NEAR = 0.75
DRAWS = 20000
EVERY = "všechny tři"
SIBLINGS = ("dary", "fary", "saly", "salf")
FAMILIES = ((("rary", "dary", "fary"), 0), (("sals", "saly", "salf"), -1))
DRAWS_KEPT = 3000
OUTSIDE = ("qor", "ykeol", "qotesy", "ykaly", "doly", "qokal", "qolsa", "raral")

Word = tuple[str, ...]


def main() -> None:
    items = joined(wheel.ring_items())
    forms = {name: forms_of(items[name]) for name in RINGS}
    written = [row.text for row in leaf.read_rows()["slovo"]]
    words = [match.glyphs(text) for text in written]
    lines, _ = lines_elsewhere()
    counts = Counter(word for line in lines if line.page != "f66r" for word in (match.glyphs(text) for text in line.words) if word)

    drawn_from = [comparable(word, counts) for word in words]
    kinds = sorted(set(counts) | set(words))
    best = {name: {word: nearest(word, tuple(forms[name])) for word in kinds} for name in RINGS}
    best[EVERY] = {word: max((best[name][word] for name in RINGS), key=lambda found: found[0]) for word in kinds}

    print("### Slova sloupce a co je jim na kole nejpodobnější\n")
    print("| slovo | výskytů v knize | slov k porovnání | nejpodobnější na kole | podoba | průměr u slov k porovnání |")
    print("|---|---|---|---|---|---|")
    for text, word, group in zip(written, words, drawn_from):
        alike, form = best[EVERY][word]
        print(f"| {code(text)} | {counts[word]} | {len(group)} | {form} | {czech(alike, 2)} | {czech(sum(best[EVERY][other][0] for other in group) / len(group), 2)} |")
    print()

    dealer = random.Random(0)
    draws = [[dealer.choice(group) for group in drawn_from] for _ in range(DRAWS)]
    print("### Sloupec proti sloupcům ze stejně vzácných a stejně dlouhých slov knihy\n")
    print("| prstenec | průměrná podoba | u tažených sloupců | tolik nebo víc | slov podobných aspoň z " + czech(NEAR * 100, 0) + " % | u tažených | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|")
    for name in (EVERY,) + RINGS:
        seen = [best[name][word][0] for word in words]
        mean, near = sum(seen) / len(seen), sum(1 for alike in seen if alike >= NEAR)
        means, nears = [], []
        for draw in draws:
            other = [best[name][word][0] for word in draw]
            means.append(sum(other) / len(other))
            nears.append(sum(1 for alike in other if alike >= NEAR))
        said = name if name == EVERY else f"{name[-1]}."
        print(f"| {said} | {czech(mean, 3)} | {czech(sum(means) / DRAWS, 3)} | {czech(sum(1 for other in means if other >= mean) / DRAWS * 100, 2)} % | {near} | {czech(sum(nears) / DRAWS, 2)} | {czech(sum(1 for other in nears if other >= near) / DRAWS * 100, 2)} % |")
    print()

    known = ("saiin", "saly", "dary")
    rest = [place for place, text in enumerate(written) if text not in known]
    seen = [best[EVERY][words[place]][0] for place in rest]
    mean = sum(seen) / len(seen)
    means = [sum(best[EVERY][draw[place]][0] for place in rest) / len(rest) for draw in draws]
    print(f"Bez tří slov psaných přesně ({', '.join(code(text) for text in known)}): průměrná podoba zbylých {len(rest)} slov {czech(mean, 3)}, u tažených {czech(sum(means) / DRAWS, 3)}, tolik nebo víc v {czech(sum(1 for other in means if other >= mean) / DRAWS * 100, 2)} %.\n")

    single = [place for place, text in enumerate(written) if text not in SIBLINGS]
    print("| jedno slovo z každé rodiny (bez " + ", ".join(code(text) for text in SIBLINGS) + ") | slov | průměrná podoba | u tažených | tolik nebo víc |")
    print("|---|---|---|---|---|")
    for name in (EVERY,) + RINGS:
        seen = [best[name][words[place]][0] for place in single]
        mean = sum(seen) / len(seen)
        means = [sum(best[name][draw[place]][0] for place in single) / len(single) for draw in draws]
        print(f"| {name if name == EVERY else name[-1] + '.'} | {len(single)} | {czech(mean, 3)} | {czech(sum(means) / DRAWS, 3)} | {czech(sum(1 for other in means if other >= mean) / DRAWS * 100, 2)} % |")
    print()

    print("| tvary kola | tvarů | slova | průměrná podoba | u tažených | tolik nebo víc |")
    print("|---|---|---|---|---|---|")
    outside = [place for place, text in enumerate(written) if text in OUTSIDE]
    kinds_of_forms = (
        ("položky a běhy, pořadí položek oběma směry (jako výš)", tuple({form for name in RINGS for form in forms[name]})),
        ("položky a běhy jen po směru zápisu", tuple({form for name in RINGS for form in forms_of(items[name], (1,))})),
        ("jen celé položky, bez běhů", tuple({match.glyphs(item[0]) for name in RINGS for item in items[name] if "@" not in item[0]})),
    )
    for said, every_form in kinds_of_forms:
        score = {word: max(likeness(word, form) for form in every_form) for word in kinds}
        for chosen, which in ((range(len(words)), "všech 15"), (outside, f"{len(outside)} mimo rodiny a `saiin`")):
            mean = sum(score[words[place]] for place in chosen) / len(chosen)
            means = [sum(score[draw[place]] for place in chosen) / len(chosen) for draw in draws]
            print(f"| {said} | {len(every_form)} | {which} | {czech(mean, 3)} | {czech(sum(means) / DRAWS, 3)} | {czech(sum(1 for other in means if other >= mean) / DRAWS * 100, 2)} % |")
    print()

    print("| rodiny držené i v tažených sloupcích | slov | průměrná podoba | u tažených | tolik nebo víc |")
    print("|---|---|---|---|---|")
    place_of = {text: place for place, text in enumerate(written)}
    kept = []
    for _ in range(DRAWS_KEPT):
        column = [dealer.choice(group) for group in drawn_from]
        for members, at in FAMILIES:
            base = column[place_of[members[0]]]
            for member in members[1:]:
                glyph = match.glyphs(member)[at]
                fellow = list(base)
                fellow[at] = glyph if base[at] != glyph else match.glyphs(members[0])[at]
                column[place_of[member]] = tuple(fellow)
        kept.append(column)
    for name in (EVERY,) + RINGS:
        every_form = tuple(form for ring in RINGS for form in forms[ring]) if name == EVERY else tuple(forms[name])
        score = functools.lru_cache(maxsize=None)(lambda word, every_form=every_form: max(likeness(word, form) for form in every_form))
        mean = sum(best[name][word][0] for word in words) / len(words)
        means = [sum(score(word) for word in column) / len(column) for column in kept]
        print(f"| {name if name == EVERY else name[-1] + '.'} | {len(words)} | {czech(mean, 3)} | {czech(sum(means) / len(means), 3)} | {czech(sum(1 for other in means if other >= mean) / len(means) * 100, 2)} % |")
    print()

    print("### Kalibrace: patnáctice popisků z jiných stránek\n")
    labels: dict[str, list[Word]] = {}
    for line in lines:
        if line.kind == "L" and line.page != "f66r":
            labels.setdefault(line.page, []).extend(word for word in (match.glyphs(text) for text in line.words) if word)
    expected: dict[Word, float] = {}

    def above(column: list[Word]) -> float:
        for word in column:
            if word not in expected:
                group = comparable(word, counts)
                expected[word] = sum(best[EVERY][other][0] for other in group) / len(group) if group else best[EVERY][word][0]
        return sum(best[EVERY][word][0] - expected[word] for word in column) / len(column)

    own = above(words)
    others = [(above(found[start : start + len(words)]), page) for page, found in labels.items() for start in range(0, len(found) - len(words) + 1, len(words))]
    higher = sorted((value, page) for value, page in others if value >= own)
    print(f"Sloupec f66r leží průměrnou podobou {czech(own, 3)} nad tím, co dají stejně vzácná a stejně dlouhá slova. Patnáctic popisků z jiných stránek je {len(others)} (z {len({page for _, page in others})} stránek); jejich průměr je {czech(sum(value for value, _ in others) / len(others), 3)} a stejně vysoko nebo výš než f66r jich leží {len(higher)} ({czech(len(higher) / len(others) * 100, 1)} %)" + (": " + ", ".join(f"{page} {czech(value, 3)}" for value, page in higher[::-1][:8]) if higher else "") + ". Pět nejvyšších: " + ", ".join(f"{page} {czech(value, 3)}" for value, page in sorted(others, reverse=True)[:5]) + ".")
    lone = above([words[place] for place in single])
    print(f"\nS jedním slovem z každé rodiny leží f66r {czech(lone, 3)} nad svými slovy k porovnání; stejně vysoko nebo výš leží {sum(1 for value, _ in others if value >= lone)} patnáctic popisků z {len(others)}.")


def comparable(word: Word, counts: Counter) -> list[Word]:
    """
    The different words of the book as frequent as the word (from half its count to double; for a word the
    book does not have, the words standing once) and no more than one glyph longer or shorter.
    """
    own = counts[word]
    return [other for other, count in counts.items() if other != word and abs(len(other) - len(word)) <= 1 and (count == 1 if not own else own / 2 <= count <= own * 2)]


def forms_of(ring: list, steps: tuple[int, ...] = (1, -1)) -> dict[Word, str]:
    """
    Every item of the ring and every run of two to RUN items side by side, as glyphs, with where it stands.
    A step of -1 takes the items of a run in the opposite order; every item is read forward.
    """
    found: dict[Word, str] = {}
    for start in range(len(ring)):
        for length in range(1, RUN + 1):
            for step in steps:
                run = [ring[(start + step * place) % len(ring)] for place in range(length)]
                if any("@" in item[0] for item in run):
                    continue

                form = tuple(glyph for item in run for glyph in match.glyphs(item[0]))
                found.setdefault(form, f"{' '.join(code(item[0]) for item in run)} ({run[0][1]:.0f}°{', položky v obráceném pořadí' if step == -1 and length > 1 else ''})")
    return found


def nearest(word: Word, forms: tuple[Word, ...]) -> tuple[float, str]:
    alike, form = max(((likeness(word, form), form) for form in forms), key=lambda found: found[0])
    return alike, code("".join(form))


@functools.lru_cache(maxsize=None)
def likeness(first: Word, second: Word) -> float:
    return 1 - match.apart(first, second) / max(len(first), len(second))


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
