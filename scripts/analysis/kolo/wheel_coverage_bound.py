"""
Upper bound of how much of the manuscript the wheel of f57v can write at all.

Question   I140 says the best brute-force programs write 0.11 to 0.18 of the manuscript's pieces at one turn. Is that
           the turn model (one turn per page or word, one emit per program), or the wheel's inventory itself? Here
           every freedom is granted: any item, any turn, any contiguous substring of an item's text, chosen anew for
           every piece. What is left uncovered no program of the wheel can write; what is covered is only a ceiling.
Measure    share of units covered (a word takes the reading of the canon that leaves the fewest units uncovered, then
           the fewest pieces), share of words written whole, pieces per written word, the uncovered units by count.
           Inventories: single-sign items of ring 4 / of any ring, the row of 17, whole items, substrings of items up
           to length 1 / 2 / 3 / any, substrings per ring.
Null       two kinds, 20 draws each: 'dealt' = the items' units dealt anew over items of the same lengths (breaks the
           word shape of the items, so it only shows that the items are words of the book, I88); 'book words' = every
           item replaced by a random word of hands 1 to 3 of the same length in units (keeps the shape, loses the
           wheel's own words): the fair null for "does the wheel carry the text's longer pieces".
Check      of the measure, not of the wheel: the wheel's own text (rings 1 and 3) under whole items must be 100 %;
           hand 2 with the units of every word shuffled must need more pieces than hand 2 as written.
Caveat     a ceiling: the unit level is covered by any inventory that holds the alphabet; what it tells is where the
           11 to 18 % of I140 come from (the turn and emit model of the programs), not that the wheel writes the text.
Text       the five pages f66r, f49v, f58r, f85r1, f85r2 and hands 1, 2, 3 of the paragraphs (layer noise) through
           box.sources set by --transcription and --alphabet (his reading where he read the page and the canon by
           default; the battery passes its own), every word the units of its main spelling with every reading of a
           unit as an alternative; k and t apart, p and f apart, no rs hook. Up to 29 Oct through corpus.py with sh
           in nine readings.
Changes    30 Oct 2026 (battery, phase 3a): every null (kind, cap, text) and the shuffled hand 2 from their own stream
           (box.control.streams); before, one stream through them in their order.
Run from data/: PYTHONPATH=../scripts python ../scripts/analysis/kolo/wheel_coverage_bound.py > wheel_coverage_bound_run.txt
"""

from __future__ import annotations

import math
import random
import argparse
import itertools
import canon_alphabet as canon
from box import result
from box import sources
from box.control import streams
from collections import Counter
from dataclasses import dataclass
from box.sources import ring_table

COST = "light"
SEED = 7
DRAWS = 20
MOST_READINGS = 24
SHOWN = 15
HANDS = ("1", "2", "3")
PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
STACK = ("noise",)
CZECH = {"five pages": "pět stránek", "hand 1": "ruka 1", "hand 2": "ruka 2", "hand 3": "ruka 3", "dealt": "rozdané jednotky", "book words": "slova knihy"}
RINGS = (1, 2, 3, 4)

Units = tuple[str, ...]
Key = tuple[tuple[Units, ...], ...]


