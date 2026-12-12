"""
One set of measures on every form of the corpus, stored as tables that machines are tested against (RemoteFox, 4 Oct 2026)

    corpora (scripts/corpus.py)  ->  one set of measures  ->  a table for each corpus  <-  machines

The corpora are stacks of layers of the normalized corpus: the text as written, cleaned (noise and the letters in
front of lines and paragraphs taken off), cut carefully, cut loosely, cut into standing words, cut into buckets
(every unit one beginning + core + ending: the standing words with the pieces without a core glued to their
neighbours; in STACKS since 6 Oct 2026, when scripts/extreme_corpora.py earn let it stay); the free variants
are merged in all of them, as the old readers do. The text cut to the end (STUDIED) gets a table and no
machines: its measures of the vocabulary come out the same for the manuscript and for its glyphs in any order
(scripts/extreme_corpora.py earn, docs/pozorovani/krajni_korpusy.md), so nothing is tested against it. The measures are the 21 facts of the sieve (scripts/facts.py) and the numbers of
the summary of machines (scripts/unglued_machines.py), taken by one function on any text given as paragraphs of
lines of words. A table holds every measure on languages A and B, on their halves and on hands 1 to 3, and a
range for A and for B: from the lowest to the highest of the language and its two halves, widened on both
sides by that spread, at least by PAD of the value. A machine is tested against a table after its text went
through the same layers as the corpus of the table: the letters by the rule learned on its own text, the cut by
the pieces of the manuscript, the cut to the end by the pattern and by the words standing alone in its own text.

Samples: A, B, their halves, hands, alternate pages; and three that keep the layout of the page apart (FAKTA
A35): "B continuous" (lines not broken by a drawing on the pages of recipes, of text only and of the baths),
"A unbroken" and "A broken" (lines of A without and with a drawing in them); and the dense text, the lines of
paragraphs that no drawing breaks on any page: "dense B" and "dense hand 1" to "dense hand 3" (dense A is
"A unbroken"). A table carries a second range,
from B continuous and its halves; the range of B is made as before. A measure that a cut makes trivial has no
range in that corpus (NO_RANGE, with the reason).

The size of the vocabulary is taken on the first VOCABULARY words, so that a half and a whole text compare.
The text of a machine has its free variants merged after the layers, as the corpora are read. The count of
measures inside the range has no ceiling at the number of measures: held_out says how many a piece of the
manuscript has inside a range made by the same rule from another piece: alternate pages of B (a like sample of
the same text), the halves of B that follow one another (another part: another hand and section), language A.

Modes:
tables    Measure the corpora and write metrics/tables/<corpus>.tsv.
machines  Run the machines of scripts/unglued_machines.py (codes as arguments, all by default) on their texts
          and store every measure in every corpus in metrics/machines.jsonl. A run is skipped corpus by corpus:
          for a stored run only the corpora missing from its row are measured. The text a machine wrote is
          kept in metrics/texts/ (not in git) and read from there the next time. Rows are appended every FLUSH
          seconds and the store is written as one row a run at the end; workers=N sets the number of workers.
verify    Write the texts of some stored runs again (codes as arguments; the first text of every machine by
          default) and measure them in the corpora their rows hold: the stored numbers must come out exactly.
languages The texts of real languages as rows of the system (data/period, every text with FLOOR words and more,
          its first LANGUAGE_WORDS words, lower case, accents taken off, in lines and paragraphs as long as
          those of language B), stored in metrics/languages.jsonl like the runs of machines (skipped form by
          form, appended every FLUSH seconds; workers=N). Three forms:
          natural   the text as it is, against the table of the manuscript as written;
          glued     the same text with spaces left out by the habit of the manuscript: the space after a word
                    is left out as often as the manuscript leaves it out after a word of that length (1, 2, 3,
                    4 and more glyphs; apart for a word that is itself glued to the one before), read from the
                    careful cut of the text of paragraphs. Against the table as written: the manuscript as
                    written is the glued text.
          cut       the glued text cut again by the careful rule (unglued.Cutter learned on the glued text
                    itself), with "one syllable" (consonants, vowels, consonants) standing for the pattern of
                    the word, which a language has not; texts in Latin letters only. Against the careful table.
                    The answer is known here, so the row also says how many of the dropped spaces came back
                    and how many true words were cut.
          glued by rank, cut by rank   a second rule of gluing, to see how much the answer hangs on the rule:
                    the k-th commonest short word of the text (SHORT letters and fewer) is glued to the next
                    word as often as the k-th commonest short word of the manuscript is (careful reading),
                    every other word as often as the other words of the manuscript are. Only on the largest
                    text of every group.
          Nulls, on the largest text of every group, through the same steps: the same text with its words
          shuffled (name#words) and with the letters shuffled inside every word (name#letters).
          The largest texts of the groups are done first, so that a run cut short covers every group.
          The cuts of the manuscript follow the pattern of its word and cannot be applied to another script;
          the free variants are not merged, a language has none. Measures made for the glyphs of the
          manuscript (the k-stems, ch with a prefix, the cores, the pieces of the word) are computed on the
          letters as they are and mean little there; they are listed apart in the summary (SCRIPT_BOUND).
compare   The comparison as a function of two texts. A source is any text measured whole and in its two halves
          (source_of): a sample of the manuscript, the text of a machine, a text of a language as it is,
          glued, or glued and cut. similar(reference, text, corpus) says which measures of the text fall
          inside the range of the reference, made as the range of B is made (the reference and its halves,
          widened by their spread, at least PAD); a reference under MINIMUM words is refused. It is not
          symmetric, so both directions are printed. The mode measures a selection (COMPARED) in the corpora
          as written and careful, keeps the sources in metrics/sources.jsonl, and prints the table of both
          directions, the nearest neighbours of the manuscript, the calibration between texts of languages,
          and the gluing hypothesis as queries.
summary   For every corpus: the machines by the number of measures inside the range of B (medians over the
          texts), written to metrics/machines_<corpus>.tsv.
markdown  The tables and the summary as docs/distributed/korpusy/tabulky.md and docs/distributed/korpusy/vysledky_stroju.md.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/metrics.py tables > metrics/tables_run.txt

Phase 1b of the refactor (30 Oct 2026) cut this part out of metrics.py (the measures take the facts of the sieve
and the generators of machines, both archived) and archived it verbatim; the corpora, samples and ranges stay in
metrics.py. Frozen, does not run from here.
"""

