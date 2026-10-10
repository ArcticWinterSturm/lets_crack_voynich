"""
Controls for the proposal 'A rest is a pair of places': the same procedure on texts that cannot carry it.

Procedure of the proposal (lep.py): the start off, the rest read as units; a table of heads and tails made from
19 rests; 56 further rests read with it (the proposal: 39 of 56). Then the 17 commonest heads and the 17
commonest tails of the whole text, and the 56 rests read with those (the proposal: 44 of 56).

Texts  inside   K0 order      the words of every part in shuffled order: nothing in the procedure looks at a
                              neighbour, so the counts cannot change (run once to show it)
                K1 signs      the signs of every rest in shuffled order: the build head, run, tail is gone, the
                              signs and the lengths stay; the table is made anew from the shuffled built part
                K2 drawn      every rest replaced by signs drawn by their share in the rests of the book
                K3 base rate  the manuscript itself: 19 rests in a row anywhere in the text of a hand as the
                              built part and the 56 rests after them as the unseen part; the table of the
                              proposal on 56 rests in a row anywhere; tables from anywhere on the proposal's 56
       period   K4 language   every text of data/period with at least FLOOR words, its first SIZE words written
                              in the signs of the manuscript, letter for sign by rank of frequency (the 23
                              commonest letters for the 23 signs of the pattern; words with other letters are
                              left out, and a text with fewer than LEFT_FLOOR words left is not measured), in
                              lines of LINE words, with a start put before every word by the seam table of the
                              manuscript (end of the word before, first sign of the word) and taken off again by
                              word_parts. Only the start depends on the word before. Then the same procedure:
                              WINDOWS windows of 19 + 56 words in a row; the 17 commonest heads and tails.
Counted  rests read whole of 56; for a whole text the share of rests read whole, given as so many of 56.
Lists    of 17, made eight ways, because the reader's own choice among them is one of the free choices:
         from rests of one unit (the reader) or from all units; the head without its run (what gives the
         reader's 44) or with it (what the title says); free forms not merged (the reader's lists) or merged
         (the proposal's table).
Merged   for the table made from 19 rests the free forms are merged, as in the proposal.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> inside > control_inside_run.txt
                PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> period     (again until all texts are done; rows go to control_period_rows.jsonl)
                PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> summary > control_period_run.txt
"""

from __future__ import annotations

import re
import sys
import lep
import json
import time
import bisect
import corpus
import random
import metrics
import functools
import word_parts
import statistics
import unicodedata
from pathlib import Path
from collections import Counter

SEED = 20261010
SHUFFLES = 2000
WINDOWS = 200
BUILT_SIZE = 19
UNSEEN_SIZE = 56
DISC = 17
SIZE = 20000
FLOOR = 5000
LEFT_FLOOR = 1000
LINE = 10
READ_CHARS = 600000
CELL_FLOOR = 5
BUDGET = 240
ROWS = Path(__file__).parent / "control_period_rows.jsonl"
READER = "one unit"
BOOK_RATE = 37.9

Word = tuple[str, ...]
Lists = tuple[set, set, bool, bool]


def main() -> None:
    if "inside" in sys.argv[1:]:
        inside()
    if "period" in sys.argv[1:]:
        period()
    if "summary" in sys.argv[1:]:
        summary()