def main() -> None:
    args = parse_args()
    measure_all(sources.using(args.transcription, args.alphabet))


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the ceiling under substrings of any length and the nulls of the five pages and hand 2."""
    found = measure_all(setting)
    numbers = [result.Number(name, value, unit, label) for name, (value, unit, label) in found.items()]
    passed = found["check own text"][0] == 1.0 and found["check shuffled pieces"][0] > found["check written pieces"][0]
    any_five, any_2 = found["units any five pages"][0], found["units any hand 2"][0]
    return result.Result(
        name="wheel_coverage_bound",
        title="Strop: kolik rukopisu kolo vůbec napíše",
        question="Kolik rukopisu napíše kolo f57v, když smí vzít jakoukoli souvislou část jakékoli položky pro každý kus slova znovu?",
        sentence=(
            f"I s úplnou volností napíše kolo z pěti dlouhých stránek podíl jednotek {result.czech(any_five)} a z ruky 2 {result.czech(any_2)}, podíl celých slov {result.czech(found['words any five pages'][0])} a {result.czech(found['words any hand 2'][0])}; "
            f"kusů na celé slovo {result.czech(found['pieces any hand 2'][0])} v ruce 2 proti {result.czech(found['null book pieces any hand 2'][0])} u kola ze slov knihy (z {result.czech(found['null book z any hand 2'][0])}): je to strop, ne důkaz, že kolo text píše."
        ),
        numbers=tuple(numbers),
        null=f"položky kola rozdané znovu po jednotkách a položky nahrazené náhodnými slovy knihy téže délky ({DRAWS} losů)",
        check=result.Check(passed, f"vlastní text kola pod celými položkami {result.czech(found['check own text'][0])} (má být 1), ruka 2 s jednotkami zamíchanými ve slově {result.czech(found['check shuffled pieces'][0])} kusů na slovo proti {result.czech(found['check written pieces'][0])} (má být víc)" + (", prošla." if passed else ", neprošla."), bounds=(result.bound("own text", found["check own text"][0], ">= 1", label="vlastní text kola pod celými položkami (bez losu)", sigma=0.0), result.bound("shuffled over written", found["check shuffled pieces"][0] / found["check written pieces"][0], "> 1", label="kusů na slovo, ruka 2 zamíchaná / psaná"))),
        verdict=result.DESCRIPTION,
        facts=("I188",),
        banner=sources.banner(setting.pages(only=frozenset(PAGES), layers=STACK)),
        reads="jednotky abecedy kola se všemi čteními jako alternativami (hlavní podoba slova), pět stránek a ruce 1, 2, 3 (vrstva noise); kolo jeho čtením",
    )


def measure_all(setting: sources.Sources) -> dict[str, tuple[float, str, str]]:
    """The whole printout; the numbers the battery reports, by name: (value, unit, Czech label)."""
    found: dict[str, tuple[float, str, str]] = {}
    print(__doc__.strip())
    print()
    print(f"text: {setting.describe()}")

    items = wheel_items(setting.alphabet)
    texts = manuscript_texts(setting)
    texts["hand 2, units shuffled in words"] = shuffled_in_words(texts["hand 2"], streams.rng(SEED, "shuffled in words"))
    inventories = inventories_of(items)

    print("=" * 110)
    print("A  coverage by inventory (share of units the wheel can write; words written whole; pieces per whole word)")
    print(f"{'inventory':<28} {'pieces':>7}  " + "  ".join(f"{name:>22}" for name in texts))
    results: dict[tuple[str, str], Coverage] = {}
    for inventory in inventories:
        row = []
        for name, text in texts.items():
            coverage = cover_text(text, inventory)
            results[inventory.name, name] = coverage
            row.append(f"{coverage.units_share:6.1%} {coverage.words_share:6.1%} {coverage.pieces_per_word:5.2f}")
        print(f"{inventory.name:<28} {len(inventory.pieces):>7}  " + "  ".join(f"{cell:>22}" for cell in row))
    print("  cell: units covered, words whole, pieces per whole word")

    print()
    print("=" * 110)
    print("B  what the wheel cannot write (units left uncovered under substrings of any length, any ring)")
    for name in ("five pages", "hand 1", "hand 2", "hand 3"):
        coverage = results["substrings, any", name]
        found[f"units any {name}"] = (coverage.units_share, "", f"podíl jednotek, {CZECH[name]}")
        found[f"words any {name}"] = (coverage.words_share, "", f"celá slova, {CZECH[name]}")
        found[f"pieces any {name}"] = (coverage.pieces_per_word, "", f"kusů na slovo, {CZECH[name]}")
        total = sum(coverage.uncovered.values())
        shown = ", ".join(f"{show(unit)} {count}" for unit, count in coverage.uncovered.most_common(SHOWN))
        a_family = sum(count for unit, count in coverage.uncovered.items() if canon.A_FAMILY.fullmatch(unit))
        print(f"{name}: {total} of {coverage.units} units uncovered ({1 - coverage.units_share:.1%}), {a_family} of them a-family variants"
              f" (with the a family one sign {(total - a_family) / coverage.units:.1%} uncovered); {shown}")
    print()
    print("   words of hand 2 written whole only as single units (no substring of length >= 2 used), share of whole words:")
    for name in ("five pages", "hand 1", "hand 2", "hand 3"):
        coverage = results["substrings, any", name]
        print(f"   {name}: {coverage.single_only_share:.1%} of whole words use only single-unit pieces; mean longest piece {coverage.mean_longest:.2f} units")

    print()
    print("=" * 110)
    print(f"C  nulls, {DRAWS} draws each: 'dealt' = the items' units dealt anew over items of the same lengths (breaks the word shape of the items);")
    print("   'book words' = every item replaced by a random word of hands 1 to 3 of the same length in units (keeps the shape, loses the wheel's own words)")
    book = book_words_by_length(texts)
    for cap in (2, 3, None):
        label = f"substrings, <= {cap}" if cap else "substrings, any"
        for name in ("five pages", "hand 2"):
            real = results[label, name]
            for kind in ("dealt", "book words"):
                nulls = []
                rng = streams.rng(SEED, kind, label, name)
                for _ in range(DRAWS):
                    null_items = dealt_items(items, rng) if kind == "dealt" else book_word_items(items, book, rng)
                    nulls.append(cover_text(texts[name], substring_inventory(null_items, label, cap, RINGS)))
                pieces_mean, pieces_sd = mean_sd([n.pieces_per_word for n in nulls])
                if cap is None:
                    short = "book" if kind == "book words" else "dealt"
                    found[f"null {short} pieces any {name}"] = (pieces_mean, "", f"kusů na slovo v nule {CZECH[kind]}, {CZECH[name]}")
                    found[f"null {short} z any {name}"] = ((real.pieces_per_word - pieces_mean) / pieces_sd if pieces_sd else math.nan, "", f"z kusů na slovo proti nule {CZECH[kind]}, {CZECH[name]}")
                longest_mean, longest_sd = mean_sd([n.mean_longest for n in nulls])
                print(f"   {label:<18} {name:<12} {kind:<11} pieces per word {real.pieces_per_word:5.2f} vs null {pieces_mean:5.2f} +- {pieces_sd:4.2f} ({z(real.pieces_per_word, pieces_mean, pieces_sd)});"
                      f" longest piece {real.mean_longest:5.2f} vs null {longest_mean:5.2f} +- {longest_sd:4.2f} ({z(real.mean_longest, longest_mean, longest_sd)})")

    print()
    print("=" * 110)
    print("D  check of the measure: hand 2 as written against hand 2 with the units of every word shuffled")
    for label in ("substrings, <= 2", "substrings, <= 3", "substrings, any", "whole items"):
        real = results[label, "hand 2"]
        shuffled = results[label, "hand 2, units shuffled in words"]
        if label == "substrings, any":
            found["check written pieces"] = (real.pieces_per_word, "", "kusů na slovo, ruka 2")
            found["check shuffled pieces"] = (shuffled.pieces_per_word, "", "kusů na slovo, ruka 2 zamíchaná")
        print(f"   {label:<18} whole words {real.words_share:6.1%} vs shuffled {shuffled.words_share:6.1%};"
              f" pieces per word {real.pieces_per_word:5.2f} vs {shuffled.pieces_per_word:5.2f}; longest piece {real.mean_longest:5.2f} vs {shuffled.mean_longest:5.2f}")

    print()
    print("=" * 110)
    print("E  the wheel's own text (rings 1 and 3 as words) under whole items: must be 100 %")
    own = Text("wheel", [wheel_words(setting.alphabet)])
    coverage = cover_text(own, inventories[3])
    print(f"   units {coverage.units_share:.1%}, whole words {coverage.words_share:.1%}")
    found["check own text"] = (coverage.units_share, "", "vlastní text kola pod celými položkami")
    return found


def wheel_items(alphabet: sources.Alphabet) -> list[tuple[Units, int]]:
    """Every item of the four rings in the alphabet's units (first readings) with its ring, in RemoteFox's reading of the wheel."""
    rings = ring_table.load_rings()
    return [(tuple(unit for position in alphabet.units(text) for unit in position[0]), ring) for ring in RINGS for text, _, _ in rings[ring]]


def wheel_words(alphabet: sources.Alphabet) -> list[Key]:
    """The items of rings 1 and 3 as words with every reading, for the check that whole items cover the wheel's own text."""
    rings = ring_table.load_rings()
    return [alphabet.units(text) for ring in (1, 3) for text, _, _ in rings[ring]]