from __future__ import annotations

import os
import re
import sys
import gzip
import json
import math
import time
import random
import statistics
import machines_synthesis as ms
from facts import FACTS
from metrics import DOCS
from metrics import RUNS
from metrics import Text
from metrics import Word
from metrics import same
from metrics import told
from pathlib import Path
from facts import Context
from metrics import DENSE
from metrics import FLOOR
from metrics import FLUSH
from metrics import FORMS
from metrics import LATIN
from metrics import NULLS
from metrics import SHEET
from metrics import SHOWN
from metrics import STORE
from metrics import TEXTS
from metrics import count
from metrics import habit
from metrics import share
from metrics import shown
from core_gain import gain
from metrics import GROUPS
from metrics import LAYERS
from metrics import LAYOUT
from metrics import PERIOD
from metrics import RANGED
from metrics import SPOKEN
from metrics import STACKS
from metrics import Source
from metrics import TABLES
from metrics import VOWELS
from metrics import inside
from metrics import merged
from metrics import middle
from metrics import ranged
from metrics import ranges
from core_gain import cores
from metrics import SAMPLES
from metrics import SOURCES
from metrics import WORKERS
from metrics import as_text
from metrics import several
from metrics import similar
from metrics import COMPARED
from metrics import DOCUMENT
from metrics import HELD_OUT
from metrics import MEASURES
from metrics import NO_RANGE
from metrics import in_stack
from metrics import range_of
from metrics import BY_LENGTH
from metrics import LONG_LINE
from metrics import CONTINUOUS
from metrics import CZECH_HELD
from metrics import VOCABULARY
from collections import Counter
from metrics import CALIBRATION
from metrics import append_rows
from metrics import how_to_read
from metrics import known_words
from metrics import sample_text
from metrics import stored_runs
from cipher_family import traces
from metrics import CZECH_STACKS
from metrics import SCRIPT_BOUND
from metrics import stored_table
from multiprocessing import Pool
from metrics import CZECH_REASONS
from metrics import corpus_anchor
from metrics import habit_by_rank
from metrics import in_lines_of_b
from metrics import language_page
from machines_labels import pieces
from metrics import SHOWN_MEASURES
from metrics import cut_as_careful
from metrics import glued_by_habit
from metrics import language_words
from metrics import machine_source
from metrics import SHOWN_LANGUAGES
from topic_locality import locality
from machines_appended import favour
from metrics import stored_languages
from machines_grille import seam_bits
from metrics import spaces_of_manuscript

from box.sources.glue import fits


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "tables"
    STORE.mkdir(exist_ok=True)
    if mode == "tables":
        tables(sys.argv[2:])
    elif mode == "machines":
        machines(sys.argv[2:])
    elif mode == "verify":
        verify(sys.argv[2:])
    elif mode == "languages":
        languages(sys.argv[2:])
    elif mode == "compare":
        compare(sys.argv[2:])
    elif mode == "summary":
        summary()
    elif mode == "markdown":
        markdown()
    else:
        raise ValueError(f"unknown mode {mode}")


def tables(arguments: list[str]) -> None:
    workers = next((int(argument.split("=")[1]) for argument in arguments if argument.startswith("workers=")), WORKERS)
    TABLES.mkdir(exist_ok=True)
    jobs = [(stack, sample) for stack in LAYERS for sample in SAMPLES]
    with Pool(workers) as pool:
        found = dict(zip(jobs, pool.map(sample_row, jobs)))

    for stack in LAYERS:
        rows = {sample: found[stack, sample] for sample in SAMPLES}
        names = list(rows["B"])
        head = ["measure", *SAMPLES, *(f"{ranged} {end}" for ranged in RANGED for end in ("low", "high"))]
        lines = ["\t".join(head)]
        for name in names:
            ends = [end for pieces_ in RANGED.values() for end in range_of([rows[piece][name] for piece in pieces_])]
            lines.append("\t".join([name, *(shown(rows[sample][name]) for sample in SAMPLES), *(shown(end) for end in ends)]))
        (TABLES / f"{stack}.tsv").write_text("\n".join(lines) + "\n")
        print(f"\n{stack}: layers {', '.join(LAYERS[stack])}, free variants merged")
        print(f"  {'':<34}" + "".join(f"{sample:>9}" for sample in SAMPLES) + f"{'range of B':>22}")
        for line in lines[1:]:
            cells = line.split("\t")
            print(f"  {cells[0]:<34}" + "".join(f"{cell:>9}" for cell in cells[1 : len(SAMPLES) + 1]) + f"{cells[len(SAMPLES) + 1]:>11} {cells[len(SAMPLES) + 2]:>10}" + ("   no range: " + NO_RANGE[stack][cells[0]] if cells[0] in NO_RANGE.get(stack, {}) else ""))


def sample_row(job: tuple[str, str]) -> dict[str, float]:
    stack, sample = job
    return measured(sample_text(stack, sample), known_words(stack))


