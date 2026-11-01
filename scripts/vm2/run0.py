"""
Program 0 on the manuscript (layers 3 and 4; `python -m vm2 program0`, README.md beside this file, "Program 0 na
rukopisu"): the pages in his reading (box.sources; f66r from paper), cut into sections (segments.Spec), every word
decomposed by the envelope in the wheel profile (sh, ch signs of the wheel), read by Program 0 with its switches:
per section the best path (Viterbi over the section) and the sum over its paths, against the null of the same code
on the words shuffled inside every section; the reading line by line; optionally a search of the holes at the
rotation and the trace (JSONL) of the best path.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 program0 --pages f66r,f58r --gap bench+next --trace program0.jsonl
"""

from __future__ import annotations

import time
import random
import argparse
import itertools

import numpy as np

from vm2 import asm
from vm2 import core
from vm2 import trace
from box import report
from box import sources
from vm2 import lattices
from vm2 import segments
from vm2 import program0 as p0
from box.plaintext import latin17
from box.wheel import geometry_vm

NULL_SEED = 1102
SEARCH_VIEWS = ("r1.whole", "r3.whole", "r4.whole", "r3.whole.joined", "r4.whole.joined")


def main(args: argparse.Namespace) -> None:
    options = p0.Options(gap=args.gap, ops=args.ops, hit=args.hit, errors=args.errors, piece=args.piece, bench_signs=args.bench_signs)
    spec = segments.parse(args.sections) if args.sections else segments.DEFAULT
    pages = [x.strip() for x in args.pages.split(",") if x.strip()]
    lay = segments.layout(pages, spec)
    print(sources.banner(*[sources.page(name) for name in pages]))
    tables = geometry_vm.build_tables("12|34")
    world, tabs = p0.world(options, tables)
    compiled = asm.compile_program(p0.program(world, tabs, options, tables), budget=args.budget or asm.DEFAULT_STATE_BUDGET)
    m = core.Machine(compiled, world)
    print(f"switches: {options.describe()}; human cost {'on' if args.cost else 'off'}; first sign {'on' if args.first_sign else 'off'}")
    print(compiled.describe())
    print(f"layout: {lay.describe()}")

    bench = "bench" in options.chain
    words = [lattices.chains_of(w, bench_units=bench) for w in lay.words]
    holes = p0.holes(compiled, world, view=args.view, origin=args.origin or 0, side=args.side, rotation=args.rotation)
    per_line = np.array([holes] * len(lay.lines), dtype=np.int32)
    firsts = None
    if args.first_sign:
        words, per_line, firsts = first_signs(lay, words, per_line, compiled, tables)
    cost = lattices.HumanCost() if args.cost else None
    errors = lattices.Errors() if options.errors else None
    built = lattices.build(words, world, pieces="envelope", cost=cost, errors=errors)
    print(f"lattice: {built.describe()}; profile {built.profile[0]} {built.profile[1][:12]}")
    text = lay.text(per_line)

    best = core.sections(m, built.lattice, text, "best")
    total = core.sections(m, built.lattice, text, "sum")
    old_seconds = word_by_word_seconds(m, built, text)
    n = len(lay.words)
    print(f"speed (one core, the native call): best path {n / best.seconds:,.0f} words/s, sum {n / total.seconds:,.0f} words/s" + (f", layer 2's word by word {n / old_seconds:,.0f} words/s" if old_seconds else ""))
    order = shuffled_order(lay, random.Random(NULL_SEED))
    null_built = lattices.build([words[k] for k in order], world, pieces="envelope", cost=cost, errors=errors)
    null_text = core.Text(text.line_of_word, text.seg_start, text.holes)
    null_best = core.sections(m, null_built.lattice, null_text, "best")
    null_total = core.sections(m, null_built.lattice, null_text, "sum")

    print()
    print("section                      words  slips  best/word  sum/word  | null: slips  best/word  sum/word")
    for k, (a, b) in enumerate(lay.sections()):
        size = b - a
        slips = sum(1 for x in best.letters[a:b] if x is None)
        null_slips = sum(1 for x in null_best.letters[a:b] if x is None)
        label = f"{lay.pages[lay.page[a]]} {lay.lines[lay.line[a]]}-{lay.lines[lay.line[b - 1]].split('.')[-1]}"
        print(
            f"{label:28s} {size:5d}  {slips:5d}  {best.section_value[a] / size:9.2f}  {total.section_value[a] / size:8.2f}"
            f"  |        {null_slips:5d}  {null_best.section_value[a] / size:9.2f}  {null_total.section_value[a] / size:8.2f}"
        )
    starts = list(np.flatnonzero(text.seg_start))
    gain = float(np.sum(total.section_value[starts]) - np.sum(null_total.section_value[starts])) / n
    print(f"sum over the sections, per word: {np.sum(total.section_value[starts]) / n:.3f}; null {np.sum(null_total.section_value[starts]) / n:.3f}; gain {gain:.3f} bits a word")

    print()
    print("reading (word in the wheel's letters = the letters read back, ~ a slip):")
    letters = latin17.LETTERS17
    for line in range(len(lay.lines)):
        ks = np.flatnonzero(lay.line == line).tolist()
        shown = " ".join(f"{shown_word(words[k])}={'~' if best.letters[k] is None else ''.join(letters[x] for x in best.letters[k])}" for k in ks)
        print(f"  {lay.lines[line]:9s} {shown}")

    if args.search:
        search(m, built, null_built, text, null_text, world, args)
    if args.trace:
        extra = {"switches": options.describe(), "sections": spec.text(), "holes": dict(zip(compiled.holes, holes)), "pages": pages}
        if firsts:
            extra["first signs"] = firsts
        with open(args.trace, "w") as out:
            count = trace.write(
                itertools.chain(
                    [trace.header(m, "program0 " + " ".join(pages), extra)],
                    trace.decode_records(m, text, best, letters, ops=not args.no_ops, span_units=built.span_letters, word_text=lambda t: lay.words[t].written),
                ),
                out,
            )
        print(f"trace: {count} lines in {args.trace}")


