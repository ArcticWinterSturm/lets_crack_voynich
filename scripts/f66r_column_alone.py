"""
What do the two columns of f66r say about each other, without the lines of text? (theories 14 to 18 of
remotefox_analyza_spojeni_dokumentu.md)

A word of the first column has the signs of the second column that stand from it down to the next word
(f66r_wheel_match.groups_of_signs): fifteen words, fifteen groups of one to three signs.

Variants  (14) RemoteFox: "on the left there is a word, to the right of it two or three variants". The signs
          of the group as what the word is varied with: a sign put before the word, after it, in place of
          its first glyph, of its last glyph, and in place of a glyph of the word that is itself a sign of
          the group. Counted: forms that are words of the book, and words of the column with such a form.
Text      (15) Is the column of words a running text? The seam of the book (last glyph of a word, first
          glyph of the next, inside a line) gives every pair of words a score, the logarithm of how much
          more often the seam is seen than its two glyphs alone would give; summed down the column. And
          the column of signs as a string: the same score from the pairs of glyphs side by side inside
          the words of the book. And the word against its own signs as a seam: the sign the word stands
          at before its first glyph, and its last glyph before the sign below. Five scores.
Sizes     (16) Does the number of signs at a word go with the word: with the shape consonant, a or o, r or
          l, consonant (f66r_column_words.py); with the beginning qo; with the count of glyphs; with the
          count of parts that are not empty (word_parts.parts).
Signs     (17) Are the signs of the group glyphs of the word: its last glyph, its first glyph, any glyph.
          And for the words of the shape, the middle of the word beside the sign of the group that is not
          its last glyph.
Wheel     (18) RemoteFox: "in the circle we have 'sa l y' too". Words of the column that are spelled by
          items of one ring of the wheel standing side by side (one to RUN items, either direction).
          Null: for every word of the column the share spelled so among the different words of the book
          that are as frequent as it (from half its count to double; for a word the book does not have,
          the words standing once). The first version took the share of the running words of the book,
          which common words carry and the words of the column are not (the review of 8. 10. 2026; that
          run is kept as _run_first).

Null for 14, 16 and 17: the groups dealt anew among the fifteen words (DEALS times); for 15 the order of the
column dealt anew. There is no control with a known answer: fifteen words and thirty-four signs.

Seen on the table of the leaf before this script was written, so not predictions: all seven words of the
shape have two signs; five of the seven have their last glyph among their signs; saiin and sa l y stand in
ring 1. Predicted before the first run: no kind of variant gives more words of the book than the dealing
does; the order of the column of words and of the column of signs scores inside the middle nine tenths of
the dealt orders; of the sizes nothing but the shape is rarer than 5 %; the first glyph is not among the
signs more often than dealt; no word of the column but the two seen is spelled by the wheel.

The book is every locus outside f57v and f66r, glyph by glyph, nothing merged. The numbered signs and air
are no glyphs of words: they vary nothing and break the string of signs.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_column_alone.py > f66r_column_alone_run.txt
"""

from __future__ import annotations

import math
import random
import word_parts
import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
from typing import Callable
from collections import Counter
from f57v_reading import joined
from f57v_words import lines_elsewhere
from theory_page_figures import code

DEALS = 20000
SMOOTH = 5
RUN = 4
RINGS = ("prstenec1", "prstenec3", "prstenec4")
VOWELS = ("a", "o")
LIQUIDS = ("r", "l")
KINDS = ("znak před slovem", "znak za slovem", "znak místo prvního glyfu", "znak místo posledního glyfu", "znak místo glyfu, který je sám znakem skupiny")

Word = tuple[str, ...]


def main() -> None:
    rows = leaf.read_rows()
    groups = match.groups_of_signs(rows)
    written = [row.text for row in rows["slovo"]]
    words = [match.glyphs(text) for text in written]
    lines, _ = lines_elsewhere()
    book = [[match.glyphs(word) for word in line.words] for line in lines if line.page != "f66r"]
    book = [[word for word in line if word] for line in book]
    vocabulary = Counter(word for line in book for word in line)
    dealer = random.Random(0)

    print("### Slova sloupce a jejich znaky\n")
    print("| slovo | znaky | znaků | začátek, jádro, koncovka | neprázdných částí | glyfů | šablona |")
    print("|---|---|---|---|---|---|---|")
    for text, word, group in zip(written, words, groups):
        parts = word_parts.parts(word)
        print(f"| {code(text)} | {' '.join(code(sign) for sign in group)} | {len(group)} | {' + '.join(parts)} | {filled(word)} | {len(word)} | {'ano' if shaped(word) else ''} |")
    print()

    variants(written, words, groups, vocabulary, dealer)
    running_text(words, groups, book, dealer)
    sizes(words, groups, dealer)
    signs_in_words(written, words, groups, dealer)
    on_the_wheel(written, words, book)