def measured(text: Text, known: frozenset[Word]) -> dict[str, float]:
    """
    Every measure of the set on one text; known are the words of B in the same corpus.
    """
    context = Context(text)
    lines = [line for paragraph in context.paragraphs for line in paragraph]
    words = [w for line in lines for w in line]
    spelled = ["".join(w) for w in words]
    rng = random.Random(1)
    out = {"words": len(words)}
    for fact in FACTS:
        try:
            out[fact.name] = fact.measure(context)
        except ZeroDivisionError:
            out[fact.name] = math.nan

    ending_core, _, four = traces(context.paragraphs)
    seen = Counter(words[:VOCABULARY])
    counts = Counter(words)
    lengths = [len(w) for w in words]
    bodies = [ms.split_begin(w)[1] for w in spelled]
    found = locality([bodies[at : at + DOCUMENT] for at in range(0, len(bodies) - DOCUMENT + 1, DOCUMENT)], rng)
    backs = [pieces(w)[4] for w in spelled]
    long = [line for line in lines if len(line) >= LONG_LINE]
    first = share(counts[line[0]] == 1 for line in long)
    inside = share(counts[w] == 1 for line in long for w in line[2:-2])
    out.update(
        {
            "core gain (bits)": gain(cores(context.paragraphs)),
            "ending -> next core (bits)": ending_core,
            "four commonest cores": four,
            f"different words in {VOCABULARY}": len(seen),
            "of them once": sum(n == 1 for n in seen.values()) / len(seen),
            "words written once": sum(n == 1 for n in counts.values()) / len(words),
            "once: line start / inside": first / inside if inside else math.nan,
            "word length": statistics.fmean(lengths),
            "word length spread (all words)": statistics.pstdev(lengths),
            "outside the pattern": share(not fits(w) for w in words),
            "words found in B": share(w in known for w in words),
            "seam (bits)": seam_bits(lines),
            "front ~ back piece (bits)": ms.binding([["".join(w) for w in line] for line in lines], rng),
            "own repeated words": found["own"],
            "words bound to a paragraph": found["bound ratio"],
            "sheet -> back piece (bits)": favour([backs[at : at + SHEET] for at in range(0, len(backs) - SHEET + 1, SHEET)], rng),
        }
    )
    return out


def machines(arguments: list[str]) -> None:
    import unglued_machines

    workers = next((int(argument.split("=")[1]) for argument in arguments if argument.startswith("workers=")), WORKERS)
    codes = [argument for argument in arguments if not argument.startswith("workers=")]
    stored = {(row["machine"], row["name"]): row for row in stored_runs()}
    jobs = []
    for machine in unglued_machines.MACHINES:
        for name in machine.texts() if not codes or machine.code in codes else ():
            missing = tuple(stack for stack in STACKS if stack not in stored.get((machine.code, name), {}))
            if missing:
                jobs.append((machine.code, name, missing))

    TEXTS.mkdir(exist_ok=True)
    print(f"{len(jobs)} runs to do ({sum(len(job[2]) for job in jobs)} measurements), {len(stored)} runs stored, {workers} workers", flush=True)
    started = last = time.time()
    waiting: list[dict] = []
    try:
        with Pool(workers) as pool:
            for done, row in enumerate(pool.imap_unordered(machine_row, jobs), 1):
                if row is None:
                    continue

                waiting.append(row)
                print(f"  {done:>4}/{len(jobs)} {(time.time() - started) / 60:>6.1f} min  {row['machine']:<14}{row['name'][:40]:<42}" + "  ".join(f"{stack} {len(inside(row[stack], ranges(stack)))}" for stack in STACKS if stack in row), flush=True)
                if time.time() - last >= FLUSH:
                    append_rows(RUNS, waiting)
                    last = time.time()
    finally:
        append_rows(RUNS, waiting)

    lines = RUNS.read_text().count("\n") if RUNS.exists() else 0
    runs = stored_runs()
    if lines > len(runs):
        RUNS.write_text("".join(json.dumps(row) + "\n" for row in runs))
        print(f"{lines} appended rows written as {len(runs)} runs", flush=True)


def machine_row(job: tuple[str, str, tuple[str, ...]]) -> dict | None:
    code, name, stacks = job
    text = machine_text(code, name)
    if text is None:
        return None
    return {"machine": code, "name": name, **{stack: measured(merged(in_stack(text, stack)), known_words(stack)) for stack in stacks}}


def machine_text(code: str, name: str, again: bool = False) -> Text | None:
    """
    The text the machine writes for one of its texts: read from metrics/texts/ when it was written before
    (machines have fixed seeds), written and kept otherwise; again writes it anew and holds it against the
    kept one.
    """
    import unglued_machines

    path = TEXTS / (re.sub(r"[^\w.-]+", "_", f"{code}__{name}") + ".json.gz")
    kept = None
    if path.exists():
        with gzip.open(path, "rt") as file:
            kept = [[[tuple(w) for w in line] for line in paragraph] for paragraph in json.load(file)]
        if not again:
            return kept

    text = next(m for m in unglued_machines.MACHINES if m.code == code).write(name)
    if text is None:
        return None

    text = [[[tuple(w) for w in line] for line in paragraph] for paragraph in text]
    if kept is not None and kept != text:
        raise ValueError(f"{code}, {name}: the text written again is not the text kept in {path}")

    if kept is None:
        TEXTS.mkdir(exist_ok=True)
        partial = path.with_suffix(f".{os.getpid()}.partial")
        with gzip.open(partial, "wt") as file:
            json.dump(text, file)
        partial.replace(path)
    return text


def verify(codes: list[str]) -> None:
    """
    The stored numbers of old runs against the same runs done again: the text written anew, taken through the
    layers and measured in every corpus the stored row holds.
    """
    import unglued_machines

    stored = {(row["machine"], row["name"]): row for row in stored_runs()}
    firsts = dict((machine, name) for machine, name in reversed(list(stored)))
    workers = next((int(code.split("=")[1]) for code in codes if code.startswith("workers=")), WORKERS)
    codes = [code for code in codes if not code.startswith("workers=")]
    jobs = [(code, name) for code, name in firsts.items() if not codes or code in codes]
    print(f"{len(jobs)} stored runs written and measured again", flush=True)
    wrong = 0
    with Pool(workers) as pool:
        for code, name, row in pool.imap_unordered(verify_row, jobs):
            old = stored[code, name]
            differ = [(stack, measure) for stack in row for measure, value in row[stack].items() if not same(value, old[stack][measure])]
            wrong += bool(differ)
            print(f"  {code:<14}{name[:40]:<42}{', '.join(row)}: " + (f"{len(differ)} numbers differ: " + "; ".join(f"{stack} {measure} {old[stack][measure]} -> {row[stack][measure]}" for stack, measure in differ[:6]) if differ else "every number as stored"), flush=True)
    print(f"{wrong} of {len(jobs)} runs differ from the stored numbers")
    if wrong:
        raise ValueError("stored runs do not come out again")


def verify_row(job: tuple[str, str]) -> tuple[str, str, dict]:
    code, name = job
    old = next(row for row in stored_runs() if (row["machine"], row["name"]) == job)
    text = machine_text(code, name, again=True)
    return code, name, {stack: measured(merged(in_stack(text, stack)), known_words(stack)) for stack in STACKS if stack in old}