def inside() -> None:
    rng = random.Random(SEED)
    built, unseen, book = manuscript()

    print("########## the manuscript, the parts of the proposal")
    heads, tails = table_from([lep.merged(rest) for rest in built])
    print(f"   table from the built part ({len(heads)} heads, {len(tails)} tails): unseen rests read whole {whole([lep.merged(rest) for rest in unseen], heads, tails)} of {len(unseen)}")
    for name, lists in lists_of(book).items():
        print(f"   lists of 17 of the book, {name:34} unseen rests read whole {whole_with(unseen, lists):2} of {len(unseen)}; whole book {whole_with(book, lists) / len(book):.1%} = {UNSEEN_SIZE * whole_with(book, lists) / len(book):.1f} of {UNSEEN_SIZE}")
    print(f"   rests of one unit: built {one_unit(built)} of {len(built)}, unseen {one_unit(unseen)} of {len(unseen)}, book {one_unit(book) / len(book):.1%}; units to a rest: unseen {units_to_a_rest(unseen):.2f}, book {units_to_a_rest(book):.2f}")

    print("\n########## K0 order: the words of every part in shuffled order")
    parts = {name: [lep.rest_of(word) for word in words] for name, words in lep.parts().items()}
    mixed = {name: rng.sample(rests, len(rests)) for name, rests in parts.items()}
    heads, tails = table_from([lep.merged(rest) for name in lep.BUILT for rest in mixed[name]])
    mixed_unseen = [rest for name in lep.UNSEEN for rest in mixed[name]]
    print(f"   table from the built part: unseen rests read whole {whole([lep.merged(rest) for rest in mixed_unseen], heads, tails)} of {len(mixed_unseen)}; lists of 17 of the book ({READER}): {whole_with(mixed_unseen, lists_of(book)[READER])} of {len(mixed_unseen)}")

    for title, remade in (("K1 signs: the signs of every rest in shuffled order", lambda rest: tuple(rng.sample(rest, len(rest)))), ("K2 drawn: every rest replaced by signs drawn by their share in the rests of the book", drawer(book, rng))):
        print(f"\n########## {title}")
        with_table, sizes = [], []
        for _ in range(SHUFFLES):
            heads, tails = table_from([lep.merged(remade(rest)) for rest in built])
            with_table.append(whole([lep.merged(remade(rest)) for rest in unseen], heads, tails))
            sizes.append(len(heads) + len(tails))
        print(f"   table made anew from the remade built part ({statistics.mean(sizes):.1f} entries on average), {SHUFFLES} times: unseen rests read whole {told(with_table)}; at least 39 in {sum(value >= 39 for value in with_table) / SHUFFLES:.1%}")
        remade_book = [remade(rest) for rest in book]
        real = {name: whole_with(unseen, lists) for name, lists in lists_of(book).items()}
        for name, lists in lists_of(remade_book).items():
            counts = [whole_with([remade(rest) for rest in unseen], lists) for _ in range(SHUFFLES)]
            print(f"   lists of 17 of the remade book, {name:34} unseen rests read whole {told(counts)}; at least the manuscript's {real[name]} in {sum(value >= real[name] for value in counts) / SHUFFLES:.1%}; whole remade book {whole_with(remade_book, lists) / len(remade_book):.1%}")
        print(f"   rests of one unit in the remade book {one_unit(remade_book) / len(remade_book):.1%}; units to a rest {units_to_a_rest(remade_book):.2f}")

    print("\n########## K3 base rate: the manuscript itself, form 'clean'")
    proposal_heads, proposal_tails = table_from([lep.merged(rest) for rest in built])
    unseen_merged = [lep.merged(rest) for rest in unseen]
    for hands in ("1", "2", "3", "123"):
        text = [lep.merged(lep.rest_of(word)) for _, word in lep.book_words(hands)]
        own, proposal_table, other_table = [], [], []
        for _ in range(SHUFFLES):
            place = rng.randrange(len(text) - BUILT_SIZE - UNSEEN_SIZE)
            heads, tails = table_from(text[place : place + BUILT_SIZE])
            window = text[place + BUILT_SIZE : place + BUILT_SIZE + UNSEEN_SIZE]
            own.append(whole(window, heads, tails))
            proposal_table.append(whole(window, proposal_heads, proposal_tails))
            other_table.append(whole(unseen_merged, heads, tails))
        print(f"   hands {hands:3} ({len(text)} rests), {SHUFFLES} windows")
        print(f"      table from 19 rests in a row, the 56 rests after them read whole: {told(own)}; at least 39 in {sum(value >= 39 for value in own) / SHUFFLES:.1%}")
        print(f"      the table of the proposal on 56 rests in a row anywhere:           {told(proposal_table)}; at least 39 in {sum(value >= 39 for value in proposal_table) / SHUFFLES:.1%}")
        print(f"      a table from 19 rests in a row anywhere on the proposal's 56:      {told(other_table)}; at least 39 in {sum(value >= 39 for value in other_table) / SHUFFLES:.1%}")


