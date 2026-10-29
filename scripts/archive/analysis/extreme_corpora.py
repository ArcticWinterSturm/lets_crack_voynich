"""
The extreme corpora: what holds in every form of the text and what only in some (RemoteFox, 5 Oct 2026)

Two corpora were added to the measuring system (scripts/metrics.py): the manuscript cut into standing words and
cut to the end (scripts/corpus.py, layers standing and pieces), the two ends of what the spacing may hide. And
three samples that keep the layout of the page apart: B continuous, A unbroken, A broken. This script holds
the studies around them that are not part of the tables.

earn      Does a corpus earn its place: can a measure in it tell the manuscript from its own glyphs without
          words? (Review of 6 Oct 2026, docs/pozorovani/recenze_2026-10-06_b.md: after the cut to the end the
          share of words written once is the same for the manuscript and for its glyphs in any order.) The
          text of paragraphs of language B, without noise, and four texts made of it that keep its lines and
          the numbers of words in them: the glyphs shuffled inside every word; the glyphs dealt over the whole
          text with the lengths of words kept; words drawn glyph by glyph from the chain of order 1 and of
          order 2 fitted on the words of B. SEEDS of each. All go through the layers of every corpus the way a
          machine does (metrics.in_stack) and are measured by the one set. A measure is usable in a corpus
          when none of the four controls (median of its seeds) falls inside the range of B of that corpus.
          Set before the run: a cut corpus stays in the measuring system only if it keeps at least KEPT of the
          measures that are usable in the clean corpus.
languages The same question where the answer is known, on texts of languages in Latin letters (the largest of
          every group of data/period with SIZE words): no word of theirs is glued, so a cut to the end by an
          analogous pattern (one syllable: consonants, vowels, consonants; the fewest pieces, ties by the
          commoner) should not be needed, and the share of words once after it shows what the cut alone
          does. Next to each text the same text with the letters shuffled inside every word. Only the
          measures of the vocabulary; the other measures of the set are made for the script of the manuscript.
glued     Words written once, machine against manuscript, without the cut to the end. The text a machine
          wrote (metrics/texts/, the texts kept so far) is glued with the habit of the manuscript: the space
          after a word is left out as often as the manuscript leaves it out after that word, as the careful
          cut reads it (words_once.glue_rates over the careful corpus, with the memory of a glued word; in
          brackets the same with the shares read from the cut to the end, as words_once.py glues its stock).
          Then the vocabulary as written and after the layers of the careful corpus, next to the manuscript.
          This adds a rule taken from the manuscript to every machine.
layout    A against B with the layout held: A unbroken, A broken, B continuous, A and B, all cut down to the
          same number of words (the smallest sample), so that the measures that grow with the length compare.
          A measure is told "of the layout" when A broken stands further from A unbroken than A unbroken from
          B continuous.
selfsync  The self-synchronising machine P4 of scripts/machines_selfsync.py (not in the list of
          scripts/unglued_machines.py) written on its ten texts and measured in every corpus, kept in
          extreme/selfsync.jsonl.
machines  From metrics/machines_<corpus>.tsv and the tables: the notable machines in every corpus (measures
          inside the range of B and of B continuous, which fail), the words written once of machine and
          manuscript in every corpus, the families of machines, and for every measure how many machines stand
          inside the range in each corpus (a measure every machine passes says nothing there).
lines     One line of the manuscript in every form.

Nothing is merged beyond the layers of the corpora (free variants merged in all of them).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/extreme_corpora.py earn languages layout > extreme/corpora_run.txt
                PYTHONPATH=../scripts uv run --project .. python ../scripts/extreme_corpora.py selfsync glued machines lines > extreme/machines_run.txt
"""

from __future__ import annotations

import os
import re
import sys
import json
import math
import corpus
import random
import metrics
import statistics
import words_once
from pathlib import Path
from collections import Counter
from multiprocessing import Pool

