"""
What does the sign before a line of leaf f66r (and the word of the column to the left of it) do with the words
of the line? (theory 1 of remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8 Oct 2026: "the sign of the
wheel says what is not written in the lines beside the word")

Leaf f66r has a column of 15 words, a column of 34 single signs and 32 lines of text; leaf f49v has a column of
26 signs before its 26 lines. Asked here: which parts of the words (beginning, core, ending, first and last
glyph) are missing and which are in surplus in the lines of a sign, and is there a rule "sign -> what happens".

Leaves    f66r: a sign belongs to the line it pairs off with in height (f66r_figure.transcript, taken from
          there by reading what it prints), a word of the column owns the signs from the one nearest to it down
          to the next word (the same as f66r_wheel_match.groups_of_signs), and lies on the item of ring 4 of
          the wheel that I70 gives it (ring[(16 - place) % 35], anticlockwise). Two signs of the column have no
          line and are left out. f49v: the column as column_f49v reads it (f as p, @192 as r).
Parts     word_parts.parts (beginning, core, ending), the first and the last glyph, every glyph of the word,
          and the two edges of the line (first glyph of the first word, last glyph of the last word).
Table     Whole: sign against the value of a part over all words of the leaf, as one number (G of the table).
          Cells: for every sign with MIN_LINES lines and every value with CELL_FLOOR words, how many words of
          its lines have the value, against the deals; the rarest cell of the leaf is compared with the rarest
          cell of every deal (so looking at some hundreds of cells costs nothing). Swap: for every sign the
          value that lost the most words and the value that gained the most, the smaller of the two counts
          ("under X the ending a is written as b"); the best swap of the leaf against the best of every deal.
Own       The sign's own glyph in its line: words that start with it, end with it, hold it, lines without it,
          first word starting with it; the first two also for the line above and the line below. And the sign
          set before the first word of its line: is the result a word of the book (the letter before the line
          written apart, E14).
Blocks    f66r only. The words of the lines a word of the column owns: do they end with, start with or hold
          the item of ring 4 of the word (the quick count "11 where 23 is expected"), do they share a part with
          the word of the column, and are there words framed by the item and the sign (I70). Null: the items
          (the words of the column) dealt anew among the blocks.
Both      Do the signs the two leaves share shift the parts the same way: for every shared sign the share of
          every value under the sign less its share on the leaf, the two leaves multiplied and summed.
Book      The first glyph of a line of the book as the sign of the line (lines of paragraphs outside the two
          leaves, not the first of a paragraph, hands 2 and 3 together and hand 1; the first word is not
          counted). Carried: the shifts of the leaf multiplied by the shifts of the book. Own glyph and the
          CANDIDATES rarest cells of every leaf counted in the book against first glyphs dealt anew inside the
          page. All six forms of the text (metrics.STACKS); f66r also in the words of the transliteration cut
          at certain spaces only, the way the quick counts were made.
Null      The signs dealt anew among the lines of the leaf, DEALS times (FORM_DEALS in the other forms). It
          keeps the lines whole, so what lines have in common by themselves is not counted as the sign's work.
Control   The signs are dealt at random and a rule is planted into the lines of the leaf: under one sign the
          final y is written as l; under every sign a word without a beginning gets the sign in front; under
          every sign a word ending with the sign loses it; each in all, half or a quarter of the words. The
          same measures are run CONTROL_RUNS times and the share of runs that see the rule (under 5 %) is
          printed; with nothing planted, and with the words dealt anew among the lines, they must see nothing.
Merged    Nothing in the text. Signs: on f49v f = p and @192 = r as column_f49v has them; between the leaves
          f = p.
Tried     Every measure counted on a leaf in the text as written goes into one list, printed at the end with
          the count of measures; the rarest result is to be multiplied by it.
Added     After the first run (data/f66r_line_parts_run_first.txt): the control with nothing planted showed
          that the rarest cell was ranked unfairly (the seen table among the deals, a deal among the deals
          with itself; 65 % of empty runs "saw a rule"). Ranked together they saw nothing even where a rule
          was planted (second run), so the cell is now measured by its distance from the mean in spreads.
          Added then too: pairs of equal words in the lines of one sign (the sign as a state of a cipher),
          with a control where every sign has its own table of endings; the edges of the line against the
          sign of the line above and below; the column of items moved along the blocks as a second null.
          The whole tables of f66r came out more even than the deals, so the other tail is printed, with the
          column moved by k lines as a second null, and the oddness of the lines of every sign (G of a line
          against the leaf). The two edges of the line were added to the measure between the leaves and the
          last glyph of the line to the book; the biggest shifts the leaves share go to the book as
          candidates too; the measure of the blocks got its own control; the controls run 100 times, not 60.

Prediction, written before the first run: none of the whole tables and none of the swaps is rarer than 5 %
after it is multiplied by the count of measures, on either leaf. The quick count "words that end with the item
of ring 4 of their block: 11 where 23 is expected" shrinks when the items are dealt among blocks: the count
stands on which block the item y lands on, and comes out in more than 5 % of deals. Words that start with the
sign of their line stay in surplus on f66r (about twice, around 1 % one-sided) but f49v does not repeat it and
it does not carry the count of measures. The shared signs do not shift the parts the same way on the two
leaves, and the book does not show the candidates of the leaves (within two spreads of the deals in the six
forms). Controls: a swap of the ending in all words under a sign with four lines is seen in most runs, in half
of the words in about half of the runs, under a sign with two lines or one seldom; the sign added before a
quarter of the words is seen.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_line_parts.py > f66r_line_parts_run.txt
"""

from __future__ import annotations

import io
import corpus
import metrics
import functools
import contextlib
import column_f49v
import numpy as np
import f66r_figure as figure
import f57v_turntable as wheel
import f66r_wheel_match as match
from typing import Callable
from word_parts import parts
from word_parts import split
from collections import Counter
from f57v_reading import joined
from dataclasses import dataclass
from word_parts import ENDINGS
from f66r_wheel_match import czech
from theory_page_figures import code

Word = tuple[str, ...]
Line = list[Word]
Planter = Callable[[list[Line], list[str], np.random.Generator], list[Line]]

PAGES = ("f66r", "f49v")
MAIN = "written"
CERTAIN = "certain"
FORMS = {"written": "jak je psán", "clean": "očištěný", "careful": "opatrný řez", "loose": "volný řez", "standing": "samostatná slova", "bucket": "bucket", CERTAIN: "jen jisté mezery"}
HANDS = {"23": "ruce 2 a 3", "1": "ruka 1"}
DEALS = 5000
FORM_DEALS = 1000
BOOK_DEALS = 200
CONTROL_DEALS = 200
CONTROL_RUNS = 100
SEEN = 0.05
RARE = 3
CELL_FLOOR = 5
MIN_LINES = 2
SHOWN_CELLS = 2
CANDIDATES = 5
SHOWN_SHARED = 10
BOOK_FLOOR = 30
QUARTER = 0.25
EVENED = 0.375
RING = "prstenec4"
RING_START = 16
BETWEEN_LEAVES = {"f": "p"}
OTHER = "…"
NONE = "-"
TRIED: list[tuple[str, str, float]] = []


def main() -> None:
    book = Book()
    leaves = [read_f66r(book), read_f49v(book)]

    print("# Co dělá znak před řádkem se slovy řádku: f66r a f49v\n")
    shown_signs(leaves)
    whole_tables(leaves)
    unusual_lines(leaves)
    candidates = missing_and_extra(leaves, book)
    swapped_parts(leaves)
    shared_words(leaves)
    own_glyph(leaves)
    letter_written_apart(leaves, book)
    word_and_ring(leaves[0])
    candidates += same_on_both(leaves[0], leaves[1], book)
    carried_to_book(leaves, book)
    own_glyph_in_book(book)
    candidates_in_book(candidates, book)
    controls(leaves)
    control_of_blocks(leaves[0])
    control_of_both(leaves[0], leaves[1])
    count_of_measures()


def read_f66r(book: Book) -> Leaf:
    """
    Leaf f66r: the sign of every line as f66r_figure.transcript pairs them (read from what it prints: eight
    columns for the word of the column, five for the sign, then the line), the block of every line (the word
    of the column that owns its sign) and the item of ring 4 every word of the column lies on.
    """
    rows = figure.read_rows()
    readings = figure.read_lines()
    printed = io.StringIO()
    with contextlib.redirect_stdout(printed):
        figure.transcript(rows, readings, "")

    signs, blocks = [], []
    block = -1
    for row in printed.getvalue().split("```")[1].splitlines():
        block += bool(row[:8].strip())
        if row[13:].strip():
            signs.append(row[8:13].strip())
            blocks.append(block)

    lines = book.lines_of_page("f66r")
    lines[CERTAIN] = [[match.glyphs(word) for word in words] for _, words in readings]
    column = [match.glyphs(row.text) for row in rows["slovo"]]
    ring = [match.token(text) for text, _, _ in joined(wheel.ring_items())[RING]]
    items = [ring[(RING_START - place) % len(ring)] for place in range(len(column))]
    if any(len(text) != len(signs) for text in lines.values()) or block != len(column) - 1:
        raise ValueError(f"f66r: {len(signs)} signs with a line, {block + 1} blocks, lines {[len(text) for text in lines.values()]}")

    return Leaf("f66r", signs, lines, blocks, column, items)