def period() -> None:
    """
    Measure the texts not measured yet and add them to ROWS; stops before BUDGET seconds, run again to go on.
    """
    began = time.monotonic()
    done = {json.loads(line)["text"] for line in ROWS.read_text().splitlines()} if ROWS.exists() else set()
    _, _, book = manuscript()
    ranked = [glyph for glyph, _ in Counter(glyph for rest in book for glyph in rest if in_pattern(glyph)).most_common()]
    glue = Glue()
    paths = sorted(Path("period").glob("*.txt"))
    with ROWS.open("a") as rows:
        for path in paths:
            if path.stem in done:
                continue

            if time.monotonic() - began > BUDGET:
                print(f"stopped at the budget: {len(done)} of {len(paths)} texts done, run again")
                return

            rng = random.Random(f"{SEED}:{path.stem}")
            words = first_words(path)
            row = {"text": path.stem, "words": len(words)}
            written = written_in_signs(words, ranked, glue, rng) if len(words) >= FLOOR else []
            if len(written) >= LEFT_FLOOR:
                row.update(measured(written, rng))
            rows.write(json.dumps(row) + "\n")
            rows.flush()
            done.add(path.stem)
            unit_cache.cache_clear()
    print(f"all {len(paths)} texts done; signs of the rests of the book by share ({len(ranked)}): {' '.join(ranked)}")


def summary() -> None:
    found = [json.loads(line) for line in ROWS.read_text().splitlines()]
    rows = [(row["text"], row) for row in found if "table" in row]
    _, unseen, book = manuscript()
    reference = {name: (whole_with(unseen, lists), UNSEEN_SIZE * whole_with(book, lists) / len(book)) for name, lists in lists_of(book).items()}
    print(f"{len(found)} texts read, {len(rows)} with at least {FLOOR} words in their first {READ_CHARS} characters and at least {LEFT_FLOOR} of them left")

    print(f"\n########## {len(rows)} texts: lowest, tenth, median, nine tenths, highest")
    print(f"   {'table from 19 words, the 56 after them read whole':52} " + ranked_row([row["table"] for _, row in rows]) + f" | proposal 39; anywhere in the book {BOOK_RATE} (control_inside_run.txt, K3); texts at least 39: {sum(row['table'] >= 39 for _, row in rows)}, at least {BOOK_RATE}: {sum(row['table'] >= BOOK_RATE for _, row in rows)}")
    for name, (on_unseen, on_book) in reference.items():
        values = [row["lists"][name] for _, row in rows]
        print(f"   {'lists of 17, ' + name:52} " + ranked_row(values) + f" | manuscript: unseen parts {on_unseen}, whole book {on_book:.1f}; texts at least {on_unseen}: {sum(value >= on_unseen for value in values)}, at least {on_book:.1f}: {sum(value >= on_book for value in values)}")
    for key, label in (("single", "share of rests of one unit (manuscript 0.75)"), ("units", "units to a rest (manuscript 1.28)"), ("front", "heads with run above 1 % (manuscript 16)"), ("tail", "tails above 1 % (manuscript 15)"), ("front_bits", "bits of head with run (manuscript 4.13)"), ("tail_bits", "bits of tail (manuscript 3.98)")):
        print(f"   {label:52} " + ranked_row([row[key] for _, row in rows]))
    print(f"   texts with at least 14 heads with run and at least 14 tails above 1 %: {sum(row['front'] >= 14 and row['tail'] >= 14 for _, row in rows)}; with at least 12 and 12: {sum(row['front'] >= 12 and row['tail'] >= 12 for _, row in rows)}")

    groups = Counter(name.split("_")[0] for name, _ in rows)
    print("\n   by group (mean over its texts): table from 19; lists of 17 the reader's way; from all units; from all units merged; share of one unit; settings above 1 %")
    for group, size in sorted(groups.items(), key=lambda item: -item[1]):
        some = [row for name, row in rows if name.split("_")[0] == group]
        print(f"   {group:16} {size:3} texts: table {statistics.mean(row['table'] for row in some):4.1f}  one unit {statistics.mean(row['lists'][READER] for row in some):4.1f}  all units {statistics.mean(row['lists']['all units'] for row in some):4.1f}  all units, merged {statistics.mean(row['lists']['all units, merged'] for row in some):4.1f}  of one unit {statistics.mean(row['single'] for row in some):5.1%}  head+run {statistics.mean(row['front'] for row in some):4.1f}  tail {statistics.mean(row['tail'] for row in some):4.1f}")

    print(f"\n{'text':58} {'words':>6} {'left':>5} | {'table 19':>8} {'17 one':>7} {'17 all':>7} {'merged':>7} | {'one unit':>8} {'units':>5} | head+run >1% bits | tail >1% bits")
    for name, row in rows:
        print(f"{name[:58]:58} {row['words']:6} {row['rests']:5} | {row['table']:8.1f} {row['lists'][READER]:7.1f} {row['lists']['all units']:7.1f} {row['lists']['all units, merged']:7.1f} | {row['single']:8.1%} {row['units']:5.2f} | {row['front']:12} {row['front_bits']:4.2f} | {row['tail']:8} {row['tail_bits']:4.2f}")


