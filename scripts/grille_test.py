"""
Can a turning grille be seen in a text? A search for the period it leaves. (RemoteFox, 3 Oct 2026)

A grille written over blocks of N units makes the text repeat a pattern with the period N: whether the unit at
place p belongs to the unit at place p+d depends on p modulo N, the same way in every block. The test:
1. the table of neighbours: for every pair of units, how much more often the second stands 1 to SHIFTS places
   after the first than their counts give (log of the ratio, the pair in hand left out of its own count);
2. the score of the place p and the shift d is the table value of the pair (unit at p, unit at p+d);
3. folding: for a tried period N the scores are summed by p modulo N. With the right N some cells of the folded
   profile stand out, with a wrong N everything smears. The measure is chi-square of the folded profile against
   a flat one, turned into standard deviations (z);
4. spectrum: the same scores as a periodogram; the measure is the power in the first HARMONICS lines at
   multiples of 1/N.
Blocks may run through the whole text or start again at every page, paragraph or line (what does not fill a
block is dropped).

Parts, chosen on the command line (all when none is given):
- power: one text of every second language group in Latin script, cut to SIZE words, as plain words and as
  the syllable table of scripts/machines_grille.py, written through a random grille of 9, 16, 25 and 36 cells (the sizes in use) and, for the syllable table, of 64
  and 100 cells;
  how often the test finds the right N, and how often it finds any N in the same text shuffled. Also: pages whose
  last square stays unfinished (tested with and without the knowledge of where pages start), a grille whose
  windows are filled down the columns, the machines G2, G3 and G4, and what the older measure of the project
  (gain from the word `gap` places back, scripts/word_distance.py) shows on the same texts.
- manuscript: hands 1, 2 and 3, whole words, words without the beginning, cores, and front piece against back
  piece; blocks through the whole hand and from every page, paragraph and line; N from 8 to 200.
The profiles for the figures go to grille_test_profiles.json.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/grille_test.py
"""

from __future__ import annotations

import sys
import json
import random
import statistics
import numpy as np
from pathlib import Path
from lm_gain import read_text
from collections import Counter
from slot_rings import cut
from slot_rings import three
from word_parts import split
from multiprocessing import Pool
from machines_grille import latin
from machines_grille import write
from machines_grille import grille
from machines_grille import pieces
from machines_grille import filling
from machines_grille import through
from word_distance import profile as gap_profile
from machines_grille import syllable_words
from machines_grille import manuscript_lines

SIZE = 11000
VOCABULARY = 2000
SHIFTS = 24
HARMONICS = 6
PADDING = 4
PERIODS = range(8, 201)
COARSE = range(8, 201, 4)
BLOCKS = (9, 16, 25, 36, 64, 100)
USUAL = (9, 16, 25, 36)
TEXTS = 20
ROWS = Path("grille_test_rows.jsonl")
PAGE = 300
FOUND = 12.0
HANDS = Path("grille_test_hands.jsonl")
SMOOTH = 0.5
SHOWN = "latin_herbarium_egerton747"

Unit = tuple[np.ndarray, np.ndarray]


def main() -> None:
    chosen = sys.argv[1:] or ["power", "manuscript"]
    store = Path("grille_test_profiles.json")
    kept = json.loads(store.read_text()) if store.exists() else {}
    if "power" in chosen:
        power(kept)
        store.write_text(json.dumps(kept))
    if "manuscript" in chosen:
        manuscript(kept)
        store.write_text(json.dumps(kept))


def numbered(streams: list[list]) -> list[np.ndarray]:
    """
    Units as numbers by rank of frequency; everything beyond the VOCABULARY commonest is one number, 0.
    """
    seen = Counter(x for stream in streams for x in stream)
    rank = {x: i + 1 for i, (x, _) in enumerate(seen.most_common(VOCABULARY - 1))}
    return [np.array([rank.get(x, 0) for x in stream], dtype=np.int64) for stream in streams]


