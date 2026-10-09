"""
Are the words of the wheel of f57v that stand nowhere else built as the words of the book that stand nowhere else?

Question   The finder's first claim rests on the mean chance of a glyph after the glyph before it over all 65
           written words of the wheel. 41 of them stand elsewhere in the book: they are built as words of the
           book because they are words of the book. Only the 24 that stand nowhere else can say how the
           wheel builds a word, and rare words must be set against rare words, not against running text.
Measure    pairs: the mean log2 chance of a glyph after the glyph before it inside a word (the start and the
           end of the word counted as glyphs) under the pairs of the whole book as written, every word of the
           book read without its own page (her measure and her GlyphPairs; the wheel is no page of the
           book). pattern: the share of words that are one word of the pattern (unglued.fits).
Sets       The N words of a part of the wheel that stand nowhere else (wheel 24, ring 1 11, ring 3 6, centre
           7). Of the book: N rows of a class whose written word stands nowhere outside its page, following
           one another in the class (up to SETS sets a class).
No words   The same sets with the glyphs shuffled inside every word; and N foreign words that stand nowhere
           in the book (her foreign_words: every letter written by the glyph of the same rank of frequency).
Known      Sets of a class with K of the N words shuffled: how often the measure falls under the lowest LOW of
answer     the sets with nothing shuffled (seen), and how often it still reaches the measure of the wheel.
Null       The sets of the book themselves; the part of the wheel is "no words of the book" when it lies under
           the lowest LOW of the sets of EVERY class (her alarm) and, stricter, of a class.
One word   Every word of the wheel that stands nowhere else: its own mean bits and the share of the words of
           the book of the same number of glyphs that stand nowhere else and lie at or under it. A word is
           odd when that share is under LOW; the number of odd words of the wheel against the number in sets
           of the book.
Merged     Nothing.
Prediction In the notes (oponent/poznamky.txt, O6), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o2_only_here.py > <this folder>/o2_only_here_run.txt
"""

from __future__ import annotations

import opp
import unglued
import numpy as np
import wheel_kind as wk
import b_not_words as nw

SEED = 9102102
SETS = 300
LOW = 0.025
CLASSES = ("P1", "P2", "P3", "L1", "L4", "C4", "R4")
PLANTED = (0.1, 0.25, 0.5)
PARTS = ("wheel", "rings", "ring 1", "ring 3", "centre")