def manuscript_texts(setting: sources.Sources) -> dict[str, Text]:
    """The five pages and the hands, every word the units of its main spelling with all their readings."""
    five = setting.pages(only=frozenset(PAGES), layers=STACK)
    print(sources.banner(five))
    out = {"five pages": Text("five pages", [[word.units for word in line] for line in five.lines() if line])}
    for hand in HANDS:
        out[f"hand {hand}"] = Text(f"hand {hand}", [[word.units for word in line] for line in setting.pages(hands=hand, layers=STACK).lines()])
    return out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    return parser.parse_args()


def shuffled_in_words(text: Text, rng: random.Random) -> Text:
    """The same words, the canonical reading only, its units shuffled inside every word."""
    lines = []
    for line in text.lines:
        words = []
        for key in line:
            units = [unit for position in key for unit in position[0]]
            rng.shuffle(units)
            words.append(tuple(((unit,),) for unit in units))
        lines.append(words)
    return Text(text.name + ", units shuffled in words", lines)


def inventories_of(items: list[tuple[Units, int]]) -> list[Inventory]:
    out = [
        Inventory("ring 4 single signs", {units for units, ring in items if ring == 4 and len(units) == 1}),
        Inventory("single signs, any ring", {units for units, _ in items if len(units) == 1}),
        Inventory("row of 17 (ring 2)", {units for units, ring in items if ring == 2}),
        Inventory("whole items", {units for units, _ in items}),
    ]
    for cap in (1, 2, 3, None):
        label = f"substrings, <= {cap}" if cap else "substrings, any"
        out.append(substring_inventory(items, label, cap, RINGS))
    for ring in RINGS:
        out.append(substring_inventory(items, f"substrings, ring {ring}", None, (ring,)))
    return out