def languages(arguments: list[str]) -> None:
    workers = next((int(argument.split("=")[1]) for argument in arguments if argument.startswith("workers=")), WORKERS)
    stored = {row["name"]: row for row in stored_languages()}
    largest: dict[str, Path] = {}
    for path in sorted(PERIOD.glob("*.txt")):
        group = path.stem.split("_")[0]
        if group not in largest or path.stat().st_size > largest[group].stat().st_size:
            largest[group] = path
    wanted = [(path.stem, tuple(FORMS)) for path in largest.values()]
    wanted += [(f"{path.stem}#{null}", BY_LENGTH) for path in largest.values() for null in NULLS]
    wanted += [(path.stem, BY_LENGTH) for path in sorted(PERIOD.glob("*.txt")) if path not in largest.values()]
    jobs = []
    for name, forms in wanted:
        missing = tuple(form for form in forms if form not in stored.get(name, {}))
        if missing and not stored.get(name, {}).get("skipped"):
            jobs.append((name, missing))

    print(f"{len(jobs)} texts to do, {len(stored)} stored, {workers} workers", flush=True)
    started = last = time.time()
    waiting: list[dict] = []
    try:
        with Pool(workers) as pool:
            for done, row in enumerate(pool.imap_unordered(language_row, jobs), 1):
                waiting.append(row)
                print(f"  {done:>4}/{len(jobs)} {(time.time() - started) / 60:>6.1f} min  {row['name'][:44]:<46}" + (row.get("skipped") or "  ".join(f"{form} {len(inside(row[form], ranges(FORMS[form])))}" for form in FORMS if row.get(form))), flush=True)
                if time.time() - last >= FLUSH:
                    append_rows(SPOKEN, waiting)
                    last = time.time()
    finally:
        append_rows(SPOKEN, waiting)


def language_row(job: tuple[str, tuple[str, ...]]) -> dict:
    name, forms = job
    source, _, null = name.partition("#")
    words = language_words(PERIOD / f"{source}.txt")
    row = {"name": name, "group": name.split("_")[0], "null": null}
    if len(words) < FLOOR:
        return {**row, "skipped": f"{len(words)} words"}

    rng = random.Random(name)
    if null == "words":
        rng.shuffle(words)
    elif null == "letters":
        words = [tuple(rng.sample(w, len(w))) for w in words]

    latin = share(c in VOWELS for w in words for c in w) >= LATIN
    row["latin"] = latin
    natural = in_lines_of_b(words)
    stuck = glued_by_habit(natural, rng, habit())
    if "natural" in forms:
        row["natural"] = measured(as_text(natural), known_words("written"))
    if "glued" in forms:
        row["glued"] = measured(as_text([[[sum(parts, ()) for parts in line] for line in paragraph] for paragraph in stuck]), known_words("written"))
        row["spaces left out"] = sum(len(parts) - 1 for paragraph in stuck for line in paragraph for parts in line) / max(sum(len(line) - 1 for paragraph in natural for line in paragraph), 1)
    if "cut" in forms and latin:
        cut, told_ = cut_as_careful(stuck)
        row["cut"] = measured(as_text(cut), known_words("careful"))
        row.update(told_)
    elif "cut" in forms:
        row["cut"] = None
    if "glued by rank" in forms or "cut by rank" in forms:
        ranked = glued_by_habit(natural, rng, habit_by_rank(words))
        row["glued by rank"] = measured(as_text([[[sum(parts, ()) for parts in line] for line in paragraph] for paragraph in ranked]), known_words("written"))
        row["spaces left out by rank"] = sum(len(parts) - 1 for paragraph in ranked for line in paragraph for parts in line) / max(sum(len(line) - 1 for paragraph in natural for line in paragraph), 1)
        row["cut by rank"] = None
        if latin:
            cut, told_ = cut_as_careful(ranked)
            row["cut by rank"] = measured(as_text(cut), known_words("careful"))
            row.update({f"{key} by rank": value for key, value in told_.items()})
    return row


def held_out(stack: str, pairs: dict[str, tuple[str, tuple[str, ...]]] = HELD_OUT) -> dict[str, int]:
    """
    How many measures a piece of the manuscript has inside a range made from another piece by the same rule.
    """
    table = stored_table(stack)
    names = [name for name in table if ranged(stack, name)]
    out = {}
    for label, (sample, pieces) in pairs.items():
        bounds = {name: range_of([table[name][piece] for piece in pieces]) for name in names}
        out[label] = sum(1 for name in names if bounds[name][0] <= table[name][sample] <= bounds[name][1])
    return out


def summary() -> None:
    runs = stored_runs()
    codes = sorted({row["machine"] for row in runs})
    for stack in STACKS:
        bounds, continuous = ranges(stack), ranges(stack, CONTINUOUS)
        placed = []
        for code in codes:
            rows = [row[stack] for row in runs if row["machine"] == code and stack in row]
            if not rows:
                continue

            medians = {name: middle([row[name] for row in rows]) for name in bounds}
            held = inside(medians, bounds)
            placed.append((len(held), code, len(rows), [name for name in bounds if name not in held], medians, inside(medians, continuous)))
        placed.sort(key=lambda item: -item[0])
        head = ["machine", "texts", "inside", "of", "outside the range", *bounds, f"inside the range of {CONTINUOUS}", f"outside the range of {CONTINUOUS}"]
        lines = ["\t".join(head)] + ["\t".join([code, str(texts), str(held), str(len(bounds)), "; ".join(out), *(shown(medians[name]) for name in bounds), str(len(smooth)), "; ".join(name for name in continuous if name not in smooth)]) for held, code, texts, out, medians, smooth in placed]
        (STORE / f"machines_{stack}.tsv").write_text("\n".join(lines) + "\n")
        print(f"\n{stack}: machines by the number of the {len(bounds)} measures inside the range of B (medians over their texts); in brackets inside the range of {CONTINUOUS}")
        print("  pieces of the manuscript against a range made from another piece: " + "; ".join(f"{label} {n}" for label, n in held_out(stack).items()))
        print("  layout of the page: " + "; ".join(f"{label} {n}" for label, n in held_out(stack, LAYOUT).items()))
        for name, reason in NO_RANGE.get(stack, {}).items():
            print(f"  no range for {name}: {reason}")
        for held, code, texts, out, _, smooth in placed[:SHOWN]:
            print(f"  {code:<14} {held:>2} ({len(smooth):>2})  ({texts} texts)  outside: {', '.join(out)}")

    told_ = language_summary()
    if told_:
        (STORE / "languages_summary.txt").write_text("\n".join(told_) + "\n")
        print("\n" + "\n".join(told_))


