"""
Is there a turning grille whose size changes by sheet? The period test folded from the start of every unit.
(RemoteFox, 5 Oct 2026; the test the review docs/pozorovani/recenze_2026-10-06.md, finding 1, asked for)

Question. Neighbouring words of the manuscript do not follow each other. The one known mechanism that hides the
order of a real text is a rearrangement: a turning grille of N cells, a word in every cell, N changed by the
sheet (machine S1). The old period test (scripts/grille_test.py) folded a whole hand with one N, tried only
N = 8, 12, 16... and had no control that keeps the place of a word in its line. Here the text is folded from
the start of every unit, every N from 4 to 40 is tried, and N may differ by sheet.

Measure (the one of scripts/grille_test.py, its functions are imported). Words are numbered by rank of frequency
in the hand (the 1999 commonest; the rest and the unreadable words are 0 and score nothing, but keep their place
in the count). The table of neighbours says for every pair of words how much more often the second stands 1 to
24 places after the first than their counts give. The score of a place p and a shift d is the table value of
the pair (word at p, word at p + d), pairs inside one unit only. Folding: the scores are summed by the place of
p in its block of N words, blocks counted from the start of the unit (what does not fill a block is dropped).
The measure is the chi-square of that folded profile against a flat one, as standard deviations ("raw z"): it
says how much the place of a word modulo N tells about which words stand around it.
- pooled: every unit of the hand (or of a section) folded with the same N. A grille on a quarter of the sheets
  still shows, weaker.
- by sheet: the same for every sheet alone, the highest value over N taken for each sheet and the mean over the
  sheets ("N unknown per sheet").
- shared: for every N the sum over the quarter of the sheets that have that N highest, and the highest such sum
  over N (a few sizes shared by groups of sheets, which sheet has which unknown).
Each of the three is also taken with only the sizes of a square grille (9, 16, 25, 36) tried.
All are read against shuffles of the same text: the value at every N in standard deviations of the shuffles
("std"), then the highest std over N; the correction for the choice of N is that every shuffle goes through the
same choice (p = share of shuffles with a highest value at least as high; z = distance in their deviations).

Units, where the count starts again: a sheet (quire and bifolio, pages in the order of the book), a side of a
sheet (the two pages that lie side by side on the flat sheet, left one first), a page, a paragraph, a block
from the start of a line (the next block starts at the first line start after the block before), and a page
read down its columns (first words of all lines, then second words...). Every unit also counted from its end
("reverse"). N is one for the hand (pooled) or free by sheet. Sections: the sheets of a hand by their kind of
page (the kind most of their words stand on).

Forms of the text (scripts/corpus.py; free variants t/k, f/p, sh/ch, ii/i merged in all):
- written: a cell is a word as transcribed, every space counts, also the uncertain ones,
- sure spaces: only the certain spaces count (words across a comma of the transliteration are one cell),
- clean: as written, without the extra letter of the first word of a line; noise words keep their place,
- careful, loose, standing: glued words cut by the three rules; a cell is a word of the pattern.
Views: whole words, and bodies (the word without its beginning, which S1 adds only when copying out).

Nulls (controls), 30 of each:
- place: words dealt again inside the page among places of the same class: the place from the start of the
  piece of writing (a line, or a part of a line beside a drawing), last word of the piece or not, first word
  of a paragraph. Holds what the place in the line makes (FAKTA E23, A21, A26, A35) and the fashion of a page.
- sheet: words dealt again freely inside the sheet. Holds only the fashion of the sheet.

Power (mode power), on texts where the answer is known, laid out in the lines, pages and sheets of each hand:
a real text (words as they are: arm L; written through the list of S1: arm S) and the words of the hand itself
shuffled inside the sheet (arm M, where nothing may show), through a grille whose size goes with the sheet
(9, 16, 25, 36; or 12, 15, 20, 28), the last square of a sheet unfinished. Then nothing more; 1, 2, 3 words
lost or added per sheet at random places; 15 % of the spaces inside lines left out (the manuscript: 17.9 % of
the written words are two) and the text then cut with the measured error rates of the careful rule (87.5 % of
the glued places come back, 1.8 % of the words are cut beside) and of the loose rule (88.5 %, 8.9 %); the rules
themselves cannot be run on a text that is not the manuscript (on S1 they cut its abbreviated words); a new
cut of the grille on every sheet; the square copied out by columns; only a few sheets; no grille at all.
Reported: how often the highest N is a true size, how often the text beats every shuffle, the z, and the raw z
at the true size when the sizes of the sheets are known (the number of the review).

A second look (mode look): the values that stood out in the manuscript run, with 150 shuffles and two
stricter nulls: the null by place that also keeps the words of the first line of a paragraph among first lines
(that line has p and f for k and t), and whole lines dealt again among lines of the same length inside the
page (keeps what the words of one line share; breaks a grille whose blocks are longer than a line).

Modes: power, manuscript, look (all keep finished rows in sheet_period/ and go on from there), example.

Run from data/:
  PYTHONPATH=../scripts uv run --project .. python ../scripts/sheet_period.py power > sheet_period_power_run.txt
  PYTHONPATH=../scripts uv run --project .. python ../scripts/sheet_period.py manuscript > sheet_period_run.txt
  PYTHONPATH=../scripts uv run --project .. python ../scripts/sheet_period.py example > sheet_period_example.txt
  PYTHONPATH=../scripts uv run --project .. python ../scripts/sheet_period.py look > sheet_period_look_run.txt
"""

from __future__ import annotations

import re
import json
import math
import random
import corpus
import argparse
import functools
import itertools
import statistics
import numpy as np
import machines_synthesis
from pathlib import Path
from word_parts import split
from lm_gain import read_text
from grille_test import scores
from collections import Counter
from pages import voynich_pages
from multiprocessing import Pool
from dataclasses import dataclass
from grille_test import VOCABULARY
from machines_grille import grille
from machines_grille import filling
from machines_grille import positions