def read_f49v(book: Book) -> Leaf:
    column, _ = column_f49v.read()
    lines = book.lines_of_page("f49v")
    if len(lines[MAIN]) != len(column):
        raise ValueError(f"f49v: {len(column)} signs, {len(lines[MAIN])} lines")

    return Leaf("f49v", [sign.replace("@", "").replace(";", "") for sign in column], lines, [], [], [])


def shown_signs(leaves: list[Leaf]) -> None:
    print("### Co stojí před řádky\n")
    print("Znak a řádky, u kterých stojí (pořadí řádku shora), s počtem slov v textu, jak je psán. Pravidlo jednoho znaku jde hledat jen tam, kde má znak aspoň dva řádky.\n")
    print("| list | znak | řádků | které | slov |")
    print("|---|---|---|---|---|")
    for leaf in leaves:
        for sign, count in Counter(leaf.signs).most_common():
            places = [place for place, under in enumerate(leaf.signs) if under == sign]
            print(f"| {leaf.name} | {code(sign)} | {count} | {', '.join(str(place + 1) for place in places)} | {sum(len(leaf.lines[MAIN][place]) for place in places)} |")
    print()
    blocks = leaves[0]
    print("Bloky f66r: slovo sloupce, položka čtvrtého prstence, na které leží, a znaky jeho řádků.\n")
    print("| slovo sloupce | položka 4. prstence | znaky řádků | řádky |")
    print("|---|---|---|---|")
    for place, (word, item) in enumerate(zip(blocks.column, blocks.items)):
        owned = [line for line, block in enumerate(blocks.blocks) if block == place]
        print(f"| {code(''.join(word))} | {code(''.join(item))} | {' '.join(code(blocks.signs[line]) for line in owned)} | {', '.join(str(line + 1) for line in owned)} |")
    print()


def whole_tables(leaves: list[Leaf]) -> None:
    """
    Sign against the value of a part, the whole table as one number: in how many deals of the signs among the
    lines the table is as uneven or more. For the text as written also the other tail (a table more even than
    the deals) and the place of the table among the tables with the whole column moved down by k lines, which
    keep the order of the column.
    """
    dealer = np.random.default_rng(1)
    print("### Souvisí znak s některou částí slov svého řádku?\n")
    print("Celá tabulka „znak × hodnota části“ jako jedno číslo (G). V buňce: v kolika procentech rozdání znaků mezi řádky vyjde tabulka stejně nerovná nebo nerovnější. Malé číslo by znamenalo, že znak o té části něco říká.\n")
    for leaf in leaves:
        kinds, labels = coded(leaf.signs)
        moved = np.array([np.roll(np.arange(len(labels)), shift) for shift in range(len(labels))])
        other_tail = []
        print(f"**{leaf.name}**\n")
        print("| část | " + " | ".join(FORMS[form] for form in leaf.lines) + " |")
        print("|---|" + "---|" * len(leaf.lines))
        for family in FAMILIES:
            shares = []
            for form, lines in leaf.lines.items():
                counts = counted(lines, family)[1]
                found = association(dealt_tables(labels, len(kinds), counts, orders_of(len(labels), deals_of(form), dealer)))
                shares.append(share_over(found))
                if form == MAIN:
                    shifted = association(dealt_tables(labels, len(kinds), counts, moved))
                    other_tail.append(f"| {family} | {czech(found[0], 0)} | {czech(found[1:].mean(), 0)} | {percent(share_under(found))} | {int((shifted < shifted[0]).sum()) + 1}. z {len(shifted)} |")
            TRIED.append((leaf.name, f"celá tabulka: {family}", shares[0]))
            print(f"| {family} | " + " | ".join(percent(share) for share in shares) + " |")
        print()
        print("Druhý konec, text, jak je psán: jak často vyjde tabulka stejně rovná nebo rovnější, a kolikátá nejrovnější je mezi tabulkami, kde se celý sloupec znaků posune o 0 až n − 1 řádků (pořadí sloupce zůstává, první je nejrovnější).\n")
        print("| část | G | průměr rozdání | stejně rovná nebo rovnější | pořadí mezi posuny sloupce |")
        print("|---|---|---|---|---|")
        print("\n".join(other_tail))
        print()


def unusual_lines(leaves: list[Leaf]) -> None:
    """
    How far the glyphs of a line lie from the glyphs of the whole leaf, by the sign of the line. A whole table
    comes out even when the unusual lines belong to signs that repeat: their lines are summed in the table.
    """
    dealer = np.random.default_rng(13)
    print("### Jak zvláštní jsou řádky kterého znaku\n")
    print("Zvláštnost řádku: jak daleko jsou počty jeho glyfů od počtů, jaké by měl podle celého listu (G řádku proti listu; jak je psán). Průměr přes řádky znaku proti rozdání znaků mezi řádky. Celá tabulka výš vyjde rovná, když zvláštní řádky patří znakům, které se opakují: jejich řádky se v tabulce sečtou.\n")
    print("| list | znak | řádků | průměrná zvláštnost řádků | při rozdání | tolik nebo míň | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|")
    for leaf in leaves:
        odd = oddness(counted(leaf.lines[MAIN], "glyf kdekoli ve slově")[1])
        kinds, labels = coded(leaf.signs)
        sizes = np.array([leaf.signs.count(kind) for kind in kinds])
        sums = dealt_tables(labels, len(kinds), odd[:, None], orders_of(len(labels), DEALS, dealer))[:, :, 0]
        repeated = sizes >= MIN_LINES
        gap = sums[:, repeated].sum(axis=1) / sizes[repeated].sum() - sums[:, ~repeated].sum(axis=1) / sizes[~repeated].sum()
        TRIED.append((leaf.name, "zvláštnost řádků: znaky, které se opakují, minus jednorázové", two_sided(gap)))
        print(f"| {leaf.name} | opakované minus jednorázové | {sizes[repeated].sum()} a {sizes[~repeated].sum()} | {czech(gap[0], 1)} | {czech(gap[1:].mean(), 1)} | {percent(share_under(gap))} | {percent(share_over(gap))} |")
        for place in np.flatnonzero(repeated):
            found = sums[:, place] / sizes[place]
            TRIED.append((leaf.name, f"zvláštnost řádků znaku {kinds[place]}", two_sided(found)))
            print(f"| {leaf.name} | {code(kinds[place])} | {sizes[place]} | {czech(found[0], 1)} | {czech(found[1:].mean(), 1)} | {percent(share_under(found))} | {percent(share_over(found))} |")
    print()


def missing_and_extra(leaves: list[Leaf], book: Book) -> list[Candidate]:
    """
    The table "sign -> what is missing and what is in surplus" of every leaf, and how rare its rarest cell is
    among the rarest cells of the deals. Returns the CANDIDATES rarest cells of every leaf whose sign is a
    glyph that opens lines of the book and whose part is a part of the word, to be looked for in the book.
    """
    dealer = np.random.default_rng(2)
    openers = openers_of(book)
    candidates = []
    print("### Znak → co v jeho řádcích chybí a co přebývá\n")
    print(f"Pro každý znak s aspoň {MIN_LINES} řádky a každou hodnotu části s aspoň {CELL_FLOOR} slovy na listu: kolik slov jeho řádků ji má, proti rozdání znaků mezi řádky. V tabulce {SHOWN_CELLS} nejvzácnější úbytky a {SHOWN_CELLS} nejvzácnější přebytky každého znaku: počet proti průměru rozdání, v závorce v kolika procentech rozdání vyjde tolik nebo míň (u přebytku tolik nebo víc). Text, jak je psán.\n")
    for leaf in leaves:
        cells, alone = rarest_cells(leaf.lines[MAIN], leaf.signs, orders_of(len(leaf.signs), DEALS, dealer))
        TRIED.append((leaf.name, "nejodlehlejší políčko tabulky znak → část", alone))
        print(f"**{leaf.name}** ({len(cells)} políček)\n")
        print("| znak | řádků | chybí | přebývá |")
        print("|---|---|---|---|")
        for sign, count in Counter(leaf.signs).most_common():
            mine = [cell for cell in cells if cell.sign == sign]
            if not mine:
                continue

            missing = sorted((cell for cell in mine if cell.seen < cell.dealt), key=lambda cell: cell.under)[:SHOWN_CELLS]
            extra = sorted((cell for cell in mine if cell.seen > cell.dealt), key=lambda cell: cell.over)[:SHOWN_CELLS]
            print(f"| {code(sign)} | {count} | {'; '.join(cell.told(cell.under) for cell in missing)} | {'; '.join(cell.told(cell.over) for cell in extra)} |")
        print()
        furthest = max(cells, key=lambda cell: cell.away)
        print(f"Nejodlehlejší políčko listu: u znaku {code(furthest.sign)} {furthest.told(furthest.rarity)}, {czech(furthest.away, 1)} rozptylu rozdání od průměru (počet po odmocnění). Stejně odlehlé nebo odlehlejší políčko má někde v tabulce {percent(alone)} rozdání.\n")
        others = []
        for form, lines in leaf.lines.items():
            if form != MAIN:
                found, share = rarest_cells(lines, leaf.signs, orders_of(len(leaf.signs), FORM_DEALS, dealer))
                far = max(found, key=lambda cell: cell.away)
                others.append(f"{FORMS[form]} {percent(share)} ({code(far.sign)}: {named(far.family, far.value)})")
        print(f"Ostatní podoby textu, nejodlehlejší políčko proti rozdáním: {'; '.join(others)}.\n")
        candidates += [Candidate(leaf.name, cell.sign, cell.family, cell.value, cell.seen < cell.dealt, f"{cell.seen:.0f} proti {czech(cell.dealt, 1)}") for cell in cells if cell.family in WORD_PARTS and cell.sign in openers][:CANDIDATES]

    return candidates