def source_of(label: str, text: Text, stack: str) -> Source:
    """
    A text that already went through the layers of the corpus, measured whole and in its halves (by paragraphs).
    """
    half = len(text) // 2
    known = known_words(stack)
    return Source(label, measured(text, known), (measured(text[:half], known), measured(text[half:], known)))


def manuscript_source(stack: str, sample: str) -> Source:
    table = stored_table(stack)
    if f"{sample}1" in SAMPLES or f"{sample} 1" in SAMPLES:
        first, second = (f"{sample}1", f"{sample}2") if f"{sample}1" in SAMPLES else (f"{sample} 1", f"{sample} 2")
        return Source(sample, {name: row[sample] for name, row in table.items()}, tuple({name: row[half] for name, row in table.items()} for half in (first, second)))
    return source_of(sample, sample_text(stack, sample), stack)


def compared_text(kind: str, label: str, form: str, stack: str) -> Text:
    if kind == "manuscript":
        return sample_text(stack, label)

    if kind == "machine":
        import unglued_machines

        name = next(m for m in unglued_machines.MACHINES if m.code == label).texts()[0]
        return merged(in_stack(machine_text(label, name), stack))

    group, _, rank = label.partition("_")
    paths = sorted((path for path in PERIOD.glob(f"{group}_*.txt")), key=lambda path: -path.stat().st_size)
    path = paths[int(rank) - 1]
    natural = in_lines_of_b(language_words(path))
    if form == "natural":
        return as_text(natural)

    stuck = glued_by_habit(natural, random.Random(path.stem), habit())
    if form == "glued":
        return as_text([[[sum(parts, ()) for parts in line] for line in paragraph] for paragraph in stuck])
    return as_text(cut_as_careful(stuck)[0])


def compared_source(job: tuple[str, str, str, str]) -> dict:
    kind, label, form, stack = job
    if kind == "manuscript" and label in RANGED:
        found = manuscript_source(stack, label)
    else:
        found = source_of(label, compared_text(kind, label, form, stack), stack)
    return {"kind": kind, "label": label, "form": form, "stack": stack, "whole": found.whole, "halves": found.halves}


def compare(arguments: list[str]) -> None:
    workers = next((int(argument.split("=")[1]) for argument in arguments if argument.startswith("workers=")), WORKERS)
    jobs = [(kind, label, "natural", stack) for stack in ("written", "careful") for kind in ("manuscript", "machine") for label in COMPARED[kind]]
    jobs += [("language", label, form, FORMS[form]) for label in COMPARED["language"] for form in BY_LENGTH if form != "cut" or label.split("_")[0] not in ("hebrew", "arabic")]
    kept = {(row["kind"], row["label"], row["form"], row["stack"]): row for row in map(json.loads, SOURCES.read_text().splitlines())} if SOURCES.exists() else {}
    todo = [job for job in jobs if job not in kept]
    print(f"{len(todo)} sources to measure, {len(kept)} kept", file=sys.stderr, flush=True)
    with Pool(workers) as pool:
        for row in pool.imap_unordered(compared_source, todo):
            kept[row["kind"], row["label"], row["form"], row["stack"]] = row
            with SOURCES.open("a") as store:
                store.write(json.dumps(row) + "\n")
            print(f"  {row['label']} {row['form']} {row['stack']}", file=sys.stderr, flush=True)

    def source(kind: str, label: str, form: str, stack: str) -> Source:
        row = kept[kind, label, form, stack]
        return Source(f"{label}{'' if form == 'natural' else ' ' + form}", row["whole"], tuple(row["halves"]))

    print("COMPARE: similar(reference, text, corpus) = how many measures of the text fall inside the range of the reference (the reference and its halves)")
    b = source("manuscript", "B", "natural", "written")
    runs = stored_runs()
    same = sum(similar(b, machine_source(row, "written"), "written").inside == inside(row["written"], ranges("written")) for row in runs)
    print(f"  the old count comes out of the function: machine against B as written, the same measures inside in {same} of {len(runs)} stored runs")
    for stack, form in (("written", "natural"), ("careful", "cut")):
        listed = [("manuscript", label, "natural") for label in COMPARED["manuscript"]] + [("machine", label, "natural") for label in COMPARED["machine"]]
        listed += [("language", label, form) for label in COMPARED["language"] if ("language", label, form, stack) in kept]
        sources = [source(kind, label, form_, stack) for kind, label, form_ in listed]
        size = len([name for name in sources[0].whole if ranged(stack, name)])
        print(f"\n  corpus {stack}{'' if stack == 'written' else ' (languages glued by the habit of the manuscript and cut again)'}: measures of {size} inside; row = text, column = reference")
        own = [one for one in sources if one.label in COMPARED["manuscript"]]
        print(f"  {'':<22}" + "".join(f"{'in ' + one.label:>12}" for one in own) + "   |" + "".join(f"{one.label + ' in it':>15}" for one in own))
        for text in sources:
            print(f"  {text.label[:21]:<22}" + "".join(f"{'-' if text is one else len(similar(one, text, stack).inside):>12}" for one in own) + "   |" + "".join(f"{'-' if text is one else len(similar(text, one, stack).inside):>15}" for one in own))
        for sample in ("B", "A"):
            mine = next(one for one in sources if one.label == sample)
            others = [one for one in sources if one.label not in COMPARED["manuscript"]]
            into = sorted(others, key=lambda one: -len(similar(one, mine, stack).inside))[:4]
            out_of = sorted(others, key=lambda one: -len(similar(mine, one, stack).inside))[:4]
            print(f"  nearest to {sample} outside the manuscript: {sample} in the range of " + ", ".join(f"{one.label} {len(similar(one, mine, stack).inside)}" for one in into) + f"; in the range of {sample}: " + ", ".join(f"{one.label} {len(similar(mine, one, stack).inside)}" for one in out_of))

    print("\n  calibration between texts of languages, as they are (both directions)")
    for label, pairs in CALIBRATION.items():
        cells = []
        for one, other in pairs:
            a, c = source("language", one, "natural", "written"), source("language", other, "natural", "written")
            cells.append(f"{one} / {other} {len(similar(a, c, 'written').inside)} and {len(similar(c, a, 'written').inside)}")
        print(f"    {label}: " + "; ".join(cells))
    a = source("manuscript", "A", "natural", "written")
    print(f"    the manuscript: A in the range of B {len(similar(b, a, 'written').inside)}, B in the range of A {len(similar(a, b, 'written').inside)}")

    print("\n  the gluing hypothesis as queries (as written): language in the range of B, glued language in the range of B; B in the range of the language, of the glued language; the cut language in the range of the language itself, and the language in the range of its cut self")
    for label in COMPARED["language"]:
        natural, stuck = source("language", label, "natural", "written"), source("language", label, "glued", "written")
        cells = f"{len(similar(b, natural, 'written').inside):>4}{len(similar(b, stuck, 'written').inside):>4}   {len(similar(natural, b, 'written').inside):>4}{len(similar(stuck, b, 'written').inside):>4}"
        if ("language", label, "cut", "careful") in kept:
            cut = source("language", label, "cut", "careful")
            cells += f"   {len(similar(natural, cut, 'written').inside):>4}{len(similar(cut, natural, 'written').inside):>4}   glued in the range of the language {len(similar(natural, stuck, 'written').inside)}"
        print(f"    {label:<14}{cells}")