def variants(written: list[str], words: list[Word], groups: list[list[str]], vocabulary: Counter, dealer: random.Random) -> None:
    print("### Teorie 14: znaky skupiny jako varianty slova\n")
    print("| slovo | znak | jak | tvar | v knize |")
    print("|---|---|---|---|---|")
    for text, word, group in zip(written, words, groups):
        for kind, sign, form in forms(word, group):
            if vocabulary[form]:
                print(f"| {code(text)} | {code(sign)} | {kind} | {code(''.join(form))} | {vocabulary[form]}× |")
    print()

    seen = hits(words, groups, vocabulary)
    dealt = []
    for _ in range(DEALS):
        other = groups[:]
        dealer.shuffle(other)
        dealt.append(hits(words, other, vocabulary))
    print("| jak | tvarů, které jsou slovo knihy | při rozdání skupin | tolik nebo víc | slov sloupce s takovým tvarem | při rozdání | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|")
    for kind in KINDS + ("cokoli z toho",):
        cells = []
        for which in (0, 1):
            value = seen[kind][which]
            others = [deal[kind][which] for deal in dealt]
            cells += [str(value), czech(sum(others) / len(others), 1), czech(sum(1 for other in others if other >= value) / len(others) * 100, 1) + " %"]
        print(f"| {kind} | " + " | ".join(cells) + " |")
    print()


def forms(word: Word, group: list[str]) -> list[tuple[str, str, Word]]:
    """
    The forms of the word varied with the signs of its group: the kind, the sign and the form.
    """
    out = []
    for sign in dict.fromkeys(group):
        if not plain(sign):
            continue

        out.append((KINDS[0], sign, (sign,) + word))
        out.append((KINDS[1], sign, word + (sign,)))
        if sign != word[0]:
            out.append((KINDS[2], sign, (sign,) + word[1:]))
        if sign != word[-1]:
            out.append((KINDS[3], sign, word[:-1] + (sign,)))
        for place, glyph in enumerate(word):
            if glyph in group and glyph != sign:
                out.append((KINDS[4], sign, word[:place] + (sign,) + word[place + 1 :]))
    return out


def hits(words: list[Word], groups: list[list[str]], vocabulary: Counter) -> dict[str, tuple[int, int]]:
    """
    For every kind of variant: how many forms are words of the book, and how many words of the column
    have such a form.
    """
    found = {kind: [0, 0] for kind in KINDS + ("cokoli z toho",)}
    for word, group in zip(words, groups):
        of_word = Counter()
        distinct = set()
        for kind, _, form in forms(word, group):
            if vocabulary[form]:
                of_word[kind] += 1
                distinct.add(form)
        for kind, count in of_word.items():
            found[kind][0] += count
            found[kind][1] += 1
        found["cokoli z toho"][0] += len(distinct)
        found["cokoli z toho"][1] += bool(distinct)
    return {kind: (forms_found, words_found) for kind, (forms_found, words_found) in found.items()}


