"""
Where in the paragraphs of f66r and f49v do the numbered signs of the column stand, and what stands at the
second lines? (theories 9 and 10 of remotefox_analyza_spojeni_dokumentu.md; their quick counts done over
as a script)

Signs     Every sign of the column of f66r with the line it pairs off with (f66r_figure.paired_off), the
          paragraph of the line and its place in the paragraph. The numbered signs (169, 172 and 195, which
          RemoteFox reads as 172): how many stand at a second line of a paragraph, and at a second line of
          a paragraph whose first word begins with t. Null, exact: the numbered signs dealt among the signs
          that have a line. The same for the column of f49v (column_f49v.read; its numbered signs).
Sair      The lines of f66r whose first word begins with sair or saiir: how many are second lines of
          paragraphs. Null, exact: those lines dealt among the lines of the leaf. Beside it the book (every
          page but f66r): how often a line begins so, at a second line of a paragraph and elsewhere.
Variants  How alike are the lines standing at the same place of two paragraphs of f66r (the first with the
          first, the second with the second; the score of f66r_lines_alike.alike_at_places) against all
          pairs of lines of different paragraphs. Null: the lines of every paragraph in a new order.

No predictions: these are counts made by hand in the night, done over. What was not counted then and was
worked out before the first run: with 195 taken as a numbered sign two of three stand at second lines, and
at least two of three do so in 5,6 % of dealings (2 of 2 without it in 2 %).

The text of f66r is as written (the words of the transliteration at both kinds of space, corpus.tokens);
nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_paragraphs.py > f66r_paragraphs_run.txt
"""

from __future__ import annotations

import re
import math
import corpus
import random
import statistics
import column_f49v
import f66r_figure as leaf
import f66r_wheel_match as match
from f66r_lines_alike import alike_at_places
from theory_page_figures import code

LEAF = "f66r"
OTHER = "f49v"
SAIR = re.compile(r"sai+r")
DEALS = 20000

Place = tuple[int, int]