def scores(units: list[Unit], shifts: list[int]) -> tuple[np.ndarray, np.ndarray]:
    """
    For every shift and every place of the text the table value of the pair (first stream at p, second stream
    at p+shift), 0 where there is no pair, and 1 or 0 for whether the pair lies inside one unit. The table is centred on its rows and columns so
    that a place where unusual units stand does not score by that alone.
    """
    first = np.concatenate([a for a, _ in units])
    second = np.concatenate([b for _, b in units])
    edge = np.concatenate([np.full(len(a), k) for k, (a, _) in enumerate(units)])
    n = len(first)
    place = np.arange(n)
    valid = np.zeros((len(shifts), n), dtype=bool)
    partner = np.zeros((len(shifts), n), dtype=np.int64)
    for k, d in enumerate(shifts):
        other = place + d
        inside = (other >= 0) & (other < n)
        inside[inside] &= edge[other[inside]] == edge[inside]
        valid[k] = inside & (first > 0)
        partner[k][inside] = second[other[inside]]
        valid[k] &= partner[k] > 0
    pairs = np.concatenate([first[valid[k]] * VOCABULARY + partner[k][valid[k]] for k in range(len(shifts))])
    counts = np.bincount(pairs, minlength=VOCABULARY**2).reshape(VOCABULARY, VOCABULARY).astype(np.float64)
    total = counts.sum()
    expected = np.outer(counts.sum(1), counts.sum(0)) / max(total, 1)
    table = np.log2((np.maximum(counts - 1, 0) + SMOOTH) / (expected + SMOOTH))
    row, column = counts.sum(1) / total, counts.sum(0) / total
    table = table - (table @ column)[:, None] - (row @ table)[None, :] + row @ table @ column
    table[0, :] = table[:, 0] = 0
    out = np.zeros((len(shifts), n), dtype=np.float32)
    for k in range(len(shifts)):
        out[k][valid[k]] = table[first[valid[k]], partner[k][valid[k]]]
    return out, valid.astype(np.float32)


def residues(lengths: list[int], period: int, starts: list[list[int]] | None = None) -> np.ndarray:
    """
    The place of every unit of the text inside its block of `period` units, -1 for what is dropped. Blocks start
    again in every unit of the text; with starts (places inside the unit where a block may begin, the starts of
    lines) the next block begins at the first such place after the block before.
    """
    out = []
    for k, length in enumerate(lengths):
        mine = np.full(length, -1)
        if starts is None:
            full = length // period * period
            mine[:full] = np.arange(full) % period
        else:
            at = 0
            for start in starts[k]:
                if start >= at and start + period <= length:
                    mine[start : start + period] = np.arange(period)
                    at = start + period
        out.append(mine)
    return np.concatenate(out)


def folded(values: np.ndarray, valid: np.ndarray, residue: np.ndarray, period: int) -> np.ndarray:
    """
    The folded profile: for every shift and every place in the block, the sum of the scores of that cell over
    all blocks in standard deviations of such a sum. The mean of every block is taken off first, so that slow
    changes of the text from block to block do not count.
    """
    keep = np.flatnonzero(residue >= 0)
    shifts = len(values)
    straight = len(keep) and keep[-1] == len(keep) - 1
    count = (valid[:, : len(keep)] if straight else valid[:, keep]).reshape(shifts, -1, period)
    score = (values[:, : len(keep)] if straight else values[:, keep]).reshape(shifts, -1, period)
    score = (score - score.sum(2, keepdims=True) / np.maximum(count.sum(2, keepdims=True), 1)) * count
    spread = np.sqrt(np.maximum(np.einsum("ijk,ijk->i", score, score) / np.maximum(count.sum((1, 2)), 1), 1e-12))
    counts = count.sum(1)
    z = score.sum(1) / (spread[:, None] * np.sqrt(np.maximum(counts, 1)))
    z[counts < 5] = 0
    return z


def bumpiness(z: np.ndarray) -> float:
    """
    Chi-square of the folded profile against a flat one, as standard deviations above what a flat profile gives.
    """
    shifts, period = z.shape
    cells = shifts * (period - 1)
    return float(((z**2).sum() - cells) / np.sqrt(2 * cells))