def substring_inventory(items: list[tuple[Units, int]], name: str, cap: int | None, rings: tuple[int, ...]) -> Inventory:
    pieces = set()
    for units, ring in items:
        if ring not in rings:
            continue

        longest = len(units) if cap is None else min(cap, len(units))
        for length in range(1, longest + 1):
            for start in range(len(units) - length + 1):
                pieces.add(units[start:start + length])
    return Inventory(name, pieces)


def dealt_items(items: list[tuple[Units, int]], rng: random.Random) -> list[tuple[Units, int]]:
    """The items' units pooled and dealt anew into items of the same lengths."""
    pool = [unit for units, _ in items for unit in units]
    rng.shuffle(pool)
    out = []
    taken = 0
    for units, ring in items:
        out.append((tuple(pool[taken:taken + len(units)]), ring))
        taken += len(units)
    return out


def book_words_by_length(texts: dict[str, Text]) -> dict[int, list[Units]]:
    """The canonical reading of every word of hands 1 to 3, by its length in units (a word counted once per occurrence)."""
    out: dict[int, list[Units]] = {}
    for hand in HANDS:
        for line in texts[f"hand {hand}"].lines:
            for key in line:
                units = tuple(unit for position in key for unit in position[0])
                out.setdefault(len(units), []).append(units)
    return out