STORE = Path("extreme")
SELFSYNC = STORE / "selfsync.jsonl"
EARNED = STORE / "earn.jsonl"
GLUED = STORE / "glued.jsonl"
PERIOD = Path("period")
SEEDS = 2
KEPT = 2 / 3
CONTROLS = ("glyphs shuffled inside words", "glyphs dealt over the text", "chain of order 1", "chain of order 2")
MANUSCRIPT = "manuscript as a text"
SIZE = 20_000
SYLLABLE = re.compile(r"^[^aeiouy]*[aeiouy]+[^aeiouy]*$")
START = "^"
STOP = "$"
WORKERS = int(os.environ.get("WORKERS", 3))
LAYOUT_SAMPLES = ("A", "A unbroken", "A broken", "B", metrics.CONTINUOUS)
LAYOUT_STACKS = ("clean", "pieces")
NOTABLE = ("recipe", "Naibbe", "Naibbe copied", "S5a", "S1", "P4 selfsync", "M7 A", "M7 B", "O10", "W8", "G1", "shuffled")
TYPICAL = "typical machine (median of all)"
ONCE = ("of them once", f"different words in {metrics.VOCABULARY}", "words written once")
FAMILIES = {"wheels and tables (M)": ("M", "pairs", "consonants", "key", "triples", "fillers", "step", "first", "leaps", "indicator", "table"), "lists (S)": ("S",), "edges and chains (O)": ("O",), "labels and discs (P)": ("P",), "word for word (W)": ("W",), "grilles (G)": ("G",)}
SHOWN_LINES = (("f34v", "6"), ("f50r", "4"), ("f58v", "20"), ("f111r", "10"))
SELF = "P4"

Text = list[list[list[tuple[str, ...]]]]


def main() -> None:
    STORE.mkdir(exist_ok=True)
    modes = {"earn": earn, "languages": languages, "glued": glued, "layout": layout, "selfsync": selfsync, "machines": machines, "lines": lines}
    for mode in sys.argv[1:] or list(modes):
        modes[mode]()


def earn() -> None:
    done = {(row["text"], row["seed"], row["stack"]) for row in rows_of(EARNED)}
    jobs = [(label, seed, stack) for label in (MANUSCRIPT, *CONTROLS) for seed in range(1 if label == MANUSCRIPT else SEEDS) for stack in metrics.LAYERS]
    jobs = [job for job in jobs if job not in done]
    print(f"earn: {len(jobs)} texts to measure", file=sys.stderr, flush=True)
    with Pool(WORKERS) as pool:
        rows = pool.map(earn_row, jobs)
    if rows:
        with EARNED.open("a") as store:
            store.write("".join(json.dumps(row) + "\n" for row in rows))

    rows = rows_of(EARNED)
    values = {stack: {label: {name: metrics.middle([row["values"][name] for row in rows if row["stack"] == stack and row["text"] == label]) for name in rows[0]["values"]} for label in (MANUSCRIPT, *CONTROLS)} for stack in metrics.LAYERS}
    usable = {}
    print(f"EARN: can a measure tell language B from its own glyphs without words? {SEEDS} texts of every control, medians; * = inside the range of B of the corpus")
    for stack in metrics.LAYERS:
        table, bounds = metrics.stored_table(stack), metrics.ranges(stack)
        usable[stack] = [name for name in bounds if not any(within(values[stack][label][name], bounds[name]) for label in CONTROLS)]
        print(f"\n  {stack}")
        print(f"  {'measure':<34}{'B':>9}{'range of B':>20}{MANUSCRIPT:>22}" + "".join(f"{label[:28]:>30}" for label in CONTROLS) + "   usable")
        for name in table:
            if name in metrics.UNRANGED:
                continue

            low, high = float(table[name]["B low"]), float(table[name]["B high"])
            cells = "".join(f"{metrics.shown(values[stack][label][name]) + ('*' if low <= values[stack][label][name] <= high else ''):>{22 if label == MANUSCRIPT else 30}}" for label in (MANUSCRIPT, *CONTROLS))
            print(f"  {name:<34}{metrics.shown(table[name]['B']):>9}{metrics.shown(low) + '..' + metrics.shown(high):>20}{cells}   {'yes' if name in usable[stack] else 'no' if name in bounds else 'no range'}")
        print(f"  the controls inside the range: " + "; ".join(f"{label} {sum(within(values[stack][label][name], bounds[name]) for name in bounds)}" for label in (MANUSCRIPT, *CONTROLS)) + f" of {len(bounds)}")

    base = set(usable["clean"])
    print(f"\n  usable measures (no control inside the range of B); a cut corpus must keep {KEPT:.0%} of those usable in the clean corpus ({len(base)})")
    for stack in metrics.LAYERS:
        kept = base & set(usable[stack])
        verdict = "" if stack in ("written", "clean") else f"   {'stays' if len(kept) >= KEPT * len(base) else 'does not earn its place'}"
        print(f"    {stack:<9} usable {len(usable[stack]):>2}, of those usable in clean kept {len(kept):>2}{verdict}")
        print(f"              lost against clean: {', '.join(sorted(base - set(usable[stack]))) or '-'}")
        print(f"              gained against clean: {', '.join(sorted(set(usable[stack]) - base)) or '-'}")