def running_text(words: list[Word], groups: list[list[str]], book: list[list[Word]], dealer: random.Random) -> None:
    print("### Teorie 15: je sloupec běžící text?\n")
    seams = [(first[-1], second[0]) for line in book for first, second in zip(line, line[1:])]
    seam = scorer(seams)
    inside = scorer([pair for line in book for word in line for pair in zip(word, word[1:])])

    print("| co | skóre v pořadí listu | při přeházení pořadí v průměru | tolik nebo víc | tolik nebo míň |")
    print("|---|---|---|---|---|")
    ends = [(word[-1], word[0]) for word in words]
    row("sloupec slov: šev mezi slovy pod sebou", ends, lambda order: sum(seam(first[0], second[1]) for first, second in zip(order, order[1:])), dealer)
    signs = [sign for group in groups for sign in group]
    row("sloupec znaků: dva znaky pod sebou jako dva glyfy vedle sebe ve slově", signs, lambda order: sum(inside(first, second) for first, second in zip(order, order[1:]) if plain(first) and plain(second)), dealer)
    row("sloupec znaků: dva znaky pod sebou jako šev", signs, lambda order: sum(seam(first, second) for first, second in zip(order, order[1:]) if plain(first) and plain(second)), dealer)
    print()
    print("| co | skóre na listu | při rozdání skupin mezi slova | tolik nebo víc | tolik nebo míň |")
    print("|---|---|---|---|---|")
    matched(
        "znak, u kterého slovo stojí, a první glyf slova jako šev",
        words,
        groups,
        lambda word, group: seam(group[0], word[0]) if plain(group[0]) else 0.0,
        dealer,
    )
    matched(
        "poslední glyf slova a znak pod ním jako šev",
        words,
        groups,
        lambda word, group: seam(word[-1], group[1]) if len(group) > 1 and plain(group[1]) else 0.0,
        dealer,
    )
    print()

    print("| slovo | poslední glyf | znak pod znakem slova | kolikrát je to v knize šev | čekáno z četností | skóre |")
    print("|---|---|---|---|---|---|")
    both = Counter(seams)
    last = Counter(pair[0] for pair in seams)
    first = Counter(pair[1] for pair in seams)
    for word, group in zip(words, groups):
        if len(group) > 1 and plain(group[1]):
            print(f"| {code(''.join(word))} | {code(word[-1])} | {code(group[1])} | {both[(word[-1], group[1])]} | {czech(last[word[-1]] * first[group[1]] / len(seams), 1)} | {czech(seam(word[-1], group[1]), 2)} |")
    print()


def scorer(pairs: list[tuple[str, str]]) -> Callable[[str, str], float]:
    """
    The logarithm (base 2) of how much more often the pair is seen than its two halves alone would give,
    with SMOOTH added to the seen and to the expected count, so that a pair of two rare glyphs scores near
    nothing.
    """
    both = Counter(pairs)
    first = Counter(pair[0] for pair in pairs)
    second = Counter(pair[1] for pair in pairs)

    def score(one: str, other: str) -> float:
        expected = first[one] * second[other] / len(pairs)
        return math.log2((both[(one, other)] + SMOOTH) / (expected + SMOOTH))

    return score


def row(said: str, order: list, score: Callable[[list], float], dealer: random.Random) -> None:
    seen = score(order)
    dealt = []
    for _ in range(DEALS):
        other = order[:]
        dealer.shuffle(other)
        dealt.append(score(other))
    print(f"| {said} | {czech(seen, 2)} | {czech(sum(dealt) / len(dealt), 2)} | {share(dealt, seen, True)} | {share(dealt, seen, False)} |")


def matched(said: str, words: list[Word], groups: list[list[str]], score: Callable[[Word, list[str]], float], dealer: random.Random) -> None:
    seen = sum(score(word, group) for word, group in zip(words, groups))
    dealt = []
    for _ in range(DEALS):
        other = groups[:]
        dealer.shuffle(other)
        dealt.append(sum(score(word, group) for word, group in zip(words, other)))
    print(f"| {said} | {czech(seen, 2)} | {czech(sum(dealt) / len(dealt), 2)} | {share(dealt, seen, True)} | {share(dealt, seen, False)} |")


