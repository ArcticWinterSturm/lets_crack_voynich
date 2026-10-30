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
Text       the five pages f66r, f49v, f58r, f85r1, f85r2 in RemoteFox's readings where he read them (--reading
           remotefox), and hands 1, 2, 3 of the paragraphs (stack noise), all in the canon's units alphabet with every
           reading of a word as an alternative; k and t apart, p and f apart, no rs hook.
Run from data/: PYTHONPATH=../scripts python ../scripts/analysis/kolo/wheel_coverage_bound.py > wheel_coverage_bound_run.txt
"""

from __future__ import annotations

import sys
import random
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import corpus  # noqa: E402
from box.sources import ring_table  # noqa: E402
import canon_alphabet as canon  # noqa: E402

SEED = 7
DRAWS = 20
MOST_READINGS = 24
SHOWN = 15
HANDS = ("1", "2", "3")
PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
STACK = ("noise",)
RINGS = (1, 2, 3, 4)

Units = tuple[str, ...]
Key = tuple[tuple[Units, ...], ...]


def main() -> None:
    rng = random.Random(SEED)
    corpus.reading_from_argv(["--reading", "remotefox"])
    print(__doc__.strip())
    print()

    items = wheel_items()
    texts = manuscript_texts()
    texts["hand 2, units shuffled in words"] = shuffled_in_words(texts["hand 2"], rng)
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
                for _ in range(DRAWS):
                    null_items = dealt_items(items, rng) if kind == "dealt" else book_word_items(items, book, rng)
                    nulls.append(cover_text(texts[name], substring_inventory(null_items, label, cap, RINGS)))
                pieces_mean, pieces_sd = mean_sd([n.pieces_per_word for n in nulls])
                longest_mean, longest_sd = mean_sd([n.mean_longest for n in nulls])
                print(f"   {label:<18} {name:<12} {kind:<11} pieces per word {real.pieces_per_word:5.2f} vs null {pieces_mean:5.2f} +- {pieces_sd:4.2f} ({z(real.pieces_per_word, pieces_mean, pieces_sd)});"
                      f" longest piece {real.mean_longest:5.2f} vs null {longest_mean:5.2f} +- {longest_sd:4.2f} ({z(real.mean_longest, longest_mean, longest_sd)})")

    print()
    print("=" * 110)
    print("D  check of the measure: hand 2 as written against hand 2 with the units of every word shuffled")
    for label in ("substrings, <= 2", "substrings, <= 3", "substrings, any", "whole items"):
        real = results[label, "hand 2"]
        shuffled = results[label, "hand 2, units shuffled in words"]
        print(f"   {label:<18} whole words {real.words_share:6.1%} vs shuffled {shuffled.words_share:6.1%};"
              f" pieces per word {real.pieces_per_word:5.2f} vs {shuffled.pieces_per_word:5.2f}; longest piece {real.mean_longest:5.2f} vs {shuffled.mean_longest:5.2f}")

    print()
    print("=" * 110)
    print("E  the wheel's own text (rings 1 and 3 as words) under whole items: must be 100 %")
    own = Text("wheel", [wheel_words()])
    coverage = cover_text(own, inventories[3])
    print(f"   units {coverage.units_share:.1%}, whole words {coverage.words_share:.1%}")


def wheel_items() -> list[tuple[Units, int]]:
    """Every item of the four rings in the canon's units with its ring, in RemoteFox's reading of the wheel."""
    rings = ring_table.load_rings()
    return [(canonical(text), ring) for ring in RINGS for text, _, _ in rings[ring]]


def wheel_words() -> list[Key]:
    """The items of rings 1 and 3 as words with every reading, for the check that whole items cover the wheel's own text."""
    rings = ring_table.load_rings()
    return [word_key(text) for ring in (1, 3) for text, _, _ in rings[ring]]


def canonical(written: str) -> Units:
    return tuple(unit for position in canon.unit_readings(written) for unit in position[0])


def word_key(written: str) -> Key:
    return tuple(canon.unit_readings(written))


def manuscript_texts() -> dict[str, Text]:
    out = {}
    pages = frozenset(PAGES)
    lines = []
    for paragraph in corpus.paragraph_tokens(pages=pages):
        for line in paragraph:
            words = [word_key("".join(w)) for token in line for w in corpus.words_of(token, STACK)]
            if words:
                lines.append(words)
    out["five pages"] = Text("five pages", lines)
    for hand in HANDS:
        out[f"hand {hand}"] = Text(f"hand {hand}", [[word_key("".join(w)) for w in line] for paragraph in corpus.paragraphs(STACK, hands=hand) for line in paragraph])
    return out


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