def swapped_parts(leaves: list[Leaf]) -> None:
    """
    "Under the sign X the ending a is not written and b is written for it": for every sign the value that lost
    the most words against the deals and the value that gained the most; the swap is as big as the smaller of
    the two. The biggest swap of the leaf against the biggest swap of every deal.
    """
    dealer = np.random.default_rng(3)
    print("### Nahrazuje se u některého znaku jedna hodnota jinou?\n")
    print("Pro každý znak hodnota, která proti rozdání nejvíc ubyla, a hodnota, která nejvíc přibyla; záměna je velká jako menší z obou rozdílů (ve slovech). V tabulce největší záměna listu v textu, jak je psán, a v kolika procentech rozdání vyjde největší záměna stejně velká nebo větší.\n")
    for leaf in leaves:
        print(f"**{leaf.name}**\n")
        print("| část | u znaku | ubylo | přibylo | slov | " + " | ".join(FORMS[form] for form in leaf.lines) + " |")
        print("|---|---|---|---|---|" + "---|" * len(leaf.lines))
        for family in SWAPPED:
            shares, told = [], ""
            for form, lines in leaf.lines.items():
                kinds, labels = coded(leaf.signs)
                values, counts = counted(lines, family)
                tables = dealt_tables(labels, len(kinds), counts, orders_of(len(labels), deals_of(form), dealer))
                moved, sign, lost, gained = swapped(tables, with_lines(kinds, leaf.signs))
                shares.append(share_over(moved))
                if form == MAIN:
                    told = f"{code(kinds[sign])} | {named(family, values[lost])} | {named(family, values[gained])} | {czech(moved[0], 1)}"
            TRIED.append((leaf.name, f"záměna: {family}", shares[0]))
            print(f"| {family} | {told} | " + " | ".join(percent(share) for share in shares) + " |")
        print()


def shared_words(leaves: list[Leaf]) -> None:
    """
    If the sign were a state of a cipher (every sign its own table), one word of the plain text would be
    written the same way only under the same sign: lines of one sign would share words more than other lines.
    Counted: pairs of equal words (equal cores) in two different lines of one sign.
    """
    dealer = np.random.default_rng(15)
    units: dict[str, Callable[[Word], object]] = {"dvojic stejných slov ve dvou řádcích téhož znaku": lambda word: word, "dvojic slov se stejným jádrem ve dvou řádcích téhož znaku": lambda word: cut(word)[1]}
    print("### Sdílejí řádky téhož znaku slova?\n")
    print("Kdyby znak byl stav šifry (každý znak vlastní tabulka), psalo by se totéž slovo předlohy stejně jen u téhož znaku. Proti znakům rozdaným znovu mezi řádky. Poslední sloupec: ostatní podoby textu, pozorováno / průměr rozdání (podíl rozdání na bližším konci).\n")
    print("| list | co se počítá | pozorováno | při rozdání | tolik nebo míň | tolik nebo víc | ostatní podoby |")
    print("|---|---|---|---|---|---|---|")
    for leaf in leaves:
        kinds, labels = coded(leaf.signs)
        for name, unit in units.items():
            first, rest = None, []
            for form, lines in leaf.lines.items():
                found = shared_within_signs(lines, labels, len(kinds), orders_of(len(labels), deals_of(form), dealer), unit)
                if form == MAIN:
                    first = found
                else:
                    rest.append(told_briefly(found))
            TRIED.append((leaf.name, name, two_sided(first)))
            print(f"| {leaf.name} | {name} | {first[0]:.0f} | {czech(first[1:].mean(), 1)} | {percent(share_under(first))} | {percent(share_over(first))} | {' · '.join(rest)} |")
    print()


def own_glyph(leaves: list[Leaf]) -> None:
    """
    The sign's own glyph in the words of its line (and of the line above and below): counted against the
    signs dealt anew among the lines, both tails.
    """
    dealer = np.random.default_rng(4)
    print("### Znak sám ve slovech svého řádku\n")
    print("Počítá se přes všechny řádky listu; znak, který není glyf textu (číslované znaky), nepřispívá. Pozorováno proti průměru rozdání znaků mezi řádky, pak podíl rozdání s tolika nebo míň a s tolika nebo víc. Poslední sloupec: ostatní podoby textu, pozorováno / průměr rozdání (podíl rozdání na bližším konci).\n")
    for leaf in leaves:
        print(f"**{leaf.name}**\n")
        print("| co se počítá | který řádek | pozorováno | při rozdání | tolik nebo míň | tolik nebo víc | " + " · ".join(FORMS[form] for form in leaf.lines if form != MAIN) + " |")
        print("|---|---|---|---|---|---|---|")
        for name, (fits, offsets) in OWN.items():
            for offset in offsets:
                first, rest = None, []
                for form, lines in leaf.lines.items():
                    kinds, labels = coded(leaf.signs)
                    found = paired(own_counts(lines, kinds, fits), labels, orders_of(len(labels), deals_of(form), dealer), offset)
                    if form == MAIN:
                        first = found
                    else:
                        rest.append(told_briefly(found))
                TRIED.append((leaf.name, f"{name}, {OFFSETS[offset]}", two_sided(first)))
                print(f"| {name} | {OFFSETS[offset]} | {first[0]:.0f} | {czech(first[1:].mean(), 1)} | {percent(share_under(first))} | {percent(share_over(first))} | {' · '.join(rest)} |")
        print()


def letter_written_apart(leaves: list[Leaf], book: Book) -> None:
    """
    Is the sign the letter that elsewhere stands before the first word of a line (E14), written apart: the
    sign set before the first word of its line gives a word that stands in the paragraphs of the book.
    """
    dealer = np.random.default_rng(5)
    print("### Je znak písmeno před prvním slovem řádku, napsané stranou?\n")
    print("Znak se přiloží před první slovo svého řádku; počítají se řádky, kde tak vznikne slovo, které stojí v odstavcích knihy mimo oba listy (v téže podobě textu). Proti znakům rozdaným znovu mezi řádky.\n")
    print("| list | podoba | řádků | při rozdání | tolik nebo míň | tolik nebo víc | která slova vzniknou |")
    print("|---|---|---|---|---|---|---|")
    for leaf in leaves:
        for form, lines in leaf.lines.items():
            known = book.known_words(MAIN if form == CERTAIN else form)
            kinds, labels = coded(leaf.signs)
            joins = np.array([[float(bool(sign_glyphs(kind)) and sign_glyphs(kind) + line[0] in known) for line in lines] for kind in kinds])
            found = paired(joins, labels, orders_of(len(labels), deals_of(form), dealer), 0)
            made = [code("".join(sign_glyphs(sign) + line[0])) for sign, line in zip(leaf.signs, lines) if sign_glyphs(sign) and sign_glyphs(sign) + line[0] in known]
            if form == MAIN:
                TRIED.append((leaf.name, "znak před prvním slovem řádku dá slovo knihy", two_sided(found)))
            print(f"| {leaf.name} | {FORMS[form]} | {found[0]:.0f} z {len(lines)} | {czech(found[1:].mean(), 1)} | {percent(share_under(found))} | {percent(share_over(found))} | {' '.join(made)} |")
    print()