def manuscript() -> tuple[list[Word], list[Word], list[Word]]:
    """
    The rests of the built part, of the unseen parts and of the book (form 'clean', hands 1, 2 and 3).
    """
    parts = {name: [lep.rest_of(word) for word in words] for name, words in lep.parts().items()}
    built = [rest for name in lep.BUILT for rest in parts[name]]
    unseen = [rest for name in lep.UNSEEN for rest in parts[name]]
    return built, unseen, [lep.rest_of(word) for _, word in lep.book_words("123")]


def measured(written: list[Word], rng: random.Random) -> dict:
    """
    The procedure of the proposal on one text written in the signs of the manuscript.
    """
    rests = [lep.rest_of(word) for word in written]
    plain = [lep.merged(rest) for rest in rests]
    counts = []
    for _ in range(WINDOWS):
        place = rng.randrange(len(plain) - BUILT_SIZE - UNSEEN_SIZE)
        heads, tails = table_from(plain[place : place + BUILT_SIZE])
        counts.append(whole(plain[place + BUILT_SIZE : place + BUILT_SIZE + UNSEEN_SIZE], heads, tails))
    cut = [unit_cache(rest) for rest in rests]
    one = [found[0] for found in cut if len(found) == 1 and found[0][0] != "?"]
    fronts, tails = Counter((head, run) for head, run, _ in one), Counter(tail for _, _, tail in one)
    return {
        "rests": len(rests),
        "table": statistics.mean(counts),
        "lists": {name: UNSEEN_SIZE * whole_with(rests, lists) / len(rests) for name, lists in lists_of(rests).items()},
        "single": len(one) / len(rests),
        "units": sum(len(found) for found in cut) / len(rests),
        "front": lep.above(fronts, 0.01) if one else 0,
        "tail": lep.above(tails, 0.01) if one else 0,
        "front_bits": lep.entropy(fronts) if one else 0.0,
        "tail_bits": lep.entropy(tails) if one else 0.0,
    }


def written_in_signs(words: list[str], ranked: list[str], glue: Glue, rng: random.Random) -> list[Word]:
    """
    The words letter for sign by rank of frequency, each with a start set by the word before it in its line.
    """
    letters = [letter for letter, _ in Counter(letter for word in words for letter in word).most_common(len(ranked))]
    sign_of = dict(zip(letters, ranked))
    out, before = [], None
    for word in words:
        if any(letter not in sign_of for letter in word):
            continue

        rest = tuple(sign_of[letter] for letter in word)
        if len(out) % LINE == 0:
            before = None
        start = glue.start(before, rest, rng)
        out.append(lep.glyphs(start) + rest)
        before = out[-1]
    return out


def first_words(path: Path) -> list[str]:
    with path.open() as source:
        text = unicodedata.normalize("NFD", source.read(READ_CHARS).lower())
    text = "".join(char for char in text if not unicodedata.combining(char))
    return re.findall(r"[^\W\d_]+", text)[:SIZE]


def in_pattern(glyph: str) -> bool:
    return glyph in lep.BENCH or glyph in lep.TALL or glyph in lep.CLOSING or glyph in ("e", "a", "o", "d", "y", "i", "ii", "iii")


def drawer(book: list[Word], rng: random.Random):
    seen = Counter(glyph for rest in book for glyph in rest)
    signs, weights = list(seen), list(seen.values())
    return lambda rest: tuple(rng.choices(signs, weights, k=len(rest)))


def table_from(rests: list[Word]) -> tuple[dict[str, int], dict[str, int]]:
    heads, tails = {}, {}
    for rest in rests:
        for head, _, tail in unit_cache(rest):
            heads.setdefault(head, len(heads))
            tails.setdefault(tail, len(tails))
    return heads, tails