def language_summary() -> list[str]:
    """
    The texts of languages against the tables: how many measures inside the range of B in each form, measure
    by measure how many texts are inside, and what gluing and cutting does to a text whose words are known.
    """
    every = [row for row in stored_languages() if not row.get("skipped")]
    rows = [row for row in every if not row.get("null")]
    if not rows:
        return []

    out = [f"languages: {len(rows)} texts of {len({row['group'] for row in rows})} groups with {FLOOR} words and more ({sum(row['latin'] for row in rows)} in Latin letters); {sum(1 for row in stored_languages() if row.get('skipped'))} shorter texts left out"]
    counts = {}
    for form, stack in FORMS.items():
        bounds = ranges(stack)
        have = [row for row in rows if row.get(form)]
        if not have:
            continue
        counts[form] = {row["name"]: len(inside(row[form], bounds)) for row in have}
        free = [name for name in bounds if name not in SCRIPT_BOUND]
        apart = sorted(len([name for name in inside(row[form], bounds) if name in free]) for row in have)
        values = sorted(counts[form].values())
        groups: dict[str, list[int]] = {}
        for row in have:
            groups.setdefault(row["group"], []).append(counts[form][row["name"]])
        by_group = sorted(statistics.median(found) for found in groups.values())
        out.append(f"\n{form} against the table {stack}: {len(have)} texts; measures inside the range of B of {len(bounds)}: median {statistics.median(values):.0f}, 5 % {values[len(values) // 20]}, 95 % {values[len(values) * 19 // 20]}, highest {values[-1]}; medians of the {len(groups)} groups from {by_group[0]:.0f} to {by_group[-1]:.0f}, median {statistics.median(by_group):.0f}")
        out.append(f"  without the {len(bounds) - len(free)} measures made for the glyphs of the manuscript, of {len(free)}: median {statistics.median(apart):.0f}, 5 % {apart[len(apart) // 20]}, 95 % {apart[len(apart) * 19 // 20]}, highest {apart[-1]}")
        best = sorted(have, key=lambda row: -counts[form][row["name"]])[:5]
        out.append("  the highest: " + "; ".join(f"{row['name'][:40]} {counts[form][row['name']]}" for row in best))
        out.append(f"  {'measure':<34}{'B':>9}{'range of B':>22}{'texts: 5 %':>12}{'median':>10}{'95 %':>10}{'inside':>8}")
        table = stored_table(stack)
        for name, (low, high) in bounds.items():
            found = sorted(row[form][name] for row in have if not math.isnan(row[form][name]))
            within_ = sum(low <= value <= high for value in found)
            out.append(f"  {name:<34}{shown(table[name]['B']):>9}{shown(low) + '..' + shown(high):>22}{shown(found[len(found) // 20]):>12}{shown(statistics.median(found)):>10}{shown(found[len(found) * 19 // 20]):>10}{within_:>8}" + ("   glyphs" if name in SCRIPT_BOUND else "") + ("   NO TEXT INSIDE" if not within_ else ""))

    out += language_gluing(every)
    cut = [row for row in rows if row.get("cut")]
    if cut:
        out.append(f"\ndamage: {len(cut)} texts in Latin letters glued by the habit of the manuscript and cut again by the careful rule (medians)")
        out.append("  " + "; ".join(f"{key} {statistics.median(row[key] for row in cut):.1%}" for key in ("spaces left out", "spaces back", "glued words cut right", "true words cut")))
        out.append(f"  measures inside: natural against written {statistics.median(counts['natural'][row['name']] for row in cut):.0f}, glued against written {statistics.median(counts['glued'][row['name']] for row in cut):.0f}, cut against careful {statistics.median(counts['cut'][row['name']] for row in cut):.0f}")
        out.append(f"  {'measure':<34}{'natural':>10}{'glued':>10}{'cut':>10}{'cut within 10 % of natural':>28}{'same side of the range':>24}{'glued inside, natural not':>27}")
        written, careful = ranges("written"), ranges("careful")
        for name in written:
            near = sum(abs(row["cut"][name] - row["natural"][name]) <= 0.1 * abs(row["natural"][name]) for row in cut)
            side = sum((written[name][0] <= row["natural"][name] <= written[name][1]) == (careful[name][0] <= row["cut"][name] <= careful[name][1]) for row in cut)
            gained = sum(written[name][0] <= row["glued"][name] <= written[name][1] and not written[name][0] <= row["natural"][name] <= written[name][1] for row in cut)
            out.append(f"  {name:<34}" + "".join(f"{shown(middle([row[form][name] for row in cut])):>10}" for form in BY_LENGTH) + f"{near:>28}{side:>24}{gained:>27}")
    return out