def word_and_ring(leaf: Leaf) -> None:
    """
    The blocks of f66r: the words of the lines a word of the column owns against the item of ring 4 the word
    lies on and against the word itself. Null: the items (the words) dealt anew among the blocks.
    """
    dealer = np.random.default_rng(6)
    size = len(leaf.column)
    print("### Slovo sloupce a jeho položka čtvrtého prstence proti slovům jeho řádků (f66r)\n")
    print("Blok jsou řádky, které slovo sloupce vlastní. Pozorováno proti průměru při rozdání položek (slov sloupce) znovu mezi bloky, podíl rozdání s tolika nebo míň a s tolika nebo víc. Pořadí mezi posuny: kolikátý nejmenší je pozorovaný počet mezi patnácti počty, kde se celý sloupec položek (slov) posune o 0 až 14 bloků; drží, co mají sousední bloky společného. Poslední sloupec: ostatní podoby textu, pozorováno / průměr rozdání (podíl rozdání na bližším konci).\n")
    print("| co se počítá | pozorováno | při rozdání | tolik nebo míň | tolik nebo víc | pořadí mezi posuny sloupce | " + " · ".join(FORMS[form] for form in leaf.lines if form != MAIN) + " |")
    print("|---|---|---|---|---|---|---|")
    for name, (things, fits) in in_blocks(leaf).items():
        first, rest = None, []
        for form, lines in leaf.lines.items():
            found = laid_on_blocks(things, block_words(leaf.blocks, lines), fits, deals_of(form), dealer)
            if form == MAIN:
                first = found
            else:
                rest.append(told_briefly(found))
        moved = moved_along_blocks(things, block_words(leaf.blocks, leaf.lines[MAIN]), fits)
        TRIED.append((leaf.name, name, two_sided(first)))
        print(f"| {name} | {first[0]:.0f} | {czech(first[1:].mean(), 1)} | {percent(share_under(first))} | {percent(share_over(first))} | {int((moved < moved[0]).sum()) + 1}. z {len(moved)} | {' · '.join(rest)} |")

    kinds, labels = coded(leaf.signs)
    first, rest = None, []
    for form, lines in leaf.lines.items():
        frames = np.array([[[float(sum(framed(item, sign_glyphs(kind), word) for word in line)) for line in lines] for kind in kinds] for item in leaf.items])
        deals = deals_of(form)
        on_blocks = orders_of(size, deals, dealer)[:, leaf.blocks]
        on_lines = labels[orders_of(len(labels), deals, dealer)]
        found = frames[on_blocks, on_lines, np.arange(len(labels))].sum(axis=1)
        if form == MAIN:
            first = found
        else:
            rest.append(told_briefly(found))
    name = "slov v rámu: začíná položkou a končí znakem řádku, nebo obráceně"
    TRIED.append((leaf.name, name, two_sided(first)))
    print(f"| {name} (rozdány položky i znaky) | {first[0]:.0f} | {czech(first[1:].mean(), 1)} | {percent(share_under(first))} | {percent(share_over(first))} | – | {' · '.join(rest)} |")
    print()

    print("Po blocích, slova končící položkou svého bloku (jak je psán; v závorce jen jisté mezery). Sloupec „kdyby tu ležela jiná položka“ je průměr přes všech patnáct položek.\n")
    print("| slovo sloupce | položka | slov v bloku | končí položkou | kdyby tu ležela jiná položka |")
    print("|---|---|---|---|---|")
    ending = {form: np.array([[float(sum(ends(item, word) for word in block)) for block in block_words(leaf.blocks, leaf.lines[form])] for item in leaf.items]) for form in (MAIN, CERTAIN)}
    for place, (word, item) in enumerate(zip(leaf.column, leaf.items)):
        sizes = [len(block_words(leaf.blocks, leaf.lines[form])[place]) for form in (MAIN, CERTAIN)]
        print(f"| {code(''.join(word))} | {code(''.join(item))} | {sizes[0]} ({sizes[1]}) | {ending[MAIN][place, place]:.0f} ({ending[CERTAIN][place, place]:.0f}) | {czech(ending[MAIN][:, place].mean(), 1)} ({czech(ending[CERTAIN][:, place].mean(), 1)}) |")
    print()


def same_on_both(first: Leaf, second: Leaf, book: Book) -> list[Candidate]:
    """
    Do the signs the two leaves share shift the parts of the words the same way on both? Returns the
    CANDIDATES biggest shifts the leaves share whose sign opens lines of the book, to be looked for there.
    """
    dealer = np.random.default_rng(7)
    signs = between_leaves(first.signs)
    both = sorted(set(signs) & set(second.signs))
    print("### Dělají stejné znaky na obou listech totéž?\n")
    print(f"Společné znaky (řádků na f66r / na f49v; `f` a `p` jako jeden znak): {', '.join(f'{code(sign)} {signs.count(sign)} / {second.signs.count(sign)}' for sign in both)}. Pro každý společný znak podíl každé hodnoty v jeho řádcích minus její podíl na listu; oba listy vynásobeny a sečteny. Kladné číslo: znak posouvá části na obou listech stejným směrem. V buňce: v kolika procentech rozdání znaků (na obou listech) vyjde součet stejný nebo větší.\n")
    print("| část | součet, jak je psán | " + " | ".join(FORMS[form] for form in second.lines) + " |")
    print("|---|---|" + "---|" * len(second.lines))
    for family in BOTH:
        shares, seen = [], 0.0
        for form in second.lines:
            found = agreement(first.lines[form], signs, second.lines[form], second.signs, family, deals_of(form), dealer)
            shares.append(share_over(found))
            if form == MAIN:
                seen = found[0]
        TRIED.append(("oba listy", f"stejný posun u společných znaků: {family}", shares[0]))
        print(f"| {family} | {czech(seen, 3)} | " + " | ".join(percent(share) for share in shares) + " |")
    print()

    shared = sorted((shift for family in BOTH for shift in shared_shifts(first.lines[MAIN], signs, second.lines[MAIN], second.signs, family)), key=lambda shift: -shift.product)
    print(f"Které posuny ty součty táhnou (jak je psán; {SHOWN_SHARED} největších součinů ze všech částí): kolik slov (u okrajů řádku řádků) v řádcích znaku má tu hodnotu, v závorce jejich podíl proti podílu na celém listu.\n")
    print("| znak | co | f66r | f49v |")
    print("|---|---|---|---|")
    for shift in shared[:SHOWN_SHARED]:
        print(f"| {code(shift.sign)} | {named(shift.family, shift.value)} | {shift.first} | {shift.second} |")
    print()
    openers = openers_of(book)
    return [Candidate("oba listy", shift.sign, shift.family, shift.value, shift.missing, f"{shift.first}; {shift.second}") for shift in shared if shift.family in CARRIED and shift.sign in openers][:CANDIDATES]


def carried_to_book(leaves: list[Leaf], book: Book) -> None:
    """
    Do the signs of a leaf shift the parts the way the first glyph of a line shifts them in the book? The
    shifts of the leaf multiplied by the shifts of the book and summed; null: the signs of the leaf dealt anew.
    """
    dealer = np.random.default_rng(8)
    forms = [form for form in FORMS if form != CERTAIN]
    shares: dict[tuple[str, str, str], list[float]] = {}
    entered: dict[tuple[str, str], list[str]] = {}
    for form in forms:
        for hands in HANDS:
            opened = book.opened_lines(form, hands)
            for family in CARRIED:
                glyphs, values, shifts = shifts_in_book(opened, family)
                for leaf in leaves:
                    kinds, labels = coded(leaf.signs)
                    mine, counts = counted(leaf.lines[form], family, rare=1)
                    tables = dealt_tables(labels, len(kinds), counts, orders_of(len(labels), deals_of(form), dealer))
                    column = {value: place for place, value in enumerate(values)}
                    theirs = np.array([[shifts[glyphs.index(kind), column[value]] if kind in glyphs and value in column else 0.0 for value in mine] for kind in kinds])
                    found = (off_rates(tables) * theirs).sum(axis=(1, 2))
                    shares.setdefault((leaf.name, hands, family), []).append(share_over(found))
                    entered[(leaf.name, hands)] = [kind for kind in kinds if kind in glyphs]

    print("### Posouvá znak listu části slov tak, jak je v knize posouvá první glyf řádku?\n")
    print(f"V knize je „znakem“ první glyf řádku (řádky odstavců mimo oba listy, ne první řádek odstavce; první slovo se nepočítá; glyfy, kterými začíná aspoň {BOOK_FLOOR} řádků). Posun hodnoty u glyfu je její podíl v řádcích s tím glyfem minus podíl, jaký by tytéž řádky měly podle svých stránek. Posuny listu a knihy vynásobeny a sečteny přes znaky, které jsou na listu i v knize. V buňce: v kolika procentech rozdání znaků listu mezi řádky vyjde součet stejný nebo větší.\n")
    print("| list | text knihy | část | " + " | ".join(FORMS[form] for form in forms) + " |")
    print("|---|---|---|" + "---|" * len(forms))
    for (name, hands, family), found in shares.items():
        TRIED.append((name, f"posun jako v knize ({HANDS[hands]}): {family}", found[0]))
        print(f"| {name} | {HANDS[hands]} | {family} | " + " | ".join(percent(share) for share in found) + " |")
    print()
    print("Znaky, které do součtu vstoupily: " + "; ".join(f"{name}, {HANDS[hands]}: {' '.join(code(kind) for kind in kinds)}" for (name, hands), kinds in entered.items()) + ".\n")


def own_glyph_in_book(book: Book) -> None:
    """
    The first glyph of a line of the book in the other words of the line, against first glyphs dealt anew
    among the lines of the page.
    """
    dealer = np.random.default_rng(9)
    forms = [form for form in FORMS if form != CERTAIN]
    print("### První glyf řádku ve slovech téhož řádku, v knize\n")
    print("Totéž co výš, ale znakem je první glyf řádku knihy a počítají se slova od druhého dál. Proti prvním glyfům rozdaným znovu mezi řádky stránky. V buňce pozorováno / průměr rozdání a v závorce odchylka v rozptylech rozdání.\n")
    print("| co se počítá | text knihy | " + " | ".join(FORMS[form] for form in forms) + " |")
    print("|---|---|" + "---|" * len(forms))
    for name in BOOK_OWN:
        fits = OWN[name][0]
        for hands in HANDS:
            told = []
            for form in forms:
                opened = book.opened_lines(form, hands)
                glyphs = opened.common_glyphs()
                fitting = np.array([[fits((glyph,), line) for glyph in glyphs] + [0.0] for line in opened.lines], dtype=float)
                labels = np.array([glyphs.index(glyph) if glyph in glyphs else len(glyphs) for glyph in opened.firsts])
                dealt = labels[dealt_within_pages(opened.page_numbers(), BOOK_DEALS, dealer)]
                found = fitting[np.arange(len(labels)), dealt].sum(axis=1)
                told.append(f"{found[0]:.0f} / {czech(found[1:].mean(), 0)} ({czech(spreads(found), 1)})")
                if form == MAIN:
                    TRIED.append((f"kniha, {HANDS[hands]}", name, two_sided(found)))
            print(f"| {name} | {HANDS[hands]} | " + " | ".join(told) + " |")
    print()