def earn_row(job: tuple[str, int, str]) -> dict:
    label, seed, stack = job
    text = control_text(label, seed)
    return {"text": label, "seed": seed, "stack": stack, "values": metrics.measured(metrics.merged(metrics.in_stack(text, stack)), metrics.known_words(stack))}


def control_text(label: str, seed: int) -> Text:
    text = corpus.paragraphs(("noise",), language="B")
    rng = random.Random(seed)
    if label == MANUSCRIPT:
        return text

    if label == CONTROLS[0]:
        return [[[tuple(rng.sample(w, len(w))) for w in line] for line in paragraph] for paragraph in text]

    if label == CONTROLS[1]:
        glyphs = [g for paragraph in text for line in paragraph for w in line for g in w]
        rng.shuffle(glyphs)
        dealt = iter(glyphs)
        return [[[tuple(next(dealt) for _ in w) for w in line] for line in paragraph] for paragraph in text]

    order = CONTROLS.index(label) - 1
    chain = Chain([w for paragraph in text for line in paragraph for w in line], order)
    return [[[chain.word(rng) for _ in line] for line in paragraph] for paragraph in text]


def rows_of(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def languages() -> None:
    groups: dict[str, list[Path]] = {}
    for path in sorted(PERIOD.glob("*.txt")):
        groups.setdefault(path.stem.split("_")[0], []).append(path)

    print(f"\nLANGUAGES: the cut to the end by a pattern of one syllable on texts in Latin letters, first {SIZE} words; the vocabulary in the first {SIZE} words or pieces")
    print(f"  {'text':<44}{'fits':>6} | {'as it is: different, once':>27} | {'cut: different, once, of all':>30} | {'letters shuffled in words: as it is':>36} | {'cut: different, once, of all':>30}")
    rng = random.Random(5)
    found = []
    for paths in groups.values():
        path = max(paths, key=lambda path: path.stat().st_size)
        words = [tuple(w) for w in words_once.read_words(path)]
        if len(words) < SIZE or words_once.share(c in words_once.VOWELS for w in words for c in w) < words_once.LATIN:
            continue

        mixed = [tuple(rng.sample(w, len(w))) for w in words]
        row = (share(map(one_syllable, words)), *spectrum(words), *spectrum(syllable_cut(words)), *spectrum(mixed), *spectrum(syllable_cut(mixed)))
        found.append(row)
        print(f"  {path.stem[:42]:<44}{row[0]:>6.0%} | {row[1]:>12}{row[2]:>8.1%}{'':>7} | {row[4]:>12}{row[5]:>8.1%}{row[6]:>10.1%} | {row[7]:>21}{row[8]:>8.1%}{'':>7} | {row[10]:>12}{row[11]:>8.1%}{row[12]:>10.1%}")
    print(f"  {'median of ' + str(len(found)) + ' texts':<44}{statistics.median(r[0] for r in found):>6.0%} | {statistics.median(r[1] for r in found):>12.0f}{statistics.median(r[2] for r in found):>8.1%}{'':>7} | {statistics.median(r[4] for r in found):>12.0f}{statistics.median(r[5] for r in found):>8.1%}{statistics.median(r[6] for r in found):>10.1%} | {statistics.median(r[7] for r in found):>21.0f}{statistics.median(r[8] for r in found):>8.1%}{'':>7} | {statistics.median(r[10] for r in found):>12.0f}{statistics.median(r[11] for r in found):>8.1%}{statistics.median(r[12] for r in found):>10.1%}")
    apart = [abs(r[5] - r[11]) for r in found]
    print(f"  share once after the cut, a text against its own shuffled letters: median distance {statistics.median(apart):.1%}; as it is {statistics.median(abs(r[2] - r[8]) for r in found):.1%}")
    print(f"  share once of all pieces after the cut: text {statistics.median(r[6] for r in found):.1%}, shuffled letters {statistics.median(r[12] for r in found):.1%}; different pieces {statistics.median(r[4] for r in found):.0f} against {statistics.median(r[10] for r in found):.0f}")


def one_syllable(word: tuple[str, ...]) -> bool:
    return bool(SYLLABLE.match("".join(word)))


def syllable_cut(words: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
    pattern = corpus.PatternCut(Counter(w for w in words if one_syllable(w)), belongs=one_syllable)
    return [part for w in words for part in pattern.to_the_end(w)]


def spectrum(words: list[tuple[str, ...]]) -> tuple[int, float, float]:
    seen = Counter(words[:SIZE])
    once = sum(n == 1 for n in seen.values())
    return len(seen), once / len(seen), once / min(SIZE, len(words))


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


def glued() -> None:
    done = {row["file"] for row in rows_of(GLUED)}
    paths = [path for path in sorted(metrics.TEXTS.glob("*.json.gz")) if path.name not in done]
    print(f"glued: {len(paths)} texts of machines to glue", file=sys.stderr, flush=True)
    with Pool(WORKERS) as pool:
        rows = pool.map(glued_row, paths)
    if rows:
        with GLUED.open("a") as store:
            store.write("".join(json.dumps(row) + "\n" for row in rows))

    rows = rows_of(GLUED)
    views = [(habit, stack) for habit in ("as made", "careful", "pieces") for stack in ("written", "careful")]
    book = {stack: vocabulary_of(metrics.sample_text(stack, "B")) for stack in ("written", "careful")}
    rates = habit_rates("careful")
    print(f"\nGLUED: the texts of machines glued with the habit of the manuscript; different words in the first {metrics.VOCABULARY} and the share of them written once")
    print(f"  habit careful: the space after a word left out as the careful cut reads the manuscript (in all {rates[None, False]:.1%} of spaces, after a glued word {rates[None, True]:.1%}); habit pieces: as the cut to the end reads it ({habit_rates('pieces')[None, False]:.1%}, {habit_rates('pieces')[None, True]:.1%})")
    print(f"  {'':<16}{'texts':>6}" + "".join(f"{habit + ', ' + stack:>26}" for habit, stack in views))
    print(f"  {'manuscript B':<16}{'':>6}" + "".join(f"{told_vocabulary(book[stack]) if habit == 'as made' else '':>26}" for habit, stack in views))
    codes = sorted({row["machine"] for row in rows})
    table = {}
    for code in codes:
        mine = [row for row in rows if row["machine"] == code]
        table[code] = {view: [statistics.median(row["values"][f"{view[0]}, {view[1]}"][k] for row in mine) for k in range(3)] for view in views}
        print(f"  {code:<16}{len(mine):>6}" + "".join(f"{told_vocabulary(table[code][view]):>26}" for view in views))
    print(f"  {'median machine':<16}{len(codes):>6}" + "".join(f"{told_vocabulary([statistics.median(table[code][view][k] for code in codes) for k in range(3)]):>26}" for view in views))
    for habit, stack in views:
        low = 0.9 * book[stack][1]
        print(f"  {habit}, {stack}: machines with a share once of at least nine tenths of the manuscript's ({low:.1%}): {sum(table[code][habit, stack][1] >= low for code in codes)} of {len(codes)}: " + " ".join(code.replace(" ", "_") for code in codes if table[code][habit, stack][1] >= low))


def told_vocabulary(row: list[float]) -> str:
    return f"{row[0]:.0f}  {row[1]:.1%}  ({row[2]:.1%})"


def vocabulary_of(text: Text) -> list[float]:
    words = [w for paragraph in text for line in paragraph for w in line]
    seen = Counter(words[: metrics.VOCABULARY])
    once = sum(n == 1 for n in seen.values())
    return [len(seen), once / len(seen), once / min(len(words), metrics.VOCABULARY)]


def habit_rates(stack: str) -> dict:
    if stack not in RATES:
        layers = metrics.LAYERS[stack] + ("merged",)
        rows: dict[tuple[str, str], list[tuple]] = {}
        for token in corpus.tokens():
            if token.kind == "P" and corpus.words_of(token, layers):
                rows.setdefault((token.page, token.locus), []).append(tuple(corpus.words_of(token, layers)))
        RATES[stack] = words_once.glue_rates(list(rows.values()))
    return RATES[stack]


RATES: dict[str, dict] = {}


def glued_row(path: Path) -> dict:
    import gzip

    with gzip.open(path, "rt") as file:
        text = [[[tuple(w) for w in line] for line in paragraph] for paragraph in json.load(file)]
    text = metrics.merged(text)
    code, name = path.name.removesuffix(".json.gz").split("__", 1)
    values = {}
    for habit in ("as made", "careful", "pieces"):
        made = text
        if habit != "as made":
            rng = random.Random(name)
            rates = habit_rates(habit)
            made = [[[sum(parts, ()) for parts in line] for line in words_once.glue(paragraph, rates, rng)] for paragraph in text]
        for stack in ("written", "careful"):
            values[f"{habit}, {stack}"] = vocabulary_of(metrics.merged(metrics.in_stack(made, stack)))
    return {"file": path.name, "machine": code, "name": name, "values": values}


def layout() -> None:
    jobs = [(stack, sample) for stack in LAYOUT_STACKS for sample in LAYOUT_SAMPLES]
    size = min(sum(len(line) for paragraph in metrics.sample_text(stack, sample) for line in paragraph) for stack, sample in jobs)
    with Pool(WORKERS) as pool:
        found = dict(zip(jobs, pool.map(cut_down_row, [(stack, sample, size) for stack, sample in jobs])))

    print(f"\nLAYOUT: every sample cut down to its first {size} words (whole lines), so that the measures that grow with the length compare")
    print("  of the layout: A broken stands further from A unbroken than A unbroken from B continuous")
    for stack in LAYOUT_STACKS:
        table = metrics.stored_table(stack)
        print(f"\n  {stack}")
        print(f"  {'measure':<34}" + "".join(f"{sample:>14}" for sample in LAYOUT_SAMPLES) + f"{'broken-unbroken':>17}{'unbroken-B cont.':>18}{'B range width':>15}")
        told = []
        for name in found[stack, "A"]:
            row = {sample: found[stack, sample][name] for sample in LAYOUT_SAMPLES}
            inside, between = row["A broken"] - row["A unbroken"], row["A unbroken"] - row[metrics.CONTINUOUS]
            width = table[name]["B high"] - table[name]["B low"] if name not in metrics.UNRANGED else math.nan
            mark = "  of the layout" if abs(inside) > abs(between) and abs(inside) > width / 4 else ""
            told.append(bool(mark))
            print(f"  {name:<34}" + "".join(f"{metrics.shown(row[sample]):>14}" for sample in LAYOUT_SAMPLES) + f"{metrics.shown(inside):>17}{metrics.shown(between):>18}{metrics.shown(width):>15}{mark}")
        print(f"  measures of the layout: {sum(told)} of {len(told)}")


def cut_down_row(job: tuple[str, str, int]) -> dict[str, float]:
    stack, sample, size = job
    return metrics.measured(cut_down(metrics.sample_text(stack, sample), size), metrics.known_words(stack))


def cut_down(text: Text, size: int) -> Text:
    out, total = [], 0
    for paragraph in text:
        out.append([])
        for line in paragraph:
            if total >= size:
                return [kept for kept in out if kept]

            out[-1].append(line)
            total += len(line)
    return out


def selfsync() -> None:
    import machines_selfsync

    done = {(row["name"], stack) for row in selfsync_rows() for stack in row if stack in metrics.LAYERS}
    jobs = [(name, tuple(stack for stack in metrics.LAYERS if (name, stack) not in done)) for name in machines_selfsync.texts()]
    jobs = [job for job in jobs if job[1]]
    print(f"selfsync: {len(jobs)} texts of {SELF} to measure", file=sys.stderr, flush=True)
    with Pool(WORKERS) as pool:
        rows = pool.map(selfsync_row, jobs)
    if rows:
        with SELFSYNC.open("a") as store:
            store.write("".join(json.dumps(row) + "\n" for row in rows))


def selfsync_row(job: tuple[str, tuple[str, ...]]) -> dict:
    import machines_selfsync

    name, stacks = job
    machine = next(m for m in machines_selfsync.MACHINES if m.code == SELF)
    text = machines_selfsync.write(machine, name).text
    return {"name": name, **{stack: metrics.measured(metrics.merged(metrics.in_stack(text, stack)), metrics.known_words(stack)) for stack in stacks}}


def selfsync_rows() -> list[dict]:
    runs: dict[str, dict] = {}
    for line in SELFSYNC.read_text().splitlines() if SELFSYNC.exists() else ():
        row = json.loads(line)
        runs.setdefault(row["name"], {}).update(row)
    return list(runs.values())


def medians_of(stack: str) -> dict[str, dict[str, float]]:
    """
    The medians of every machine in one corpus, from the stored runs, with P4 of the self-synchronising family.
    """
    bounds = metrics.ranges(stack)
    out: dict[str, dict[str, float]] = {}
    runs = metrics.stored_runs()
    for code in sorted({row["machine"] for row in runs}):
        rows = [row[stack] for row in runs if row["machine"] == code and stack in row]
        if rows:
            out[code] = {name: metrics.middle([row[name] for row in rows]) for name in bounds}
    own = [row[stack] for row in selfsync_rows() if stack in row]
    if own:
        out["P4 selfsync"] = {name: metrics.middle([row[name] for row in own]) for name in bounds}
    return out


def machines() -> None:
    stacks = list(metrics.STACKS)
    medians = {stack: medians_of(stack) for stack in stacks}
    bounds = {stack: metrics.ranges(stack) for stack in stacks}
    smooth = {stack: metrics.ranges(stack, metrics.CONTINUOUS) for stack in stacks}
    tables = {stack: metrics.stored_table(stack) for stack in stacks}
    listed = [code for code in medians[stacks[0]] if code != "P4 selfsync"]
    print("MACHINES: measures inside the range of B (in brackets inside the range of B continuous), medians over the texts of a machine")
    print("  references of the scale, pieces of the manuscript against a range made from another piece:")
    for stack in stacks:
        print(f"    {stack:<9} of {len(bounds[stack])}: " + "; ".join(f"{label} {n}" for label, n in {**metrics.held_out(stack), **metrics.held_out(stack, metrics.LAYOUT)}.items()))
    print(f"\n  {'machine':<34}" + "".join(f"{stack:>14}" for stack in stacks))
    for code in NOTABLE:
        print(f"  {code:<34}" + "".join(f"{told_inside(medians[stack].get(code), bounds[stack], smooth[stack]):>14}" for stack in stacks))
    counts = {stack: [len(metrics.inside(medians[stack][code], bounds[stack])) for code in listed if code in medians[stack]] for stack in stacks}
    print(f"  {TYPICAL:<34}" + "".join(f"{statistics.median(counts[stack]):>10.0f}    " for stack in stacks))
    print(f"  {'best machine':<34}" + "".join(f"{max(counts[stack]):>10.0f}    " for stack in stacks))
    print(f"  {'machines measured':<34}" + "".join(f"{len(counts[stack]):>10.0f}    " for stack in stacks))
    for family, starts in FAMILIES.items():
        codes = [code for code in listed if code.startswith(starts) and "mixed" not in code and code != "shuffled"]
        print(f"  {family + f' ({len(codes)}), median':<34}" + "".join(f"{statistics.median(len(metrics.inside(medians[stack][code], bounds[stack])) for code in codes if code in medians[stack]):>10.1f}    " for stack in stacks))

    print("\n  which measures fail (outside the range of B)")
    for code in NOTABLE:
        print(f"\n  {code}")
        for stack in stacks:
            if code in medians[stack]:
                print(f"    {stack:<9} " + ", ".join(name for name in bounds[stack] if name not in metrics.inside(medians[stack][code], bounds[stack])))

    print("\nWORDS WRITTEN ONCE: machine against manuscript in every corpus (medians; * = inside the range of B)")
    for name in ONCE:
        print(f"\n  {name}")
        print(f"  {'':<34}" + "".join(f"{stack:>14}" for stack in stacks))
        print(f"  {'manuscript B':<34}" + "".join(f"{metrics.shown(tables[stack][name]['B']):>14}" for stack in stacks))
        print(f"  {'manuscript B continuous':<34}" + "".join(f"{metrics.shown(tables[stack][name][metrics.CONTINUOUS]):>14}" for stack in stacks))
        print(f"  {'manuscript A':<34}" + "".join(f"{metrics.shown(tables[stack][name]['A']):>14}" for stack in stacks))
        print(f"  {'range of B':<34}" + "".join(f"{metrics.shown(bounds[stack][name][0]) + '..' + metrics.shown(bounds[stack][name][1]):>14}" for stack in stacks))
        for code in NOTABLE:
            print(f"  {code:<34}" + "".join(f"{told_value(medians[stack].get(code), name, bounds[stack]):>14}" for stack in stacks))
        print(f"  {'machines inside the range':<34}" + "".join(f"{sum(within(medians[stack][code][name], bounds[stack][name]) for code in listed if code in medians[stack]):>11} of {len(counts[stack])}"[-14:].rjust(14) for stack in stacks))
        print(f"  {'median of all machines':<34}" + "".join(f"{metrics.shown(statistics.median(medians[stack][code][name] for code in listed if code in medians[stack])):>14}" for stack in stacks))

    print("\nMEASURE BY MEASURE: how many of the machines stand inside the range of B in each corpus, and the width of the range against the value of B")
    print(f"  {'measure':<34}" + "".join(f"{stack:>16}" for stack in stacks))
    for name in bounds[stacks[0]]:
        cells = ""
        for stack in stacks:
            if name not in bounds[stack]:
                cells += f"{'no range':>16}"
                continue

            low, high = bounds[stack][name]
            passed = sum(within(medians[stack][code][name], (low, high)) for code in listed if code in medians[stack])
            cells += f"{passed:>4}/{len(counts[stack]):<3} {metrics.shown(low)}..{metrics.shown(high)}"[:16].rjust(16)
        print(f"  {name:<34}{cells}")


class Chain:
    """
    Words drawn glyph by glyph: every glyph by the one or two glyphs before it, as the words of a text have them.
    """

    def __init__(self, words: list[tuple[str, ...]], order: int) -> None:
        self.order = order
        self.after: dict[tuple[str, ...], Counter] = {}
        for word in words:
            padded = (START,) * order + word + (STOP,)
            for at in range(order, len(padded)):
                self.after.setdefault(padded[at - order : at], Counter())[padded[at]] += 1
        self.drawn = {before: (list(seen), list(seen.values())) for before, seen in self.after.items()}

    def word(self, rng: random.Random) -> tuple[str, ...]:
        out = (START,) * self.order
        while True:
            glyphs, weights = self.drawn[out[len(out) - self.order :]]
            glyph = rng.choices(glyphs, weights)[0]
            if glyph == STOP:
                if len(out) > self.order:
                    return out[self.order :]
                continue

            out += (glyph,)


def within(value: float, bounds: tuple[float, float]) -> bool:
    return bounds[0] <= value <= bounds[1]


def told_inside(values: dict[str, float] | None, bounds: dict, smooth: dict) -> str:
    if values is None:
        return "-"
    return f"{len(metrics.inside(values, bounds))} ({len(metrics.inside(values, smooth))})"


def told_value(values: dict[str, float] | None, name: str, bounds: dict) -> str:
    if values is None:
        return "-"
    return metrics.shown(values[name]) + ("*" if within(values[name], bounds[name]) else "")


def lines() -> None:
    print("\nLINES: one line in every form")
    for page, locus in SHOWN_LINES:
        tokens = [token for token in corpus.tokens() if (token.page, token.locus) == (page, locus)]
        print(f"\n  {page}.{locus}, hand {tokens[0].hand}, language {tokens[0].language}")
        print(f"    {'transliteration':<10} " + "".join(token.written + {".": " ", ",": " ", corpus.BREAK: " <-> ", corpus.EDGE: ""}[token.after] for token in tokens))
        for stack, layers in metrics.LAYERS.items():
            print(f"    {stack:<10} " + " ".join("".join(word) for token in tokens for word in corpus.words_of(token, layers)))


if __name__ == "__main__":
    main()