def language_gluing(every: list[dict]) -> list[str]:
    """
    Does gluing make a language look like the manuscript, and does cutting give back what gluing took: the
    largest text of every group in every form, with its nulls, and a handful of named languages.
    """
    first = {row["name"]: row for row in every if row.get("glued by rank")}
    if not first:
        return []

    written, careful, table = ranges("written"), ranges("careful"), stored_table("written")
    nulls = {null: [row for row in every if row.get("null") == null and row["name"].split("#")[0] in first] for null in NULLS}
    out = [f"\ngluing: the largest text of each of {len(first)} groups; medians. B and A: the manuscript as written; the careful cut of B in brackets"]
    out.append(f"  spaces left out: by length {statistics.median(row['spaces left out'] for row in first.values()):.1%}, by rank {statistics.median(row['spaces left out by rank'] for row in first.values()):.1%}; the manuscript by the careful reading {sum(left for _, _, left in spaces_of_manuscript()) / len(spaces_of_manuscript()):.1%}")
    latin = [row for row in first.values() if row.get("cut")]
    out.append(f"  cut back ({len(latin)} texts in Latin letters): spaces back {statistics.median(row['spaces back'] for row in latin):.1%} (by rank {statistics.median(row['spaces back by rank'] for row in latin):.1%}), glued words cut right {statistics.median(row['glued words cut right'] for row in latin):.1%} ({statistics.median(row['glued words cut right by rank'] for row in latin):.1%}), true words cut {statistics.median(row['true words cut'] for row in latin):.1%} ({statistics.median(row['true words cut by rank'] for row in latin):.1%})")
    out.append("  measures inside the range of B (natural and glued against written, cut against careful): " + "; ".join(f"{form} {statistics.median(len(inside(row[form], ranges(FORMS[form]))) for row in first.values() if row.get(form)):.0f}" for form in FORMS) + "; nulls " + "; ".join(f"{null}: " + ", ".join(f"{form} {statistics.median(len(inside(row[form], ranges(FORMS[form]))) for row in nulls[null] if row.get(form)):.0f}" for form in BY_LENGTH) for null in NULLS if nulls[null]))
    out.append(f"  {'measure':<32}{'B':>8}{'(careful)':>10}{'A':>8} |" + "".join(f"{form:>14}" for form in FORMS) + " |" + "".join(f"{null + ' ' + form:>16}" for null in NULLS for form in BY_LENGTH))
    careful_table = stored_table("careful")
    for name in SHOWN_MEASURES:
        cells = "".join(f"{shown(middle([row[form][name] for row in first.values() if row.get(form)])):>14}" for form in FORMS)
        cells += " |" + "".join(f"{shown(middle([row[form][name] for row in nulls[null] if row.get(form)])) if nulls[null] else '-':>16}" for null in NULLS for form in BY_LENGTH)
        out.append(f"  {name[:31]:<32}{shown(table[name]['B']):>8}{shown(careful_table[name]['B']):>10}{shown(table[name]['A']):>8} |{cells}")
    gain = "word-bigram gain (bits)"
    low = [row for row in first.values()]
    out.append(f"  word-bigram gain, texts at or under the top of the range of B as written ({written[gain][1]:.4f}): natural {sum(row['natural'][gain] <= written[gain][1] for row in low)}, glued {sum(row['glued'][gain] <= written[gain][1] for row in low)}, glued by rank {sum(row['glued by rank'][gain] <= written[gain][1] for row in low)} of {len(low)}; lowest glued {min(row['glued'][gain] for row in low):.3f}, by rank {min(row['glued by rank'][gain] for row in low):.3f}")
    out.append(f"  cut back, texts at or under the top of the range of the careful B ({careful[gain][1]:.4f}): {sum(row['cut'][gain] <= careful[gain][1] for row in latin)} of {len(latin)}, by rank {sum(row['cut by rank'][gain] <= careful[gain][1] for row in latin)}; share of the natural gain that is there after gluing: median {statistics.median(row['glued'][gain] / row['natural'][gain] for row in low):.0%}, after cutting back {statistics.median(row['cut'][gain] / row['natural'][gain] for row in latin):.0%}")
    out.append("\n  named languages (the largest text of the group): natural / glued / cut  (glued by rank / cut by rank)")
    for group in SHOWN_LANGUAGES:
        row = next((row for row in first.values() if row["group"] == group), None)
        if row is None:
            continue

        out.append(f"  {row['name'][:60]}: measures inside " + " / ".join(str(len(inside(row[form], ranges(FORMS[form])))) if row.get(form) else "-" for form in FORMS))
        for name in SHOWN_MEASURES[:9]:
            out.append(f"    {name[:31]:<32}" + " / ".join(shown(row[form][name]) if row.get(form) else "-" for form in BY_LENGTH) + "   (" + " / ".join(shown(row[form][name]) if row.get(form) else "-" for form in ("glued by rank", "cut by rank")) + ")")
    return out