def candidates_in_book(candidates: list[Candidate], book: Book) -> None:
    """
    The candidates of the leaves counted in the book: the words with the value in the lines that start with
    the glyph, against first glyphs dealt anew among the lines of the page. And what the count would show if
    the lines of the glyph had a QUARTER fewer (or more) words with the value, planted into one deal.
    """
    dealer = np.random.default_rng(10)
    forms = [form for form in FORMS if form != CERTAIN]
    print("### Kandidáti z listů na řádcích knihy\n")
    print(f"Z každého listu {CANDIDATES} nejvzácnějších políček tabulky „znak → část“ a {CANDIDATES} největších posunů společných oběma listům; jen znaky, kterými v knize začíná aspoň {BOOK_FLOOR} řádků. V knize: slova s tou hodnotou v řádcích, které tím glyfem začínají (první slovo se nepočítá), proti prvním glyfům rozdaným znovu mezi řádky stránky. V buňkách odchylka v rozptylech rozdání pro šest podob textu ({' / '.join(FORMS[form] for form in forms)}); záporná znamená, že hodnoty je v těch řádcích míň. Poslední sloupec: odchylka, jakou by dalo o čtvrtinu míň (u přebytku o čtvrtinu víc) slov s tou hodnotou (jak je psán; ruce 2 a 3 / ruka 1).\n")
    print("| odkud | znak | co | na listu | kniha, ruce 2 a 3: podíl proti rozdání | odchylky, ruce 2 a 3 | kniha, ruka 1: podíl proti rozdání | odchylky, ruka 1 | o čtvrtinu |")
    print("|---|---|---|---|---|---|---|---|---|")
    for candidate in candidates:
        glyph = sign_glyphs(candidate.sign)[0]
        rates, deviations, planted = [], [], []
        for hands in HANDS:
            told = []
            for form in forms:
                opened = book.opened_lines(form, hands)
                with_value = np.array([FAMILIES[candidate.family](line).count(candidate.value) for line in opened.lines], dtype=float)
                words = np.array([len(FAMILIES[candidate.family](line)) for line in opened.lines], dtype=float)
                opening = np.array([first == glyph for first in opened.firsts])
                dealt = opening[dealt_within_pages(opened.page_numbers(), BOOK_DEALS, dealer)]
                found = dealt @ with_value
                told.append(czech(spreads(found), 1))
                if form == MAIN:
                    TRIED.append((f"kniha, {HANDS[hands]}", f"kandidát ({candidate.source}): {candidate.sign}, {candidate.family} {candidate.value}", two_sided(found)))
                    under_glyph = max(float(opening @ words), 1.0)
                    rates.append(f"{czech(found[0] / under_glyph * 100, 1)} % proti {czech(found[1:].mean() / under_glyph * 100, 1)} % ({opening.sum()} řádků)")
                    ruled = with_rule(with_value[dealt[1]], candidate.missing, dealer)
                    planted.append(czech(spreads(np.concatenate([[ruled], found[1:]])), 1))
            deviations.append(" / ".join(told))
        print(f"| {candidate.source} | {code(candidate.sign)} | {named(candidate.family, candidate.value)} | {candidate.seen} | {rates[0]} | {deviations[0]} | {rates[1]} | {deviations[1]} | {' / '.join(planted)} |")
    print()


def controls(leaves: list[Leaf]) -> None:
    """
    What the measures see when the answer is known: the signs dealt at random among the lines of the leaf, a
    rule planted into the lines, the same measures run; and with nothing planted.
    """
    dealer = np.random.default_rng(11)
    print("### Kontrola se známou odpovědí\n")
    print(f"Řádky listu (jak je psán), znaky rozdané náhodně mezi řádky, do textu zasazené pravidlo a na to tytéž míry; {CONTROL_RUNS} běhů, v každém {CONTROL_DEALS} rozdání. V buňce podíl běhů, ve kterých míra vyjde pod 5 % (pravidlo vidí). Kde nic zasazeno není, má vyjít kolem 5 %. Sloupec „jmenuje zasazené“: největší záměna posledního glyfu je právě ta zasazená.\n")
    for leaf in leaves:
        lines = leaf.lines[MAIN]
        print(f"**{leaf.name}**\n")
        print("| co je zasazeno | " + " | ".join(BATTERY) + " | jmenuje zasazené |")
        print("|---|" + "---|" * (len(BATTERY) + 1))
        for name, (plant, expected) in planted_rules(leaf).items():
            seen: Counter = Counter()
            named_right = 0
            for _ in range(CONTROL_RUNS):
                signs = [str(sign) for sign in dealer.permutation(leaf.signs)]
                shares, swap = battery(plant(lines, signs, dealer), signs, CONTROL_DEALS, dealer)
                seen.update(measure for measure, share in shares.items() if share < SEEN)
                named_right += swap == expected
            print(f"| {name} | " + " | ".join(f"{seen[measure] / CONTROL_RUNS * 100:.0f} %" for measure in BATTERY) + f" | {f'{named_right / CONTROL_RUNS * 100:.0f} %' if expected else '–'} |")
        print()


def control_of_blocks(leaf: Leaf) -> None:
    """
    The control of the measure of the blocks: the items of ring 4 dealt at random among the blocks, and the
    words that end with the item of their block written without it.
    """
    dealer = np.random.default_rng(14)
    print("### Kontrola míry bloků (f66r)\n")
    print(f"Položky čtvrtého prstence rozdané náhodně mezi bloky a do řádků (jak je psán) zasazeno: slovo, které končí položkou svého bloku, se píše bez ní; {CONTROL_RUNS} běhů po {CONTROL_DEALS} rozdáních. Podíl běhů, kde slov končících položkou vyjde tak málo, jak to dá nejvýš 5 % rozdání.\n")
    print("| co je zasazeno | běhů, které úbytek vidí |")
    print("|---|---|")
    for name, strength in (("nic", 0.0), ("ve čtvrtině slov", QUARTER), ("v polovině slov", 0.5), ("ve všech slovech", 1.0)):
        seen = 0
        for _ in range(CONTROL_RUNS):
            items = [leaf.items[place] for place in dealer.permutation(len(leaf.items))]
            text = with_end_left_out(leaf.lines[MAIN], [items[block] for block in leaf.blocks], dealer, strength)
            seen += share_under(laid_on_blocks(items, block_words(leaf.blocks, text), ends, CONTROL_DEALS, dealer)) < SEEN
        print(f"| {name} | {seen / CONTROL_RUNS * 100:.0f} % |")
    print()


def control_of_both(first: Leaf, second: Leaf) -> None:
    """
    The control of the measure between the leaves: the same swap planted under the same sign on both leaves.
    """
    dealer = np.random.default_rng(12)
    signs = between_leaves(first.signs)
    print("### Kontrola míry mezi listy\n")
    print(f"Znaky obou listů rozdané náhodně, pod znakem `y` na obou listech zasazená záměna koncového `-y` za `-l`; {CONTROL_RUNS} běhů po {CONTROL_DEALS} rozdáních. Podíl běhů, kde míra „stejný posun u společných znaků“ vyjde pod 5 %.\n")
    print("| co je zasazeno | " + " | ".join(BOTH) + " |")
    print("|---|" + "---|" * len(BOTH))
    for name, strength in (("nic", 0.0), ("v polovině slov", 0.5), ("ve všech slovech", 1.0)):
        seen: Counter = Counter()
        for _ in range(CONTROL_RUNS):
            ours = [str(sign) for sign in dealer.permutation(signs)]
            theirs = [str(sign) for sign in dealer.permutation(second.signs)]
            one = with_ending_swapped(first.lines[MAIN], ours, dealer, "y", strength)
            other = with_ending_swapped(second.lines[MAIN], theirs, dealer, "y", strength)
            seen.update(family for family in BOTH if share_over(agreement(one, ours, other, theirs, family, CONTROL_DEALS, dealer)) < SEEN)
        print(f"| {name} | " + " | ".join(f"{seen[family] / CONTROL_RUNS * 100:.0f} %" for family in BOTH) + " |")
    print()


def count_of_measures() -> None:
    shares = sorted(TRIED, key=lambda entry: entry[2])
    print("### Kolik věcí jsem zkoušela\n")
    print(f"Měr počítaných na textu, jak je psán: {len(TRIED)}. Pod 5 % jich vyšlo {sum(share < 0.05 for _, _, share in TRIED)} (náhodou by jich bylo asi {czech(len(TRIED) * 0.05, 1)}), pod 1 % {sum(share < 0.01 for _, _, share in TRIED)} (náhodou asi {czech(len(TRIED) * 0.01, 1)}). U měr s oběma konci je číslo dvojnásobek menšího konce. Každá míra je navíc spočítaná v ostatních podobách textu; ty nejsou další nezávislé pokusy a do počtu nejdou.\n")
    print("| kde | míra | vzácnost | po vynásobení počtem měr |")
    print("|---|---|---|---|")
    for where, measure, share in shares[:12]:
        print(f"| {where} | {measure} | {percent(share)} | {percent(min(1.0, max(share, 1 / DEALS) * len(TRIED)))} |")
    print()


