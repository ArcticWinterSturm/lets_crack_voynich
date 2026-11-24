"""
The reader's side of the wheel (S16; RemoteFox 24 Nov 2026: "pri desifrovani ctenar musi provadet reverzni operaci a
_musi_ byt jasny co ma na kole kam vybrat / namapovat / udelat"; "vstupni pismeno musi vstoupit bud na 2 nebo 4 ...
vstupni abeceda, co je vymazana z textu knihy a nikdy se nebere"). A reader holds a written word, finds its pieces on
rings 1, 3 and 4 and reads along the ray which sign of the row (ring 2) lies under each place: that sign is the letter
in the input alphabet, which is why the text never writes it. Question: does every piece have one reading on the row,
and where it has not, what would one datum per line (the setting) have to say?

Pieces    box.wheel.envelope over rings 1, 3, 4 (the row left out), mode `wheel` (sh, ch one letter each; a bench
          gallows is off the wheel), every contiguous run of an item a piece.
Readers   mid   any piece, the sign of the row under the middle of the piece's arc;
          head  a piece from the start of its item (or the whole item), the sign under its last sign;
          tail  a piece to the end of its item (or the whole item), the sign under its first sign.
          Each is the inverse of one writer (whole item by its middle; box.wheel.dialing HEAD and TAIL). The sign
          under an anchor is the place of the row whose middle is nearest (as dialing.sign_under). The wheel as
          drawn: rings 3 and 4 not turned (an axis, not his).
Words     read in their fewest pieces under the reader (`--all` every decomposition). The letter of a piece is the
          sign of the row (place mod 17: every item of one sign carries one letter, canon point 5); the reading of a
          word is the set of sequences of signs over its decompositions and variants.
Settings  one datum per line narrowing the locations: quarter of the anchor, half (quarters 1-2, the f half, or 3-4,
          the p half), ring, ring and quarter. A value is admissible for a line when every word the reader reads
          without it is still read; bits a line lacks = sum over its words of log2 of their number of sequences.
Column    the best admissible values of a line against the sign of the column beside it, by order and by height
          (box.sources.f66r.column): do lines with one sign share a best value more often than with the signs
          dealt among the lines at random?
Null      the wheel dealt `matched` (box.wheel.dealt_items.dealt_rings, matched=True: every item among the places of
          its ring with as many signs, the items with a mark stay): the pieces and their numbers of locations stay,
          what lies under them moves.
Control   planted text by the inverse writer: Latin folded to 17 letters (box.plaintext.latin17), letter = sign of the
          row by index, the item of the ring over that sign of the row in a quarter cut head / tail / whole, the ring
          and quarter fixed per line (`line`), drawn per letter (`letter`) or the quarter set by the column sign
          (`column`), word lengths in pieces those of his f66r words. The reader must read it back.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py control > ../workbench/b0/2026-11-24_ctenar/control_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py table > ../workbench/b0/2026-11-24_ctenar/table_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py settings > ../workbench/b0/2026-11-24_ctenar/settings_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py read > ../workbench/b0/2026-11-24_ctenar/read_run.txt
"""

from __future__ import annotations

import math
import random
import argparse
import itertools
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict
from collections.abc import Callable
from collections.abc import Iterator

import numpy as np

from box.wheel import cut
from box.sources import f66r
from box.wheel import thread
from box.wheel import dialing
from box.wheel import envelope
from box.plaintext import latin17
from box.wheel import dealt_items
from box.sources import manuscript

READER_RINGS = (1, 3, 4)
MODE = envelope.MODE
READERS = ("mid", "head", "tail")
ROW = thread.ROW_NAMES
SPECIAL = frozenset({4, 5, 9, 12, 13, 16})
SETTINGS = ("quarter", "half", "ring", "ring_quarter")
PAGES = ("f66r", "f49v", "f58r", "f85r1")
CAP = 100_000
NULL_SEEDS = 100
PERMUTATIONS = 10_000
SHOWN_LINES = (5, 6, 7, 1, 2, 3, 4)
ORDER_COLUMN = (
    "y", "o", "s", "sh", "y", "d", "o", "f", "169", "x", "air", "d", "sh", "y", "f", "f",
    "y", "d", "s", "f", "e", "172", "x", "t", "195", "l", "r", "t", "o", "x", "p", "d",
)  # fmt: skip
WRITERS = {"mid": "whole", "head": dialing.HEAD, "tail": dialing.TAIL}
PLANT_MODES = ("line", "letter", "column", "clean")
OUT = Path(__file__).resolve().parents[3] / "data" / "results" / "2026-11-24_reader_table"

