"""
Can the piece up to the beak write the manuscript's words at all (step 0 of item 2 of the wheel thread's plan)?

Question  The piece up to the beak (steps.BEAKS, Composer.span_book; from his "opisovat kam míří který zobáček ...
          opticky"): a letter is the run of the output ring from its thread clockwise to the nearest `v` of that ring
          (`beak_v`), or `v` or numbered sign (`beak_sign`), the stopper not written, 1 to SPAN_MAX signs, no filler.
          Without filler the true program writes nearly every word (the plant of the piece between two threads 0.95
          to 1.00, I283). What share of the words of f58r and f66r can these programs write at all?
Measure   reading.Coverage, the state and the order of the letters aside (an upper bound on any reading):
          (a) the ring's stock: every piece up to a beak the ring has, joined freely, per ring and all three rings;
          it holds for every program, setting and key, `any` and the walks too, because the run to a beak of the same
          ring does not move when the discs turn;
          (b) every program of the family (q1..q4, 1 to MAX_STEPS steps, no bench2; books told apart by fingerprint),
          per paragraph its best setting, gap rule "none" (any setting that writes a letter) and "letter".
Null      none: without filler coverage is a necessary condition and needs no null (I283).
Control   the plant of I283 writes 0.95 to 1.00 of its words; a plant written by a book is written by it in full. The
          measure's own check: every run of 1 to SPAN_MAX signs of the three rings as the stock (`control_every_run`,
          the free cuts of I262) must write most words.
Merges    nothing beyond the wheel's units; a word with several spellings counts when one of them is written.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/beak_coverage.py > results/<dir>/beak_coverage_run.txt
"""

from __future__ import annotations

import json
import argparse
import collections

import numpy as np

from box import report
from box import sources
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import spans_check as chk

PAGES = ("f58r", "f66r")
SHOWN = 8


def main() -> None:
    args = parse_args()
    wheel = st.Wheel()
    wheel.add_spans()
    families = {beak: family_of(beak) for beak in st.BEAKS}
    progress = report.Progress(
        report.job_name(), total=len(args.pages) * sum(len(f) for f in families.values()), unit="program"
    )
    for page in args.pages:
        print(sources.banner(sources.page(page)), flush=True)
        ctx = sc.Context.of(rd.manuscript_sections(page), wheel=wheel, lines=rd.manuscript_lines(page))
        coverage = rd.Coverage(ctx.universe, ctx.page)
        words = [spelling(chains) for section in ctx.sections for chains in section]
        print(f"page {page}: {len(words)} words, babble {json.dumps(chk.babble_of(ctx.sections))}", flush=True)
        for beak in st.BEAKS:
            print_stock(wheel, coverage, words, beak)
            print_family(ctx, coverage, beak, families[beak], progress)
        print(flush=True)
    progress.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--pages", type=lambda s: s.split(","), default=list(PAGES))
    return p.parse_args()


def family_of(beak: str) -> list[st.Program]:
    return [p for p in st.programs(outputs=(beak,)) if p.input != "any" and "bench2" not in p.steps]


def spelling(chains) -> str:
    """The first spelling of a word, its units joined."""
    return "".join(x for unit in chains[0] for x in unit[0][0])


def print_stock(wheel: st.Wheel, coverage: rd.Coverage, words: list[str], beak: str) -> None:
    """(a) the words every ring's stock of pieces up to a beak can write, and which they are."""
    stocks = {k: stock_of(wheel.spans[k], beak) for k in st.SPAN_RINGS}
    stocks["all"] = sorted(set().union(*stocks.values()))
    stocks["control_every_run"] = sorted({int(i) for k in st.SPAN_RINGS for i in wheel.spans[k].ids[:, 1:].ravel()})
    for ring, pieces in stocks.items():
        written = written_words(coverage, pieces)
        shown = collections.Counter(w for w, ok in zip(words, written) if ok).most_common(SHOWN)
        row = {
            "beak": beak,
            "ring": ring,
            "pieces": len(pieces),
            "words_written": round(float(written.mean()), 4),
            "most_common": shown,
        }
        print(json.dumps(row), flush=True)


def stock_of(span: st.SpanRing, beak: str) -> list[int]:
    """Every piece up to a beak of the ring: from each sign 1 to SPAN_MAX signs before the stopper."""
    ahead = span.stop[beak]
    return sorted({int(span.ids[i, ahead[i]]) for i in range(len(ahead)) if 1 <= ahead[i] <= st.SPAN_MAX})


def written_words(coverage: rd.Coverage, pieces: list[int]) -> np.ndarray:
    """Per word of the page whether the pieces, joined freely, write it."""
    book = np.array(pieces, dtype=np.int64)[None, None, :]
    has = np.zeros(coverage.size, dtype=bool)
    has[book.ravel()] = True
    by_type = np.zeros(len(coverage.types), dtype=bool)
    for ty, (end, spans) in enumerate(coverage.types):
        reach = np.zeros(end + 1, dtype=bool)
        reach[0] = True
        for a, b, piece in spans:
            reach[b] |= reach[a] & has[piece]
        by_type[ty] = reach[end]
    return by_type[coverage.word_type]


def print_family(
    ctx: sc.Context, coverage: rd.Coverage, beak: str, family: list[st.Program], progress: report.Progress
) -> None:
    """(b) per program its best setting per paragraph: the share of words written, under gap rules none and letter."""
    total = len(coverage.word_type)
    rows, seen = [], set()
    for program in family:
        progress.advance(1, program.name)
        book = ctx.composer.span_book(program, gap="none")
        letters = (book[:, :, 0] >= 0).sum(1)
        if not letters.any():
            continue
        mark = st.fingerprint(book)
        if mark in seen:
            continue
        seen.add(mark)
        free = coverage.per_setting(book).max(0).sum() / total
        book[letters < st.MIN_LETTERS] = -1
        strict = coverage.per_setting(book).max(0).sum() / total if (letters >= st.MIN_LETTERS).any() else 0.0
        rows.append(
            {
                "program": program.name,
                "max_letters": int(letters.max()),
                "words_written": round(float(free), 4),
                "words_written_letter_rule": round(float(strict), 4),
            }
        )

    free = np.array([r["words_written"] for r in rows])
    strict = np.array([r["words_written_letter_rule"] for r in rows if r["max_letters"] >= st.MIN_LETTERS])
    summary = {
        "beak": beak,
        "programs": len(family),
        "books": len(rows),
        "gap_none": {"median": round(float(np.median(free)), 4), "max": round(float(free.max()), 4)},
        "gap_letter": {
            "books": len(strict),
            "median": round(float(np.median(strict)), 4) if len(strict) else None,
            "max": round(float(strict.max()), 4) if len(strict) else None,
        },
    }
    print(json.dumps(summary), flush=True)
    for row in sorted(rows, key=lambda r: -r["words_written"])[:SHOWN]:
        print("  " + json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