def markdown() -> None:
    DOCS.mkdir(exist_ok=True)
    tables_ = {stack: stored_table(stack) for stack in STACKS}
    out = ["# Reference tables of the measures", "", f"Results for the fourth box of the [measurement system](../system.md): what the same set of measures gives on each of the {len(STACKS)} forms of the manuscript. Machines are tested against these numbers. The page is made by `scripts/archive/metrics_machines.py markdown` from `data/metrics/tables/`; not edited by hand.", ""]
    out += how_to_read(tables_["written"])
    out += ["## Four corpora side by side", "", f"Since 6 Oct 2026 there are {len(STACKS)} of them: the one split into standalone words was added on 5 Oct and the bucket corpus on 6 Oct (the heading stayed because of the links that lead to it). Language B (the text of paragraphs), each column one form of the manuscript. This shows what each edit of the text does to a measure. The detailed tables with language A, the halves, the hands and the range for machines are below, for each corpus separately.", ""]
    for group in GROUPS:
        out += [f"### {group}", "", "| measure | what it says | " + " | ".join(CZECH_STACKS[stack].lower() for stack in STACKS) + " |", "|---|---|" + "---|" * len(STACKS)]
        out += [f"| {czech_name} | {meaning} | " + " | ".join(told(tables_[stack][name]["B"], kind) for stack in STACKS) + " |" for name, (kind, czech_name, meaning, where) in MEASURES.items() if where == group]
        out.append("")
    out += ["## Continuous text and text broken by a drawing side by side", "", "After a drawing in the middle of a line the scribe starts again as at the beginning of a line, so a page with drawings has more beginnings and ends of writing. Three samples keep this apart: **B continuous** are the lines without a drawing on the pages of recipes, of text only and of the baths; **A unbroken** and **A broken** are the lines of language A without and with a drawing. A line stays a line, the sample is only a selection of lines. The samples differ in length (the number of words is in the table) and the measures of vocabulary depend on length; a comparison at the same length is in the [extreme corpora](../../pozorovani/krajni_korpusy.md).", ""]
    for stack in STACKS:
        out += [f"### {CZECH_STACKS[stack]}", "", "| measure | A | A unbroken | A broken | B | B continuous | halves of continuous B | range from continuous B |", "|---|---|---|---|---|---|---|---|"]
        for name, (kind, czech_name, meaning, where) in MEASURES.items():
            row = tables_[stack][name]
            span = "no range" if not ranged(stack, name) else several([row[f"{CONTINUOUS} low"], row[f"{CONTINUOUS} high"]], kind, " to ", floor=True)
            out.append(f"| {czech_name} | {told(row['A'], kind)} | {told(row['A unbroken'], kind)} | {told(row['A broken'], kind)} | {told(row['B'], kind)} | {told(row[CONTINUOUS], kind)} | {several([row[f'{CONTINUOUS} 1'], row[f'{CONTINUOUS} 2']], kind)} | {span} |")
        out.append("")
    out += ["## Dense text only", "", "Dense text is the lines of paragraphs that no drawing breaks, on all pages (continuous B above takes only recipes, pages with text and baths). The sample is a selection of lines, the form of the text does not change; dense A is the column \"A unbroken\" in the tables above. The samples differ in length (the number of words is in the table) and the measures of vocabulary depend on length.", ""]
    for stack in STACKS:
        out += [f"### {CZECH_STACKS[stack]}", "", "| measure | B | dense B | hands 1 / 2 / 3 | hands 1 / 2 / 3, dense text |", "|---|---|---|---|---|"]
        for name, (kind, czech_name, meaning, where) in MEASURES.items():
            row = tables_[stack][name]
            out.append(f"| {czech_name} | {told(row['B'], kind)} | {told(row[f'{DENSE} B'], kind)} | {several([row[f'hand {hand}'] for hand in '123'], kind)} | {several([row[f'{DENSE} hand {hand}'] for hand in '123'], kind)} |")
        out.append("")
    for stack in STACKS:
        out += [f"## {CZECH_STACKS[stack]}", "", f"What this form is: [corpora](korpusy.md#{corpus_anchor(stack)}). Words in paragraphs: language A {count(tables_[stack]['words']['A'])}, language B {count(tables_[stack]['words']['B'])}.", ""]
        if NO_RANGE.get(stack):
            out += ["Measures that this edit of the text makes by itself, and which therefore have no range in this corpus and are not counted for machines: " + "; ".join(f"{MEASURES[name][1]} ({CZECH_REASONS[reason]})" for name, reason in NO_RANGE[stack].items()) + ".", ""]
        for group in GROUPS:
            out += [f"### {group}", "", "| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |", "|---|---|---|---|---|---|---|"]
            for name, (kind, czech_name, meaning, where) in MEASURES.items():
                if where != group or name not in tables_[stack]:
                    continue

                row = tables_[stack][name]
                span = "no range" if not ranged(stack, name) else several([row["B low"], row["B high"]], kind, " to ", floor=True)
                halves = several([row["B1"], row["B2"]], kind)
                hands = several([row[f"hand {hand}"] for hand in "123"], kind)
                out.append(f"| {czech_name} | {meaning} | {told(row['A'], kind)} | {told(row['B'], kind)} | {halves} | {hands} | {span} |")
            out.append("")
    (DOCS / "tabulky.md").write_text("\n".join(out))

    if not (STORE / "machines_written.tsv").exists():
        return

    out = ["# Machines against the tables", "", "Made by the script `scripts/archive/metrics_machines.py markdown` from `data/metrics/machines_*.tsv`; not edited by hand. How a machine is tested is in the [description](stroje.md).", ""]
    out += ["For each corpus: how many measures a machine has inside the range of language B (median over its texts) and which are outside. The text of the machine went through the same layers as the corpus. The last column says how many measures the machine has inside the range taken only from continuous text B (lines without a drawing in recipes, on pages with text and in baths).", ""]
    for stack in STACKS:
        if not (STORE / f"machines_{stack}.tsv").exists():
            continue

        lines = [line.split("\t") for line in (STORE / f"machines_{stack}.tsv").read_text().splitlines()]
        out += [f"## {CZECH_STACKS[stack]}", "", "A piece of the manuscript against the range from another piece (how many measures pass): " + "; ".join(f"{CZECH_HELD[label]} {n}" for label, n in held_out(stack).items()) + ". The first three numbers are a homogeneous sample of the same text (alternate pages), the next two another part of the manuscript (the halves follow one another and differ in hand and section), the last two another language and another hand.", ""]
        out += ["Page layout: " + "; ".join(f"{CZECH_HELD[label]} {n}" for label, n in held_out(stack, LAYOUT).items()) + ".", ""]
        if NO_RANGE.get(stack):
            out += [f"{lines[1][3]} measures are counted: " + "; ".join(f"{MEASURES[name][1]} has no range ({CZECH_REASONS[reason]})" for name, reason in NO_RANGE[stack].items()) + ".", ""]
        out += ["| machine | texts | inside the range | outside the range | inside the range from continuous B |", "|---|---|---|---|---|"]
        for cells in lines[1:]:
            outside = ", ".join(MEASURES[name][1] if name in MEASURES else name for name in cells[4].split("; ") if name)
            out.append(f"| {cells[0]} | {cells[1]} | {cells[2]} of {cells[3]} | {outside} | {cells[-2]} |")
        out.append("")
    (DOCS / "vysledky_stroju.md").write_text("\n".join(out))
    language_page()


if __name__ == "__main__":
    main()