Allowed = Callable[["Spot"], bool] | None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("table", "settings", "read", "control"))
    parser.add_argument("--all", action="store_true", help="every decomposition, not the fewest pieces")
    parser.add_argument("--seeds", type=int, default=NULL_SEEDS)
    args = parser.parse_args()

    fewest = not args.all
    print(
        f"# reader_table {args.what}; pieces of rings {READER_RINGS}, mode {MODE}, {'fewest pieces' if fewest else 'every decomposition'}"
    )
    if args.what == "table":
        show_table(fewest, args.seeds)
    elif args.what == "settings":
        show_settings(fewest)
    elif args.what == "read":
        show_reading(fewest, args.seeds)
    else:
        show_control(fewest)


def show_table(fewest: bool, seeds: int) -> None:
    """A: per word every decomposition, per piece its locations and the places of the row under them (TSV), summaries."""
    drawn = Wheel()
    text = page_text("f66r")
    with (OUT / "f66r_reader_table.tsv").open("w", encoding="utf-8") as table:
        table.write("reader\tline\tword\twritten\tdecomposition\tpiece\tlocations\tplaces\tsigns\n")
        for reader in READERS:
            for number, line in enumerate(text, 1):
                for k, (written, variants) in enumerate(line):
                    found = read_word(written, variants, drawn, reader, None, fewest)
                    for decomposition in found.decompositions:
                        shown = "+".join(envelope.render(letters) for letters, _ in decomposition)
                        for letters, spots in decomposition:
                            places = ",".join(f"r{s.ring}:{s.item}@{s.name}" for s in spots)
                            signs = ",".join(ROW[sign] for sign in sorted({s.sign for s in spots}))
                            table.write(
                                f"{reader}\t{number}\t{k}\t{written}\t{shown}\t{envelope.render(letters)}\t{len(spots)}\t{places}\t{signs}\n"
                            )

    for reader in READERS:
        print(f"\n## reader {reader}")
        found = read_text(text, drawn, reader, None, fewest)
        summary = piece_summary(found)
        print_piece_summary(summary, found)
        nulls = [piece_summary(read_text(text, Wheel(seed), reader, None, fewest)) for seed in range(seeds)]
        print_against_null(summary, nulls)

    print("\n## the other pages he read (fewest pieces, drawn wheel)")
    print("page reader words read_by_reader one_sequence median_bits pieces_one_place multi_harmless multi_one_quarter")
    for page in PAGES:
        page_lines = page_text(page)
        for reader in READERS:
            found = read_text(page_lines, drawn, reader, None, fewest)
            words = [w for line in found for w in line]
            read = [w for w in words if w.decomposable]
            one = sum(w.count == 1 for w in read)
            summary = piece_summary(found)
            bits = statistics.median(w.bits for w in read) if read else float("nan")
            print(
                f"{page} {reader} {len(words)} {len(read)} {one} ({one / max(len(read), 1):.2f}) {bits:.1f} {summary.single_share:.2f} {summary.harmless_share:.2f} {summary.quarter_share:.2f}"
            )


def show_settings(fewest: bool) -> None:
    """B: per line of f66r the bits it lacks, without a setting and with the best value of each kind of setting, and the column."""
    drawn = Wheel()
    text = page_text("f66r")
    by_height = height_column()
    for reader in READERS:
        print(f"\n## reader {reader}")
        found = read_text(text, drawn, reader, None, fewest)
        print(
            "line order_sign height_signs words read bits0 | "
            + " | ".join(f"{kind}: bits best lost" for kind in SETTINGS)
        )
        best: dict[str, list[frozenset]] = {kind: [] for kind in SETTINGS}
        for number, (line, readings) in enumerate(zip(text, found, strict=True), 1):
            base = sum(w.bits for w in readings if w.decomposable)
            cells = []
            for kind in SETTINGS:
                values, bits, lost = best_values(line, readings, drawn, reader, kind, fewest)
                best[kind].append(values)
                shown = ",".join(value_name(kind, v) for v in sorted(values, key=str)) or "-"
                cells.append(f"{bits:.1f} {shown} {lost}")
            read = sum(w.decomposable for w in readings)
            print(
                f"{number} {ORDER_COLUMN[number - 1]} {','.join(sorted(by_height.get(number, ()))) or '-'} {len(line)} {read} {base:.1f} | "
                + " | ".join(cells)
            )
        print_line_totals(text, found, drawn, reader, fewest)
        for kind in SETTINGS:
            for name, signs in (
                ("order", [frozenset({s}) for s in ORDER_COLUMN]),
                ("height", [frozenset(by_height.get(n, ())) for n in range(1, len(text) + 1)]),
            ):
                share, null, p, pairs = column_test(best[kind], signs)
                print(
                    f"column {name} {kind}: same-sign pairs sharing a best value {share:.3f} ({pairs} pairs), signs dealt {null:.3f}, p {p:.3f}"
                )