def main() -> None:
    rng = np.random.default_rng(SEED)
    shelf = wk.Shelf("written")
    found, pairs = shelf.book, shelf.pairs
    rarity = opp.rarity_of_rows(found)
    models = Models(pairs)
    once = {name: np.array([at for at in shelf.streams[name].rows if rarity[at] == 0]) for name in CLASSES}
    scored = {int(at): models.of_row(int(at), int(found.page_of[at])) for rows in once.values() for at in rows}
    print("rows of a class whose written word stands nowhere outside its page: " + ", ".join(f"{name} {len(rows)} of {len(shelf.streams[name].rows)}" for name, rows in once.items()))

    lengths: dict[int, list[float]] = {}
    for at, (bits, count) in scored.items():
        lengths.setdefault(count - 1, []).append(bits / count)
    floors = {length: float(np.percentile(values, 100 * LOW)) for length, values in lengths.items()}

    foreign = [word for words in nw.foreign_words(found).values() for word in words if found.total[word] == 0]
    parts = opp.parts_of_wheel()
    for part in PARTS:
        words = [word for run in parts[part] for word in run if found.elsewhere(word, None) == 0]
        size = len(words)
        mine = [models.of_word(word, None) for word in words]
        wheel = sum(bits for bits, _ in mine) / sum(count for _, count in mine)
        fits = np.mean([unglued.fits(wk.merged(word)) for word in words])
        print(f"\n--- the {part}: {size} written words that stand nowhere else: " + " ".join("".join(word) for word in words) + " ---")
        print(f"  the {part}: pairs {wheel:.3f}, in the pattern {fits:.3f}")
        alarm = []
        for name, rows in once.items():
            starts = range(0, len(rows) - size + 1) if len(rows) - size + 1 <= SETS else rng.choice(len(rows) - size + 1, SETS, replace=False)
            sets = [rows[start : start + size] for start in starts]
            if not sets:
                print(f"  {name}: fewer such rows than {size}")
                continue

            true = np.array([set_bits([scored[int(at)] for at in mine]) for mine in sets])
            in_pattern = np.array([np.mean([unglued.fits(wk.merged(found.units[at][0])) for at in mine]) for mine in sets])
            mixed = np.array([set_bits([models.of_word(wk.shuffled(found.units[at][0], rng), int(found.page_of[at])) for at in mine]) for mine in sets])
            floor = float(np.percentile(true, 100 * LOW))
            alarm.append(floor)
            print(f"  {name}: {len(sets)} sets ({len(rows) // size} that do not overlap); pairs {ranged(true)}; in the pattern {ranged(in_pattern)}; shuffled, pairs {ranged(mixed)}")
            print(f"      sets at or under the {part}: pairs {np.mean(true <= wheel):.1%}, in the pattern {np.mean(in_pattern <= fits):.1%}; shuffled sets that reach the {part}: {np.mean(mixed >= wheel):.1%}")
            for share in PLANTED:
                planted = max(1, round(share * size))
                reached, seen = [], []
                for chosen in sets:
                    taken = set(rng.choice(size, planted, replace=False).tolist())
                    value = set_bits([models.of_word(wk.shuffled(found.units[at][0], rng), int(found.page_of[at])) if k in taken else scored[int(at)] for k, at in enumerate(chosen)])
                    reached.append(value >= wheel)
                    seen.append(value < floor)
                print(f"      known answer, {planted} of {size} words shuffled: seen (under the lowest {LOW:.1%} of the true sets) {np.mean(seen):.0%}; still reach the {part} {np.mean(reached):.1%}")

        strange = np.array([set_bits([models.of_word(foreign[at], None) for at in rng.choice(len(foreign), size, replace=False)]) for _ in range(SETS)])
        print(f"  foreign words that stand nowhere in the book ({len(foreign)}): pairs {ranged(strange)}; sets that reach the {part}: {np.mean(strange >= wheel):.1%}")
        print(f"  the {part} called no words of the book (under the lowest {LOW:.1%} of the sets of every class, {min(alarm):.3f}): {'YES' if wheel < min(alarm) else 'no'}; under the lowest {LOW:.1%} of the sets of: " + (" ".join(name for name, floor in zip(once, alarm) if wheel < floor) or "no class"))

        print("  one word at a time: mean bits a pair; the share of the words of the book of as many glyphs that stand nowhere else and lie at or under it")
        odd = 0
        for word, (bits, count) in zip(words, mine):
            same = lengths.get(len(word), [])
            under = float(np.mean(np.array(same) <= bits / count)) if same else float("nan")
            odd += under < LOW
            print(f"    {''.join(word):<12}{bits / count:>8.3f}{under:>8.1%}  of {len(same)}{'  ODD' if under < LOW else ''}")
        print(f"  odd words of the {part} (under the lowest {LOW:.1%} of the words of the book of their length): {odd} of {size}")
        for name, rows in once.items():
            if len(rows) < size:
                continue

            counts = [sum(scored[int(at)][0] / scored[int(at)][1] < floors[scored[int(at)][1] - 1] for at in rng.choice(rows, size, replace=False)) for _ in range(SETS)]
            print(f"      sets of {size} such words of {name} drawn at random: odd words median {np.median(counts):.0f}, 97.5% {np.percentile(counts, 97.5):.0f}; sets with {odd} or more {np.mean(np.array(counts) >= odd):.1%}")


def set_bits(found: list[tuple[float, int]]) -> float:
    return sum(bits for bits, _ in found) / sum(count for _, count in found)


def ranged(values: np.ndarray) -> str:
    return f"{np.median(values):.3f} ({np.percentile(values, 100 * LOW):.3f} to {np.percentile(values, 100 * (1 - LOW)):.3f})"


class Models:
    """
    The log2 chances of the pairs of glyphs of the book with one page left out, kept by page.
    """

    def __init__(self, pairs: wk.GlyphPairs) -> None:
        self.pairs = pairs
        self.kept: dict[int | None, np.ndarray] = {}

    def without(self, page: int | None) -> np.ndarray:
        if page not in self.kept:
            pages = set() if page is None else {page}
            self.kept[page] = np.log2(self.pairs.shares(self.pairs.of_book_without(pages), None))
        return self.kept[page]

    def of_row(self, at: int, page: int) -> tuple[float, int]:
        """
        The summed log2 chance of the pairs of a row and their number.
        """
        mine = self.pairs.of_row[at]
        return float(self.without(page)[mine].sum()), len(mine)

    def of_word(self, word: wk.Word, page: int | None) -> tuple[float, int]:
        mine = self.pairs.pairs([word])
        return float(self.without(page)[mine].sum()), len(mine)


if __name__ == "__main__":
    main()
