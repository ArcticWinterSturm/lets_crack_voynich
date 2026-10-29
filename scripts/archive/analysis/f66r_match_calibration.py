"""
How often does the search of f66r_wheel_match.py find a match as good as the one of leaf f66r where there
is none to find? (independent check of I70, 8 Oct 2026)

The search slid every array of the wheel of f57v against every array of leaf f66r (388 comparisons) and its
rarest comparison laid the fifteen words of the column on ring 4 anticlockwise, 8 of 15 fitting. Here the
same family of comparisons, with the same rules of what fits (fits() is imported, the arrays are built as
search() builds them), is run on leaves and wheels that have nothing to do with one another.

Leaves    random leaf: fifteen words drawn from the labels of other pages and from the rare words of the
          book (at most RARE times in paragraphs), each of the length of a word of the column and starting
          and ending on a sign of the wheel or not as that word does; 34 signs drawn from the single glyphs
          that stand free in the book; 32 lines running one after another somewhere in the text of
          language B. Neither f57v nor f66r is drawn from.
          dealt column: the real column of words in a random order (the null of the search itself), the
          rest of the leaf real.
          other alphabet: the real column with every glyph replaced by another one of the same band of
          frequency (six frequent, eight rare), so the families (rary dary fary, sals saly salf) stay.
Wheels    ring 4 dealt: the items of ring 4 in a random order, the leaf real.
          other circles: the circular texts (loci C) of every other page with at least RING_ITEMS items as
          the rings of a wheel (items, words and single signs of every ring, all rings one after another),
          the leaf real. No other circle of the book has a row of single signs, so this control is weak.
Counted   For every control run the rarest comparison of the whole search and the most words of the column
          that fit under any array. The answer is the share of control runs whose rarest comparison is at
          least as rare as that of the real leaf (the share of deals of the real leaf's rarest comparison
          counted with REFERENCE deals), and the share with at least 8 words of 15.
Deals     A comparison is dealt in growing batches and left as soon as FEW deals reached its count within
          SHALLOW deals; the others are dealt on, to DEEP deals or to MANY that reached it. So a common
          comparison has a coarse share (4 of a few dozen deals) and a rare one is counted as finely as
          with DEEP deals; whether it is as rare as the real one is decided as with DEEP fixed deals,
          except that of the comparisons truly that rare under 1 % are left early.
Planted   Into the column of a random leaf a match with ring 4 is planted: from a random place, clockwise
          or anticlockwise, PLANTED words of 15 are replaced by words of the pool that fit their item. How
          often it comes out as the rarest comparison of the search and as rare as the real one.
Review    A few counts for the review of f66r_wheel_match.py: the real alignment under other rules and
          readings, and where the two alignments of the search put a word and the signs beside it.
Merged    Nothing; words are glyphs of the transliteration (corpus.glyphs_of, no free variants merged), a
          word ends at a certain space on the leaves and at any space in the circles, as in the search.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_match_calibration.py > f66r_match_calibration_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import time
import numpy as np
import f57v_drawing
import f66r_figure as leaf
import f57v_turntable as wheel
import f66r_wheel_match as match
from pathlib import Path
from collections import Counter
from f57v_reading import CENTRE
from f57v_reading import joined
from dataclasses import dataclass
from f66r_wheel_match import code
from f66r_wheel_match import Token
from f66r_wheel_match import czech

SEED = 66
RANDOM_LEAVES = 300
DEALT_COLUMNS = 4000
OTHER_ALPHABETS = 3000
DEALT_RINGS = 300
PLANTED_LEAVES = 80
PLANTED = (4, 6, 8, 10)
FIRST = 16
FEW = 4
SHALLOW = 2048
MANY = 12
DEEP = 20480
REFERENCE = 400000
REVIEW_DEALS = 100000
CELLS_AT_ONCE = 2000000
RARE = 3
SHORTEST = 3
LONGEST = 6
FREQUENT = 6
RING_ITEMS = 15
LEAF_LINES = 32
OWN_PAGES = ("f57v", "f66r")
TRANSLITERATION = Path("ZL3b-n.txt")
COLUMN = "slova sloupce"
SIGNS = "znaky sloupce"
RING_ARRAY = "4. prstenec, položky"
ALL_RINGS = "všechny prstence za sebou"
RING_OF = {
    "1. prstenec, položky": 1, "1. prstenec, slova": 1, "1. prstenec, značky": 1, "řada": 2,
    "3. prstenec, položky": 3, "3. prstenec, slova": 3, "3. prstenec, značky": 3,
    "4. prstenec, položky": 4, "4. prstenec, znaky": 4,
}
HEADER = re.compile(r"<(f\w+)>\s+<!(.*)>")
LOCUS = re.compile(r"<(f\w+)\.\d+,[^A-Za-z]*([A-Za-z])[^>]*>\s+(.*)")

Arrays = dict[str, list]
FITS: dict[tuple[Token, Token], float] = {}
RUNS = 0


def main() -> None:
    dealer = np.random.default_rng(SEED)
    rings, centre = wheel_tokens()
    on_wheel = wheel_arrays(rings, centre)
    on_leaf = real_leaf()
    book = read_book(set(sign for ring in rings.values() for (sign,) in match.signs_of(ring)), on_leaf[COLUMN])

    real = compared(on_wheel, on_leaf, dealer)
    reference = real_search(real, on_wheel, on_leaf, dealer)
    for_the_review(rings, on_leaf, real, dealer)

    leaves = [random_leaf(book, on_leaf, dealer) for _ in range(RANDOM_LEAVES)]
    random_leaves = [searched("random leaf", on_wheel, sheet, [], dealer) for sheet in leaves]
    apart_from_column = [entry for entry in real if entry.leaf != COLUMN]
    dealt_columns = [searched("dealt column", on_wheel, {COLUMN: in_random_order(on_leaf[COLUMN], dealer)}, apart_from_column, dealer) for _ in range(DEALT_COLUMNS)]
    other_alphabets = [searched("other alphabet", on_wheel, {COLUMN: in_other_alphabet(on_leaf[COLUMN], dealer)}, apart_from_column, dealer) for _ in range(OTHER_ALPHABETS)]
    dealt_rings = [with_ring_dealt(rings, centre, on_leaf, real, dealer) for _ in range(DEALT_RINGS)]
    circles = [searched("other circles", wheel_of_circles(texts), on_leaf, [], dealer) for texts in book.circles.values()]

    calibration(reference, real, random_leaves, dealt_columns, other_alphabets, dealt_rings, circles, book)
    where_the_rarest_lies(random_leaves, real, reference)
    planted_matches(rings, on_wheel, book, leaves, random_leaves, reference, dealer)


def real_search(real: list[Comparison], on_wheel: Arrays, on_leaf: Arrays, dealer: np.random.Generator) -> float:
    """
    The search on the real leaf, as a check against data/f66r_wheel_match_run.txt, and the share of deals of
    its rarest comparison counted with REFERENCE deals: the bar every control run is held against.
    """
    ordered = sorted(real, key=rarity_order)
    top = ordered[0]
    table = fit_tables({top.wheel: on_wheel[top.wheel]}, {top.leaf: on_leaf[top.leaf]})[(top.wheel, top.leaf)]
    best, mean, reference = share_of_deals(table, top.stride, REFERENCE, dealer)
    if MANY / DEEP <= reference:
        raise ValueError(f"the real leaf is not rare enough for the deals to tell: {reference} against {MANY / DEEP}")

    print("### Skutečný list: totéž hledání znovu\n")
    print(f"Porovnání: {len(real)}. Osm nejvzácnějších (podíl přeházení u běžných porovnání je hrubý, viz Rozdávání níž):\n")
    print("| pole z kola | pole z listu | krok | od místa | sedí | při přeházení listu | stejně nebo víc |")
    print("|---|---|---|---|---|---|---|")
    for entry in ordered[:8]:
        print(f"| {entry.wheel} | {entry.leaf} | {entry.stride:+d} | {entry.start} | {entry.best} | {czech(entry.mean, 1)} | {czech(entry.share * 100, 3)} % |")
    print()
    print(f"Nejvzácnější porovnání s {REFERENCE} přeházeními: {best} z {len(on_leaf[top.leaf])}, při přeházení {czech(mean, 2)}, stejně nebo víc v {czech(reference * 100, 4)} % ({round(reference * REFERENCE)} přeházení). To je laťka pro kontrolní běhy; po vynásobení {len(real)} porovnáními {czech(reference * len(real) * 100, 1)} %.\n")
    print(f"Rozdávání: porovnání se rozdává po dávkách a končí, jakmile {FEW} přeházení dosáhla jeho počtu do {SHALLOW} přeházení; ostatní jdou do {DEEP} přeházení nebo do {MANY} takových. Běžné porovnání má tedy podíl hrubý, vzácné tak jemný jako s {DEEP} přeházeními.\n")
    return reference


def for_the_review(rings: dict[str, list[Token]], on_leaf: Arrays, real: list[Comparison], dealer: np.random.Generator) -> None:
    ring = rings["prstenec4"]
    column = on_leaf[COLUMN]
    hooks_as_s = match.placed(ring, 16, ("s",))
    hooks_as_r = match.placed(ring, 10, ("r",))
    readings = {
        "začíná nebo končí položkou (míra zápisu)": (ring, column, match.edge),
        "jen začíná položkou": (ring, column, starts_with),
        "jen končí položkou": (ring, column, ends_with),
        "položky na 70° a 24° obě `s` (týž tvar)": (hooks_as_s, column, match.edge),
        "položky na 70° a 24° obě `r` (týž tvar)": (hooks_as_r, column, match.edge),
        "`r` a `s` jeden znak na kole i na listu": (match.swapped(ring, {"r": "s"}), match.swapped(column, {"r": "s"}), match.edge),
    }
    print("### K recenzi: skutečné zarovnání pod jinou mírou a jiným čtením\n")
    print(f"Sloupec slov proti čtvrtému prstenci proti směru hodin, nejlepší začátek, {REVIEW_DEALS} přeházení slov.\n")
    print("| míra nebo čtení | sedí | při přeházení slov | stejně nebo víc | krát 388 |")
    print("|---|---|---|---|---|")
    for name, (wheel_side, leaf_side, rule) in readings.items():
        table = np.array([[rule(piece, word) for word in leaf_side] for piece in wheel_side], dtype=np.uint8)
        best, mean, share = share_of_deals(table, -1, REVIEW_DEALS, dealer)
        print(f"| {name} | {best} z {len(leaf_side)} | {czech(mean, 1)} | {czech(share * 100, 3)} % | {czech(min(share * 388, 1) * 100, 0)} % |")
    print()

    single = match.signs_of(ring)
    backward = single[::-1]
    run = match.longest(backward, on_leaf[SIGNS], numbered_as_one)
    at = next(place for place in range(len(backward) - len(run) + 1) if all(numbered_as_one(backward[place + step], sign) for step, sign in enumerate(run)))
    print(f"Nejdelší společný kus sloupce znaků a čtvrtého prstence s číslovanými znaky jako jedním: ve sloupci {' '.join(code(sign[0]) for sign in run)}, na prstenci {' '.join(code(sign[0]) for sign in backward[at : at + len(run)])}.\n")

    items = joined(wheel.ring_items())["prstenec4"]
    angles = [match.middle(item) for item in items if len(match.token(item[0])) == 1]
    beside = match.groups_of_signs(leaf.read_rows())
    words_from = next(entry.start for entry in real if (entry.wheel, entry.leaf, entry.stride) == (RING_ARRAY, COLUMN, -1))
    signs_from = next(entry.start for entry in real if (entry.wheel, entry.leaf, entry.stride) == ("4. prstenec, znaky", SIGNS, -1))
    near = 0
    sign = 0
    shown = []
    for place, group in enumerate(beside):
        of_word = match.middle(items[(words_from - place) % len(items)])
        of_signs = [angles[(signs_from - sign - step) % len(angles)] for step in range(len(group))]
        near += sum(abs((angle - of_word + 180) % 360 - 180) <= 15 for angle in of_signs)
        sign += len(group)
        if place in (0, 7, 14):
            shown.append(f"{place + 1}. slovo na {of_word:.0f}°, jeho znaky na {', '.join(f'{angle:.0f}°' for angle in of_signs)}")
    print(f"Zarovnání sloupce slov (od položky {words_from}, krok −1) a zarovnání sloupce znaků (jen jednotlivé znaky prstence, od místa {signs_from}, krok −1) kladou znak nejvýš 15° od jeho slova u {near} znaků z {sign}: {'; '.join(shown)}.\n")


def starts_with(piece: Token, word: Token) -> bool:
    return word[: len(piece)] == piece


def ends_with(piece: Token, word: Token) -> bool:
    return word[-len(piece) :] == piece


def numbered_as_one(one: Token, other: Token) -> bool:
    return one == other or (one[0].isdigit() and other[0].isdigit())


def calibration(reference: float, real: list[Comparison], random_leaves: list, dealt_columns: list, other_alphabets: list, dealt_rings: list, circles: list, book: Book) -> None:
    print("### Kalibrace: nejvzácnější porovnání celého hledání na kontrolních listech a kolech\n")
    print(f"Zásoba slov pro náhodné listy: {sum(len(words) for words in book.words.values())} různých slov o {SHORTEST} až {LONGEST} glyfech z popisků jiných stránek a ze slov, která stojí v odstavcích nejvýš {RARE}krát; {len(book.signs)} volně stojících znaků ({', '.join(f'{code(sign)} {count}' for sign, count in Counter(sign[0] for sign in book.signs).most_common(6))}, …); {len(book.lines)} řádků jazyka B. Kruhových stránek s aspoň jedním kruhem o {RING_ITEMS} položkách: {len(book.circles)}.\n")
    print(f"Laťka: nejvzácnější porovnání skutečného listu, {czech(reference * 100, 4)} %. Skutečný list má u sloupce slov nejvíc {most_words(real)} z 15.\n")
    print("| kontrola | běhů | porovnání na běh | medián nejvzácnějšího | nejvzácnější aspoň jako u f66r | interval 95 % | nejvzácnější pod 0,1 % | sloupec slov aspoň 8 z 15 | nejvíc slov, průměr |")
    print("|---|---|---|---|---|---|---|---|---|")
    for name, runs in (
        ("náhodný list (slova, znaky, řádky) proti kolu", random_leaves),
        ("skutečný sloupec slov v náhodném pořadí", dealt_columns),
        ("skutečný sloupec slov v jiné abecedě", other_alphabets),
        ("skutečný list proti čtvrtému prstenci v náhodném pořadí", dealt_rings),
        ("skutečný list proti kruhům jiných stránek", circles),
    ):
        shares = np.array([min(found, key=rarity_order).share for found in runs])
        most = np.array([most_words(found) for found in runs])
        hits = int((shares <= reference).sum())
        low, high = interval(hits, len(runs))
        print(f"| {name} | {len(runs)} | {czech(np.mean([len(found) for found in runs]), 0)} | {czech(np.median(shares) * 100, 2)} % | {hits} ({czech(hits / len(runs) * 100, 1)} %) | {czech(low * 100, 1)} až {czech(high * 100, 1)} % | {czech((shares < 0.001).mean() * 100, 1)} % | {int((most >= 8).sum())} ({czech((most >= 8).mean() * 100, 1)} %) | {czech(most.mean(), 1)} |")
    print()


def where_the_rarest_lies(random_leaves: list[list[Comparison]], real: list[Comparison], reference: float) -> None:
    """
    On random leaves: which array of the leaf and which ring the rarest comparison uses, and how often the
    column of signs points at the ring and the direction the column of words points at.
    """
    rarest = [min(found, key=rarity_order) for found in random_leaves]
    print("### Náhodné listy: kde leží nejvzácnější porovnání\n")
    print("| pole z listu | běhů, kde je nejvzácnější | podíl |")
    print("|---|---|---|")
    for name, count in Counter(entry.leaf for entry in rarest).most_common():
        print(f"| {name} | {count} | {czech(count / len(rarest) * 100, 1)} % |")
    print()
    on_fourth = sum(entry.wheel in (RING_ARRAY, "4. prstenec, znaky") for entry in rarest)
    print(f"Nejvzácnější porovnání leží na samotném čtvrtém prstenci v {on_fourth} bězích z {len(rarest)} ({czech(on_fourth / len(rarest) * 100, 1)} %).\n")
    print("Běhy, které laťku dosáhly:\n")
    print("| pole z kola | pole z listu | krok | sedí | při přeházení listu | stejně nebo víc |")
    print("|---|---|---|---|---|---|")
    for entry in sorted(rarest, key=rarity_order):
        if entry.share <= reference:
            print(f"| {entry.wheel} | {entry.leaf} | {entry.stride:+d} | {entry.best} | {czech(entry.mean, 1)} | {czech(entry.share * 100, 3)} % |")
    print()

    agreeing = sum(pointing(found, COLUMN) == pointing(found, SIGNS) for found in random_leaves)
    ring, stride = pointing(real, COLUMN)
    print(f"Skutečný list: sloupec slov ukazuje (nejvzácnější porovnání s jedním prstencem) na prstenec {ring}, krok {stride:+d}; sloupec znaků na prstenec {pointing(real, SIGNS)[0]}, krok {pointing(real, SIGNS)[1]:+d}. Na náhodných listech ukážou oba sloupce na týž prstenec a týž krok v {agreeing} bězích z {len(random_leaves)} ({czech(agreeing / len(random_leaves) * 100, 1)} %).\n")


def planted_matches(rings: dict[str, list[Token]], on_wheel: Arrays, book: Book, leaves: list[Arrays], random_leaves: list[list[Comparison]], reference: float, dealer: np.random.Generator) -> None:
    ring = rings["prstenec4"]
    pool = [word for words in book.words.values() for word in words]
    fitting = {piece: [word for word in pool if fit(piece, word)] for piece in set(ring)}
    print("### Zasazená shoda: kdy ji hledání najde\n")
    print(f"Do sloupce slov náhodného listu ({PLANTED_LEAVES} listů) je zasazena shoda se čtvrtým prstencem: od náhodného místa, po směru nebo proti směru hodin, a daný počet slov z 15 je nahrazen slovem zásoby, které na svou položku sedí. Nalezeno = nejvzácnější porovnání celého hledání je sloupec slov proti čtvrtému prstenci (nebo všem prstencům za sebou) se zasazeným krokem.\n")
    print("| zasazeno slov z 15 | sedí pak na zasazeném místě, průměr | je nejvzácnější porovnání hledání | aspoň tak vzácné jako u f66r | medián podílu přeházení |")
    print("|---|---|---|---|---|")
    for count in PLANTED:
        fitted = []
        first = 0
        rare = 0
        shares = []
        for sheet, base in zip(leaves[:PLANTED_LEAVES], random_leaves):
            column, start, stride = with_planted(sheet[COLUMN], ring, fitting, count, dealer)
            fitted.append(sum(fit(ring[(start + place * stride) % len(ring)], word) for place, word in enumerate(column)))
            found = searched(f"planted {count}", on_wheel, {COLUMN: column}, [entry for entry in base if entry.leaf != COLUMN], dealer)
            top = min(found, key=rarity_order)
            first += top.leaf == COLUMN and top.wheel in (RING_ARRAY, ALL_RINGS) and top.stride == stride
            rare += top.share <= reference
            shares.append(next(entry.share for entry in found if entry.leaf == COLUMN and entry.wheel == RING_ARRAY and entry.stride == stride))
        runs = min(PLANTED_LEAVES, len(leaves))
        print(f"| {count} | {czech(np.mean(fitted), 1)} | {first} z {runs} ({czech(first / runs * 100, 0)} %) | {rare} z {runs} ({czech(rare / runs * 100, 0)} %) | {czech(np.median(shares) * 100, 3)} % |")
    print()


def searched(name: str, on_wheel: Arrays, on_leaf: Arrays, kept: list[Comparison], dealer: np.random.Generator) -> list[Comparison]:
    """
    One control run: the comparisons of the given arrays, with the comparisons kept from another run (those
    the control does not change).
    """
    global RUNS
    RUNS += 1
    if RUNS % 20 == 0:
        print(f"{time.strftime('%H:%M:%S')} run {RUNS}: {name}", file=sys.stderr)

    return compared(on_wheel, on_leaf, dealer) + kept


def compared(on_wheel: Arrays, on_leaf: Arrays, dealer: np.random.Generator) -> list[Comparison]:
    """
    Every array of the wheel slid against every array of the leaf with every stride, as search() of
    f66r_wheel_match.py does it.
    """
    found = []
    for (wheel_name, leaf_name), table in fit_tables(on_wheel, on_leaf).items():
        if not table.any():
            continue

        for stride in match.STRIDES:
            best, start, mean, share = slid(table, stride, dealer)
            found.append(Comparison(wheel_name, leaf_name, stride, best, start, mean, share))

    return found


def fit_tables(on_wheel: Arrays, on_leaf: Arrays) -> dict[tuple[str, str], np.ndarray]:
    """
    For every pair of arrays the table of what fits: a row a place of the wheel, a column a place of the
    leaf. A line fits when one of its words does.
    """
    pieces = {piece: place for place, piece in enumerate(dict.fromkeys(piece for ring in on_wheel.values() for piece in ring))}
    words = {word: place for place, word in enumerate(dict.fromkeys(word for sheet in on_leaf.values() for thing in sheet for word in (thing if is_line(thing) else [thing])))}
    fitting = np.array([[fit(piece, word) for word in words] for piece in pieces], dtype=np.uint8)
    tables = {}
    for wheel_name, ring in on_wheel.items():
        of_ring = fitting[[pieces[piece] for piece in ring]]
        for leaf_name, sheet in on_leaf.items():
            if is_line(sheet[0]):
                tables[(wheel_name, leaf_name)] = np.stack([of_ring[:, [words[word] for word in line]].max(axis=1) for line in sheet], axis=1)
                continue

            tables[(wheel_name, leaf_name)] = np.ascontiguousarray(of_ring[:, [words[word] for word in sheet]])

    return tables


def fit(piece: Token, word: Token) -> float:
    if (piece, word) not in FITS:
        FITS[(piece, word)] = match.fits(piece, word)

    return FITS[(piece, word)]


def is_line(thing) -> bool:
    return isinstance(thing, list)


def slid(table: np.ndarray, stride: int, dealer: np.random.Generator) -> tuple[int, int, float, float]:
    """
    The leaf laid on the ring from every place of the ring: the most pairs that fit, the place it starts at,
    the mean of the same most with the leaf in a random order, and the share of deals that reach it. Dealt
    in growing batches, see Deals in the docstring of the module.
    """
    cells, scores = cells_of(table, stride)
    best = int(scores.max())
    deals = reached = total = 0
    batch = FIRST
    while True:
        tops = dealt(table, cells, batch, dealer)
        deals += batch
        reached += int((tops >= best).sum())
        total += int(tops.sum())
        if reached >= (FEW if deals <= SHALLOW else MANY) or deals >= DEEP:
            break

        batch = min(deals, SHALLOW)

    return best, int(scores.argmax()), total / deals, reached / deals


def share_of_deals(table: np.ndarray, stride: int, deals: int, dealer: np.random.Generator) -> tuple[int, float, float]:
    cells, scores = cells_of(table, stride)
    tops = dealt(table, cells, deals, dealer)
    return int(scores.max()), float(tops.mean()), float((tops >= scores.max()).mean())


def cells_of(table: np.ndarray, stride: int) -> tuple[np.ndarray, np.ndarray]:
    """
    For every start (row) and every place of the leaf (column) the cell of the flattened table that holds
    the row of the ring the place lies on, without the column; and the counts of the leaf as it stands.
    """
    size, length = table.shape
    places = np.arange(length, dtype=np.int32)
    rows = (places[None, :] * stride + np.arange(size, dtype=np.int32)[:, None]) % size
    return rows * length, table[rows, places[None, :]].sum(axis=1, dtype=np.int32)


def dealt(table: np.ndarray, cells: np.ndarray, deals: int, dealer: np.random.Generator) -> np.ndarray:
    """
    The most pairs that fit, over all starts, for the leaf in a random order, deals times.
    """
    flat = table.ravel()
    places = np.arange(table.shape[1], dtype=np.int32)
    at_once = max(1, CELLS_AT_ONCE // cells.size)
    tops = []
    for first in range(0, deals, at_once):
        orders = dealer.permuted(np.broadcast_to(places, (min(at_once, deals - first), places.size)), axis=1)
        tops.append(flat.take(cells[None, :, :] + orders[:, None, :]).sum(axis=2, dtype=np.int32).max(axis=1))

    return np.concatenate(tops)


def rarity_order(entry: Comparison) -> tuple[float, float]:
    return entry.share, entry.mean - entry.best


def most_words(found: list[Comparison]) -> int:
    return max(entry.best for entry in found if entry.leaf == COLUMN)


def pointing(found: list[Comparison], leaf_name: str) -> tuple[int, int]:
    top = min((entry for entry in found if entry.leaf == leaf_name and entry.wheel in RING_OF), key=rarity_order)
    return RING_OF[top.wheel], top.stride


def interval(hits: int, runs: int) -> tuple[float, float]:
    """
    Wilson's 95 % interval of a share.
    """
    share = hits / runs
    spread = 1.96 * math.sqrt(share * (1 - share) / runs + 1.96**2 / (4 * runs**2))
    return max(0.0, (share + 1.96**2 / (2 * runs) - spread) / (1 + 1.96**2 / runs)), (share + 1.96**2 / (2 * runs) + spread) / (1 + 1.96**2 / runs)


def wheel_tokens() -> tuple[dict[str, list[Token]], list[Token]]:
    items = joined(wheel.ring_items())
    rings = {name: match.tokens(name, items[name]) for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4")}
    centre = [match.glyphs(word) for text, *_ in f57v_drawing.ALONG + f57v_drawing.RAYS for word in CENTRE.get(text, text).split()]
    return rings, centre


def wheel_arrays(rings: dict[str, list[Token]], centre: list[Token]) -> Arrays:
    loop = rings["prstenec3"] + rings["prstenec1"]
    return {
        "1. prstenec, položky": rings["prstenec1"], "1. prstenec, slova": match.words_of(rings["prstenec1"]), "1. prstenec, značky": match.signs_of(rings["prstenec1"]),
        "3. prstenec, položky": rings["prstenec3"], "3. prstenec, slova": match.words_of(rings["prstenec3"]), "3. prstenec, značky": match.signs_of(rings["prstenec3"]),
        RING_ARRAY: rings["prstenec4"], "4. prstenec, znaky": match.signs_of(rings["prstenec4"]), "řada": rings["prstenec2"],
        "prstence 3 a 1 za sebou, položky": loop, "prstence 3 a 1 za sebou, slova": match.words_of(loop), "prstence 3 a 1 za sebou, značky": match.signs_of(loop),
        ALL_RINGS: rings["prstenec1"] + rings["prstenec2"] + rings["prstenec3"] + rings["prstenec4"], "slova středu": centre,
    }


def real_leaf() -> Arrays:
    rows = leaf.read_rows()
    column = [match.glyphs(row.text) for row in rows["slovo"]]
    signs = [(match.shown(row.text),) for row in rows["znak"]]
    lines = [[match.glyphs(word) for word in words] for _, words in leaf.read_lines()]
    return leaf_arrays(column, signs, lines)


def leaf_arrays(column: list[Token], signs: list[Token], lines: list[list[Token]]) -> Arrays:
    return {
        SIGNS: signs, COLUMN: column, "první slova řádků": [line[0] for line in lines], "druhá slova řádků": [line[1] for line in lines],
        "poslední slova řádků": [line[-1] for line in lines], "řádky": lines, "text slovo po slovu": [word for line in lines for word in line],
    }


def random_leaf(book: Book, on_leaf: Arrays, dealer: np.random.Generator) -> Arrays:
    words = []
    for word in on_leaf[COLUMN]:
        alike = book.words[shape_of(word, book.on_wheel)]
        words.append(alike[dealer.integers(len(alike))])

    signs = [book.signs[place] for place in dealer.integers(len(book.signs), size=len(on_leaf[SIGNS]))]
    first = int(dealer.integers(len(book.lines) - LEAF_LINES))
    return leaf_arrays(words, signs, book.lines[first : first + LEAF_LINES])


def in_random_order(column: list[Token], dealer: np.random.Generator) -> list[Token]:
    return [column[place] for place in dealer.permutation(len(column))]


def in_other_alphabet(column: list[Token], dealer: np.random.Generator) -> list[Token]:
    """
    The column with every glyph replaced by another glyph of its band of frequency in the column.
    """
    counts = Counter(sign for word in column for sign in word)
    changes = {}
    for band in ([sign for sign in counts if counts[sign] >= FREQUENT], [sign for sign in counts if counts[sign] < FREQUENT]):
        order = dealer.permutation(len(band))
        while any(place == other for place, other in enumerate(order)):
            order = dealer.permutation(len(band))

        changes.update({sign: band[other] for sign, other in zip(band, order)})

    return match.swapped(column, changes)


def with_ring_dealt(rings: dict[str, list[Token]], centre: list[Token], on_leaf: Arrays, real: list[Comparison], dealer: np.random.Generator) -> list[Comparison]:
    ring = rings["prstenec4"]
    arrays = wheel_arrays(dict(rings, prstenec4=[ring[place] for place in dealer.permutation(len(ring))]), centre)
    changed = (RING_ARRAY, "4. prstenec, znaky", ALL_RINGS)
    return searched("ring 4 dealt", {name: arrays[name] for name in changed}, on_leaf, [entry for entry in real if entry.wheel not in changed], dealer)


def wheel_of_circles(texts: list[list[Token]]) -> Arrays:
    arrays = {}
    for number, ring in enumerate(texts, 1):
        arrays[f"{number}. kruh, položky"] = ring
        arrays[f"{number}. kruh, slova"] = match.words_of(ring)
        arrays[f"{number}. kruh, značky"] = match.signs_of(ring)
    if len(texts) > 1:
        arrays["všechny kruhy za sebou"] = [piece for ring in texts for piece in ring]

    return {name: ring for name, ring in arrays.items() if len(ring) > 1}


def with_planted(column: list[Token], ring: list[Token], fitting: dict[Token, list[Token]], count: int, dealer: np.random.Generator) -> tuple[list[Token], int, int]:
    """
    The column with count of its words replaced by words that fit the items of the ring they lie on, from
    a random place of the ring and in a random direction that has room for so many.
    """
    while True:
        start = int(dealer.integers(len(ring)))
        stride = int(dealer.choice((1, -1)))
        pieces = [ring[(start + place * stride) % len(ring)] for place in range(len(column))]
        room = [place for place, piece in enumerate(pieces) if fitting[piece]]
        if len(room) >= count:
            break

    out = list(column)
    for place in dealer.choice(room, size=count, replace=False):
        words = fitting[pieces[place]]
        out[place] = words[dealer.integers(len(words))]

    return out, start, stride


def read_book(on_wheel: set[str], column: list[Token]) -> Book:
    """
    What the control leaves and wheels are drawn from: the words of labels and the rare words by shape, the
    single glyphs that stand free, the lines of language B, and the circular texts by page.
    """
    language = None
    page = ""
    labels = []
    paragraphs = []
    signs = []
    lines = []
    circles: dict[str, list[list[Token]]] = {}
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        header = HEADER.match(raw)
        if header:
            page = header[1]
            language = re.search(r"\$L=(\w)", header[2])
            continue

        locus = LOCUS.match(raw)
        if not locus or page in OWN_PAGES:
            continue

        words = words_of_locus(locus[3], r"\.")
        signs += [word for word in words if len(word) == 1]
        if locus[2] == "L":
            labels += words
        if locus[2] == "P":
            paragraphs += words
        if locus[2] == "P" and language and language[1] == "B" and len(words) > 1:
            lines.append(words)
        if locus[2] == "C":
            ring = words_of_locus(locus[3], r"[.,]")
            if len(ring) >= RING_ITEMS:
                circles.setdefault(page, []).append(ring)

    counts = Counter(paragraphs)
    pool = set(labels) | {word for word, count in counts.items() if count <= RARE}
    by_shape: dict[tuple[int, bool, bool], list[Token]] = {}
    for word in sorted(pool):
        if SHORTEST <= len(word) <= LONGEST:
            by_shape.setdefault(shape_of(word, on_wheel), []).append(word)

    missing = [word for word in column if len(by_shape.get(shape_of(word, on_wheel), [])) < 20]
    if missing:
        raise ValueError(f"the pool has too few words shaped as {missing}")

    return Book(by_shape, signs, lines, circles, on_wheel)


def words_of_locus(text: str, space: str) -> list[Token]:
    """
    The words of a locus of the transliteration, cleaned the way f66r_figure.loci() cleans the leaf; a word
    with an unreadable or a numbered sign is left out.
    """
    text = re.sub(r"<[^>]*>", "", text.replace("<->", "."))
    text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text).replace("{", "").replace("}", "")
    return [match.glyphs(word) for word in re.split(space, text.strip()) if word and "?" not in word and "@" not in word and match.glyphs(word)]


def shape_of(word: Token, on_wheel: set[str]) -> tuple[int, bool, bool]:
    return len(word), word[0] in on_wheel, word[-1] in on_wheel


@dataclass
class Comparison:
    wheel: str
    leaf: str
    stride: int
    best: int
    start: int
    mean: float
    share: float


@dataclass
class Book:
    words: dict[tuple[int, bool, bool], list[Token]]
    signs: list[Token]
    lines: list[list[Token]]
    circles: dict[str, list[list[Token]]]
    on_wheel: set[str]


if __name__ == "__main__":
    main()