def show_reading(fewest: bool, seeds: int) -> None:
    """C: what the reader reads on lines 5-7 and 1-4 of f66r, and the plain counts of the signs against the matched null."""
    drawn = Wheel()
    text = page_text("f66r")
    for reader in READERS:
        print(f"\n## reader {reader}")
        found = read_text(text, drawn, reader, None, fewest)
        for number in SHOWN_LINES:
            line = text[number - 1]
            values, bits, _ = best_values(line, found[number - 1], drawn, reader, "quarter", fewest)
            print(
                f"line {number} (column {ORDER_COLUMN[number - 1]}): best quarter {','.join(value_name('quarter', v) for v in sorted(values)) or '-'} ({bits:.1f} bits left)"
            )
            set_to = None if not values else quarter_allowed(min(values))
            for (written, variants), reading in zip(line, found[number - 1], strict=True):
                under = read_word(written, variants, drawn, reader, set_to, fewest) if set_to else None
                print(f"  {written:12s} {describe(reading)}" + (f"   || set: {describe(under)}" if under else ""))
        stats = sign_stats(found)
        nulls = [sign_stats(read_text(text, Wheel(seed), reader, None, fewest)) for seed in range(seeds)]
        print(
            f"signs read: {stats.pieces} pieces with one sign; kinds {stats.kinds}; entropy {stats.entropy:.2f} bits; special {stats.special:.3f}; repeats {stats.repeats:.3f}; steps +-1 {stats.steps:.3f}"
        )
        for name in ("pieces", "kinds", "entropy", "special", "repeats", "steps"):
            values = [getattr(n, name) for n in nulls]
            mean, sd = statistics.mean(values), statistics.pstdev(values)
            real = getattr(stats, name)
            print(
                f"  {name}: drawn {real:.3f}, matched {mean:.3f} +- {sd:.3f}, z {(real - mean) / sd if sd else float('nan'):.1f}"
            )
        print("  counts: " + " ".join(f"{ROW[s]}:{c}" for s, c in sorted(stats.counts.items())))


def show_control(fewest: bool) -> None:
    """D: planted text by the inverse writer read back by the reader of the same cut; the manuscript beside it."""
    print("prediction: a reader of the writer's own cut reads most planted words back with the true setting; without a")
    print(
        "setting fewer; the best setting of a `line` plant is its true one; a `column` plant shows lines of one sign sharing a quarter"
    )
    drawn = Wheel()
    text = page_text("f66r")
    by_reader = {reader: read_text(text, drawn, reader, None, fewest) for reader in READERS}
    for reader in READERS:
        lengths = [[w.size for w in line if w.decomposable] for line in by_reader[reader]]
        print(
            f"\n## writer {WRITERS[reader]} / reader {reader}; word lengths in pieces of f66r: {sum(map(len, lengths))} words"
        )
        for mode in PLANT_MODES:
            plant = planted(lengths, reader, mode, random.Random(2411))
            judge_plant(plant, mode, drawn, reader, fewest)
        manuscript_line(by_reader[reader], text, drawn, reader, fewest)


def page_text(page: str) -> list[list[tuple[str, tuple[envelope.Variant, ...]]]]:
    """A page he read: lines of (written, variants decomposed over rings 1, 3, 4); f66r in his reading (remotefox)."""
    lines = f66r.lines() if page == "f66r" else manuscript.page(page).lines()
    return [[(word.written, envelope.decompose(word, MODE, READER_RINGS).variants) for word in line] for line in lines]


def read_text(text, wheel: Wheel, reader: str, allowed: Allowed, fewest: bool) -> list[list[Reading]]:
    return [
        [read_word(written, variants, wheel, reader, allowed, fewest) for written, variants in line] for line in text
    ]


def read_word(
    written: str, variants: tuple[envelope.Variant, ...], wheel: Wheel, reader: str, allowed: Allowed, fewest: bool
) -> Reading:
    """Every decomposition of a word the reader can find on the wheel (the fewest pieces) with the spots of every piece."""
    lattices = []
    for variant in variants:
        letters = variant.letters

        def spots_of(start: int, end: int, letters: tuple[str, ...] = letters) -> tuple[Spot, ...]:
            spots = wheel.spots(letters[start:end], reader)
            return spots if allowed is None else tuple(s for s in spots if allowed(s))

        edges = [[end for end in variant.edges[start] if spots_of(start, end)] for start in range(len(letters))]
        lattices.append((letters, edges, spots_of, fewest_from(edges)))

    reachable = [least[0] for _, _, _, least in lattices if least[0] is not None]
    found: dict[tuple, tuple] = {}
    for letters, edges, spots_of, least in lattices:
        if least[0] is None or (fewest and least[0] != min(reachable)):
            continue
        for bounds in paths(edges, 0, (0,), least if fewest else None):
            key = tuple(letters[a:b] for a, b in itertools.pairwise(bounds))
            found.setdefault(key, tuple((letters[a:b], spots_of(a, b)) for a, b in itertools.pairwise(bounds)))
    decompositions = list(found.values())

    signs = [[sorted({s.sign for s in spots}) for _, spots in d] for d in decompositions]
    bound = sum(math.prod(map(len, d)) for d in signs)
    sequences = None
    if bound <= CAP:
        sequences = frozenset(seq for d in signs for seq in itertools.product(*d))
    return Reading(written, tuple(decompositions), sequences, bound)