def sizes(words: list[Word], groups: list[list[str]], dealer: random.Random) -> None:
    print("### Teorie 16: jde počet znaků u slova se slovem?\n")
    counts = [len(group) for group in groups]
    features = {
        "šablona (souhláska, `a` nebo `o`, `r` nebo `l`, souhláska)": [float(shaped(word)) for word in words],
        "začátek `qo`": [float(word[:2] == ("q", "o")) for word in words],
        "počet glyfů": [float(len(word)) for word in words],
        "počet neprázdných částí": [float(filled(word)) for word in words],
    }
    print("| rys slova | průměr znaků u slov s rysem (nebo nad průměrem) | u ostatních | rozdíl | při rozdání skupin stejně velký nebo větší rozdíl |")
    print("|---|---|---|---|---|")
    for said, values in features.items():
        middle = sum(values) / len(values)
        marked = [value > middle for value in values]
        seen = apart(counts, marked)
        dealt = []
        for _ in range(DEALS):
            other = counts[:]
            dealer.shuffle(other)
            dealt.append(apart(other, marked))
        with_it = [count for count, mark in zip(counts, marked) if mark]
        without = [count for count, mark in zip(counts, marked) if not mark]
        print(f"| {said} | {czech(sum(with_it) / len(with_it), 2)} ({len(with_it)} slov) | {czech(sum(without) / len(without), 2)} ({len(without)} slov) | {czech(seen, 2)} | {czech(sum(1 for other in dealt if abs(other) >= abs(seen)) / len(dealt) * 100, 2)} % |")
    print()

    with_shape = [count for count, word in zip(counts, words) if shaped(word)]
    two = sum(1 for count in counts if count == 2)
    exact = math.comb(two, len(with_shape)) / math.comb(len(counts), len(with_shape))
    print(f"Slov se šablonou je {len(with_shape)} a právě dva znaky má {sum(1 for count in with_shape if count == 2)} z nich; dva znaky má {two} slov z {len(counts)}. Že všechna slova se šablonou padnou mezi slova se dvěma znaky, vyjde při rozdání v {czech(exact * 100, 2)} % (přesně). Zkoušené rysy jsou čtyři; šablona byla vidět před měřením.\n")


def apart(counts: list[int], marked: list[bool]) -> float:
    with_it = [count for count, mark in zip(counts, marked) if mark]
    without = [count for count, mark in zip(counts, marked) if not mark]
    return sum(with_it) / len(with_it) - sum(without) / len(without)


def signs_in_words(written: list[str], words: list[Word], groups: list[list[str]], dealer: random.Random) -> None:
    print("### Teorie 17: jsou znaky skupiny glyfy slova?\n")
    measures = {
        "poslední glyf slova je mezi jeho znaky": lambda word, group: word[-1] in group,
        "první glyf slova je mezi jeho znaky": lambda word, group: word[0] in group,
        "některý glyf slova je mezi jeho znaky": lambda word, group: any(glyph in group for glyph in word),
        "první znak skupiny je glyf slova": lambda word, group: group[0] in word,
        "každý znak skupiny, který je glyf, je glyf slova": lambda word, group: all(sign in word for sign in group if plain(sign)) and any(plain(sign) for sign in group),
    }
    print("| co | slov z 15 | při rozdání skupin | tolik nebo víc | slov se šablonou ze 7 | při rozdání | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|")
    with_shape = [shaped(word) for word in words]
    for said, holds in measures.items():
        seen = [holds(word, group) for word, group in zip(words, groups)]
        dealt_all, dealt_shape = [], []
        for _ in range(DEALS):
            other = groups[:]
            dealer.shuffle(other)
            now = [holds(word, group) for word, group in zip(words, other)]
            dealt_all.append(sum(now))
            dealt_shape.append(sum(1 for hit, mark in zip(now, with_shape) if hit and mark))
        of_shape = sum(1 for hit, mark in zip(seen, with_shape) if hit and mark)
        print(f"| {said} | {sum(seen)} | {czech(sum(dealt_all) / len(dealt_all), 1)} | {share(dealt_all, sum(seen), True)} | {of_shape} | {czech(sum(dealt_shape) / len(dealt_shape), 1)} | {share(dealt_shape, of_shape, True)} |")
    print()

    print("| slovo se šablonou | 1. souhláska | střed | 2. souhláska | znaky | 2. souhláska mezi znaky | zbylý znak |")
    print("|---|---|---|---|---|---|---|")
    for text, word, group in zip(written, words, groups):
        if shaped(word):
            rest = list(group)
            if word[-1] in rest:
                rest.remove(word[-1])
            print(f"| {code(text)} | {code(word[0])} | {code(word[1] + word[2])} | {code(word[3])} | {' '.join(code(sign) for sign in group)} | {'ano' if word[-1] in group else 'ne'} | {' '.join(code(sign) for sign in rest)} |")
    print()