STORE = Path("sheet_period")
PERIODS = tuple(range(4, 41))
SHIFTS = list(range(1, 25))
HANDS = ("1", "2", "3")
FORMS = {
    "written": ((), False),
    "sure spaces": ((), True),
    "clean": (("noise", "letters"), False),
    "careful": (("noise", "letters", "careful"), False),
    "loose": (("noise", "letters", "loose"), False),
    "standing": (("noise", "letters", "standing"), False),
}
VIEWS = ("words", "bodies")
RESTARTS = ("sheet", "side of a sheet", "page", "paragraph", "line block", "page by columns")
DIRECTIONS = ("forward", "reverse")
NULLS = ("place", "sheet")
STRICT_NULLS = ("first line", "lines")
LOOK_SHUFFLES = 150
LOOKS = (
    ("3", "loose", "bodies", "paragraph"),
    ("3", "careful", "bodies", "paragraph"),
    ("2", "careful", "words", "paragraph"),
    ("2", "loose", "words", "side of a sheet"),
    ("1", "loose", "bodies", "sheet"),
    ("3", "sure spaces", "words", "line block"),
    ("2", "loose", "bodies", "page"),
    ("1", "clean", "bodies", "sheet"),
    ("3", "sure spaces", "words", "sheet"),
    ("1", "written", "words", "side of a sheet"),
    ("1", "sure spaces", "words", "page"),
)
PRIMARY = "sheet forward"
SHUFFLES = 30
POWER_SHUFFLES = 20
WORKERS = 2
LEAST_BLOCKS = 6
LEAST_POOLED = 8
PLACE_CAP = 15
SECTION_WORDS = 1500
SQUARES = (3, 4, 5, 6)
STRIPS = ((2, 6), (3, 5), (4, 5), (4, 7))
USUAL = (9, 16, 25, 36)
TEXTS = (
    "latin_herbarium_egerton747",
    "tagalog_bible_nt_1905",
    "albanian_buzuku_meshari",
    "italian_boccaccio_comento_inferno",
    "oldczech_bible_kladrubska_pentateuch",
    "enhg_rationale_divinorum_officiorum",
)
CONDITIONS = {
    "grille": {},
    "1 word lost or added per sheet": {"events": 1},
    "2 words lost or added per sheet": {"events": 2},
    "3 words lost or added per sheet": {"events": 3},
    "no grille, the order of speech": {"sizes": None},
    "sizes 12, 15, 20, 28": {"sizes": "strips"},
    "a new cut on every sheet": {"fresh": True},
    "copied out by columns": {"columns": True},
    "glued and cut": {"glued": True},
    "4 sheets": {"sheets": 4},
    "8 sheets": {"sheets": 8},
    "16 sheets": {"sheets": 16},
}
ARMS = {
    "L": ("grille", "1 word lost or added per sheet", "2 words lost or added per sheet", "3 words lost or added per sheet", "no grille, the order of speech"),
    "S": tuple(CONDITIONS),
    "M": ("grille",),
}
GLUED = 0.18
CUTS = {"glued, as written": (0.0, 0.0), "glued, cut as the careful rule": (0.875, 0.018), "glued, cut as the loose rule": (0.885, 0.089)}
MIXED_SEEDS = ("mixed 1", "mixed 2", "mixed 3", "mixed 4")
PRIMARY_Z = 3.4
ANY_Z = 4.0
EXAMPLE = "aqua vitae bis in die recipe radicem et folia salviae"
SHOWN_LINE = ("f34v", "6")

Word = tuple[str, ...]
Cell = Word | str | None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("power", "manuscript", "example", "look"))
    chosen = parser.parse_args()
    STORE.mkdir(exist_ok=True)
    if chosen.mode == "power":
        power()
    elif chosen.mode == "manuscript":
        manuscript()
    elif chosen.mode == "example":
        example()
    else:
        look()


def power() -> None:
    jobs = [(hand, arm, text, condition) for hand in HANDS for arm, conditions in ARMS.items() for text in (MIXED_SEEDS if arm == "M" else TEXTS) for condition in conditions if fits_hand(hand, condition)]
    rows = finished(STORE / "power.jsonl", planted_trial, jobs)
    print(f"POWER: a grille planted in the layout of every hand; N tried {PERIODS[0]} to {PERIODS[-1]}, units = sheets, {POWER_SHUFFLES} shuffles by place inside the page for every trial")
    print("arm L = words of a real text; arm S = the same text written through the list of S1 (view bodies); arm M = the words of the hand shuffled inside the sheet (nothing may show)")
    print("columns: trials | pooled: best N is a true size | pooled beats every shuffle | pooled z median (lowest..highest) | by sheet: beats every shuffle | by sheet z median | sheets whose own best N is their true size | shared: best N is a true size | shared: true sizes among the four highest N (mean) | shared beats every shuffle | shared z median (lowest..highest) | sizes known: raw z at the true size, median (lowest..highest) | the same in deviations of the shuffles")
    for hand in HANDS:
        skeleton = Layout(manuscript_rows(hand, "written"))
        print(f"\nhand {hand}: {len(skeleton.sheets)} sheets, {len(skeleton.words)} words; words per sheet {told_range([b - a for a, b in skeleton.runs(skeleton.sheet)])}")
        for arm in ARMS:
            for label in power_labels(arm):
                mine = [r for r in rows if r["hand"] == hand and r["arm"] == arm and r["label"] == label]
                if mine:
                    print(f"  {arm} {label:<34}" + told_power(mine))
    print("\nwhat gluing and cutting do to the count (arm S, per sheet): " + told_glue(rows))
    print("\nhighest N of the pooled test in the trials 'no grille, the order of speech' and in arm M (a false size): " + ", ".join(f"{r['arm']} hand {r['hand']} N {r['pooled N']} z {r['pooled z']:+.1f}" for r in rows if r["label"] == "no grille, the order of speech" or r["arm"] == "M"))


def fits_hand(hand: str, condition: str) -> bool:
    wanted = CONDITIONS[condition].get("sheets")
    return wanted is None or wanted < len({r.sheet for r in manuscript_rows(hand, "written")})


def power_labels(arm: str) -> list[str]:
    out = []
    for condition in ARMS[arm]:
        out += list(CUTS) if condition == "glued and cut" else [condition]
    return out


def told_power(rows: list[dict]) -> str:
    n = len(rows)
    known = [z for r in rows for z in r["known raw"] if not math.isnan(z)]
    known_std = [z for r in rows for z in r["known std"] if not math.isnan(z)]
    right = statistics.fmean(r["sheets right"] for r in rows)
    out = f"{n} | {sum(r['pooled true'] for r in rows)}/{n} | {sum(r['pooled p'] <= 1 / (POWER_SHUFFLES + 1) for r in rows)}/{n} | {told_spread([r['pooled z'] for r in rows])} | "
    out += f"{sum(r['sheets p'] <= 1 / (POWER_SHUFFLES + 1) for r in rows)}/{n} | {statistics.median(r['sheets z'] for r in rows):+5.1f} | {right:4.0%} | "
    out += f"{sum(r['shared true'] for r in rows)}/{n} | {statistics.fmean(r['shared four true'] for r in rows):.1f} | {sum(r['shared p'] <= 1 / (POWER_SHUFFLES + 1) for r in rows)}/{n} | {told_spread([r['shared z'] for r in rows])} | "
    out += f"{told_spread(known)} | {told_spread(known_std)}" if known else "- | -"
    usual = [r["usual"] for r in rows]
    return out + f" || only 9, 16, 25, 36 tried: pooled beats every shuffle {sum(u['pooled p'] <= 1 / (POWER_SHUFFLES + 1) for u in usual)}/{n}, z {told_spread([u['pooled z'] for u in usual])}; by sheet {sum(u['sheets p'] <= 1 / (POWER_SHUFFLES + 1) for u in usual)}/{n}, z {told_spread([u['sheets z'] for u in usual])}; shared {sum(u['shared p'] <= 1 / (POWER_SHUFFLES + 1) for u in usual)}/{n}, z {told_spread([u['shared z'] for u in usual])}"