def fewest_from(edges: list[list[int]]) -> list[int | None]:
    """The fewest pieces from every position to the end of the word (None: the end cannot be reached)."""
    least: list[int | None] = [None] * len(edges) + [0]
    for start in range(len(edges) - 1, -1, -1):
        options = [least[end] + 1 for end in edges[start] if least[end] is not None]
        least[start] = min(options) if options else None
    return least


def paths(
    edges: list[list[int]], start: int, bounds: tuple[int, ...], least: list[int | None] | None
) -> Iterator[tuple[int, ...]]:
    """Every way through the lattice; with `least`, only the ways of the fewest pieces."""
    if start == len(edges):
        yield bounds
        return

    for end in edges[start]:
        if least is None or (least[end] is not None and least[end] == least[start] - 1):
            yield from paths(edges, end, bounds + (end,), least)


def piece_summary(found: list[list[Reading]]) -> PieceSummary:
    """Pieces of the fewest decompositions, each occurrence weighted by 1 / the decompositions of its word."""
    weights: Counter = Counter()
    spots: dict[tuple[str, ...], tuple[Spot, ...]] = {}
    for line in found:
        for reading in line:
            for decomposition in reading.decompositions:
                for letters, piece_spots in decomposition:
                    weights[letters] += 1 / len(reading.decompositions)
                    spots[letters] = piece_spots
    total = sum(weights.values())
    single = sum(w for p, w in weights.items() if len(spots[p]) == 1)
    multi = {p: w for p, w in weights.items() if len(spots[p]) > 1}
    harmless = sum(w for p, w in multi.items() if len({s.sign for s in spots[p]}) == 1)
    quarter = sum(w for p, w in multi.items() if len({s.quarter for s in spots[p]}) == 1)
    multi_total = sum(multi.values())
    return PieceSummary(weights, spots, single / total, harmless / multi_total, quarter / multi_total, total)


def print_piece_summary(summary: PieceSummary, found: list[list[Reading]]) -> None:
    words = [w for line in found for w in line]
    read = [w for w in words if w.decomposable]
    print(
        f"words {len(words)}, read by the reader {len(read)}, with one sequence {sum(w.count == 1 for w in read)}; median bits a word {statistics.median(w.bits for w in read):.1f}"
    )
    print(
        f"piece occurrences {summary.total:.0f}: one place {summary.single_share:.2f}; of the rest one sign of the row {summary.harmless_share:.2f}, one quarter {summary.quarter_share:.2f}"
    )
    print("(i) pieces with one place (occurrences): what the reader reads")
    for piece, weight in sorted(summary.weights.items(), key=lambda kv: -kv[1]):
        spots = summary.spots[piece]
        if len(spots) == 1:
            s = spots[0]
            print(f"    {envelope.render(piece):10s} {weight:5.1f}  r{s.ring}:{s.item} -> {s.name}")
    print("(ii) pieces with more places (occurrences, places, signs of the row under them)")
    for piece, weight in sorted(summary.weights.items(), key=lambda kv: -kv[1]):
        spots = summary.spots[piece]
        if len(spots) > 1:
            signs = Counter(s.sign for s in spots)
            quarters = sorted({s.quarter + 1 for s in spots})
            tag = "harmless" if len(signs) == 1 else "needs setting"
            shown = " ".join(f"{ROW[k]}x{c}" for k, c in signs.most_common())
            print(
                f"    {envelope.render(piece):10s} {weight:5.1f}  {len(spots):2d} places  {tag:13s} signs {shown}  quarters {quarters}"
            )
    off = Counter(w.word for w in words if not w.decomposable)
    print(
        f"(iii) words the reader does not find on the wheel: {sum(off.values())}: "
        + ", ".join(f"{w}" + (f" x{c}" if c > 1 else "") for w, c in off.most_common())
    )


def print_against_null(summary: PieceSummary, nulls: list[PieceSummary]) -> None:
    for name in ("harmless_share", "quarter_share"):
        values = [getattr(n, name) for n in nulls]
        mean, sd = statistics.mean(values), statistics.pstdev(values)
        real = getattr(summary, name)
        above = sum(v >= real for v in values)
        print(
            f"null matched ({len(nulls)} seeds) {name}: drawn {real:.3f}, dealt {mean:.3f} +- {sd:.3f}, dealt >= drawn {above}/{len(nulls)}"
        )