def battery(lines: list[Line], signs: list[str], deals: int, dealer: np.random.Generator) -> tuple[dict[str, float], tuple[str, str, str]]:
    """
    The measures of the leaf run on any lines and signs, for the controls: the name of every measure with
    its rarity, and the biggest swap of the last glyph as (sign, lost, gained).
    """
    kinds, labels = coded(signs)
    orders = orders_of(len(lines), deals, dealer)
    kept = with_lines(kinds, signs)
    found = {}
    swap = ("", "", "")
    for family in ("koncovka", "začátek", "poslední glyf"):
        values, counts = counted(lines, family)
        tables = dealt_tables(labels, len(kinds), counts, orders)
        moved, sign, lost, gained = swapped(tables, kept)
        found[f"záměna: {family}"] = share_over(moved)
        if family == "poslední glyf":
            swap = (kinds[sign], values[lost], values[gained])
        else:
            found[f"celá tabulka: {family}"] = share_over(association(tables))

    found["nejodlehlejší políčko"] = rarest_cells(lines, signs, orders)[1]
    found["stejná slova u téhož znaku"] = share_over(shared_within_signs(lines, labels, len(kinds), orders, lambda word: word))
    for name in BOOK_OWN[:2]:
        found[name] = two_sided(paired(own_counts(lines, kinds, OWN[name][0]), labels, orders, 0))

    return found, swap


def planted_rules(leaf: Leaf) -> dict[str, tuple[Planter, tuple[str, str, str] | None]]:
    """
    The rules planted into a leaf, by name: the planter and, for a swap, what the swap should be named as.
    The swap is planted under the sign with the most lines, under one with two lines and under one with one.
    """
    sizes = Counter(leaf.signs)
    rules: dict[str, tuple[Planter, tuple[str, str, str] | None]] = {"nic (znaky rozdané znovu)": (lambda lines, signs, dealer: lines, None), "nic (i slova rozdaná znovu mezi řádky)": (words_dealt_anew, None)}
    for size in (max(sizes.values()), 2, 1):
        sign = next(kind for kind, count in sizes.most_common() if count == size and sign_glyphs(kind))
        for strength in (1.0, 0.5):
            rules[f"u znaku {code(sign)} ({size} ř.) se koncové `-y` píše `-l`, {strength:.0%} slov"] = (functools.partial(with_ending_swapped, sign=sign, strength=strength), (sign, "y", "l"))

    for strength in (1.0, 0.5):
        rules[f"každý znak má vlastní tabulku koncovek, {strength:.0%} slov"] = (functools.partial(with_own_endings, strength=strength), None)
    for strength in (0.5, QUARTER):
        rules[f"slovo bez začátku dostane znak řádku dopředu, {strength:.0%} slov"] = (functools.partial(with_sign_added, strength=strength), None)
    for strength in (1.0, 0.5):
        rules[f"slovo, které znakem řádku končí, se píše bez něj, {strength:.0%} slov"] = (functools.partial(with_sign_left_out, strength=strength), None)

    return rules


def with_ending_swapped(lines: list[Line], signs: list[str], dealer: np.random.Generator, sign: str, strength: float) -> list[Line]:
    return [[word[:-1] + ("l",) if under == sign and word[-1] == "y" and dealer.random() < strength else word for word in line] for line, under in zip(lines, signs)]


def with_own_endings(lines: list[Line], signs: list[str], dealer: np.random.Generator, strength: float) -> list[Line]:
    """
    The sign as a state: every sign has its own table that writes every ending (and no ending) as another one,
    and the words of its lines are written by it, in `strength` of the cases.
    """
    pool = [()] + [tuple(ending) for ending in ENDINGS]
    tables = {sign: dict(zip(pool, (pool[place] for place in dealer.permutation(len(pool))))) for sign in sorted(set(signs))}
    out = []
    for line, under in zip(lines, signs):
        written = []
        for word in line:
            beginning, middle, ending = split(word)
            changed = beginning + middle + tables[under][ending]
            written.append(changed if changed and dealer.random() < strength else word)
        out.append(written)

    return out


def with_sign_added(lines: list[Line], signs: list[str], dealer: np.random.Generator, strength: float) -> list[Line]:
    return [[sign_glyphs(under) + word if cut(word)[0] == NONE and dealer.random() < strength else word for word in line] for line, under in zip(lines, signs)]


def with_sign_left_out(lines: list[Line], signs: list[str], dealer: np.random.Generator, strength: float) -> list[Line]:
    return with_end_left_out(lines, [sign_glyphs(sign) for sign in signs], dealer, strength)


def with_end_left_out(lines: list[Line], pieces: list[Word], dealer: np.random.Generator, strength: float) -> list[Line]:
    """
    A word that ends with the piece of its line is written without it, in `strength` of the cases.
    """
    return [[word[: -len(piece)] if piece and len(word) > len(piece) and ends(piece, word) and dealer.random() < strength else word for word in line] for line, piece in zip(lines, pieces)]


def words_dealt_anew(lines: list[Line], signs: list[str], dealer: np.random.Generator) -> list[Line]:
    words = [word for line in lines for word in line]
    order = iter(dealer.permutation(len(words)))
    return [[words[next(order)] for _ in line] for line in lines]


def with_rule(with_value: np.ndarray, missing: bool, dealer: np.random.Generator) -> float:
    """
    The count of words with a value in the lines of a glyph if a rule took a QUARTER of them away, or added
    a quarter as many.
    """
    moved = float(dealer.binomial(with_value.astype(int), QUARTER).sum())
    return float(with_value.sum()) - moved if missing else float(with_value.sum()) + moved


def rarest_cells(lines: list[Line], signs: list[str], orders: np.ndarray) -> tuple[list[Cell], float]:
    """
    Every cell "sign x value of a part" (signs with MIN_LINES lines, values with CELL_FLOOR words), the rarest
    first, and the share of deals whose furthest cell lies as far as the furthest cell seen or further. How
    far a cell lies is the distance of its count from the mean of the seen table and all the deals together,
    in their spreads, after the square root of the count plus EVENED is taken (it makes the spread of a small
    count about the same whatever its mean). The first run ranked the seen table among the deals only and
    saw a rule where none was; the second ranked it by the place of the count among 201 tables, which
    hundreds of cells fill up, and saw no rule even where one was planted in every word.
    """
    kinds, labels = coded(signs)
    names, columns = [], []
    for family in CELL_FAMILIES:
        values, counts = counted(lines, family)
        tables = dealt_tables(labels, len(kinds), counts, orders)
        for place in with_lines(kinds, signs):
            for column, value in enumerate(values):
                if value != OTHER and counts[:, column].sum() >= CELL_FLOOR:
                    names.append((kinds[place], family, value))
                    columns.append(tables[:, place, column])

    every = np.array(columns).T
    under, over = tail_shares(every, every)
    evened = np.sqrt(every + EVENED)
    spread = evened.std(axis=0)
    away = np.abs(evened - evened.mean(axis=0)) / np.where(spread > 0, spread, 1.0)
    furthest = away.max(axis=1)
    cells = [Cell(sign, family, value, float(every[0, place]), float(every[1:, place].mean()), float(under[0, place]), float(over[0, place]), float(away[0, place])) for place, (sign, family, value) in enumerate(names)]
    return sorted(cells, key=lambda cell: (cell.rarity, -cell.away)), float((furthest[1:] >= furthest[0]).mean())