def shown_word(chains: list) -> str:
    """The word's first reading in the wheel's letters."""
    return "".join(l for unit in chains[0] for l in unit[0][0])


def shuffled_order(lay: segments.Layout, rng: random.Random) -> list[int]:
    order = []
    for a, b in lay.sections():
        block = list(range(a, b))
        rng.shuffle(block)
        order += block
    return order


def word_by_word_seconds(m: core.Machine, built: lattices.Built, text: core.Text) -> float | None:
    """Layer 2's reading (every word on its own best end) on the same lattice, where its 40 units allow it."""
    if int(built.lattice.type_len.max()) > core.MAXLEN:
        return None
    return core.decode(m, built.lattice, text).seconds


def first_signs(lay: segments.Layout, words: list, per_line: np.ndarray, compiled: asm.Compiled, tables) -> tuple[list, np.ndarray, list[str]]:
    """Layer 4: every section's first sign set aside; the rotation its aim gives (ring 4, the row's v of quarter 1)."""
    aims = p0.setting_choices(tables, ring=4)
    at = compiled.holes.index("T")
    words = list(words)
    signs = []
    for a, _ in lay.sections():
        chain = words[a][0]
        signs.append(chain[0][0][0][0])
        words[a] = [c[1:] for c in words[a] if len(c) > 1] or words[a]
    rotations = p0.first_sign_setting(signs, aims, int(per_line[0, at]))
    section_of_line = lay.section[np.searchsorted(lay.line, np.arange(len(lay.lines)))]
    per_line = per_line.copy()
    per_line[:, at] = np.array(rotations)[section_of_line]
    return words, per_line, signs


def search(m, built, null_built, text, null_text, world, args) -> None:
    """The start of the alphabet x output view x side at the rotation, ranked by the sections' sum, beside the null's."""
    compiled = m.compiled
    grid = list(itertools.product(range(17), [v for v in SEARCH_VIEWS if v in world.ids()], (0, 1)))
    progress = report.Progress(report.job_name(), total=len(grid), part="program0_search", unit="setting")
    rows = []
    started = time.perf_counter()
    for origin, view, side in grid:
        holes = p0.holes(compiled, world, view=view, origin=origin, side=side, rotation=args.rotation)
        per_line = np.array([holes] * len(text.holes), dtype=np.int32)
        t = core.Text(text.line_of_word, text.seg_start, per_line)
        tn = core.Text(null_text.line_of_word, null_text.seg_start, per_line)
        starts = np.flatnonzero(t.seg_start)
        real = float(np.sum(core.sections(m, built.lattice, t, "sum").section_value[starts]))
        null = float(np.sum(core.sections(m, null_built.lattice, tn, "sum").section_value[starts]))
        rows.append((real - null, real, null, origin, view, side))
        progress.advance()
    progress.finish()
    n = len(text.line_of_word)
    rows.sort(reverse=True)
    gains = np.array([r[0] for r in rows]) / n
    median, mad = float(np.median(gains)), float(np.median(np.abs(gains - np.median(gains)))) or 1e-9
    print()
    print(f"search at rotation {args.rotation}: {len(rows)} settings in {time.perf_counter() - started:.1f} s; gain = (sum - null sum) per word; median {median:.3f}, MAD {mad:.3f}")
    for gain, real, null, origin, view, side in rows[:8]:
        print(f"  origin {origin:2d} {view:16s} side {side}  gain {gain / n:7.3f} (z {(gain / n - median) / (1.4826 * mad):5.2f})  sum {real / n:8.3f}  null {null / n:8.3f}")