def best_values(
    line, readings: list[Reading], wheel: Wheel, reader: str, kind: str, fewest: bool
) -> tuple[frozenset, float, int]:
    """The values of a kind of setting that leave the line fewest bits with no word lost; else those that lose fewest words."""
    scored = []
    for value in setting_values(kind):
        allowed = setting_allowed(kind, value)
        bits = 0.0
        lost = 0
        for (written, variants), base in zip(line, readings, strict=True):
            if not base.decomposable:
                continue
            under = read_word(written, variants, wheel, reader, allowed, fewest)
            if under.decomposable:
                bits += under.bits
            else:
                lost += 1
        scored.append((lost, bits, value))
    least = min(lost for lost, _, _ in scored)
    bits = min(b for lost, b, _ in scored if lost == least)
    return frozenset(v for lost, b, v in scored if lost == least and abs(b - bits) < 1e-9), bits, least


def print_line_totals(text, found: list[list[Reading]], wheel: Wheel, reader: str, fewest: bool) -> None:
    base = [sum(w.bits for w in line if w.decomposable) for line in found]
    print(
        f"bits a line lacks without a setting: median {statistics.median(base):.1f}, lines read whole {sum(b == 0 for b in base)}/{len(base)}"
    )
    for kind in SETTINGS:
        rows = [
            best_values(line, readings, wheel, reader, kind, fewest) for line, readings in zip(text, found, strict=True)
        ]
        clean = [bits for values, bits, lost in rows if lost == 0]
        whole = sum(1 for values, bits, lost in rows if lost == 0 and bits == 0)
        cost = math.log2(len(setting_values(kind)))
        print(
            f"  {kind} ({cost:.1f} bits): lines with an admissible value {len(clean)}/{len(rows)}, read whole {whole}, median bits left {statistics.median(clean) if clean else float('nan'):.1f}"
        )


def column_test(best: list[frozenset], signs: list[frozenset]) -> tuple[float, float, float, int]:
    """Share of pairs of lines with a common column sign whose best values meet; the same with the signs dealt among the lines."""

    def share(column: list[frozenset]) -> tuple[float, int]:
        pairs = [
            (a, b)
            for a, b in itertools.combinations(range(len(best)), 2)
            if column[a] & column[b] and best[a] and best[b]
        ]
        if not pairs:
            return float("nan"), 0
        return sum(bool(best[a] & best[b]) for a, b in pairs) / len(pairs), len(pairs)

    real, pairs = share(signs)
    rng = random.Random(1124)
    nulls = []
    for _ in range(PERMUTATIONS):
        dealt = signs[:]
        rng.shuffle(dealt)
        nulls.append(share(dealt)[0])
    nulls = [n for n in nulls if not math.isnan(n)]
    return real, statistics.mean(nulls), sum(n >= real for n in nulls) / len(nulls), pairs


def setting_values(kind: str) -> list:
    if kind == "quarter":
        return [0, 1, 2, 3]
    if kind == "half":
        return [0, 1]
    if kind == "ring":
        return list(READER_RINGS)
    return [(ring, q) for ring in READER_RINGS for q in range(4)]


def setting_allowed(kind: str, value) -> Callable[[Spot], bool]:
    if kind == "quarter":
        return quarter_allowed(value)
    if kind == "half":
        return lambda spot: spot.quarter // 2 == value
    if kind == "ring":
        return lambda spot: spot.ring == value
    return lambda spot: (spot.ring, spot.quarter) == value


def quarter_allowed(value: int) -> Callable[[Spot], bool]:
    return lambda spot: spot.quarter == value


def value_name(kind: str, value) -> str:
    if kind == "quarter":
        return f"q{value + 1}"
    if kind == "half":
        return ("f", "p")[value]
    if kind == "ring":
        return f"r{value}"
    return f"r{value[0]}q{value[1] + 1}"


def height_column() -> dict[int, set[str]]:
    """Line -> the signs of the column nearest to it on the scan (box.sources.f66r.column)."""
    out: dict[int, set[str]] = defaultdict(set)
    for sign in f66r.column():
        if sign.kind == "sign":
            out[sign.line].add(sign.table.strip("@;"))
    return out