def on_the_wheel(written: list[str], words: list[Word], book: list[list[Word]]) -> None:
    print("### Teorie 18: slova sloupce vyhláskovaná položkami kola\n")
    items = joined(wheel.ring_items())
    spelled: dict[Word, list[str]] = {}
    for name in RINGS:
        ring = items[name]
        for start in range(len(ring)):
            for length in range(1, RUN + 1):
                for step in (1, -1):
                    run = [ring[(start + step * place) % len(ring)] for place in range(length)]
                    if any("@" in item[0] for item in run):
                        continue

                    form = tuple(glyph for item in run for glyph in match.glyphs(item[0]))
                    said = f"{name[-1]}. prstenec, {' '.join(code(item[0]) for item in run)} od {czech(run[0][1], 0)}°{'' if step == 1 or length == 1 else ', proti směru zápisu'}"
                    spelled.setdefault(form, []).append((length, said))

    print("| slovo | kde na kole | položek |")
    print("|---|---|---|")
    found_one, found_more = 0, 0
    for text, word in zip(written, words):
        places = spelled.get(word, [])
        if places:
            shortest = min(length for length, _ in places)
            found_one += shortest == 1
            found_more += shortest > 1
            for length, said in sorted(set(places))[:3]:
                print(f"| {code(text)} | {said} | {length} |")
    print()

    running = [word for line in book for word in line]
    one = sum(1 for word in running if any(length == 1 for length, _ in spelled.get(word, []))) / len(running)
    more = sum(1 for word in running if word in spelled and all(length > 1 for length, _ in spelled[word])) / len(running)
    types = set(running)
    print(f"Jednou položkou kola je psáno {found_one} slov sloupce z {len(words)}, dvěma až {RUN} položkami vedle sebe {found_more}. Ze slov knihy (běžící text, {len(running)} slov) je jednou položkou psáno {czech(one * 100, 1)} % a dvěma až {RUN} položkami {czech(more * 100, 1)} %; z {len(types)} různých slov knihy {czech(sum(1 for word in types if any(length == 1 for length, _ in spelled.get(word, []))) / len(types) * 100, 1)} % a {czech(sum(1 for word in types if word in spelled and all(length > 1 for length, _ in spelled[word])) / len(types) * 100, 1)} %.")
    print("To je podíl, který nesou běžná slova; slova sloupce běžná nejsou. Proti různým slovům knihy stejně častým jako slovo sloupce (polovina až dvojnásobek výskytů; u slova, které v knize není, slova s jedním výskytem):\n")
    counts = Counter(running)
    chances: dict[str, list[float]] = {"jednou položkou": [], f"dvěma až {RUN} položkami": [], "jakkoli": []}
    for word in words:
        own = counts[word]
        alike = [other for other, count in counts.items() if other != word and (count == 1 if not own else own / 2 <= count <= own * 2)]
        single = sum(1 for other in alike if any(length == 1 for length, _ in spelled.get(other, []))) / len(alike)
        several = sum(1 for other in alike if other in spelled and all(length > 1 for length, _ in spelled[other])) / len(alike)
        for said, chance in zip(chances, (single, several, single + several)):
            chances[said].append(chance)
    print("| jak je slovo psáno | slov sloupce | čekáno | tolik nebo víc |")
    print("|---|---|---|---|")
    for (said, own), count in zip(chances.items(), (found_one, found_more, found_one + found_more)):
        print(f"| {said} | {count} | {czech(sum(own), 2)} | {czech(at_least(own, count) * 100, 2)} % |")


def at_least(chances: list[float], count: int) -> float:
    """
    The chance that at least `count` of independent things with these chances come true.
    """
    ways = [1.0]
    for chance in chances:
        ways = [(ways[hits] if hits < len(ways) else 0.0) * (1 - chance) + (ways[hits - 1] * chance if hits else 0.0) for hits in range(len(ways) + 1)]
    return sum(ways[count:])


def shaped(word: Word) -> bool:
    return len(word) == 4 and word[1] in VOWELS and word[2] in LIQUIDS


def filled(word: Word) -> int:
    return sum(1 for part in word_parts.parts(word) if part != "-")


def plain(sign: str) -> bool:
    return not sign.isdigit() and len(match.glyphs(sign)) == 1


def share(dealt: list[float], seen: float, more: bool) -> str:
    return czech(sum(1 for other in dealt if (other >= seen if more else other <= seen)) / len(dealt) * 100, 1) + " %"


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