def periodogram(values: np.ndarray, valid: np.ndarray) -> np.ndarray:
    """
    The mean periodogram of the score series over the shifts on a grid PADDING times finer than the length of
    the text, divided by its own running median, so that 1 is the level of a series without any period.
    """
    n = values.shape[1]
    out = np.zeros(PADDING * n // 2 + 1)
    for series, use in zip(values, valid):
        use = use > 0
        centred = np.where(use, series - series[use].mean(), 0) / (series[use].std() or 1)
        out += np.abs(np.fft.rfft(centred, PADDING * n)) ** 2 / max(use.sum(), 1)
    out /= len(values)
    knots = np.unique(np.geomspace(4, len(out) - 1, 400).astype(int))
    level = np.array([np.median(out[max(k - max(40, k // 4), 1) : k + max(40, k // 4)]) for k in knots])
    return out / np.interp(np.arange(len(out)), knots, level)


def harmonics(spectrum: np.ndarray, period: int, shifts: int) -> float:
    """
    The power in the first HARMONICS lines of the period, as standard deviations above the level.
    """
    lines = min(HARMONICS, (period - 1) // 2)
    bins = np.rint(np.arange(1, lines + 1) * 2 * (len(spectrum) - 1) / period).astype(int)
    return float((spectrum[bins].sum() - lines) / np.sqrt(lines / shifts))


def scan(units: list[Unit], shifts: list[int], starts: list[list[int]] | None = None, periods=PERIODS, spectrum: bool = False) -> dict[int, tuple[float, float]]:
    values, valid = scores(units, shifts)
    lengths = [len(a) for a, _ in units]
    lines = periodogram(values, valid) if spectrum else None
    out = {}
    for period in periods:
        residue = residues(lengths, period, starts)
        if (residue == 0).sum() >= 8:
            out[period] = (bumpiness(folded(values, valid, residue, period)), harmonics(lines, period, len(shifts)) if spectrum else 0.0)
    return out


def best(curve: dict[int, tuple[float, float]], which: int) -> tuple[int, float, float]:
    """
    The period with the highest measure, the measure there, and how far it stands above the other periods (in
    their robust standard deviations).
    """
    period = max(curve, key=lambda p: curve[p][which])
    values = [v[which] for v in curve.values()]
    middle = statistics.median(values)
    spread = 1.4826 * statistics.median(abs(v - middle) for v in values) or 1.0
    return period, curve[period][which], (curve[period][which] - middle) / spread


def whole(stream: list) -> list[Unit]:
    numbers = numbered([stream])[0]
    return [(numbers, numbers)]


def cut_pages(stream: list, lengths: list[int]) -> list[Unit]:
    numbers = numbered([stream])[0]
    out, at = [], 0
    for length in lengths:
        out.append((numbers[at : at + length], numbers[at : at + length]))
        at += length
    return out


def shuffled(stream: list, rng: random.Random) -> list:
    out = []
    for start in range(0, len(stream), PAGE):
        page = stream[start : start + PAGE]
        rng.shuffle(page)
        out.extend(page)
    return out


def unfinished(stream: list, order: list[int], rng: random.Random) -> tuple[list, list[int]]:
    """
    Pages of 150 to 350 units; every page is written square after square and its last square stays unfinished:
    the units left go into the first windows and the empty cells are skipped when the square is copied out.
    """
    size = len(order)
    out, lengths, at = [], [], 0
    while at < len(stream):
        page = stream[at : at + rng.randrange(150, 351)]
        at += len(page)
        full = len(page) // size * size
        written = through(page[:full], order)
        rest = page[full:]
        square = {place: unit for place, unit in zip(order, rest)}
        written.extend(square[place] for place in sorted(square))
        out.extend(written)
        lengths.append(len(written))
    return out, lengths


def trial(job: tuple[str, str, int, bool, bool]) -> dict:
    name, kind, cells, shown, more = job
    plain = [w for w in read_text(name) if w]
    rng = random.Random(f"{name} {kind} {cells}")
    stream = plain[:SIZE] if kind == "plain words" else syllable_words(plain, None, SIZE)[0]
    side = int(cells**0.5)
    order = filling("square", side, side, grille("square", side, side, rng))
    written = through(stream, order)
    shifts = list(range(1, SHIFTS + 1))
    row = {"name": name, "kind": kind, "cells": cells}
    curve = scan(whole(written), shifts, spectrum=True)
    row["grille"] = [best(curve, which) for which in (0, 1)]
    row["shuffled"] = [best(scan(whole(shuffled(list(written), rng)), shifts, spectrum=True), which) for which in (0, 1)]
    if kind == "syllable table" and more:
        row["in order"] = [best(scan(whole(stream), shifts, periods=COARSE), 0)]
        pages, lengths = unfinished(stream, order, rng)
        row["unfinished, pages known"] = [best(scan(cut_pages(pages, lengths), shifts, periods=COARSE), 0)]
        row["unfinished, pages not known"] = [best(scan(whole(pages), shifts, periods=COARSE), 0)]
        down = sorted(range(cells), key=lambda k: (k // (cells // 4), order[k] % side, order[k] // side))
        row["filled down the columns"] = [best(scan(whole(through(stream, [order[k] for k in down])), shifts, periods=COARSE), 0)]
        lost = {start + rng.randrange(cells) for start in range(0, len(written), cells) if rng.random() < 0.5}
        row["a word lost in every second block"] = [best(scan(whole([w for k, w in enumerate(written) if k not in lost]), shifts, periods=COARSE), 0)]
        row["gaps"] = gap_profile([written[i : i + 150] for i in range(0, len(written), 150)])[0]
        if cells == BLOCKS[0]:
            row["gaps in order"] = gap_profile([stream[i : i + 150] for i in range(0, len(stream), 150)])[0]
    if shown:
        row["profile"] = {str(p): np.round(folded(*scores(whole(written), shifts), residues([len(written)], p), p), 2).tolist() for p in (36, 35)}
        row["periodogram"] = np.round(periodogram(*scores(whole(written), shifts)), 2).tolist()
        row["curve"] = {str(p): round(v[0], 2) for p, v in curve.items()}
    return row


def either(job: tuple) -> dict:
    row = machine_trial(job) if len(job) == 2 else trial(job)
    row["job"] = list(job)
    return row


def machine_trial(job: tuple[str, str]) -> dict:
    name, machine = job
    plain = [w for w in read_text(name) if w]
    rng = random.Random(name + machine)
    units = pieces(plain, None, SIZE)[0] if machine.startswith("G2") else syllable_words(plain, None, SIZE)[0]
    written, _ = write(machine, units, rng)
    row = {"name": name, "machine": machine}
    if machine.startswith("G2"):
        fronts, backs = numbered([[a for a, _ in written]])[0], numbered([[b for _, b in written]])[0]
        shifts = [d for d in range(-12, 13) if d]
        row["pieces"] = [best(scan([(fronts, backs)], shifts), 0)]
        written = [a + b for a, b in written]
    row["words"] = [best(scan(whole(written), list(range(1, SHIFTS + 1))), 0)]
    return row


def power(kept: dict) -> None:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    names = [n for n in sorted(groups.values()) if latin(n)][::2][:TEXTS]
    jobs = [(name, kind, cells, kind == "syllable table" and cells == 36 and name == SHOWN, name in names[::2] and cells in USUAL) for name in names for kind in ("plain words", "syllable table") for cells in BLOCKS if kind == "syllable table" or cells in USUAL]
    jobs += [(name, machine) for name in names[::2] for machine in ("G2 pieces 6x6", "G3 strip 2x8", "G4 size by sheet")]
    rows = [json.loads(line) for line in ROWS.read_text().splitlines()] if ROWS.exists() else []
    done = {tuple(r["job"]) for r in rows}
    with Pool(2) as pool, ROWS.open("a") as store:
        for row in pool.imap_unordered(either, [j for j in jobs if tuple(j) not in done]):
            rows.append(row)
            store.write(json.dumps(row) + "\n")
            store.flush()
    wanted = {tuple(j) for j in jobs}
    rows = [r for r in rows if tuple(r["job"]) in wanted]
    machines = [r for r in rows if "machine" in r]
    rows = [r for r in rows if "machine" not in r]
    print(f"  power: {len(names)} texts of {SIZE} units, N tried from {PERIODS[0]} to {PERIODS[-1]}, shifts 1 to {SHIFTS}")
    print(f"  found = the highest measure stands at the right N (or, for the shuffled text, anywhere) and is at least {FOUND} standard deviations")
    for which, method in ((0, "folding"), (1, "spectrum")):
        print(f"\n  {method}")
        for kind in ("plain words", "syllable table"):
            for cells in BLOCKS:
                mine = [r for r in rows if r["kind"] == kind and r["cells"] == cells]
                if not mine:
                    continue
                right = sum(r["grille"][which][0] == cells and r["grille"][which][1] >= FOUND for r in mine)
                multiple = sum(r["grille"][which][0] % cells == 0 and r["grille"][which][1] >= FOUND for r in mine)
                false = sum(r["shuffled"][which][1] >= FOUND for r in mine)
                print(f"     {kind:<15} N {cells:>3}: right N in {right:>2} of {len(mine)} ({right / len(mine):.0%}), right N or its multiple {multiple / len(mine):.0%}; z at the best N median {statistics.median(r['grille'][which][1] for r in mine):6.1f}, lowest {min(r['grille'][which][1] for r in mine):6.1f}; shuffled: found in {false} ({false / len(mine):.0%}), z median {statistics.median(r['shuffled'][which][1] for r in mine):5.1f}, highest {max(r['shuffled'][which][1] for r in mine):5.1f}")
    print("\n  folding, other cases (syllable table)")
    mine = [r for r in rows if "in order" in r]
    print(f"     the text in the order of speech, no grille: found in {sum(r['in order'][0][1] >= FOUND for r in mine) // len(USUAL)} of {len(mine) // len(USUAL)}, z highest {max(r['in order'][0][1] for r in mine):.1f}")
    print("     (the other cases are tried on N = 8, 12, 16 ... 200 only, so 9 and 25 are found as 36 and 100)")
    for case in ("unfinished, pages known", "unfinished, pages not known", "filled down the columns", "a word lost in every second block"):
        for cells in USUAL:
            here = [r for r in mine if r["cells"] == cells]
            right = sum(r[case][0][0] % cells == 0 and r[case][0][1] >= FOUND for r in here)
            print(f"     {case:<34} N {cells:>3}: right N or its multiple in {right:>2} of {len(here)} ({right / len(here):.0%}), z median {statistics.median(r[case][0][1] for r in here):6.1f}")
    print("\n  the machines (syllable table), folding")
    for machine in ("G2 pieces 6x6", "G3 strip 2x8", "G4 size by sheet"):
        here = [r for r in machines if r["machine"] == machine]
        for view in ("words", "pieces"):
            if view in here[0]:
                print(f"     {machine:<18}{view:<7}: best N {Counter(r[view][0][0] for r in here).most_common(4)}, z median {statistics.median(r[view][0][1] for r in here):6.1f}, at least {FOUND} in {sum(r[view][0][1] >= FOUND for r in here)} of {len(here)}")
    print("\n  the older measure: bits added by the word `gap` places back, above the page shuffled (gaps 1 2 3 4 6 8 12), median over the texts")
    print("     in the order of speech   " + " ".join(f"{statistics.median(r['gaps in order'][k] for r in mine if 'gaps in order' in r):6.3f}" for k in range(7)))
    for cells in USUAL:
        here = [r for r in mine if r["cells"] == cells]
        print(f"     grille of {cells:>3} cells      " + " ".join(f"{statistics.median(r['gaps'][k] for r in here):6.3f}" for k in range(7)) + "   lowest of the highest gap value: " + f"{min(max(r['gaps']) for r in here):.3f}")
    shown = next(r for r in rows if "profile" in r)
    kept["text"] = {"name": shown["name"], "profile": shown["profile"], "periodogram": shown["periodogram"], "curve": shown["curve"]}


def views(pages: list) -> dict[str, list]:
    """
    A hand seen as whole words, words without the beginning, cores, and front piece against back piece.
    """
    word = lambda w: "".join(w)
    tail = lambda w: "".join(split(w)[1] + split(w)[2]) or "-"
    core = lambda w: "".join(split(w)[1]) or "-"
    return {"whole words": (word, word), "without beginning": (tail, tail), "cores": (core, core), "front against back piece": (front_piece, back_piece)}


def front_piece(word: tuple[str, ...]) -> str:
    slots = cut(word)
    return three(slots)[0] or "-" if slots else "?" + "".join(word)


def back_piece(word: tuple[str, ...]) -> str:
    slots = cut(word)
    return three(slots)[1] + three(slots)[2] or "-" if slots else "?" + "".join(word)


def arranged(pages: list, mode: str, first, second) -> tuple[list[Unit], list[list[int]] | None]:
    lines = lambda page: [line for paragraph in page for line in paragraph]
    if mode == "whole hand":
        groups = [[w for page in pages for line in lines(page) for w in line]]
    elif mode == "paragraph":
        groups = [[w for line in paragraph for w in line] for page in pages for paragraph in page]
    else:
        groups = [[w for line in lines(page) for w in line] for page in pages]
    starts = None
    if mode == "line":
        starts = []
        for page in pages:
            at, mine = 0, []
            for line in lines(page):
                mine.append(at)
                at += len(line)
            starts.append(mine)
    numbers_a = numbered([[first(w) for group in groups for w in group]])[0]
    numbers_b = numbered([[second(w) for group in groups for w in group]])[0]
    units, at = [], 0
    for group in groups:
        units.append((numbers_a[at : at + len(group)], numbers_b[at : at + len(group)]))
        at += len(group)
    return units, starts


def hand_scan(job: tuple[str, str, str]) -> dict:
    hand, view, mode = job
    pages = manuscript_lines()[hand]
    first, second = views(pages)[view]
    shifts = [d for d in range(-12, 13) if d] if "piece" in view else list(range(1, SHIFTS + 1))
    units, starts = arranged(pages, mode, first, second)
    curve = scan(units, shifts, starts, spectrum=mode == "whole hand")
    rng = random.Random(hand + view + mode)
    mixed_pages = []
    for page in pages:
        words = [w for paragraph in page for line in paragraph for w in line]
        rng.shuffle(words)
        at, out = 0, []
        for paragraph in page:
            out.append([])
            for line in paragraph:
                out[-1].append(words[at : at + len(line)])
                at += len(line)
        mixed_pages.append(out)
    mixed_units, _ = arranged(mixed_pages, mode, first, second)
    row = {"hand": hand, "view": view, "mode": mode, "best": [best(curve, which) for which in (0, 1)], "mixed": [best(scan(mixed_units, shifts, starts, spectrum=mode == "whole hand"), which) for which in (0, 1)]}
    row["curve"] = {str(p): round(v[0], 2) for p, v in curve.items()}
    period = row["best"][0][0]
    values, valid = scores(units, shifts)
    row["profile"] = np.round(folded(values, valid, residues([len(a) for a, _ in units], period, starts), period), 2).tolist()
    row["squares"] = {str(cells): round(curve[cells][0], 2) if cells in curve else float("nan") for cells in (9, 16, 25, 36, 64, 100, 144)}
    if mode == "whole hand":
        row["periodogram"] = np.round(periodogram(values, valid), 2).tolist()
    return row


def manuscript(kept: dict) -> None:
    modes = ("whole hand", "page", "paragraph", "line")
    jobs = [(hand, view, mode) for hand in "123" for view in ("whole words", "without beginning", "front against back piece") for mode in modes]
    rows = [json.loads(line) for line in HANDS.read_text().splitlines()] if HANDS.exists() else []
    done = {(r["hand"], r["view"], r["mode"]) for r in rows}
    with Pool(2) as pool, HANDS.open("a") as store:
        for row in pool.imap_unordered(hand_scan, [j for j in jobs if j not in done]):
            rows.append(row)
            store.write(json.dumps(row) + "\n")
            store.flush()
    rows.sort(key=lambda r: (r["hand"], r["view"], modes.index(r["mode"])))
    print(f"\n  the manuscript, paragraph text, N tried from {PERIODS[0]} to {PERIODS[-1]}: the best N by folding, its z, and how far it stands above the other N; the same for the page shuffled")
    for row in rows:
        period, z, above = row["best"][0]
        mixed = row["mixed"][0]
        spectrum = row["best"][1]
        found = f"spectrum: N {spectrum[0]:>3} z {spectrum[1]:5.1f}" if row["mode"] == "whole hand" else "spectrum: only for the whole hand"
        print(f"     hand {row['hand']}  {row['view']:<25}{row['mode']:<11} best N {period:>3}  z {z:5.1f}  above the others {above:4.1f}   shuffled: N {mixed[0]:>3} z {mixed[1]:5.1f}   {found}   z at 9/16/25/36/64/100/144: " + " ".join(f"{row['squares'][str(c)]:5.1f}" for c in (9, 16, 25, 36, 64, 100, 144)))
    print("\n  front against back piece, without what the start of a paragraph or a line brings: best N, z, and z at 9/16/25/36")
    shifts = [d for d in range(-12, 13) if d]
    hands = manuscript_lines()
    for hand in "123":
        pages = hands[hand]
        units, _ = arranged([[paragraph[1:] for paragraph in page if len(paragraph) > 1] for page in pages], "paragraph", front_piece, back_piece)
        curve = scan(units, shifts)
        print(f"     hand {hand}  paragraphs without their first line: best N {best(curve, 0)[0]:>3}  z {best(curve, 0)[1]:5.1f}   " + " ".join(f"{curve[c][0]:5.1f}" for c in USUAL))
        units, starts = arranged(pages, "line", front_piece, back_piece)
        curve = scan(units, shifts, [[start + 1 for start in line] for line in starts])
        print(f"     hand {hand}  blocks from the second word of a line: best N {best(curve, 0)[0]:>3}  z {best(curve, 0)[1]:5.1f}   " + " ".join(f"{curve[c][0]:5.1f}" for c in USUAL))
    kept["manuscript"] = [{k: row[k] for k in ("hand", "view", "mode", "best", "curve", "profile") if k in row} | ({"periodogram": row["periodogram"]} if "periodogram" in row and row["view"] == "whole words" else {}) for row in rows if row["view"] in ("whole words", "front against back piece")]


if __name__ == "__main__":
    main()