def describe(reading: Reading | None) -> str:
    """The reading of a word: per decomposition the pieces with the signs of the row (quarters) under them."""
    if reading is None or not reading.decomposable:
        return "(not on the wheel)"
    shown = []
    for decomposition in reading.decompositions:
        parts = []
        for letters, spots in decomposition:
            by_sign: dict[int, set[int]] = defaultdict(set)
            for s in spots:
                by_sign[s.sign].add(s.quarter + 1)
            if len(by_sign) == 1:
                sign, quarters = next(iter(by_sign.items()))
                parts.append(f"{envelope.render(letters)}={ROW[sign]}q{''.join(map(str, sorted(quarters)))}")
            else:
                parts.append(f"{envelope.render(letters)}={{{','.join(ROW[k] for k in sorted(by_sign))}}}")
        shown.append(" ".join(parts))
    return f"[{reading.count} seq] " + " / ".join(shown)


def sign_stats(found: list[list[Reading]]) -> SignStats:
    """Signs read from pieces with one sign of the row, in the words with one decomposition; runs within a word."""
    counts: Counter = Counter()
    repeats = steps = pairs = 0
    for line in found:
        for reading in line:
            if len(reading.decompositions) != 1:
                continue
            signs = [
                next(iter({s.sign for s in spots})) if len({s.sign for s in spots}) == 1 else None
                for _, spots in reading.decompositions[0]
            ]
            counts.update(s for s in signs if s is not None)
            for a, b in itertools.pairwise(signs):
                if a is None or b is None:
                    continue
                pairs += 1
                repeats += a == b
                steps += (b - a) % 17 in (1, 16)
    total = sum(counts.values())
    probabilities = [c / total for c in counts.values()]
    entropy = -sum(p * math.log2(p) for p in probabilities)
    special = sum(c for s, c in counts.items() if s in SPECIAL) / total
    return SignStats(total, len(counts), entropy, special, repeats / max(pairs, 1), steps / max(pairs, 1), counts)


def planted(lengths: list[list[int]], reader: str, mode: str, rng: random.Random) -> list[list[PlantWord]]:
    """The inverse writer over the shape of f66r (module, Control); a letter whose piece the envelope lacks is lost."""
    letters = iter(latin17.LatinModel.letters_of(latin17.PLANT_TEXT, sum(map(sum, lengths)) + 10))
    reverse = piece_by_glyphs()
    out = []
    for number, line in enumerate(lengths, 1):
        ring, quarter = rng.choice(READER_RINGS), rng.randrange(4)
        if mode == "column":
            quarter = hash_quarter(ORDER_COLUMN[number - 1])
        words = []
        for size in line:
            pieces, truth, settings, lost = [], [], [], 0
            for _ in range(size):
                letter = next(letters)
                if mode == "letter":
                    ring, quarter = rng.choice(READER_RINGS), rng.randrange(4)
                if mode == "clean":
                    ring = clean_ring(quarter, letter, reader, reverse)
                piece = None if ring is None else written_piece(ring, quarter * 17 + letter, WRITERS[reader], reverse)
                if piece is None:
                    lost += 1
                    continue
                pieces.append(piece)
                truth.append(letter)
                settings.append((ring, quarter))
            words.append(PlantWord(tuple(pieces), tuple(truth), tuple(settings), lost))
        out.append(words)
    return out


def clean_ring(quarter: int, letter: int, reader: str, reverse: dict) -> int | None:
    """The first ring whose piece for the letter lies, among its places in the quarter, under the letter's sign alone."""
    wheel = Wheel()
    for ring in READER_RINGS:
        piece = written_piece(ring, quarter * 17 + letter, WRITERS[reader], reverse)
        spots = [s for s in wheel.spots(piece, reader) if s.quarter == quarter] if piece else []
        if spots and {s.sign for s in spots} == {letter}:
            return ring
    return None


def hash_quarter(sign: str) -> int:
    """A fixed quarter for a sign of the column, for the `column` plant: the same sign, the same quarter."""
    return sum(map(ord, sign)) % 4


def piece_by_glyphs() -> dict[tuple[int, int, int, int], tuple[str, ...]]:
    """(ring, place, first glyph, last glyph + 1) -> the letters of the piece there (the envelope's index)."""
    out = {}
    for piece, locations in envelope.index(MODE, READER_RINGS).items():
        for loc in locations:
            out.setdefault((loc.ring, loc.place, loc.glyph_start, loc.glyph_end), piece)
    return out


def written_piece(ring: int, row_place: int, kind: str, reverse: dict) -> tuple[str, ...] | None:
    """What the writer copies for a place of the row: the item of `ring` over it (the nearer item in a gap), cut by `kind`."""
    crossing = dialing.on_edge(cut.cross(ring, float(dialing.place_angles()[row_place]), cut.SIGN, tolerance=360.0)[0])
    atoms = crossing.atoms
    under = dialing.sign_under(crossing)
    if kind == dialing.HEAD:
        span = (0, atoms[under].glyphs[1])
    elif kind == dialing.TAIL:
        span = (atoms[under].glyphs[0], atoms[-1].glyphs[1])
    else:
        span = (0, atoms[-1].glyphs[1])
    return reverse.get((ring, crossing.place, *span))