def lists_of(rests: list[Word]) -> dict[str, Lists]:
    """
    The 17 commonest heads and tails of a text, made eight ways; each with whether it is merged and whether
    its heads carry their run of e.
    """
    counted = Counter(rests)
    out = {}
    for merge in (False, True):
        heads = {(source, with_run): Counter() for source in ("one unit", "all units") for with_run in (False, True)}
        tails = {"one unit": Counter(), "all units": Counter()}
        for rest, times in counted.items():
            found = unit_cache(lep.merged(rest) if merge else rest)
            sources = ("one unit", "all units") if len(found) == 1 else ("all units",)
            for head, run, tail in found:
                if head == "?":
                    continue

                for source in sources:
                    heads[source, False][head] += times
                    heads[source, True][head, run] += times
                    tails[source][tail] += times
        for with_run in (False, True):
            for source in ("one unit", "all units"):
                name = source + (", run with head" if with_run else "") + (", merged" if merge else "")
                out[name] = (commonest(heads[source, with_run]), commonest(tails[source]), merge, with_run)
    return out


def commonest(seen: Counter) -> set:
    return {piece for piece, _ in seen.most_common(DISC)}


def whole(rests: list[Word], heads, tails) -> int:
    return sum(all(head in heads and tail in tails for head, _, tail in unit_cache(rest)) for rest in rests)


def whole_with(rests: list[Word], lists: Lists) -> int:
    heads, tails, merge, with_run = lists
    return sum(times for rest, times in Counter(rests).items() if all(((head, run) if with_run else head) in heads and tail in tails for head, run, tail in unit_cache(lep.merged(rest) if merge else rest)))


def one_unit(rests: list[Word]) -> int:
    return sum(len(unit_cache(rest)) == 1 for rest in rests)


def units_to_a_rest(rests: list[Word]) -> float:
    return sum(len(unit_cache(rest)) for rest in rests) / len(rests)


@functools.lru_cache(maxsize=None)
def unit_cache(rest: Word) -> tuple[lep.Unit, ...]:
    return tuple(lep.units(rest))


def told(values: list[int]) -> str:
    ranked = sorted(values)
    return f"mean {statistics.mean(values):.1f} (from {ranked[0]} to {ranked[-1]}, middle half {ranked[len(ranked) // 4]} to {ranked[3 * len(ranked) // 4]})"


def ranked_row(values: list[float]) -> str:
    ranked = sorted(values)
    return "  ".join(f"{ranked[min(len(ranked) - 1, int(share * len(ranked)))]:6.2f}" for share in (0, 0.1, 0.5, 0.9, 1))


class Glue:
    """
    The seam table of the manuscript as a rule for writing: which start a word gets after the end of the
    word before it and before its own first sign (bucket form, hands 1, 2 and 3, free forms merged).
    """

    def __init__(self) -> None:
        text = corpus.paragraphs(metrics.LAYERS["bucket"] + ("merged",), hands="123")
        self.cells: dict[tuple[str, str], Counter] = {}
        self.by_first: dict[str, Counter] = {}
        self.any = Counter()
        for paragraph in text:
            for line in paragraph:
                for place, word in enumerate(line):
                    if len(word) < 2:
                        continue

                    start, core, ending = word_parts.split(word)
                    first = (core + ending)[0]
                    self.by_first.setdefault(first, Counter())["".join(start)] += 1
                    self.any["".join(start)] += 1
                    if place and len(line[place - 1]) > 1:
                        self.cells.setdefault((line[place - 1][-1], first), Counter())["".join(start)] += 1
        self.drawn: dict = {}

    def start(self, before: Word | None, rest: Word, rng: random.Random) -> str:
        first = lep.merged(rest[:1])[0]
        key = (lep.merged(before[-1:])[0], first) if before else (None, first)
        if key not in self.drawn:
            cell = self.cells.get(key, Counter())
            if sum(cell.values()) < CELL_FLOOR:
                cell = self.by_first.get(first, Counter())
            if sum(cell.values()) < CELL_FLOOR:
                cell = self.any
            names = list(cell)
            edges, total = [], 0
            for name in names:
                total += cell[name]
                edges.append(total)
            self.drawn[key] = (names, edges, total)
        names, edges, total = self.drawn[key]
        return names[bisect.bisect_right(edges, rng.random() * total)]


if __name__ == "__main__":
    main()