def main() -> None:
    table = [token for token in corpus.tokens() if token.kind == "P"]
    places, firsts, lines = paragraphs_of(table, LEAF)
    rows = leaf.read_rows()
    signs = [match.shown(row.text) for row in rows["znak"]]
    paired = {sign: line for sign, line in leaf.paired_off(rows) if sign is not None}

    print("### Sloupec znaků f66r po odstavcích\n")
    print("| odstavec | řádků | první slovo | znaky před řádky | druhý řádek začíná |")
    print("|---|---|---|---|---|")
    for paragraph in sorted({place[0] for place in places}):
        own = [line for line, place in enumerate(places) if place[0] == paragraph]
        before = [code(sign) for number, sign in enumerate(signs) if paired[number] in own]
        print(f"| {paragraph} | {len(own)} | {code(firsts[own[0]])} | {' '.join(before)} | {code(firsts[own[1]]) if len(own) > 1 else '–'} |")
    alone = [code(sign) for number, sign in enumerate(signs) if paired[number] is None]
    print(f"\nZnaky bez řádku: {', '.join(alone) or 'žádný'}.\n")

    print("### Číslované znaky a místo řádku v odstavci\n")
    print("| list | znak | pořadí ve sloupci | odstavec | řádek odstavce | první slovo odstavce |")
    print("|---|---|---|---|---|---|")
    with_line = [number for number in range(len(signs)) if paired[number] is not None]
    numbered = [number for number in with_line if signs[number].isdigit()]
    for number in numbered:
        paragraph, at = places[paired[number]]
        opener = firsts[next(line for line, place in enumerate(places) if place == (paragraph, 1))]
        print(f"| {LEAF} | {code(signs[number])} | {number + 1}. | {paragraph} | {at}. | {code(opener)} |")
    column, other_lines = column_f49v.read()
    other_places, other_firsts, _ = paragraphs_of(table, OTHER)
    if len(column) != len(other_places):
        raise ValueError(f"{len(column)} signs of {OTHER}, {len(other_places)} lines")
    other_numbered = [number for number, sign in enumerate(column) if any(glyph.isdigit() for glyph in sign)]
    for number in other_numbered:
        paragraph, at = other_places[number]
        opener = other_firsts[next(line for line, place in enumerate(other_places) if place == (paragraph, 1))]
        print(f"| {OTHER} | {code(match.shown(column[number]))} | {number + 1}. | {paragraph} | {at}. | {code(opener)} |")
    print()

    print("| list | co se počítá | číslovaných znaků | z nich tam | míst toho druhu ze všech | při rozdání tolik nebo víc |")
    print("|---|---|---|---|---|---|")
    second = [number for number in with_line if places[paired[number]][1] == 2]
    with_t = [number for number in second if firsts[next(line for line, place in enumerate(places) if place == (places[paired[number]][0], 1))].startswith("t")]
    for said, chosen, marks in (
        ("u druhého řádku odstavce", numbered, second),
        ("u druhého řádku odstavce na `t`", numbered, with_t),
        ("totéž bez 195: u druhého řádku odstavce", [number for number in numbered if signs[number] != "195"], second),
        ("totéž bez 195: u druhého řádku odstavce na `t`", [number for number in numbered if signs[number] != "195"], with_t),
    ):
        hits = sum(1 for number in chosen if number in marks)
        print(f"| {LEAF} | {said} | {len(chosen)} | {hits} | {len(marks)} z {len(with_line)} | {czech(tail(len(with_line), len(marks), len(chosen), hits) * 100, 2)} % |")
    other_second = [number for number, place in enumerate(other_places) if place[1] == 2]
    hits = sum(1 for number in other_numbered if number in other_second)
    print(f"| {OTHER} | u druhého řádku odstavce | {len(other_numbered)} | {hits} | {len(other_second)} z {len(column)} | {czech(tail(len(column), len(other_second), len(other_numbered), hits) * 100, 2)} % |")
    rare = [number for number in other_numbered if column.count(column[number]) == 1]
    hits = sum(1 for number in rare if number in other_second)
    print(f"| {OTHER} | totéž jen pro znaky, které jsou ve sloupci jednou | {len(rare)} | {hits} | {len(other_second)} z {len(column)} | {czech(tail(len(column), len(other_second), len(rare), hits) * 100, 2)} % |")
    print()

    print("### Řádky, které začínají na `sair` nebo `saiir`\n")
    starting = [line for line, word in enumerate(firsts) if SAIR.match(word)]
    seconds = [line for line, place in enumerate(places) if place[1] == 2]
    hits = sum(1 for line in starting if line in seconds)
    print(f"Na f66r je jich {len(starting)} ({', '.join(code(firsts[line]) for line in starting)}; řádky odstavců: {', '.join(f'{places[line][0]}/{places[line][1]}' for line in starting)}); u druhých řádků odstavců {hits}. Druhých řádků je {len(seconds)} z {len(places)}; při rozdání tolik nebo víc v {czech(tail(len(places), len(seconds), len(starting), hits) * 100, 2)} %.\n")
    counts = {"druhý řádek odstavce": [0, 0], "jiný řádek": [0, 0]}
    for page in sorted({token.page for token in table if token.page != LEAF}):
        page_places, page_firsts, _ = paragraphs_of(table, page)
        for place, word in zip(page_places, page_firsts):
            kind = "druhý řádek odstavce" if place[1] == 2 else "jiný řádek"
            counts[kind][0] += 1
            counts[kind][1] += bool(SAIR.match(word))
    print("| kniha bez f66r | řádků | začíná na `sair` nebo `saiir` |")
    print("|---|---|---|")
    for kind, (total, found) in counts.items():
        print(f"| {kind} | {total} | {found} ({czech(found / total * 100, 2)} %) |")
    print()

    print("### Jsou odstavce listu tatáž věta ve variantách?\n")
    dealer = random.Random(0)
    by_paragraph: dict[int, list[int]] = {}
    for line, place in enumerate(places):
        by_paragraph.setdefault(place[0], []).append(line)
    seen = same_place(by_paragraph, lines)
    dealt = []
    for _ in range(DEALS):
        mixed = {paragraph: dealer.sample(own, len(own)) for paragraph, own in by_paragraph.items()}
        dealt.append(same_place(mixed, lines))
    across = statistics.fmean(alike_at_places(lines[first], lines[second]) for first in range(len(lines)) for second in range(first + 1, len(lines)) if places[first][0] != places[second][0])
    print(f"Podoba stejnolehlých řádků dvou odstavců: {czech(seen, 3)}; všech dvojic řádků z různých odstavců: {czech(across, 3)}; při novém pořadí řádků uvnitř odstavců v průměru {czech(statistics.fmean(dealt), 3)}, tolik nebo víc v {czech(sum(1 for other in dealt if other >= seen) / len(dealt) * 100, 1)} %.")


def paragraphs_of(table: list, page: str) -> tuple[list[Place], list[str], list[list[tuple[str, ...]]]]:
    """
    For every line of paragraphs of the page its paragraph and its place in it (both from one), its first
    word as written, and its words in glyphs.
    """
    loci: dict[str, list] = {}
    for token in table:
        if token.page == page:
            loci.setdefault(token.locus, []).append(token)

    places, firsts, lines = [], [], []
    paragraph, at = 0, 0
    for tokens in loci.values():
        if tokens[0].opens or not paragraph:
            paragraph, at = paragraph + 1, 0
        at += 1
        places.append((paragraph, at))
        firsts.append(tokens[0].written)
        lines.append([corpus.glyphs_of(token.written, False) for token in tokens])
    return places, firsts, lines


def same_place(by_paragraph: dict[int, list[int]], lines: list) -> float:
    pairs = []
    order = sorted(by_paragraph)
    for place, first in enumerate(order):
        for second in order[place + 1 :]:
            pairs += [alike_at_places(lines[one], lines[other]) for one, other in zip(by_paragraph[first], by_paragraph[second])]
    return statistics.fmean(pairs)


def tail(everything: int, marked: int, drawn: int, seen: int) -> float:
    """
    The chance that of `drawn` things dealt among `everything` places at least `seen` land on the `marked`
    places.
    """
    return sum(math.comb(marked, count) * math.comb(everything - marked, drawn - count) for count in range(seen, min(marked, drawn) + 1)) / math.comb(everything, drawn)


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