def judge_plant(plant: list[list[PlantWord]], mode: str, wheel: Wheel, reader: str, fewest: bool) -> None:
    """How much of the planted text the reader reads back: without a setting, with the true one, with the best one."""
    pieces = envelope.index(MODE, READER_RINGS)
    text = []
    for line in plant:
        row = []
        for word in line:
            letters = tuple(letter for piece in word.pieces for letter in piece)
            variant = envelope.Variant(
                0, "", letters, frozenset(), envelope.lattice(letters, pieces), (), frozenset(), MODE, READER_RINGS
            )
            row.append((envelope.render(letters), (variant,)))
        text.append(row)

    found = read_text(text, wheel, reader, None, fewest)
    words = [
        (w, r)
        for line, readings in zip(plant, found, strict=True)
        for w, r in zip(line, readings, strict=True)
        if w.pieces
    ]
    lost = sum(w.lost for line in plant for w in line)
    one = sum(r.count == 1 for _, r in words)
    right = sum(r.count == 1 and r.sequences == {w.truth} for w, r in words)
    inside = sum(r.sequences is not None and w.truth in r.sequences for w, r in words)
    segmented = sum(any(tuple(letters for letters, _ in d) == w.pieces for d in r.decompositions) for w, r in words)
    print(
        f"  plant {mode}: {len(words)} words, letters lost by the writer {lost}; one sequence {one} ({one / len(words):.2f}), right {right}, truth among the sequences {inside} ({inside / len(words):.2f}); shuffled truth right {shuffled_right(words)}"
    )
    print(f"    the writer's cut among the reader's fewest decompositions: {segmented} ({segmented / len(words):.2f})")
    bits = [sum(r.bits for r in readings if r.decomposable) for readings in found]
    print(f"    bits a line lacks without a setting: median {statistics.median(bits):.1f}")
    if mode == "letter":
        return

    true_one = true_right = best_true = lines = 0
    for line, readings, rows in zip(plant, found, text, strict=True):
        kind = "quarter" if mode == "clean" else "ring_quarter"
        settings = {setting[1] if mode == "clean" else setting for word in line for setting in word.settings}
        if len(settings) != 1:
            continue
        lines += 1
        setting = next(iter(settings))
        allowed = setting_allowed(kind, setting)
        for word, (written, variants) in zip(line, rows, strict=True):
            if word.pieces:
                under = read_word(written, variants, wheel, reader, allowed, fewest)
                true_one += under.count == 1
                true_right += under.count == 1 and under.sequences == {word.truth}
        values, _, _ = best_values(rows, readings, wheel, reader, kind, fewest)
        best_true += setting in values
    print(
        f"    with the true {kind}: one sequence {true_one} ({true_one / len(words):.2f}), right {true_right}; lines whose best {kind} holds the true one {best_true}/{lines}"
    )
    if mode == "column":
        best = [
            best_values(rows, readings, wheel, reader, "quarter", fewest)[0]
            for rows, readings in zip(text, found, strict=True)
        ]
        share, null, p, pairs = column_test(best, [frozenset({s}) for s in ORDER_COLUMN])
        print(
            f"    column test (quarter, order): same-sign pairs sharing a best quarter {share:.3f} ({pairs}), dealt {null:.3f}, p {p:.4f}"
        )


def shuffled_right(words: list[tuple[PlantWord, Reading]]) -> int:
    """Words read right against a truth whose letters are dealt among the words of the same length (what chance gives)."""
    rng = random.Random(7)
    by_size: dict[int, list[tuple[int, ...]]] = defaultdict(list)
    for w, _ in words:
        by_size[len(w.truth)].append(w.truth)
    for truths in by_size.values():
        rng.shuffle(truths)
    return sum(r.count == 1 and r.sequences == {by_size[len(w.truth)].pop()} for w, r in words)


def manuscript_line(found: list[list[Reading]], text, wheel: Wheel, reader: str, fewest: bool) -> None:
    words = [w for line in found for w in line if w.decomposable]
    one = sum(w.count == 1 for w in words)
    bits = [sum(w.bits for w in line if w.decomposable) for line in found]
    best_one = 0
    for line, readings in zip(text, found, strict=True):
        values, _, lost = best_values(line, readings, wheel, reader, "ring_quarter", fewest)
        if lost or not values:
            continue
        allowed = setting_allowed("ring_quarter", min(values))
        best_one += sum(
            read_word(written, variants, wheel, reader, allowed, fewest).count == 1
            for (written, variants), r in zip(line, readings, strict=True)
            if r.decomposable
        )
    print(
        f"  manuscript f66r: {len(words)} words read; one sequence {one} ({one / len(words):.2f}); with the best ring+quarter of lines with no word lost {best_one}; bits a line lacks median {statistics.median(bits):.1f}"
    )