def book_word_items(items: list[tuple[Units, int]], book: dict[int, list[Units]], rng: random.Random) -> list[tuple[Units, int]]:
    """Every item replaced by a random word of the book of the same length in units; a length the book lacks keeps the item."""
    return [(rng.choice(book[len(units)]) if len(units) in book else units, ring) for units, ring in items]


def cover_text(text: Text, inventory: Inventory) -> Coverage:
    units = 0
    covered = 0
    words = 0
    whole = 0
    pieces_in_whole = 0
    single_only = 0
    longest_sum = 0
    uncovered: Counter = Counter()
    cache: dict[Key, tuple[int, list[Units], Units]] = {}
    for line in text.lines:
        for key in line:
            if key not in cache:
                cache[key] = cover_word(key, inventory.pieces, inventory.longest)
            left, pieces, reading = cache[key]
            units += len(reading)
            covered += len(reading) - left
            words += 1
            if left == 0:
                whole += 1
                pieces_in_whole += len(pieces)
                longest_sum += max(len(p) for p in pieces)
                if all(len(p) == 1 for p in pieces):
                    single_only += 1
            else:
                uncovered.update(unit for unit in reading if (unit,) not in inventory.pieces)
    return Coverage(units, covered / units if units else 0.0, whole / words if words else 0.0, pieces_in_whole / whole if whole else 0.0,
                    single_only / whole if whole else 0.0, longest_sum / whole if whole else 0.0, uncovered)


def cover_word(key: Key, pieces: set[Units], longest: int) -> tuple[int, list[Units], Units]:
    """
    The reading of the word that leaves the fewest units uncovered, then uses the fewest pieces.

    Returns:
        Uncovered units, the pieces used (in order), the reading taken.
    """
    best = None
    for combination in itertools.islice(itertools.product(*key), MOST_READINGS):
        reading = tuple(unit for part in combination for unit in part)
        left, used = cut(reading, pieces, longest)
        candidate = (left, len(used), used, reading)
        if best is None or candidate[:2] < best[:2]:
            best = candidate
    return best[0], best[2], best[3]


def cut(reading: Units, pieces: set[Units], longest: int) -> tuple[int, list[Units]]:
    """Dynamic programme over the word: minimise uncovered units, then the number of pieces; an uncovered unit is skipped alone."""
    n = len(reading)
    cost: list[tuple[int, int]] = [(0, 0)] * (n + 1)
    choice: list[int | None] = [None] * (n + 1)
    for i in range(n - 1, -1, -1):
        skipped = cost[i + 1]
        best = (skipped[0] + 1, skipped[1])
        pick = None
        for j in range(i + 1, min(n, i + longest) + 1):
            if reading[i:j] in pieces:
                after = cost[j]
                candidate = (after[0], after[1] + 1)
                if candidate < best:
                    best = candidate
                    pick = j
        cost[i] = best
        choice[i] = pick
    used = []
    i = 0
    while i < n:
        j = choice[i]
        if j is None:
            i += 1
            continue
        used.append(reading[i:j])
        i = j
    return cost[0][0], used


def z(real: float, mean: float, sd: float) -> str:
    """The distance of the real value from the null in standard deviations, as text."""
    if sd == 0:
        return "z n/a, null sd 0"
    return f"z {(real - mean) / sd:+.1f}"


def mean_sd(values: list[float]) -> tuple[float, float]:
    mean = sum(values) / len(values)
    sd = (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5
    return mean, sd


def show(unit: str) -> str:
    if len(unit) == 1 and ord(unit) >= canon.PRIVATE_USE:
        return f"({ord(unit) - canon.PRIVATE_USE})"
    return unit


@dataclass
class Text:
    name: str
    lines: list[list[Key]]


@dataclass
class Inventory:
    name: str
    pieces: set[Units]

    @property
    def longest(self) -> int:
        return max(len(p) for p in self.pieces)


@dataclass
class Coverage:
    units: int
    units_share: float
    words_share: float
    pieces_per_word: float
    single_only_share: float
    mean_longest: float
    uncovered: Counter


if __name__ == "__main__":
    main()