def told_spread(values: list[float]) -> str:
    return f"{statistics.median(values):+5.1f} ({min(values):+.1f}..{max(values):+.1f})"


def told_range(values: list[int]) -> str:
    return f"{min(values)} to {max(values)}, median {statistics.median(values):.0f}"


def told_glue(rows: list[dict]) -> str:
    mine = [r for r in rows if "glue" in r]
    if not mine:
        return "no rows"

    out = []
    for label in CUTS:
        here = [r["glue"] for r in mine if r["label"] == label]
        out.append(f"{label}: glued {statistics.median(g['glued share'] for g in here):.1%} of the spaces, places where the count is off {statistics.median(g['off per sheet'] for g in here):.0f} per sheet (median), {statistics.median(g['off per 300'] for g in here):.1f} per 300 words")
    return "; ".join(out)


def planted_trial(job: tuple[str, str, str, str]) -> list[dict]:
    """
    One text planted in the layout of one hand under one condition, measured against its own shuffles.
    """
    hand, arm, text, condition = job
    plan = CONDITIONS[condition]
    skeleton = sorted_rows(manuscript_rows(hand, "written"))
    rng = random.Random(" ".join(job))
    cells = plain_cells(hand, arm, text, skeleton)
    rows, sizes = through_grille(skeleton, cells, plan, random.Random(f"{text} windows"), rng)
    if plan.get("sheets"):
        names = list(dict.fromkeys(r.sheet for r in rows))
        kept = {names[round(k)] for k in np.linspace(0, len(names) - 1, plan["sheets"])}
        rows = [r for r in rows if r.sheet in kept]

    view = "bodies" if arm == "S" else "words"
    found = []
    if arm == "S":
        rows = copied_out(rows, random.Random(" ".join(job) + " copy"))
    if plan.get("glued"):
        for label, cut_rows, glue in glued_and_cut(rows, rng):
            found.append((label, cut_rows, glue))
    else:
        found.append((condition, rows, None))

    out = []
    for label, text_rows, glue in found:
        if arm == "S":
            text_rows = [r.with_words([corpus.glyphs_of(w, True) for w in r.words]) for r in text_rows]
        row = {"hand": hand, "arm": arm, "text": text, "condition": condition, "label": label, **trial_numbers(Layout(text_rows), view, sizes, " ".join(job) + label)}
        if glue:
            row["glue"] = glue
        out.append(row)
    return out


def plain_cells(hand: str, arm: str, text: str, skeleton: list[Row]) -> list[str]:
    """
    The words that go into the windows: of a real text, of the same text as bodies of the list of S1, or the
    words of the hand shuffled inside every sheet.
    """
    count = sum(len(r.words) for r in skeleton)
    if arm == "M":
        rng = random.Random(f"{hand} {text}")
        out = []
        for _, rows in itertools.groupby(skeleton, key=lambda r: r.sheet):
            words = ["".join(w) if w else "?" for r in rows for w in r.words]
            rng.shuffle(words)
            out += words
        return out

    plain = [w for w in read_text(text) if w][:count]
    if len(plain) < count:
        raise ValueError(f"{text} has {len(plain)} words, hand {hand} needs {count}")

    if arm == "L":
        return plain

    writer = machines_synthesis.Writer("S1", plain, random.Random(text + "S1"))
    return [writer.body(word, k, False) for k, word in enumerate(plain)]


def through_grille(skeleton: list[Row], cells: list[str], plan: dict, cutting: random.Random, rng: random.Random) -> tuple[list[Row], dict[str, int]]:
    """
    The cells written sheet by sheet through a grille whose size goes with the sheet, with words lost or added
    after it, laid into the pieces of writing of the sheet. Also the true size of every sheet.
    """
    shapes = [] if plan.get("sizes", "squares") is None else STRIPS if plan.get("sizes") == "strips" else [(s, s) for s in SQUARES]
    orders = [window_order(shape, cutting, plan.get("columns", False)) for shape in shapes]
    out, sizes, at = [], {}, 0
    for n, (name, group) in enumerate(itertools.groupby(skeleton, key=lambda r: r.sheet)):
        rows = list(group)
        count = sum(len(r.words) for r in rows)
        written = cells[at : at + count]
        at += count
        if orders:
            order = window_order(shapes[n % len(shapes)], rng, plan.get("columns", False)) if plan.get("fresh") else orders[n % len(orders)]
            sizes[name] = len(order)
            written = squares_of_a_sheet(written, order)
        for _ in range(plan.get("events", 0)):
            place = rng.randrange(len(written))
            if rng.random() < 0.5:
                del written[place]
            else:
                written.insert(place, rng.choice(written))
        out += laid_into(rows, written)
    return out, sizes