class Wheel:
    """
    Rings 1, 3, 4 where they lie (as drawn, or dealt matched by a seed) and the spots of a piece under a reader: its
    locations in the envelope, each with the place of the row under its anchor.
    """

    def __init__(self, seed: int | None = None):
        drawn = {ring: cut.items(ring) for ring in READER_RINGS}
        for ring, items in drawn.items():
            if [item.place for item in items] != list(range(len(items))):
                raise ValueError(f"ring {ring}: the items are not in the order of their places")
        self.lying = drawn if seed is None else lying_dealt(drawn, seed)
        self.found: dict[tuple, tuple[Spot, ...]] = {}

    def spots(self, piece: tuple[str, ...], reader: str) -> tuple[Spot, ...]:
        key = (piece, reader)
        if key not in self.found:
            locations = envelope.index(MODE, READER_RINGS).locations(piece)
            self.found[key] = tuple(self.spot(loc, reader) for loc in locations if admitted(loc, reader))
        return self.found[key]

    def spot(self, location: envelope.Location, reader: str) -> Spot:
        item = self.lying[location.ring][location.place]
        glyphs = (location.glyph_start, location.glyph_end)
        angle = anchor(item, glyphs, reader)
        return Spot(location.ring, location.place, location.item, glyphs, row_place_at(angle), angle)


def lying_dealt(drawn: dict, seed: int) -> dict:
    """drawn place -> the item as it lies on the wheel dealt matched (items of one text matched in order)."""
    dealt = dealt_items.dealt_rings(drawn, random.Random(seed), matched=True)
    out = {}
    for ring, items in drawn.items():
        by_text: dict[str, list] = defaultdict(list)
        for item in dealt[ring]:
            by_text[item.text].append(item)
        out[ring] = tuple(by_text[item.text].pop(0) for item in items)
    return out


def admitted(location: envelope.Location, reader: str) -> bool:
    if reader == "head":
        return location.start == 0
    if reader == "tail":
        return location.end == len(location.item_letters)
    return True


def anchor(item, glyphs: tuple[int, int], reader: str) -> float:
    """The angle the reader reads the row at: the middle of the piece, of its last sign (head) or of its first (tail)."""
    first, last = glyphs
    if reader == "mid":
        return envelope.middle(item.glyphs[first].start, item.glyphs[last - 1].end)
    glyph = last - 1 if reader == "head" else first
    return next(atom.middle for atom in cut.atoms_of(item, cut.SIGN) if atom.glyphs[0] <= glyph < atom.glyphs[1])


def row_place_at(angle: float) -> int:
    """The place of the row (0..67) whose middle is nearest to an angle."""
    off = np.abs((dialing.place_angles() - angle + 180) % 360 - 180)
    return int(np.argmin(off))


@dataclass(frozen=True, slots=True)
class Spot:
    """A location of a piece as the reader sees it: ring, place and item, its glyphs, the place of the row (0..67) under its anchor, the anchor's angle (drawn frame)."""

    ring: int
    place: int
    item: str
    glyphs: tuple[int, int]
    row_place: int
    angle: float

    @property
    def sign(self) -> int:
        return self.row_place % 17

    @property
    def quarter(self) -> int:
        return self.row_place // 17

    @property
    def name(self) -> str:
        return thread.row_place(self.row_place)


@dataclass(frozen=True, slots=True)
class Reading:
    """A word as the reader reads it: its decompositions (pieces with their spots), the sequences of signs (None over CAP), their bound."""

    word: str
    decompositions: tuple[tuple[tuple[tuple[str, ...], tuple[Spot, ...]], ...], ...]
    sequences: frozenset[tuple[int, ...]] | None
    bound: int

    @property
    def decomposable(self) -> bool:
        return bool(self.decompositions)

    @property
    def count(self) -> int:
        return len(self.sequences) if self.sequences is not None else self.bound

    @property
    def bits(self) -> float:
        return math.log2(self.count)

    @property
    def size(self) -> int:
        return len(self.decompositions[0])


@dataclass(frozen=True, slots=True)
class PieceSummary:
    weights: Counter
    spots: dict
    single_share: float
    harmless_share: float
    quarter_share: float
    total: float


@dataclass(frozen=True, slots=True)
class SignStats:
    pieces: int
    kinds: int
    entropy: float
    special: float
    repeats: float
    steps: float
    counts: Counter


@dataclass(frozen=True, slots=True)
class PlantWord:
    pieces: tuple[tuple[str, ...], ...]
    truth: tuple[int, ...]
    settings: tuple[tuple[int, int], ...]
    lost: int


if __name__ == "__main__":
    main()