def tail_shares(dealt: np.ndarray, values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    For every value of every column the share of the deals of that column at or under it and at or over it.
    """
    ordered = np.sort(dealt, axis=0)
    under = np.empty(values.shape)
    over = np.empty(values.shape)
    for column in range(values.shape[1]):
        under[:, column] = np.searchsorted(ordered[:, column], values[:, column], side="right")
        over[:, column] = len(ordered) - np.searchsorted(ordered[:, column], values[:, column], side="left")

    return under / len(ordered), over / len(ordered)


def swapped(tables: np.ndarray, kept: list[int]) -> tuple[np.ndarray, int, int, int]:
    """
    The biggest swap of the seen table and of every deal, and for the seen one the sign, the value that lost
    and the value that gained. The column of rare values (the last) is not taken.
    """
    off = (tables - tables.mean(axis=0))[:, kept, :-1]
    moved = np.minimum((-off).max(axis=2), off.max(axis=2))
    best = int(moved[0].argmax())
    return moved.max(axis=1), kept[best], int((-off[0, best]).argmax()), int(off[0, best].argmax())


def shared_within_signs(lines: list[Line], labels: np.ndarray, kinds: int, orders: np.ndarray, unit: Callable[[Word], object]) -> np.ndarray:
    """
    Pairs of words with the same unit (the word, its core) that stand in two different lines of one sign: for
    the signs as they stand and for every order.
    """
    seen = [Counter(unit(word) for word in line) for line in lines]
    alike = np.array([[float(sum(count * other[value] for value, count in one.items())) for other in seen] for one in seen])
    np.fill_diagonal(alike, 0.0)
    of_sign = np.eye(kinds)[labels][orders]
    return (of_sign * np.matmul(alike, of_sign)).sum(axis=(1, 2)) / 2


def association(tables: np.ndarray) -> np.ndarray:
    """
    G of every table signs x values: twice the sum of count times the logarithm of count over expected.
    """
    expected = tables.sum(axis=2, keepdims=True) * tables.sum(axis=1, keepdims=True) / tables.sum(axis=(1, 2), keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = np.where(tables > 0, tables * np.log(tables / expected), 0.0)

    return 2 * terms.sum(axis=(1, 2))


def oddness(counts: np.ndarray) -> np.ndarray:
    """
    G of every line against the leaf: twice the sum of count times the logarithm of count over the count the
    line would have by the shares of the leaf.
    """
    expected = counts.sum(axis=1, keepdims=True) * counts.sum(axis=0, keepdims=True) / counts.sum()
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = np.where(counts > 0, counts * np.log(counts / expected), 0.0)

    return 2 * terms.sum(axis=1)


def agreement(first: list[Line], first_signs: list[str], second: list[Line], second_signs: list[str], family: str, deals: int, dealer: np.random.Generator) -> np.ndarray:
    """
    The shifts of the shared signs on two leaves multiplied and summed: the seen one first, then the deals
    (the signs of both leaves dealt anew).
    """
    values = sorted({value for line in first + second for value in FAMILIES[family](line)})
    shifts = []
    both = sorted(set(first_signs) & set(second_signs))
    for lines, signs in ((first, first_signs), (second, second_signs)):
        kinds, labels = coded(signs)
        tables = dealt_tables(labels, len(kinds), counted(lines, family, values=values)[1], orders_of(len(labels), deals, dealer))
        shifts.append(off_rates(tables)[:, [kinds.index(sign) for sign in both], :])

    return (shifts[0] * shifts[1]).sum(axis=(1, 2))


def shared_shifts(first: list[Line], first_signs: list[str], second: list[Line], second_signs: list[str], family: str) -> list[SharedShift]:
    """
    For every sign the two leaves share and every value of the part: the shift on either leaf and their product.
    """
    values = sorted({value for line in first + second for value in FAMILIES[family](line)})
    sides = []
    for lines, signs in ((first, first_signs), (second, second_signs)):
        kinds, labels = coded(signs)
        sides.append((kinds, dealt_tables(labels, len(kinds), counted(lines, family, values=values)[1], np.arange(len(labels))[None, :])[0]))

    found = []
    for sign in sorted(set(first_signs) & set(second_signs)):
        for place, value in enumerate(values):
            counts = [(table[kinds.index(sign), place], table[kinds.index(sign)].sum(), table[:, place].sum(), table.sum()) for kinds, table in sides]
            shifts = [under / words - whole / total for under, words, whole, total in counts]
            told = [f"{under:.0f} z {words:.0f} ({czech(under / words * 100, 0)} % proti {czech(whole / total * 100, 0)} %)" for under, words, whole, total in counts]
            found.append(SharedShift(sign, family, value, shifts[0] * shifts[1], shifts[0] < 0, told[0], told[1]))

    return found


def off_rates(tables: np.ndarray) -> np.ndarray:
    """
    The share of every value under every sign less the share of the value on the leaf.
    """
    return tables / tables.sum(axis=2, keepdims=True) - tables.sum(axis=1, keepdims=True) / tables.sum(axis=(1, 2), keepdims=True)


def shifts_in_book(opened: OpenedLines, family: str) -> tuple[list[str], list[str], np.ndarray]:
    """
    For every glyph that opens BOOK_FLOOR lines and every value of the part: the share of the value in the
    lines the glyph opens less the share those lines would have by their pages. Glyphs, values, glyphs x values.
    """
    values, counts = counted(opened.lines, family, rare=1)
    pages = opened.page_numbers()
    on_page = np.zeros((pages.max() + 1, counts.shape[1]))
    np.add.at(on_page, pages, counts)
    words = counts.sum(axis=1)
    off = counts - words[:, None] * (on_page / on_page.sum(axis=1, keepdims=True))[pages]
    glyphs = opened.common_glyphs()
    opening = [np.array([first == glyph for first in opened.firsts]) for glyph in glyphs]
    return glyphs, values, np.array([off[lines].sum(axis=0) / words[lines].sum() for lines in opening])


def dealt_within_pages(pages: np.ndarray, deals: int, dealer: np.random.Generator) -> np.ndarray:
    """
    Orders of the lines that move a line only inside its page (the lines come page after page): the order as
    it stands first, then `deals` deals.
    """
    return np.vstack([np.arange(len(pages)), np.argsort(dealer.random((deals, len(pages))) + pages, axis=1)])


def paired(counts: np.ndarray, labels: np.ndarray, orders: np.ndarray, offset: int) -> np.ndarray:
    """
    The sum over the lines of counts[sign of the line, the line `offset` lines further], seen and dealt.
    """
    places = np.arange(max(0, -offset), len(labels) - max(0, offset))
    return counts[labels[orders][:, places], places + offset].sum(axis=1)


def own_counts(lines: list[Line], kinds: list[str], fits: Callable[[Word, Line], float]) -> np.ndarray:
    return np.array([[float(fits(sign_glyphs(kind), line)) if sign_glyphs(kind) else 0.0 for line in lines] for kind in kinds])


def in_blocks(leaf: Leaf) -> dict[str, tuple[list[Word], Callable[[Word, Word], bool]]]:
    """
    The measures of the blocks by name: what is laid on a block (its item of ring 4, its word of the column)
    and when a word of the block fits it.
    """
    without_y = [item if item != ("y",) else () for item in leaf.items]
    return {
        "slov, která končí položkou prstence": (leaf.items, ends),
        "totéž bez položky `y`": (without_y, lambda item, word: bool(item) and ends(item, word)),
        "slov, která položkou prstence začínají": (leaf.items, starts),
        "slov, která položku prstence obsahují": (leaf.items, match.held),
        "slov se stejným začátkem jako slovo sloupce": (leaf.column, lambda thing, word: cut(thing)[0] == cut(word)[0]),
        "slov se stejným jádrem": (leaf.column, lambda thing, word: cut(thing)[1] == cut(word)[1]),
        "slov se stejnou koncovkou": (leaf.column, lambda thing, word: cut(thing)[2] == cut(word)[2]),
        "slov se stejným prvním glyfem": (leaf.column, lambda thing, word: thing[0] == word[0]),
        "slov se stejným posledním glyfem": (leaf.column, lambda thing, word: thing[-1] == word[-1]),
    }


def block_words(blocks: list[int], lines: list[Line]) -> list[list[Word]]:
    return [[word for line, block in zip(lines, blocks) if block == place for word in line] for place in range(max(blocks) + 1)]


def laid_on_blocks(things: list[Word], blocks: list[list[Word]], fits: Callable[[Word, Word], bool], deals: int, dealer: np.random.Generator) -> np.ndarray:
    """
    How many words of the blocks fit the thing laid on their block: as the things lie first, then with the
    things dealt anew among the blocks.
    """
    return fitting_blocks(things, blocks, fits)[orders_of(len(things), deals, dealer), np.arange(len(things))].sum(axis=1)


def moved_along_blocks(things: list[Word], blocks: list[list[Word]], fits: Callable[[Word, Word], bool]) -> np.ndarray:
    """
    The same count with the whole column of things moved down by 0, 1, 2... blocks (around the end).
    """
    fitting = fitting_blocks(things, blocks, fits)
    return np.array([np.trace(np.roll(fitting, shift, axis=0)) for shift in range(len(things))])


def fitting_blocks(things: list[Word], blocks: list[list[Word]], fits: Callable[[Word, Word], bool]) -> np.ndarray:
    return np.array([[float(sum(fits(thing, word) for word in block)) for block in blocks] for thing in things])


def framed(item: Word, sign: Word, word: Word) -> bool:
    return bool(sign) and ((starts(item, word) and ends(sign, word)) or (starts(sign, word) and ends(item, word)))


def starts(piece: Word, word: Word) -> bool:
    return word[: len(piece)] == piece


def ends(piece: Word, word: Word) -> bool:
    return word[-len(piece) :] == piece


def counted(lines: list[Line], family: str, rare: int = RARE, values: list[str] | None = None) -> tuple[list[str], np.ndarray]:
    """
    How many times every value of a part stands in every line: the values and a table lines x values. Values
    that stand under `rare` times on the whole (or are not among the `values` given) go into the last column.
    """
    seen = [Counter(FAMILIES[family](line)) for line in lines]
    if values is None:
        total: Counter = Counter()
        for counter in seen:
            total.update(counter)
        values = sorted(value for value, count in total.items() if count >= rare)

    column = {value: place for place, value in enumerate(values)}
    table = np.zeros((len(lines), len(values) + 1))
    for row, counter in enumerate(seen):
        for value, count in counter.items():
            table[row, column.get(value, len(values))] += count

    return values + [OTHER], table


def dealt_tables(labels: np.ndarray, kinds: int, counts: np.ndarray, orders: np.ndarray) -> np.ndarray:
    """
    The table signs x values for every order of the signs: orders x signs x values.
    """
    return np.matmul(np.eye(kinds)[labels][orders].transpose(0, 2, 1), counts)


def orders_of(count: int, deals: int, dealer: np.random.Generator) -> np.ndarray:
    """
    The order as it stands first, then `deals` random orders.
    """
    return np.vstack([np.arange(count), np.argsort(dealer.random((deals, count)), axis=1)])


def coded(signs: list[str]) -> tuple[list[str], np.ndarray]:
    kinds = [sign for sign, _ in Counter(signs).most_common()]
    return kinds, np.array([kinds.index(sign) for sign in signs])


def with_lines(kinds: list[str], signs: list[str]) -> list[int]:
    return [place for place, kind in enumerate(kinds) if signs.count(kind) >= MIN_LINES]


def between_leaves(signs: list[str]) -> list[str]:
    return [BETWEEN_LEAVES.get(sign, sign) for sign in signs]


def openers_of(book: Book) -> set[str]:
    """
    The glyphs that open BOOK_FLOOR lines of the book in the text of one of the groups of hands.
    """
    return {glyph for hands in HANDS for glyph in book.opened_lines(MAIN, hands).common_glyphs()}


def sign_glyphs(sign: str) -> Word:
    """
    The sign as glyphs of the text; a sign written by a number is no glyph of the text.
    """
    return corpus.glyphs_of(sign, False) if sign.isalpha() else ()


@functools.lru_cache(maxsize=None)
def cut(word: Word) -> tuple[str, str, str]:
    return parts(word)


def deals_of(form: str) -> int:
    return DEALS if form == MAIN else FORM_DEALS


def share_over(found: np.ndarray) -> float:
    return float((found[1:] >= found[0]).mean())


def share_under(found: np.ndarray) -> float:
    return float((found[1:] <= found[0]).mean())


def two_sided(found: np.ndarray) -> float:
    return min(1.0, 2 * min(share_over(found), share_under(found)))


def told_briefly(found: np.ndarray) -> str:
    """
    Seen / mean of the deals, and the share of deals in the nearer tail.
    """
    return f"{found[0]:.0f} / {czech(found[1:].mean(), 1)} ({percent(min(share_under(found), share_over(found)))})"


def spreads(found: np.ndarray) -> float:
    """
    How far the seen value lies from the mean of the deals, in spreads of the deals; 0 when the deals do not vary.
    """
    return float((found[0] - found[1:].mean()) / found[1:].std()) if found[1:].std() else 0.0


def percent(share: float) -> str:
    return f"{czech(share * 100, 2 if share < 0.01 else 1)} %"


def named(family: str, value: str) -> str:
    if value == NONE:
        return {"začátek": "bez začátku", "jádro": "bez jádra", "koncovka": "bez koncovky"}[family]

    return TOLD[family].format(code(value))


class Book:
    """
    The paragraphs of the book from the corpus, every row with its words in every form of the text, read once.
    """

    def __init__(self) -> None:
        self.rows = [token for token in corpus.tokens() if token.kind == "P"]
        self.words = {form: [corpus.words_of(token, layers) for token in self.rows] for form, layers in metrics.STACKS.items()}
        self.opened: dict[tuple[str, str], OpenedLines] = {}

    def lines_of_page(self, page: str) -> dict[str, list[Line]]:
        """
        The lines of one page in every form, from the top.
        """
        places = [place for place, token in enumerate(self.rows) if token.page == page]
        loci = sorted({int(self.rows[place].locus) for place in places})
        return {form: [[word for place in places if int(self.rows[place].locus) == locus for word in words[place]] for locus in loci] for form, words in self.words.items()}

    def known_words(self, form: str) -> frozenset[Word]:
        return frozenset(word for token, words in zip(self.rows, self.words[form]) if token.page not in PAGES for word in words)

    def opened_lines(self, form: str, hands: str) -> OpenedLines:
        """
        The lines of the hands outside the two leaves that do not open a paragraph: the first glyph of the line
        as written, the page, and the words behind the first written word. Lines with an unreadable first
        word or with under two words behind it are left out.
        """
        if (form, hands) not in self.opened:
            loci: dict[tuple[str, str], list[int]] = {}
            for place, token in enumerate(self.rows):
                if token.hand in hands and token.page not in PAGES and not token.opens:
                    loci.setdefault((token.page, token.locus), []).append(place)

            found = OpenedLines([], [], [])
            for (page, _), places in loci.items():
                rest = [word for place in places[1:] for word in self.words[form][place]]
                if self.rows[places[0]].noise == NONE and len(rest) >= 2:
                    found.firsts.append(corpus.glyphs_of(self.rows[places[0]].written, False)[0])
                    found.pages.append(page)
                    found.lines.append(rest)
            self.opened[(form, hands)] = found

        return self.opened[(form, hands)]


FAMILIES: dict[str, Callable[[Line], list[str]]] = {
    "začátek": lambda line: [cut(word)[0] for word in line],
    "jádro": lambda line: [cut(word)[1] for word in line],
    "koncovka": lambda line: [cut(word)[2] for word in line],
    "první glyf": lambda line: [word[0] for word in line],
    "poslední glyf": lambda line: [word[-1] for word in line],
    "glyf kdekoli ve slově": lambda line: [glyph for word in line for glyph in word],
    "první glyf řádku": lambda line: [line[0][0]],
    "poslední glyf řádku": lambda line: [line[-1][-1]],
}
WORD_PARTS = ("začátek", "jádro", "koncovka", "první glyf", "poslední glyf")
CELL_FAMILIES = WORD_PARTS + ("glyf kdekoli ve slově",)
SWAPPED = ("začátek", "koncovka", "první glyf", "poslední glyf")
EDGES = ("první glyf řádku", "poslední glyf řádku")
BOTH = WORD_PARTS + EDGES
CARRIED = SWAPPED + EDGES[1:]
TOLD = {"začátek": "začátek {}", "jádro": "jádro {}", "koncovka": "koncovka {}", "první glyf": "první glyf {}", "poslední glyf": "poslední glyf {}", "glyf kdekoli ve slově": "glyf {} kdekoli", "první glyf řádku": "řádek začíná {}", "poslední glyf řádku": "řádek končí {}"}
OFFSETS = {0: "svůj", -1: "nad sebou", 1: "pod sebou"}
OWN: dict[str, tuple[Callable[[Word, Line], float], tuple[int, ...]]] = {
    "slov, která znakem začínají": (lambda piece, line: sum(starts(piece, word) for word in line), (0, -1, 1)),
    "slov, která znakem končí": (lambda piece, line: sum(ends(piece, word) for word in line), (0, -1, 1)),
    "slov, která znak obsahují": (lambda piece, line: sum(match.held(piece, word) for word in line), (0,)),
    "řádků, kde znak vůbec není": (lambda piece, line: not any(match.held(piece, word) for word in line), (0,)),
    "řádků, jejichž první slovo znakem začíná": (lambda piece, line: starts(piece, line[0]), (0, -1, 1)),
    "řádků, jejichž poslední slovo znakem končí": (lambda piece, line: ends(piece, line[-1]), (0, -1)),
}
BOOK_OWN = ("slov, která znakem začínají", "slov, která znakem končí", "slov, která znak obsahují")
BATTERY = ("celá tabulka: koncovka", "celá tabulka: začátek", "záměna: koncovka", "záměna: začátek", "záměna: poslední glyf", "nejodlehlejší políčko", "stejná slova u téhož znaku", "slov, která znakem začínají", "slov, která znakem končí")


@dataclass
class Leaf:
    """
    A leaf with a column of signs: the sign of every line, the lines in every form of the text, and for f66r
    the block of every line, the words of the column and the items of ring 4 they lie on.
    """

    name: str
    signs: list[str]
    lines: dict[str, list[Line]]
    blocks: list[int]
    column: list[Word]
    items: list[Word]


@dataclass
class Cell:
    """
    One cell of the table sign -> part: how many words of the lines of the sign have the value, the mean of
    the deals, and the shares of deals at or under and at or over what is seen.
    """

    sign: str
    family: str
    value: str
    seen: float
    dealt: float
    under: float
    over: float
    away: float

    @property
    def rarity(self) -> float:
        return min(self.under, self.over)

    def told(self, share: float) -> str:
        return f"{named(self.family, self.value)} {self.seen:.0f} proti {czech(self.dealt, 1)} ({percent(share)})"


@dataclass
class Candidate:
    """
    A shift seen on a leaf (or on both) that is looked for in the book: under the sign there are fewer
    (missing) or more words with the value of the part.
    """

    source: str
    sign: str
    family: str
    value: str
    missing: bool
    seen: str


@dataclass
class SharedShift:
    """
    A value of a part under a sign the two leaves share: the product of its shifts on the two leaves, whether
    it is missing on the first, and what stands on either leaf, told.
    """

    sign: str
    family: str
    value: str
    product: float
    missing: bool
    first: str
    second: str


@dataclass
class OpenedLines:
    """
    Lines of the book with their first glyph taken as the sign of the line.
    """

    firsts: list[str]
    pages: list[str]
    lines: list[Line]

    def page_numbers(self) -> np.ndarray:
        numbers: dict[str, int] = {}
        return np.array([numbers.setdefault(page, len(numbers)) for page in self.pages])

    def common_glyphs(self) -> list[str]:
        return [glyph for glyph, count in Counter(self.firsts).most_common() if count >= BOOK_FLOOR]


if __name__ == "__main__":
    main()