def window_order(shape: tuple[int, int], rng: random.Random, columns: bool) -> list[int]:
    """
    The place in the block that the first, second... written word lands on. A square is turned by quarters, a
    strip end for end and over; with columns the block is copied out down its columns, not along its rows.
    """
    rows, width = shape
    kind = "square" if rows == width else "strip"
    order = filling(kind, rows, width, grille(kind, rows, width, rng, apart=True))
    return [(place % width) * rows + place // width for place in order] if columns else order


def squares_of_a_sheet(words: list[str], order: list[int]) -> list[str]:
    """
    As machines_synthesis.grilled: full squares one after another; the last square of the sheet stays
    unfinished, its words go into the first windows and the empty cells are skipped in the copy.
    """
    size = len(order)
    full = len(words) // size * size
    out = []
    for at in range(0, full, size):
        square = [""] * size
        for k, place in enumerate(order):
            square[place] = words[at + k]
        out += square
    last = dict(zip(order, words[full:]))
    return out + [last[place] for place in sorted(last)]


def laid_into(rows: list[Row], words: list[str]) -> list[Row]:
    out, at = [], 0
    for k, row in enumerate(rows):
        end = len(words) if k == len(rows) - 1 else at + len(row.words)
        if words[at:end]:
            out.append(row.with_words(words[at:end]))
        at = end
    return out


def copied_out(rows: list[Row], rng: random.Random) -> list[Row]:
    """
    The copying of S1 (machines_synthesis.lay): the beginning of a word from the table of the seam by the last
    glyph of the word before, the first word of a piece from the table of line starts, the first word of a
    paragraph with p or t, a closing r of the last word written as m.
    """
    table = machines_synthesis.sheet()
    out = []
    for row in rows:
        line: list[str] = []
        for k, body in enumerate(row.words):
            glyph = machines_synthesis.first_glyph(body)
            if k == 0 and row.opens:
                begin = rng.choice("ppt")
            elif k == 0:
                begin = machines_synthesis.beginning(table.start, glyph, {}, glyph, rng)
            else:
                begin = machines_synthesis.beginning(table.seam, (machines_synthesis.last_glyph(line[-1]), glyph), table.inside, glyph, rng)
            line.append(begin + body)
        if line[-1].endswith("r"):
            line[-1] = line[-1][:-1] + "m"
        out.append(row.with_words(line))
    return out


def glued_and_cut(rows: list[Row], rng: random.Random) -> list[tuple[str, list[Row], dict]]:
    """
    The text with GLUED of the spaces inside its pieces of writing left out (never two in a row), then as it
    stands and cut with the measured error rates of the two rules of the manuscript: the share of glued places
    that come back, and the share of whole words cut in two beside. With it how far the count of words is off.
    """
    glued_after = []
    for row in rows:
        joins, before = [], False
        for _ in row.words[1:]:
            before = not before and rng.random() < GLUED
            joins.append(before)
        glued_after.append(joins + [False])

    words = sum(len(r.words) for r in rows)
    sheets = len({r.sheet for r in rows})
    out = []
    for label, (back, beside) in CUTS.items():
        made, off = [], 0
        for row, joins in zip(rows, glued_after):
            line: list[str] = []
            joined = False
            for word, glue in zip(row.words, joins):
                if joined:
                    line[-1] += word
                elif len(word) > 1 and not glue and rng.random() < beside:
                    line += [word[: len(word) // 2], word[len(word) // 2 :]]
                    off += 1
                else:
                    line.append(word)
                joined = glue and rng.random() >= back
                off += joined
            made.append(row.with_words(line))
        out.append((label, made, {"glued share": sum(map(sum, glued_after)) / words, "off per sheet": off / sheets, "off per 300": 300 * off / words}))
    return out


def trial_numbers(layout: Layout, view: str, sizes: dict[str, int], seed: str) -> dict:
    """
    The planted text against its shuffles by place: the pooled test, the test by sheet, and the raw value at
    the true size over the sheets of that size.
    """
    true = sorted(set(sizes.values()))
    groups = [("all", np.ones(len(layout.sheets), dtype=bool))] + [(f"size {size}", np.array([sizes.get(name) == size for name in layout.sheets])) for size in true]
    numbers = numbered(layout.words, view)
    rng = np.random.default_rng(abs(hash_of(seed)))
    real = measured(numbers, layout, ("sheet",), ("forward",), groups)[PRIMARY]
    mixed = [measured(dealt(numbers, layout.classes("place"), rng), layout, ("sheet",), ("forward",), groups)[PRIMARY] for _ in range(POWER_SHUFFLES)]
    pooled = against(real[0][0][None, :], np.array([m[0][0][None, :] for m in mixed]))
    by_sheet = against(real[1], np.array([m[1] for m in mixed]))
    best = [PERIODS[k] for k in np.nanargmax(np.where(np.isnan(by_sheet["std"]).all(1, keepdims=True), 0, by_sheet["std"]), 1)]
    ranked = [PERIODS[k] for k in np.argsort(-np.nan_to_num(pooled["std"][0], nan=-99))]
    out = {"words": len(layout.words), "sheets": len(layout.sheets), "pooled N": ranked[0], "pooled true": ranked[0] in true, "four highest true": len(set(ranked[: len(true)]) & set(true)), "pooled p": pooled["p"], "pooled z": pooled["z"]}
    ranked_shared = [PERIODS[k] for k in np.argsort(-by_sheet["shared by N"])]
    out.update({"shared N": by_sheet["shared N"], "shared true": by_sheet["shared N"] in true, "shared four true": len(set(ranked_shared[: len(true)]) & set(true)), "shared p": by_sheet["shared p"], "shared z": by_sheet["shared z"]})
    out["usual"] = usual_sizes(real[0][0][None, :], np.array([m[0][0][None, :] for m in mixed]), real[1], np.array([m[1] for m in mixed]))
    out.update({"sheets p": by_sheet["p"], "sheets z": by_sheet["z"], "sheets right": float(np.mean([sizes.get(name) == n for name, n in zip(layout.sheets, best)])) if sizes else 0.0})
    out["known raw"], out["known std"] = [], []
    for g, size in enumerate(true, start=1):
        at = PERIODS.index(size)
        values = np.array([m[0][g][at] for m in mixed])
        out["known raw"].append(float(real[0][g][at]))
        out["known std"].append(float((real[0][g][at] - values.mean()) / (values.std() or 1e-9)))
    return out


def manuscript() -> None:
    jobs = [(hand, form, view, SHUFFLES) for hand in HANDS for form in FORMS for view in VIEWS]
    rows = finished(STORE / "manuscript.jsonl", manuscript_trial, jobs)
    print(f"THE MANUSCRIPT: folded from the start of every unit, N {PERIODS[0]} to {PERIODS[-1]}, {SHUFFLES} shuffles for each null")
    print("pooled = one N for all units; std = raw z in deviations of the shuffles; highest std over N with p (share of shuffles as high) and z")
    print("by sheet = mean over the sheets of every sheet's highest std over N, with p and z; then the sheets that beat every shuffle of their own")
    for row in rows:
        report_hand(row)
    digest(rows)


def report_hand(row: dict) -> None:
    print(f"\n\nhand {row['hand']}, {row['form']}, {row['view']}: {row['words']} words, {row['scoring']} of them among the {VOCABULARY - 1} commonest; {row['sheets']} sheets; sections {row['sections']}; shuffle by place moves {row['moved']:.0%} of the words")
    for test in row["tests"]:
        if test["group"] != "all":
            continue

        usual = " ".join(f"{test['std'][PERIODS.index(n)]:+5.1f}" for n in USUAL)
        line = f"  {test['restart'] + ' ' + test['direction']:<26}{test['null']:<6} pooled: raw best N {test['raw N']:>2} z {test['raw z']:5.1f}; std highest at N {test['N']:>2} {test['std max']:+5.1f} (p {test['p']:.2f}, z {test['z']:+5.1f}); std at 9/16/25/36 {usual}"
        line += f" | by sheet: {test['sheet mean']:+5.2f} (p {test['sheet p']:.2f}, z {test['sheet z']:+5.1f}); beat every shuffle {test['sheets alone']} of {test['sheets tried']}; shared: N {test['shared N']:>2} (p {test['shared p']:.2f}, z {test['shared z']:+5.1f}); best N by sheet: {told_sizes(test['sheet N'])}"
        usual = test["usual"]
        line += f" | only 9, 16, 25, 36: pooled z {usual['pooled z']:+5.1f} (p {usual['pooled p']:.2f}), by sheet z {usual['sheets z']:+5.1f} (p {usual['sheets p']:.2f}), shared N {usual['shared N']:>2} z {usual['shared z']:+5.1f} (p {usual['shared p']:.2f})"
        print(line)
    print("  sections, pooled (units = sheets and pages, forward, null by place):")
    for test in row["tests"]:
        if test["group"] != "all" and test["direction"] == "forward" and test["null"] == "place" and test["restart"] in ("sheet", "page"):
            print(f"    {test['group']:<4}{test['restart']:<8} raw best N {test['raw N']:>2} z {test['raw z']:5.1f}; std highest at N {test['N']:>2} {test['std max']:+5.1f} (p {test['p']:.2f}, z {test['z']:+5.1f})")
    print(f"  profile, units = sheets, forward, std at N = {PERIODS[0]}..{PERIODS[-1]}:")
    for test in row["tests"]:
        if test["group"] == "all" and test["restart"] + " " + test["direction"] == PRIMARY:
            print(f"    {test['null']:<6}" + " ".join(f"{v:+5.1f}" for v in test["std"]))
    print(f"  what the place in the line makes alone (shuffles by place measured against shuffles inside the sheet, units = sheets, forward): std at the highest N, mean {row['place alone'][0]:+.1f}, highest {row['place alone'][1]:+.1f}; line block forward: mean {row['place alone'][2]:+.1f}, highest {row['place alone'][3]:+.1f}")


def told_sizes(sizes: list[int]) -> str:
    return " ".join(f"{n}×{k}" if k > 1 else f"{n}" for n, k in sorted(Counter(sizes).items(), key=lambda item: (-item[1], item[0]))[:8])


def digest(rows: list[dict]) -> None:
    tests = [(row, test) for row in rows for test in row["tests"]]
    primary = [(row, test) for row, test in tests if test["restart"] + " " + test["direction"] == PRIMARY and test["null"] == "place" and test["group"] == "all"]
    print(f"\n\nDIGEST\n  primary tests (units = sheets, forward, whole hand, null by place): {len(primary)} pooled and {len(primary)} by sheet")
    for name, key_p, key_z in (("pooled", "p", "z"), ("by sheet", "sheet p", "sheet z"), ("shared", "shared p", "shared z")):
        values = [test[key_z] for _, test in primary]
        print(f"    {name:<9} z: median {statistics.median(values):+.2f}, lowest {min(values):+.2f}, highest {max(values):+.2f}; p at most 0.05 in {sum(test[key_p] <= 0.05 for _, test in primary)} of {len(primary)} (chance {0.05 * len(primary):.1f}); z at least {PRIMARY_Z} in {sum(v >= PRIMARY_Z for v in values)}")
    for name in ("pooled", "sheets", "shared"):
        values = [test["usual"][f"{name} z"] for _, test in primary]
        print(f"    only 9, 16, 25, 36, {name:<7} z: median {statistics.median(values):+.2f}, lowest {min(values):+.2f}, highest {max(values):+.2f}; p at most 0.05 in {sum(test['usual'][f'{name} p'] <= 0.05 for _, test in primary)} of {len(primary)}; z at least {PRIMARY_Z} in {sum(v >= PRIMARY_Z for v in values)}")
    print(f"  all tests: {len(tests)} pooled and {len(tests)} by sheet")
    for name, key_p, key_z in (("pooled", "p", "z"), ("by sheet", "sheet p", "sheet z"), ("shared", "shared p", "shared z")):
        values = [test[key_z] for _, test in tests if not math.isnan(test[key_z])]
        print(f"    {name:<9} z: median {statistics.median(values):+.2f}, highest {max(values):+.2f}; p at most 0.05 in {sum(test[key_p] <= 0.05 for _, test in tests if not math.isnan(test[key_z]))} of {len(values)} (chance {0.05 * len(values):.0f}); z at least {ANY_Z} in {sum(v >= ANY_Z for v in values)}")
    for null in NULLS:
        mine = [(row, test) for row, test in tests if test["null"] == null]
        print(f"  the twelve highest pooled z against the null by {null}:")
        for row, test in sorted(mine, key=lambda item: -item[1]["z"])[:12]:
            print(f"    hand {row['hand']} {row['form']:<12}{row['view']:<7}{test['group']:<4}{test['restart'] + ' ' + test['direction']:<26} N {test['N']:>2} std {test['std max']:+5.1f} p {test['p']:.2f} z {test['z']:+5.1f}")
        print(f"  the eight highest shared z against the null by {null}:")
        for row, test in sorted((item for item in mine if item[1]["group"] == "all"), key=lambda item: -item[1]["shared z"])[:8]:
            print(f"    hand {row['hand']} {row['form']:<12}{row['view']:<7}{test['restart'] + ' ' + test['direction']:<26} N {test['shared N']:>2} p {test['shared p']:.2f} z {test['shared z']:+5.1f}; best N by sheet: {told_sizes(test['sheet N'])}")
        print(f"  the eight highest z by sheet against the null by {null}:")
        for row, test in sorted((item for item in mine if not math.isnan(item[1]["sheet z"]) and item[1]["group"] == "all"), key=lambda item: -item[1]["sheet z"])[:8]:
            print(f"    hand {row['hand']} {row['form']:<12}{row['view']:<7}{test['restart'] + ' ' + test['direction']:<26} mean {test['sheet mean']:+5.2f} p {test['sheet p']:.2f} z {test['sheet z']:+5.1f}; best N by sheet: {told_sizes(test['sheet N'])}")
    favoured = Counter(test["N"] for _, test in primary)
    print("  N of the highest pooled std in the primary tests: " + told_sizes(list(favoured.elements())))


def manuscript_trial(job: tuple[str, str, str, int]) -> list[dict]:
    """
    One hand in one form and view: every unit and direction against both nulls.
    """
    hand, form, view, shuffles = job
    return [tested(hand, form, view, shuffles, NULLS, RESTARTS)]


def tested(hand: str, form: str, view: str, shuffles: int, nulls: tuple[str, ...], restarts: tuple[str, ...]) -> dict:
    layout = Layout(manuscript_rows(hand, form))
    numbers = numbered(layout.words, view)
    groups = [("all", np.ones(len(layout.sheets), dtype=bool))] + [(section, np.array([s == section for s in layout.sections])) for section in layout.large_sections()]
    rng = np.random.default_rng(abs(hash_of(" ".join((hand, form, view) + (() if nulls == NULLS else nulls + restarts)))))
    real = measured(numbers, layout, restarts, DIRECTIONS, groups)
    mixed = {null: [measured(dealt(numbers, layout.classes(null), rng), layout, restarts, DIRECTIONS, groups) for _ in range(shuffles)] for null in nulls}
    tests = []
    for key in real:
        restart, direction = key.rsplit(" ", 1)
        for null in nulls:
            by_sheet = against(real[key][1], np.array([m[key][1] for m in mixed[null]]))
            tried = ~np.isnan(by_sheet["std"]).all(1)
            best = [PERIODS[k] for k in np.nanargmax(by_sheet["std"][tried], 1)] if tried.any() else []
            for g, (group, _) in enumerate(groups):
                pooled = against(real[key][0][g][None, :], np.array([m[key][0][g][None, :] for m in mixed[null]]))
                raw = np.nan_to_num(real[key][0][g], nan=-99)
                test = {"restart": restart, "direction": direction, "null": null, "group": group, "raw N": PERIODS[int(raw.argmax())], "raw z": float(raw.max())}
                test.update({"std": [round(float(v), 2) for v in np.nan_to_num(pooled["std"][0])], "N": PERIODS[int(np.nan_to_num(pooled["std"][0], nan=-99).argmax())], "std max": pooled["highest"], "p": pooled["p"], "z": pooled["z"]})
                test.update({"shared N": by_sheet["shared N"], "shared p": by_sheet["shared p"], "shared z": by_sheet["shared z"]})
                test.update({"sheet mean": by_sheet["highest"], "sheet p": by_sheet["p"], "sheet z": by_sheet["z"], "sheets alone": int((by_sheet["alone"][tried] <= 1 / (shuffles + 1)).sum()), "sheets tried": int(tried.sum()), "sheet N": best})
                test["usual"] = usual_sizes(real[key][0][g][None, :], np.array([m[key][0][g][None, :] for m in mixed[null]]), real[key][1], np.array([m[key][1] for m in mixed[null]]))
                tests.append(test)
    alone = []
    for key in (PRIMARY, "line block forward") if nulls == NULLS else ():
        values = [against(m[key][0][0][None, :], np.array([o[key][0][0][None, :] for o in mixed["sheet"]]))["highest"] for m in mixed["place"]]
        alone += [statistics.fmean(values), max(values)]
    moved = statistics.fmean(float((dealt(numbers, layout.classes(nulls[0]), rng) != numbers).sum() / max((numbers > 0).sum(), 1)) for _ in range(3))
    return {"hand": hand, "form": form, "view": view, "shuffles": shuffles, "words": len(layout.words), "scoring": int((numbers > 0).sum()), "sheets": len(layout.sheets), "sections": dict(Counter(layout.sections)), "moved": moved, "place alone": alone, "tests": tests}


def look() -> None:
    """
    The values of the manuscript run that stood out, again with LOOK_SHUFFLES shuffles and two stricter nulls.
    """
    rows = finished(STORE / "look.jsonl", look_trial, [(*found, LOOK_SHUFFLES) for found in LOOKS])
    print(f"A SECOND LOOK at what stood out in the manuscript run: {LOOK_SHUFFLES} shuffles, two stricter nulls")
    print("first line = the null by place that also keeps the words of the first line of a paragraph among first lines")
    print("lines = whole pieces of writing dealt again among pieces of the same length inside the page (first lines among first lines): keeps the place in the line and what the words of one line share")
    for row in rows:
        print(f"\nhand {row['hand']}, {row['form']}, {row['view']}: the first null moves {row['moved']:.0%} of the words")
        for test in row["tests"]:
            line = f"  {test['group']:<4}{test['restart'] + ' ' + test['direction']:<26}{test['null']:<11} pooled: std highest at N {test['N']:>2} {test['std max']:+5.1f} (p {test['p']:.3f}, z {test['z']:+5.1f})"
            if test["group"] == "all":
                line += f" | by sheet {test['sheet mean']:+5.2f} (p {test['sheet p']:.3f}, z {test['sheet z']:+5.1f}); shared N {test['shared N']:>2} (p {test['shared p']:.3f}, z {test['shared z']:+5.1f}); best N by sheet: {told_sizes(test['sheet N'])}"
            print(line)


def look_trial(job: tuple[str, str, str, str, int]) -> list[dict]:
    hand, form, view, restart, shuffles = job
    return [tested(hand, form, view, shuffles, STRICT_NULLS, (restart,))]


def example() -> None:
    """
    A grille of nine cells on a Latin phrase, and one line of the manuscript in every form.
    """
    rng = random.Random("example")
    windows = grille("square", 3, 3, rng, apart=True)
    order = filling("square", 3, 3, windows)
    words = EXAMPLE.split()
    square = [""] * 9
    print(f"the phrase: {EXAMPLE}\nwindows cut at (row, column): {windows}; the place in the square of the 1st, 2nd... written word: {order}")
    ends = list(itertools.accumulate(len(position) for position in positions("square", 3, 3, windows)))
    for k, place in enumerate(order):
        square[place] = words[k]
        if k + 1 in ends:
            print(f"  after position {ends.index(k + 1) + 1}: " + " / ".join(" ".join(f"{w or '.':<8}" for w in square[r : r + 3]) for r in range(0, 9, 3)))
    print("copied out along the rows: " + " ".join(square))
    print(f"\nline {SHOWN_LINE[0]}.{SHOWN_LINE[1]} in every form (| = a cell; ? = a word that keeps its place but does not score):")
    for form in FORMS:
        rows = [r for r in manuscript_rows("2", form) if (r.page, r.line) == SHOWN_LINE]
        print(f"  {form:<12}" + " | ".join("".join(w) if w else "?" for r in rows for w in r.words))
    for hand in HANDS:
        print(f"\nhand {hand}: words by form: " + ", ".join(f"{form} {sum(len(r.words) for r in manuscript_rows(hand, form))}" for form in FORMS))


def finished(path: Path, work, jobs: list[tuple]) -> list[dict]:
    """
    The rows of all jobs: those kept in the file, the others computed now and added to it.
    """
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []
    done = {tuple(r["job"]) for r in rows}
    with Pool(WORKERS) as pool, path.open("a") as store:
        for job, found in pool.imap_unordered(with_job, [(work, job) for job in jobs if job not in done]):
            for row in found:
                row["job"] = list(job)
                rows.append(row)
                store.write(json.dumps(row) + "\n")
            store.flush()
    wanted = {job: k for k, job in enumerate(jobs)}
    return sorted((r for r in rows if tuple(r["job"]) in wanted), key=lambda r: wanted[tuple(r["job"])])


def with_job(task: tuple) -> tuple[tuple, list[dict]]:
    work, job = task
    return job, work(job)


def hash_of(text: str) -> int:
    return random.Random(text).getrandbits(60)


def manuscript_rows(hand: str, form: str) -> list[Row]:
    """
    The paragraph text of a hand as pieces of writing, with the sheet, side and section of their page.
    """
    return list(cached_rows(hand, form))


@functools.lru_cache(maxsize=None)
def cached_rows(hand: str, form: str) -> tuple[Row, ...]:
    layers, joined = FORMS[form]
    where = {page.name: page for page in voynich_pages()}
    out = []
    for number, paragraph in enumerate(corpus.paragraph_tokens(hands=hand)):
        for at, line in enumerate(paragraph):
            for part, tokens in itertools.groupby(line, key=lambda token: token.part):
                tokens = list(tokens)
                words = cells_of(tokens, layers, joined)
                if not words:
                    continue

                page = where[tokens[0].page]
                first_half = page.leaf < "m"
                recto = re.match(r"f\d+([rv])", page.name).group(1) == "r"
                outer = first_half == recto
                left = (not first_half) if outer else first_half
                out.append(Row(f"{page.quire}{page.sheet}", 0 if outer else 1, 0 if left else 1, page.name, number, tokens[0].locus, at == 0 and part == 1, tokens[0].picture, tuple(words)))
    return tuple(out)


def cells_of(tokens: list, layers: tuple[str, ...], joined: bool) -> list[Cell]:
    """
    The cells a run of rows of the corpus gives. A word that the form drops (unreadable, noise) stays as an
    empty cell, so that the count of words holds; with joined, words across an uncertain space are one cell.
    """
    out: list[Cell] = []
    glue = False
    for token in tokens:
        dropped = token.noise == "unreadable" or ("noise" in layers and token.noise != "-")
        found: list[Cell] = [None] if dropped else list(corpus.words_of(token, layers + ("merged",)))
        if glue and out and found:
            out[-1] = None if out[-1] is None or found[0] is None else out[-1] + found[0]
            found = found[1:]
        out += found
        glue = joined and token.after == ","
    return out


def sorted_rows(rows: list[Row]) -> list[Row]:
    """
    Sheets one after another in the order they first come in the book, the pages of a sheet in book order.
    """
    rank = {name: k for k, name in enumerate(dict.fromkeys(r.sheet for r in rows))}
    return sorted(rows, key=lambda r: rank[r.sheet])


def numbered(words: list[Cell], view: str) -> np.ndarray:
    """
    Words as numbers by rank of frequency; an empty cell and everything beyond the commonest is 0.
    """
    shown = [None if w is None else body_of(w) if view == "bodies" else w for w in words]
    rank = {w: k + 1 for k, (w, _) in enumerate(Counter(w for w in shown if w is not None).most_common(VOCABULARY - 1))}
    return np.array([rank.get(w, 0) for w in shown], dtype=np.int64)


def body_of(word: Cell) -> Cell:
    parts = split(word)
    return parts[1] + parts[2] or ("-",)


def dealt(numbers: np.ndarray, classes: list[np.ndarray], rng: np.random.Generator) -> np.ndarray:
    out = numbers.copy()
    for places in classes:
        out[places] = numbers[rng.permutation(places)]
    return out


def measured(numbers: np.ndarray, layout: Layout, restarts: tuple[str, ...], directions: tuple[str, ...], groups: list[tuple[str, np.ndarray]]) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """
    For every unit and direction: the raw z of the pooled fold for every group of sheets and every N, and the
    raw z of every sheet alone for every N (nan where the sheet has fewer than LEAST_BLOCKS blocks).
    """
    out = {}
    for restart in restarts:
        order, unit, lines = layout.stream(restart)
        mine = numbers if order is None else numbers[order]
        sheet = layout.sheet if order is None else layout.sheet[order]
        runs = layout.runs(unit)
        values, valid = scores([(mine[a:b], mine[a:b]) for a, b in runs], SHIFTS)
        for direction in directions:
            pooled = np.full((len(groups), len(PERIODS)), np.nan)
            alone = np.full((len(layout.sheets), len(PERIODS)), np.nan)
            for k, period in enumerate(PERIODS):
                residue = line_blocks(runs, lines, period, direction == "reverse", len(mine)) if restart == "line block" else blocks(runs, period, direction == "reverse", len(mine))
                pooled[:, k], alone[:, k] = folded_by_sheet(values, valid, residue, sheet, period, groups)
            out[f"{restart} {direction}"] = (pooled, alone)
    return out


def folded_by_sheet(values: np.ndarray, valid: np.ndarray, residue: np.ndarray, sheet: np.ndarray, period: int, groups: list[tuple[str, np.ndarray]]) -> tuple[np.ndarray, np.ndarray]:
    """
    The fold of grille_test.folded and grille_test.bumpiness, computed once for all sheets: the mean of every
    block is taken off, the scores are summed by shift and place in the block for every sheet, and the sums of
    the sheets of a group are added for the pooled value. Returns the raw z of every group and of every sheet.
    """
    sheets = len(groups[0][1])
    kept = np.flatnonzero(residue >= 0)
    pooled, alone = np.full(len(groups), np.nan), np.full(sheets, np.nan)
    if not len(kept):
        return pooled, alone

    count = valid[:, kept].reshape(len(values), -1, period)
    score = values[:, kept].reshape(len(values), -1, period)
    score = (score - score.sum(2, keepdims=True) / np.maximum(count.sum(2, keepdims=True), 1)) * count
    of_block = sheet[kept[::period]]
    first = np.flatnonzero(np.diff(of_block, prepend=-1))
    present = of_block[first]
    cells = np.zeros((sheets, len(values), period))
    counts = np.zeros((sheets, len(values), period))
    squares = np.zeros((sheets, len(values)))
    cells[present] = np.add.reduceat(score, first, axis=1).transpose(1, 0, 2)
    counts[present] = np.add.reduceat(count, first, axis=1).transpose(1, 0, 2)
    squares[present] = np.add.reduceat((score * score).sum(2), first, axis=1).T
    in_sheet = np.bincount(of_block, minlength=sheets)
    alone = np.where(in_sheet >= LEAST_BLOCKS, raw_z(cells, counts, squares), np.nan)
    for g, (_, chosen) in enumerate(groups):
        if in_sheet[chosen].sum() >= LEAST_POOLED:
            pooled[g] = raw_z(cells[chosen].sum(0)[None], counts[chosen].sum(0)[None], squares[chosen].sum(0)[None])[0]
    return pooled, alone


def raw_z(cells: np.ndarray, counts: np.ndarray, squares: np.ndarray) -> np.ndarray:
    """
    Chi-square of folded profiles (unit, shift, place in the block) against flat ones, as standard deviations.
    """
    spread = np.sqrt(np.maximum(squares / np.maximum(counts.sum(2), 1), 1e-12))
    z = cells / (spread[:, :, None] * np.sqrt(np.maximum(counts, 1)))
    z[counts < 5] = 0
    free = cells.shape[1] * (cells.shape[2] - 1)
    return ((z * z).sum((1, 2)) - free) / np.sqrt(2 * free)


def blocks(runs: list[tuple[int, int]], period: int, reverse: bool, size: int) -> np.ndarray:
    """
    The place of every word in its block of `period` words, -1 for what is dropped; blocks are counted from
    the start of every unit, or from its end.
    """
    out = np.full(size, -1)
    for a, b in runs:
        full = (b - a) // period * period
        start = b - full if reverse else a
        out[start : start + full] = np.arange(full) % period
    return out


def line_blocks(pages: list[tuple[int, int]], lines: np.ndarray, period: int, reverse: bool, size: int) -> np.ndarray:
    """
    Blocks that may begin only where a line begins: the next block starts at the first line start after the
    block before. In reverse a block ends where a line ends and the page is gone through from its end.
    """
    out = np.full(size, -1)
    for a, b in pages:
        edges = [a + k for k in np.flatnonzero(np.diff(lines[a:b])) + 1]
        starts = [b - end for end in reversed(edges + [b])] if reverse else [start - a for start in [a] + edges]
        at = 0
        for start in starts:
            if start >= at and start + period <= b - a:
                if reverse:
                    out[b - start - period : b - start] = np.arange(period)
                else:
                    out[a + start : a + start + period] = np.arange(period)
                at = start + period
    return out


def against(real: np.ndarray, mixed: np.ndarray) -> dict:
    """
    The real values (units by N) in deviations of the shuffles at the same unit and N, the highest over N for
    every unit and the mean of that over the units; the same for every shuffle against the other shuffles.
    Returns the std table, the mean of the highest, its p and z, and for every unit the p of its own highest.
    """
    top = highest(standard(real, mixed))
    others = np.array([highest(standard(mixed[j], np.delete(mixed, j, 0))) for j in range(len(mixed))])
    value, values = np.nanmean(top), np.nanmean(others, 1)
    alone = (1 + (others >= top[None, :]).sum(0)) / (len(mixed) + 1)
    shared = quarter(standard(real, mixed))
    shared_others = np.array([quarter(standard(mixed[j], np.delete(mixed, j, 0))).max() for j in range(len(mixed))])
    out = {"std": standard(real, mixed), "highest": float(value), "p": float((1 + (values >= value).sum()) / (len(mixed) + 1)), "z": float((value - values.mean()) / (values.std() or 1e-9)), "alone": alone}
    out.update({"shared N": PERIODS[int(shared.argmax())], "shared by N": shared, "shared p": float((1 + (shared_others >= shared.max()).sum()) / (len(mixed) + 1)), "shared z": float((shared.max() - shared_others.mean()) / (shared_others.std() or 1e-9))})
    return out


def quarter(table: np.ndarray) -> np.ndarray:
    """
    For every N the sum of the std of the quarter of the units that have it highest there (at least two): high
    when a part of the sheets shares one size.
    """
    taken = max(2, round(len(table) / 4))
    return np.sort(np.nan_to_num(table, nan=-9.0), 0)[-taken:].sum(0)


def usual_sizes(pooled: np.ndarray, pooled_mixed: np.ndarray, sheets: np.ndarray, sheets_mixed: np.ndarray) -> dict:
    """
    The three tests with only the sizes of a square grille (9, 16, 25, 36) tried: z and p of each.
    """
    at = [PERIODS.index(n) for n in USUAL]
    one = against(pooled[:, at], pooled_mixed[:, :, at])
    many = against(sheets[:, at], sheets_mixed[:, :, at])
    return {"pooled z": one["z"], "pooled p": one["p"], "sheets z": many["z"], "sheets p": many["p"], "shared z": many["shared z"], "shared p": many["shared p"], "shared N": USUAL[PERIODS.index(many["shared N"])]}


def standard(value: np.ndarray, mixed: np.ndarray) -> np.ndarray:
    spread = mixed.std(0)
    return np.where(spread > 1e-9, (value - mixed.mean(0)) / np.where(spread > 1e-9, spread, 1), np.nan)


def highest(table: np.ndarray) -> np.ndarray:
    return np.where(np.isnan(table).all(1), np.nan, np.nanmax(np.where(np.isnan(table).all(1, keepdims=True), 0, table), 1))


class Layout:
    """
    The words of one text in the order sheet by sheet, with the unit every word belongs to and the class of
    its place in the line.
    """

    def __init__(self, rows: list[Row]) -> None:
        rows = sorted_rows(rows)
        self.words: list[Cell] = [w for r in rows for w in r.words]
        self.sheets = list(dict.fromkeys(r.sheet for r in rows))
        self.sheet = self.ids(rows, lambda r: r.sheet)
        self.side = self.ids(rows, lambda r: (r.sheet, r.side))
        self.page = self.ids(rows, lambda r: r.page)
        self.paragraph = self.ids(rows, lambda r: (r.page, r.paragraph))
        self.line = self.ids(rows, lambda r: (r.page, r.line))
        self.place = np.concatenate([np.arange(len(r.words)) for r in rows])
        self.last = np.concatenate([np.arange(len(r.words)) == len(r.words) - 1 for r in rows])
        self.opens = np.concatenate([(np.arange(len(r.words)) == 0) & r.opens for r in rows])
        self.first_line = np.concatenate([np.full(len(r.words), r.opens) for r in rows])
        self.row = np.concatenate([np.full(len(r.words), k) for k, r in enumerate(rows)])
        self.left = np.concatenate([np.full(len(r.words), r.left) for r in rows])
        self.sections = [Counter(dict(self.section_words(rows, name))).most_common(1)[0][0] for name in self.sheets]
        self.section_size = Counter()
        for name, section in zip(self.sheets, self.sections):
            self.section_size[section] += sum(len(r.words) for r in rows if r.sheet == name)

    def ids(self, rows: list[Row], key) -> np.ndarray:
        known: dict = {}
        return np.array([known.setdefault(key(r), len(known)) for r in rows for _ in r.words], dtype=np.int64)

    def section_words(self, rows: list[Row], name: str) -> Counter:
        found = Counter()
        for r in rows:
            if r.sheet == name:
                found[r.section] += len(r.words)
        return found

    def large_sections(self) -> list[str]:
        found = Counter(self.sections)
        return [s for s in sorted(found) if len(found) > 1 and found[s] >= 2 and self.section_size[s] >= SECTION_WORDS]

    def runs(self, unit: np.ndarray) -> list[tuple[int, int]]:
        edges = [0] + [int(k) + 1 for k in np.flatnonzero(np.diff(unit))] + [len(unit)]
        return list(zip(edges, edges[1:]))

    def stream(self, restart: str) -> tuple[np.ndarray | None, np.ndarray, np.ndarray]:
        """
        The order the words are read in (None = sheet by sheet as in the book), the unit of every word in that
        order, and the line of every word (for blocks that start with a line).
        """
        index = np.arange(len(self.words))
        if restart == "side of a sheet":
            order = np.lexsort((index, self.left, self.side))
            return order, self.side[order], self.line[order]

        if restart == "page by columns":
            in_line = np.concatenate([np.arange(b - a) for a, b in self.runs(self.line)])
            order = np.lexsort((index, in_line, self.page))
            return order, self.page[order], self.line[order]

        unit = {"sheet": self.sheet, "page": self.page, "paragraph": self.paragraph, "line block": self.page}[restart]
        return None, unit, self.line

    def classes(self, null: str) -> list[np.ndarray]:
        """
        The groups of places among which a null deals the words again.
        """
        if null == "sheet":
            return [np.arange(a, b) for a, b in self.runs(self.sheet)]

        if null == "lines":
            pieces = self.runs(self.row)
            alike: dict[tuple, list[np.ndarray]] = {}
            for a, b in pieces:
                alike.setdefault((int(self.page[a]), b - a, bool(self.first_line[a])), []).append(np.arange(a, b))
            return [np.array(found) for found in alike.values() if len(found) > 1]

        key = ((self.page * (PLACE_CAP + 1) + np.minimum(self.place, PLACE_CAP)) * 2 + self.last) * 2 + self.opens
        if null == "first line":
            key = key * 2 + self.first_line
        order = np.argsort(key, kind="stable")
        return [order[a:b] for a, b in self.runs(key[order]) if b - a > 1]


@dataclass(frozen=True)
class Row:
    """
    One piece of writing: a line, or the part of a line on one side of a drawing.
    """

    sheet: str
    side: int
    left: int
    page: str
    paragraph: int
    line: str
    opens: bool
    section: str
    words: tuple

    def with_words(self, words: list) -> Row:
        return Row(self.sheet, self.side, self.left, self.page, self.paragraph, self.line, self.opens, self.section, tuple(words))


if __name__ == "__main__":
    main()
