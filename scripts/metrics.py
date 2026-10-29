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
"""

from __future__ import annotations

import os
import re
import sys
import gzip
import json
import math
import time
import corpus
import random
import functools
import statistics
import machines_synthesis as ms
from pathlib import Path
from facts import FACTS
from unglued import fits
from facts import Context
from unglued import Cutter
from core_gain import gain
from core_gain import cores
from collections import Counter
from dataclasses import dataclass
from multiprocessing import Pool
from cipher_family import traces
from machines_labels import pieces
from unglued import manuscript_cutter
from machines_appended import favour
from topic_locality import locality
from machines_grille import seam_bits

STORE = Path("metrics")
TABLES = STORE / "tables"
RUNS = STORE / "machines.jsonl"
TEXTS = STORE / "texts"
SPOKEN = STORE / "languages.jsonl"
PERIOD = Path("period")
FLOOR = 12_000
LANGUAGE_WORDS = 20_000
LANGUAGE_BYTES = 2_000_000
LATIN = 0.25
VOWELS = set("aeiouy")
SYLLABLE = re.compile(r"^[^aeiouy]*[aeiouy]+[^aeiouy]*$")
FORMS = {"natural": "written", "glued": "written", "cut": "careful", "glued by rank": "written", "cut by rank": "careful"}
BY_LENGTH = ("natural", "glued", "cut")
NULLS = ("words", "letters")
SHORT = 3
SOURCES = STORE / "sources.jsonl"
MINIMUM = 10_000
COMPARED = {
    "manuscript": ("B", "A", "hand 1", "hand 2", "hand 3"),
    "machine": ("recipe", "Naibbe", "S5a", "S1", "M7 A", "M7 B"),
    "language": ("latin_1", "latin_2", "italian_1", "italian_2", "castilian_1", "occitan_1", "enhg_1", "mhg_1", "oldczech_1", "me_1", "hebrew_1", "arabic_1"),
}
CALIBRATION = {
    "the same language": (("latin_1", "latin_2"), ("italian_1", "italian_2")),
    "related languages": (("italian_1", "castilian_1"), ("enhg_1", "mhg_1")),
    "unrelated languages": (("latin_1", "hebrew_1"), ("oldczech_1", "arabic_1")),
}
SCRIPT_BOUND = ("k-stems: qok after -y", "k-stems: ok after -n", "ch-stems with a prefix", "outside the pattern", "four commonest cores", "core gain (bits)", "ending -> next core (bits)", "front ~ back piece (bits)", "sheet -> back piece (bits)", "ending climate (mbit)", "ending agreement (neighbours)")
DOCS = Path("../docs/distributed/korpusy")
STACKS = {
    "written": ("unreadable",),
    "clean": ("noise", "letters"),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
    "standing": ("noise", "letters", "standing"),
    "bucket": ("noise", "letters", "bucket"),
}
STUDIED = {"pieces": ("noise", "letters", "pieces")}
LAYERS = {**STACKS, **STUDIED}
CONTINUOUS = "B continuous"
DENSE = "dense"
SELECTED = {
    CONTINUOUS: {"language": "B", "broken": False, "pictures": "STB"},
    "A unbroken": {"language": "A", "broken": False},
    "A broken": {"language": "A", "broken": True},
    f"{DENSE} B": {"language": "B", "broken": False},
    f"{DENSE} hand 1": {"hands": "1", "broken": False},
    f"{DENSE} hand 2": {"hands": "2", "broken": False},
    f"{DENSE} hand 3": {"hands": "3", "broken": False},
}
SAMPLES = ("A", "A1", "A2", "B", "B1", "B2", "B11", "B12", "B21", "B22", "even", "odd", "q0", "q1", "q2", "q3", "hand 1", "hand 2", "hand 3", CONTINUOUS, f"{CONTINUOUS} 1", f"{CONTINUOUS} 2", "A unbroken", "A broken", f"{DENSE} B", f"{DENSE} hand 1", f"{DENSE} hand 2", f"{DENSE} hand 3")
STRIDES = {"even": (2, 0), "odd": (2, 1), "q0": (4, 0), "q1": (4, 1), "q2": (4, 2), "q3": (4, 3)}
RANGED = {"B": ("B", "B1", "B2"), "A": ("A", "A1", "A2"), CONTINUOUS: (CONTINUOUS, f"{CONTINUOUS} 1", f"{CONTINUOUS} 2")}
LAYOUT = {
    "B continuous against the range of B": (CONTINUOUS, RANGED["B"]),
    "B against the range of B continuous": ("B", RANGED[CONTINUOUS]),
    "A against the range of B continuous": ("A", RANGED[CONTINUOUS]),
    "A unbroken against the range of B continuous": ("A unbroken", RANGED[CONTINUOUS]),
    "A broken against the range of B continuous": ("A broken", RANGED[CONTINUOUS]),
    "A unbroken against the range of B": ("A unbroken", RANGED["B"]),
    "A broken against the range of B": ("A broken", RANGED["B"]),
}
HELD_OUT = {
    "odd pages of B against the range of the even pages": ("odd", ("even", "q0", "q2")),
    "even pages of B against the range of the odd pages": ("even", ("odd", "q1", "q3")),
    "odd pages of B against the range of B": ("odd", ("B", "B1", "B2")),
    "B2 against the range of B1": ("B2", ("B1", "B11", "B12")),
    "B1 against the range of B2": ("B1", ("B2", "B21", "B22")),
    "A against the range of B": ("A", ("B", "B1", "B2")),
    "hand 1 against the range of B": ("hand 1", ("B", "B1", "B2")),
}
PAD = 0.05
FLUSH = 600
VOCABULARY = 9000
SHEET = 300
DOCUMENT = 90
LONG_LINE = 5
WORKERS = 3
SHOWN = 20
UNRANGED = ("words", "words found in B")
NO_RANGE: dict[str, dict[str, str]] = {}

Word = tuple[str, ...]
Text = list[list[list[Word]]]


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


def sample_text(stack: str, sample: str, merged: bool = True) -> Text:
    """The sample in the stack, with the free variants merged unless `merged` is False (canon_alphabet merges them its own way)."""
    layers = LAYERS[stack] + (("merged",) if merged else ())
    if sample.startswith("hand"):
        return corpus.paragraphs(layers, hands=sample[-1])

    if sample in STRIDES:
        step, rest = STRIDES[sample]
        return corpus.paragraphs(layers, language="B", pages=frozenset(page for k, page in enumerate(pages_of_b()) if k % step == rest))

    chosen = next((name for name in SELECTED if sample.startswith(name)), None)
    if chosen:
        text = corpus.paragraphs(layers, **SELECTED[chosen])
        halves = sample[len(chosen) :].strip()
    else:
        text, halves = corpus.paragraphs(layers, language=sample[0]), sample[1:]

    for half in halves:
        middle = len(text) // 2
        text = text[:middle] if half == "1" else text[middle:]
    return text


@functools.lru_cache
def pages_of_b() -> tuple[str, ...]:
    seen: dict[str, None] = {}
    for token in corpus.tokens():
        if token.kind == "P" and token.language == "B":
            seen.setdefault(token.page)
    return tuple(seen)


@functools.lru_cache
def known_words(stack: str) -> frozenset[Word]:
    return frozenset(w for paragraph in sample_text(stack, "B") for line in paragraph for w in line)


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


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


def range_of(values: list[float]) -> tuple[float, float]:
    low, high = min(values), max(values)
    pad = max(high - low, PAD * abs(values[0]))
    return low - pad, high + pad


def shown(value: float) -> str:
    return f"{value:.0f}" if abs(value) >= 1000 else f"{value:.4g}"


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


def same(a: float, b: float) -> bool:
    return a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b))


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


def append_rows(path: Path, waiting: list[dict]) -> None:
    if not waiting:
        return

    with path.open("a") as store:
        store.write("".join(json.dumps(row) + "\n" for row in waiting))
    waiting.clear()


def stored_languages() -> list[dict]:
    rows: dict[str, dict] = {}
    for line in SPOKEN.read_text().splitlines() if SPOKEN.exists() else ():
        row = json.loads(line)
        rows.setdefault(row["name"], {}).update(row)
    return list(rows.values())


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


def language_words(path: Path) -> list[Word]:
    import unicodedata

    with path.open("rb") as file:
        text = file.read(LANGUAGE_BYTES).decode("utf-8", errors="ignore").lower()
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    return [tuple(word) for word in re.findall(r"[^\W\d_]+", text)[:LANGUAGE_WORDS]]


def as_text(text: Text) -> Text:
    return [[line for line in paragraph if line] for paragraph in text]


@functools.lru_cache
def shape_of_b() -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(len(line) for line in paragraph) for paragraph in sample_text("written", "B"))


def in_lines_of_b(words: list[Word]) -> Text:
    """
    The words in paragraphs and lines as long as those of language B as written, taken in turn.
    """
    out, at = [], 0
    for paragraph in shape_of_b():
        out.append([])
        for size in paragraph:
            if at >= len(words):
                return [kept for kept in out if kept]

            out[-1].append(words[at : at + size])
            at += size
    return out


@functools.lru_cache
def spaces_of_manuscript() -> tuple[tuple[Word, bool, bool], ...]:
    """
    Every word of the careful cut of the text of paragraphs that has a word behind it in its line: the word,
    whether it is itself glued to the one before, and whether the space behind it is left out.
    """
    rows: dict[tuple[str, str], list[list[Word]]] = {}
    for token in corpus.tokens():
        parts = corpus.words_of(token, STACKS["careful"]) if token.kind == "P" else []
        if parts:
            rows.setdefault((token.page, token.locus), []).append(parts)
    return tuple((part, at > 0, at < len(parts) - 1) for line in rows.values() for k, parts in enumerate(line) for at, part in enumerate(parts) if at < len(parts) - 1 or k < len(line) - 1)


@functools.lru_cache
def habit():
    """
    How often the manuscript leaves out the space after a word, by the length of the word (1, 2, 3, 4 and more
    glyphs) and by whether the word is itself glued to the one before.
    """
    together, met = Counter(), Counter()
    for part, joined, left_out in spaces_of_manuscript():
        met[min(len(part), 4), joined] += 1
        together[min(len(part), 4), joined] += left_out
    rates = {key: together[key] / n for key, n in met.items()}
    return lambda word, joined: rates[min(len(word), 4), joined]


def habit_by_rank(words: list[Word]):
    """
    The k-th commonest short word of a text glued as often as the k-th commonest short word of the manuscript,
    every other word as often as the other words of the manuscript.
    """
    together, met = Counter(), Counter()
    for part, _, left_out in spaces_of_manuscript():
        met[part] += 1
        together[part] += left_out
    short = [word for word, _ in met.most_common() if len(word) <= SHORT]
    rest = sum(together[w] for w in met if w not in short) / sum(met[w] for w in met if w not in short)
    mine = [word for word, _ in Counter(words).most_common() if len(word) <= SHORT]
    rates = {word: together[piece] / met[piece] for word, piece in zip(mine, short)}
    return lambda word, joined: rates.get(word, rest)


def glued_by_habit(text: Text, rng: random.Random, rate) -> list[list[list[tuple[Word, ...]]]]:
    """
    The text with spaces left out by a habit of the manuscript: every written word as the words it is glued of.
    """
    out = []
    for paragraph in text:
        out.append([])
        for line in paragraph:
            written: list[tuple[Word, ...]] = []
            for k, word in enumerate(line):
                if k and rng.random() < rate(line[k - 1], len(written[-1]) > 1):
                    written[-1] = written[-1] + (word,)
                else:
                    written.append((word,))
            out[-1].append(written)
    return out


def one_syllable(word: Word) -> bool:
    return bool(SYLLABLE.match("".join(word)))


def cut_as_careful(stuck: list[list[list[tuple[Word, ...]]]]) -> tuple[Text, dict[str, float]]:
    """
    The glued text of a language cut by the careful rule learned on it, with one syllable in the place of the
    pattern of the word; and against the known answer: the share of the left-out spaces that came back, of the
    written words cut as they were glued, and of the words that were not glued and were cut.
    """
    import unglued

    lines = [[sum(parts, ()) for parts in line] for paragraph in stuck for line in paragraph]
    pattern, unglued.fits = unglued.fits, one_syllable
    try:
        cutter = Cutter(lines)
        cut = [[[part for parts in line for part in cutter.careful(sum(parts, ()))] for line in paragraph] for paragraph in stuck]
        back = dropped = right = glued_words = false = single = 0
        for paragraph in stuck:
            for line in paragraph:
                for parts in line:
                    found = tuple(cutter.careful(sum(parts, ())))
                    if len(parts) > 1:
                        glued_words += 1
                        right += found == parts
                        dropped += len(parts) - 1
                        back += len(ends_of(parts) & ends_of(found))
                    else:
                        single += 1
                        false += len(found) > 1
    finally:
        unglued.fits = pattern
    return cut, {"spaces back": back / max(dropped, 1), "glued words cut right": right / max(glued_words, 1), "true words cut": false / max(single, 1), "pieces": len(cutter.pieces)}


def ends_of(parts: tuple[Word, ...]) -> set[int]:
    out, at = set(), 0
    for part in parts[:-1]:
        at += len(part)
        out.add(at)
    return out


def in_stack(text: Text, stack: str) -> Text:
    """
    The text of a machine taken through the layers of a corpus: the letters by the rule learned on the text
    itself, then the cut of the corpus (cut_text). A machine writes no noise.
    """
    layers = LAYERS[stack]
    if "letters" in layers:
        text = corpus.letters_off(text)

    form = next((layer for layer in layers if layer in corpus.CUTS), None)
    return cut_text(text, form) if form else text


def cut_text(text: Text, form: str) -> Text:
    """
    A text that is not the manuscript cut as a layer of the corpus cuts: carefully and loosely by the pieces
    of the manuscript and the words of the text; to the end by the pattern, ties by the pieces the loose cut
    of the same text gives; into standing words by the words that stand corpus.COMMON times and more in the
    text itself; into buckets by that cut into standing words and the pieces the text itself mostly writes
    together with the next word (corpus.pieces_of), a line taken for one piece of writing. The last three
    are found on the words with the free variants merged, as in the corpus, and the words stay spelled as
    they were.
    """
    cutter = Cutter([line for paragraph in text for line in paragraph], pieces=manuscript_cutter().pieces)
    if form in ("careful", "loose"):
        rule = cutter.loose if form == "loose" else cutter.careful
        return [[[part for w in line for part in rule(w)] for line in paragraph] for paragraph in text]

    pattern = corpus.PatternCut(Counter(corpus.glyphs_of("".join(part), True) for paragraph in text for line in paragraph for w in line for part in cutter.loose(w)))
    alone = corpus.standing_alone([w for paragraph in merged(text) for line in paragraph for w in line])
    if form == "bucket":
        glued = corpus.pieces_of(corpus.glued_ahead([line for paragraph in merged(text) for line in paragraph]))
        return [[[corpus.glyphs_of(unit, False) for units in corpus.into_buckets([corpus.cuts_to_the_end(pattern, alone, "".join(w), "-")[1].split() for w in line], glued) for unit in units] for line in paragraph] for paragraph in text]

    column = ("pieces", "standing").index(form)
    return [[[corpus.glyphs_of(part, False) for w in line for part in corpus.cuts_to_the_end(pattern, alone, "".join(w), "-")[column].split()] for line in paragraph] for paragraph in text]


def merged(text: Text) -> Text:
    """
    The free variants merged, as the corpora are read; after the layers, which work on the text as written.
    """
    return [[[corpus.glyphs_of("".join(w), True) for w in line] for line in paragraph] for paragraph in text]


def middle(values: list[float]) -> float:
    kept = [value for value in values if not math.isnan(value)]
    return statistics.median(kept) if kept else math.nan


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


def ranged(stack: str, name: str) -> bool:
    return name not in UNRANGED and name not in NO_RANGE.get(stack, {})


def stored_runs() -> list[dict]:
    """
    The runs of the store, one row a run: rows appended later for the same machine and text add their corpora.
    """
    runs: dict[tuple[str, str], dict] = {}
    for line in RUNS.read_text().splitlines() if RUNS.exists() else ():
        row = json.loads(line)
        runs.setdefault((row["machine"], row["name"]), {}).update(row)
    return list(runs.values())


@functools.lru_cache
def ranges(stack: str, language: str = "B") -> dict[str, tuple[float, float]]:
    lines = [line.split("\t") for line in (TABLES / f"{stack}.tsv").read_text().splitlines()]
    low, high = lines[0].index(f"{language} low"), lines[0].index(f"{language} high")
    return {cells[0]: (float(cells[low]), float(cells[high])) for cells in lines[1:] if ranged(stack, cells[0])}


def inside(values: dict[str, float], bounds: dict[str, tuple[float, float]]) -> list[str]:
    return [name for name, (low, high) in bounds.items() if low <= values[name] <= high]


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


def similar(reference: Source, text: Source, stack: str) -> Similarity:
    """
    Which measures of the text fall inside the range of the reference in one corpus. The range is made from
    the reference and its two halves, as the range of B in the tables.
    """
    if reference.whole["words"] < MINIMUM:
        raise ValueError(f"{reference.label}: {reference.whole['words']:.0f} words, a reference needs {MINIMUM} to be halved")

    names = [name for name in reference.whole if ranged(stack, name)]
    bounds = {name: range_of([reference.whole[name], reference.halves[0][name], reference.halves[1][name]]) for name in names}
    held = [name for name in names if bounds[name][0] <= text.whole[name] <= bounds[name][1]]
    return Similarity(held, [name for name in names if name not in held])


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


def machine_source(row: dict, stack: str) -> Source:
    """
    A stored run of a machine as a text to be compared; it has no halves and cannot be a reference.
    """
    return Source(f"{row['machine']}, {row['name']}", row[stack], None)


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


@dataclass
class Source:
    """
    A text measured whole and in its two halves; without halves it can be compared but cannot be a reference.
    """

    label: str
    whole: dict[str, float]
    halves: tuple[dict[str, float], dict[str, float]] | None


@dataclass
class Similarity:
    inside: list[str]
    outside: list[str]


SHOWN_MEASURES = ("word-bigram gain (bits)", f"different words in {VOCABULARY}", "of them once", "words written once", "word length", "word length spread (all words)", "seam (bits)", "coupling inside line (mbit)", "top-10 word coverage", "word entropy (bits)", "repeated bigrams vs shuffled", "Zipf top-20 length ratio")
SHOWN_LANGUAGES = ("latin", "italian", "oldczech", "enhg", "me", "castilian", "hebrew", "arabic")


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
    out = ["# Referenční tabulky měr", "", f"Výsledky pro čtvrtý box [systému měření](../system.md): co naměří stejná sada měr na každé z {len(STACKS)} podob rukopisu. Proti těmhle číslům se zkoušejí stroje. Stránku vyrábí `scripts/metrics.py markdown` z `data/metrics/tables/`; ručně se neupravuje.", ""]
    out += how_to_read(tables_["written"])
    out += ["## Čtyři korpusy vedle sebe", "", f"Od 6. 10. 2026 je jich {len(STACKS)}: 5. 10. přibyl rozdělený na samostatná slova a 6. 10. bucket korpus (nadpis zůstal kvůli odkazům, které na něj vedou). Jazyk B (text odstavců), každý sloupec jedna podoba rukopisu. Tady je vidět, co která úprava textu s mírou udělá. Podrobné tabulky s jazykem A, půlkami, rukama a rozsahem pro stroje jsou pod tím, pro každý korpus zvlášť.", ""]
    for group in GROUPS:
        out += [f"### {group}", "", "| míra | co říká | " + " | ".join(CZECH_STACKS[stack].lower() for stack in STACKS) + " |", "|---|---|" + "---|" * len(STACKS)]
        out += [f"| {czech_name} | {meaning} | " + " | ".join(told(tables_[stack][name]["B"], kind) for stack in STACKS) + " |" for name, (kind, czech_name, meaning, where) in MEASURES.items() if where == group]
        out.append("")
    out += ["## Souvislý a kresbou přerušený text vedle sebe", "", "Za kresbou uprostřed řádku písař začíná znovu jako na začátku řádku, takže stránka s kresbami má víc začátků a konců psaní. Tři vzorky to drží zvlášť: **B souvislý** jsou řádky bez kresby na stránkách receptů, čistého textu a lázní; **A nepřerušené** a **A přerušené** jsou řádky jazyka A bez kresby a s kresbou. Řádek zůstává řádkem, vzorek je jen výběr řádků. Vzorky jsou různě dlouhé (počet slov je v tabulce) a míry slovníku na délce závisí; srovnání na stejné délce je v [krajních korpusech](../../pozorovani/krajni_korpusy.md).", ""]
    for stack in STACKS:
        out += [f"### {CZECH_STACKS[stack]}", "", "| míra | A | A nepřerušené | A přerušené | B | B souvislý | půlky B souvislého | rozsah ze souvislého B |", "|---|---|---|---|---|---|---|---|"]
        for name, (kind, czech_name, meaning, where) in MEASURES.items():
            row = tables_[stack][name]
            span = "bez rozsahu" if not ranged(stack, name) else several([row[f"{CONTINUOUS} low"], row[f"{CONTINUOUS} high"]], kind, " až ", floor=True)
            out.append(f"| {czech_name} | {told(row['A'], kind)} | {told(row['A unbroken'], kind)} | {told(row['A broken'], kind)} | {told(row['B'], kind)} | {told(row[CONTINUOUS], kind)} | {several([row[f'{CONTINUOUS} 1'], row[f'{CONTINUOUS} 2']], kind)} | {span} |")
        out.append("")
    out += ["## Jen hutný text", "", "Hutný text jsou řádky odstavců, které nepřerušuje kresba, na všech stránkách (souvislý B výš bere jen recepty, stránky s textem a lázně). Vzorek je výběr řádků, podoba textu se nemění; hutné A je sloupec „A nepřerušené“ v tabulkách výš. Vzorky jsou různě dlouhé (počet slov je v tabulce) a míry slovníku na délce závisí.", ""]
    for stack in STACKS:
        out += [f"### {CZECH_STACKS[stack]}", "", "| míra | B | B hutný | ruce 1 / 2 / 3 | ruce 1 / 2 / 3, hutný text |", "|---|---|---|---|---|"]
        for name, (kind, czech_name, meaning, where) in MEASURES.items():
            row = tables_[stack][name]
            out.append(f"| {czech_name} | {told(row['B'], kind)} | {told(row[f'{DENSE} B'], kind)} | {several([row[f'hand {hand}'] for hand in '123'], kind)} | {several([row[f'{DENSE} hand {hand}'] for hand in '123'], kind)} |")
        out.append("")
    for stack in STACKS:
        out += [f"## {CZECH_STACKS[stack]}", "", f"Co tahle podoba je: [korpusy](korpusy.md#{corpus_anchor(stack)}). Slov v odstavcích: jazyk A {count(tables_[stack]['words']['A'])}, jazyk B {count(tables_[stack]['words']['B'])}.", ""]
        if NO_RANGE.get(stack):
            out += ["Míry, které tahle úprava textu dělá sama, a proto v tomhle korpusu rozsah nemají a u strojů se nepočítají: " + "; ".join(f"{MEASURES[name][1]} ({CZECH_REASONS[reason]})" for name, reason in NO_RANGE[stack].items()) + ".", ""]
        for group in GROUPS:
            out += [f"### {group}", "", "| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |", "|---|---|---|---|---|---|---|"]
            for name, (kind, czech_name, meaning, where) in MEASURES.items():
                if where != group or name not in tables_[stack]:
                    continue

                row = tables_[stack][name]
                span = "bez rozsahu" if not ranged(stack, name) else several([row["B low"], row["B high"]], kind, " až ", floor=True)
                halves = several([row["B1"], row["B2"]], kind)
                hands = several([row[f"hand {hand}"] for hand in "123"], kind)
                out.append(f"| {czech_name} | {meaning} | {told(row['A'], kind)} | {told(row['B'], kind)} | {halves} | {hands} | {span} |")
            out.append("")
    (DOCS / "tabulky.md").write_text("\n".join(out))

    if not (STORE / "machines_written.tsv").exists():
        return

    out = ["# Stroje proti tabulkám", "", "Vyrobeno skriptem `scripts/metrics.py markdown` z `data/metrics/machines_*.tsv`; ručně se neupravuje. Jak se stroj testuje, je v [popisu](stroje.md).", ""]
    out += ["U každého korpusu: kolik měr má stroj v rozsahu jazyka B (medián přes jeho texty) a které jsou mimo. Text stroje prošel stejnými vrstvami jako korpus. Poslední sloupec říká, kolik měr má stroj v rozsahu vzatém jen ze souvislého textu B (řádky bez kresby v receptech, na stránkách s textem a v lázních).", ""]
    for stack in STACKS:
        if not (STORE / f"machines_{stack}.tsv").exists():
            continue

        lines = [line.split("\t") for line in (STORE / f"machines_{stack}.tsv").read_text().splitlines()]
        out += [f"## {CZECH_STACKS[stack]}", "", "Kus rukopisu proti rozsahu z jiného kusu (kolik měr projde): " + "; ".join(f"{CZECH_HELD[label]} {n}" for label, n in held_out(stack).items()) + ". První tři čísla jsou stejnorodý vzorek téhož textu (stránky střídavě), další dvě jiná část rukopisu (půlky jdou za sebou a liší se rukou a oddílem), poslední dvě jiný jazyk a jiná ruka.", ""]
        out += ["Rozvržení stránky: " + "; ".join(f"{CZECH_HELD[label]} {n}" for label, n in held_out(stack, LAYOUT).items()) + ".", ""]
        if NO_RANGE.get(stack):
            out += [f"Počítá se {lines[1][3]} měr: " + "; ".join(f"{MEASURES[name][1]} rozsah nemá ({CZECH_REASONS[reason]})" for name, reason in NO_RANGE[stack].items()) + ".", ""]
        out += ["| stroj | textů | v rozsahu | mimo rozsah | v rozsahu ze souvislého B |", "|---|---|---|---|---|"]
        for cells in lines[1:]:
            outside = ", ".join(MEASURES[name][1] if name in MEASURES else name for name in cells[4].split("; ") if name)
            out.append(f"| {cells[0]} | {cells[1]} | {cells[2]} z {cells[3]} | {outside} | {cells[-2]} |")
        out.append("")
    (DOCS / "vysledky_stroju.md").write_text("\n".join(out))
    language_page()


def language_page() -> None:
    """
    docs/distributed/korpusy/vysledky_jazyku.md: the texts of languages against the tables, form by form.
    """
    every = [row for row in stored_languages() if not row.get("skipped")]
    rows = [row for row in every if not row.get("null")]
    if not rows:
        return

    out = ["# Jazyky proti tabulkám", "", "Vyrobeno skriptem `scripts/metrics.py markdown` z `data/metrics/languages.jsonl`; ručně se neupravuje. Jak se texty jazyků měří, je v [popisu](stroje.md#jazyky-stejnou-cestou), co z toho plyne, v [krajních korpusech](../../pozorovani/krajni_korpusy.md).", ""]
    out += [f"Změřeno {len(rows)} textů z {len({row['group'] for row in rows})} jazykových skupin (prvních {count(LANGUAGE_WORDS)} slov, v řádcích a odstavcích dlouhých jako v jazyce B). Každý text ve třech podobách: jak je; slepený zvykem rukopisu (mezera za slovem vypadne tak často, jak ji rukopis vynechává za slovem téže délky); slepený a znovu rozdělený opatrným řezem (jen latinka). První dvě se čtou proti tabulce „jak je psán“, třetí proti „opatrně rozdělený“. Reference škály: stejnorodý vzorek rukopisu 36 z 36, jiná část rukopisu 21 až 28, jazyk A proti B 17 až 24.", ""]
    out += ["Jedenáct měr je šitých na znaky rukopisu (`qok` po `-y`, jádra, přední a zadní kus) a na jiném písmu mnoho neříká; jsou označené křížkem a druhý počet je bez nich.", ""]
    for form, stack in FORMS.items():
        have = [row for row in rows if row.get(form)]
        if not have:
            continue

        bounds = ranges(stack)
        free = [name for name in bounds if name not in SCRIPT_BOUND]
        counts = sorted(len(inside(row[form], bounds)) for row in have)
        apart = sorted(len([name for name in inside(row[form], bounds) if name in free]) for row in have)
        out += [f"## {CZECH_FORMS[form]}", "", f"{len(have)} textů proti tabulce „{CZECH_STACKS[stack].lower()}“. Měr v rozsahu B z {len(bounds)}: medián {statistics.median(counts):.0f}, devět textů z deseti mezi {counts[len(counts) // 20]} a {counts[len(counts) * 19 // 20]}, nejvíc {counts[-1]}. Bez měr šitých na znaky rukopisu, z {len(free)}: medián {statistics.median(apart):.0f}, nejvíc {apart[-1]}.", ""]
        out += ["| míra | rukopis B | rozsah B | texty: medián | 5 % až 95 % textů | textů v rozsahu |", "|---|---|---|---|---|---|"]
        table = stored_table(stack)
        for name, (low, high) in bounds.items():
            kind, czech_name = MEASURES[name][0], MEASURES[name][1]
            found = sorted(row[form][name] for row in have if not math.isnan(row[form][name]))
            within_ = sum(low <= value <= high for value in found)
            out.append(f"| {czech_name}{' †' if name in SCRIPT_BOUND else ''} | {told(table[name]['B'], kind)} | {several([low, high], kind, ' až ', floor=True)} | {told(statistics.median(found), kind)} | {several([found[len(found) // 20], found[len(found) * 19 // 20]], kind, ' až ')} | {within_} z {len(found)} |")
        out.append("")
    nulls = [row for row in every if row.get("null")]
    if nulls:
        out += ["## Kontroly beze slov a bez pořadí", "", "Největší text každé skupiny se slovy zamíchanými a se znaky zamíchanými uvnitř každého slova, stejnou cestou. Měr v rozsahu B (medián):", "", "| kontrola | jak je | slepený | slepený a rozdělený |", "|---|---|---|---|"]
        for null, label in (("words", "slova zamíchaná"), ("letters", "znaky zamíchané ve slovech")):
            mine = [row for row in nulls if row["null"] == null]
            cells = " | ".join(f"{statistics.median(len(inside(row[form], ranges(FORMS[form]))) for row in mine if row.get(form)):.0f}" if any(row.get(form) for row in mine) else "–" for form in BY_LENGTH)
            out.append(f"| {label} ({len(mine)} textů) | {cells} |")
        out.append("")
    (DOCS / "vysledky_jazyku.md").write_text("\n".join(out))


def how_to_read(table: dict[str, dict[str, float]]) -> list[str]:
    seam = table["seam (bits)"]
    once = table["of them once"]
    return [
        "## Jak tabulky číst",
        "",
        "Každý řádek je jedna míra, každá tabulka jedna skupina měr. Co která míra počítá podrobně, je v [seznamu měr](miry.md).",
        "",
        "Stránka má dvě osy. **Korpus** říká, jak je text upravený (jak je psán, očištěný, opatrně nebo volně rozdělený, rozdělený na samostatná slova, bucket korpus); každý korpus má níž vlastní oddíl. **Sloupce** uvnitř oddílu říkají, která část rukopisu se měřila:",
        "",
        "- **A, B:** dva „jazyky“ rukopisu, tedy dvě skupiny stránek, které se liší slovníkem a pravopisem (A píše hlavně ruka 1, B ruce 2 a 3). Měří se jen text odstavců, bez popisků.",
        "- **Půlky B:** jazyk B rozdělený v půli na první a druhou část. Rozdíl mezi nimi ukazuje, jak moc míra kolísá uvnitř jednoho textu.",
        "- **Ruce 1 / 2 / 3:** tři písaři, kteří napsali většinu textu.",
        "- **Stroj musí být mezi:** rozsah, do kterého se musí vejít stroj, aby v té míře „seděl“. Bere se od nejnižší po nejvyšší hodnotu z B a jeho dvou půlek a na obě strany se rozšíří o jejich rozpětí, nejméně o 5 % hodnoty.",
        "- **Jednotky:** procenta jsou podíly; bity a milibity říkají, kolik informace jedna věc nese o druhé (0 = nic); „krát“ je poměr proti náhodě nebo proti zamíchanému textu (1 = jako náhoda).",
        "",
        f"Příklad, šev v podobě „jak je psán“: poslední znak slova říká o prvním znaku dalšího slova {told(seam['A'], 'bits')} v jazyce A a {told(seam['B'], 'bits')} v jazyce B. Půlky B mají {told(seam['B1'], 'bits')} a {told(seam['B2'], 'bits')}, takže stroj sedí, když má {told(seam['B low'], 'bits')} až {told(seam['B high'], 'bits')}. Stroj bez švu (0 bitů) na té míře padá.",
        "",
        f"Druhý příklad, slova psaná jednou: v prvních 9 000 slovech B se {told(once['B'], 'share')} různých slov vyskytne jen jednou; stroj musí mít {told(once['B low'], 'share')} až {told(once['B high'], 'share')}.",
        "",
    ]


def stored_table(stack: str) -> dict[str, dict[str, float]]:
    lines = [line.split("\t") for line in (TABLES / f"{stack}.tsv").read_text().splitlines()]
    return {cells[0]: {column: float(cell) for column, cell in zip(lines[0][1:], cells[1:])} for cells in lines[1:]}


def corpus_anchor(stack: str) -> str:
    return {"written": "jak-je-psan", "clean": "ocisteny", "careful": "opatrne-rozdeleny", "loose": "volne-rozdeleny", "standing": "rozdeleny-na-samostatna-slova", "pieces": "rozdeleny-do-konce-jen-studie", "bucket": "bucket-korpus"}[stack]


def several(values: list[float], kind: str, between: str = " / ", floor: bool = False) -> str:
    """
    Several values of one kind in one cell, with the unit written once at the end.
    """
    unit = UNITS.get(kind, "")
    bare = [told(value, kind, floor=floor and k == 0).removesuffix(unit) for k, value in enumerate(values)]
    return between.join(bare) + unit


def count(value: float) -> str:
    return f"{value:,.0f}".replace(",", " ")


def told(value: float, kind: str, floor: bool = False) -> str:
    """
    A value in the Czech form of its kind; floor keeps the low end of a range of a share or a count at zero.
    """
    if math.isnan(value):
        return "–"

    if floor and kind in ("share", "count"):
        value = max(value, 0.0)
    if kind == "count":
        return count(value)

    if kind == "share":
        shown_ = f"{100 * value:.1f} %" if abs(value) < 0.1 else f"{100 * value:.0f} %"
    elif kind == "mbit":
        shown_ = f"{value:.0f} mbit"
    elif kind == "bits":
        shown_ = f"{value:.3f} bitu"
    elif kind == "times":
        shown_ = f"{value:.2f}krát"
    else:
        shown_ = f"{value:.2f}"
    return shown_.replace(".", ",").replace("-", "−")


CZECH_HELD = {
    "odd pages of B against the range of the even pages": "liché stránky B proti rozsahu ze sudých",
    "even pages of B against the range of the odd pages": "sudé stránky B proti rozsahu z lichých",
    "odd pages of B against the range of B": "liché stránky B proti rozsahu B z tabulky",
    "B2 against the range of B1": "druhá půlka B proti rozsahu z první",
    "B1 against the range of B2": "první půlka B proti rozsahu z druhé",
    "A against the range of B": "jazyk A proti rozsahu B",
    "hand 1 against the range of B": "ruka 1 proti rozsahu B",
    "B continuous against the range of B": "B souvislý proti rozsahu B",
    "B against the range of B continuous": "B proti rozsahu ze souvislého B",
    "A against the range of B continuous": "A proti rozsahu ze souvislého B",
    "A unbroken against the range of B continuous": "A nepřerušené proti rozsahu ze souvislého B",
    "A broken against the range of B continuous": "A přerušené proti rozsahu ze souvislého B",
    "A unbroken against the range of B": "A nepřerušené proti rozsahu B",
    "A broken against the range of B": "A přerušené proti rozsahu B",
}
CZECH_STACKS = {
    "written": "Jak je psán",
    "clean": "Očištěný",
    "careful": "Opatrně rozdělený",
    "loose": "Volně rozdělený",
    "standing": "Rozdělený na samostatná slova",
    "pieces": "Rozdělený do konce (jen studie)",
    "bucket": "Bucket korpus",
}
CZECH_REASONS: dict[str, str] = {}
CZECH_FORMS = {
    "natural": "Jak je",
    "glued": "Slepený zvykem rukopisu",
    "cut": "Slepený a znovu rozdělený",
    "glued by rank": "Slepený podle pořadí krátkých slov",
    "cut by rank": "Slepený podle pořadí a znovu rozdělený",
}
UNITS = {"share": " %", "mbit": " mbit", "bits": " bitu", "times": "krát"}
GROUPS = ("Znaky a slovo", "Slovník", "Šev mezi slovy", "Pořadí slov", "Stránka a arch")
MEASURES = {
    "bits per glyph": ("number", "bity na znak", "kolik informace nese jeden znak, když znám znak před ním", GROUPS[0]),
    "positional rigidity": ("share", "pevnost pozic znaků", "jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec)", GROUPS[0]),
    "word length": ("number", "délka slova", "průměrný počet znaků ve slově", GROUPS[0]),
    "word length spread": ("number", "rozptyl délky slova", "jak moc se délky slov liší (první část textu)", GROUPS[0]),
    "word length spread (all words)": ("number", "rozptyl délky, celý text", "totéž na celém textu", GROUPS[0]),
    "Zipf top-20 length ratio": ("times", "délka nejčastějších slov", "délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší", GROUPS[0]),
    "outside the pattern": ("share", "slova mimo vzorec", "slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus", GROUPS[0]),
    "four commonest cores": ("share", "čtyři nejčastější jádra", "kolik slov má jedno ze čtyř nejčastějších jader", GROUPS[0]),
    "front ~ back piece (bits)": ("bits", "vazba předního a zadního kusu", "co přední kus slova říká o zadním", GROUPS[0]),
    "words": ("count", "slov ve vzorku", "kolik slov se měřilo", GROUPS[1]),
    f"different words in {VOCABULARY}": ("count", "různých slov", "kolik různých slov je v prvních 9 000 slovech", GROUPS[1]),
    "of them once": ("share", "z nich jednou", "kolik z těch různých slov se vyskytne jen jednou", GROUPS[1]),
    "words written once": ("share", "jednou ze všech slov", "jak často čtenář narazí na slovo, které se už neopakuje", GROUPS[1]),
    "hapax share": ("share", "jednou z různých slov (síto)", "totéž jako „z nich jednou“, na prvních 9 000 slovech", GROUPS[1]),
    "type/token (9000 words)": ("share", "různých slov na slovo textu", "bohatost slovníku na prvních 9 000 slovech", GROUPS[1]),
    "word entropy (bits)": ("number", "entropie slov", "jak rovnoměrně se slova střídají, v bitech na slovo", GROUPS[1]),
    "top-10 word coverage": ("share", "deset nejčastějších slov", "kolik textu dělá deset nejčastějších slov", GROUPS[1]),
    "words found in B": ("share", "slova známá z B", "kolik slov vzorku se vyskytuje i v jazyce B", GROUPS[1]),
    "seam (bits)": ("bits", "šev", "co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text", GROUPS[2]),
    "word boundary coupling": ("bits", "vazba přes mezeru (síto)", "totéž bez odečtení náhody", GROUPS[2]),
    "coupling inside line (mbit)": ("mbit", "šev uvnitř řádku", "šev jen mezi slovy téhož řádku", GROUPS[2]),
    "coupling across line (mbit)": ("mbit", "šev přes konec řádku", "šev mezi posledním slovem řádku a prvním slovem dalšího", GROUPS[2]),
    "last glyph / word as predictor": ("times", "poslední znak proti slovu", "kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo", GROUPS[2]),
    "k-stems: qok after -y": ("share", "`qok` po `-y`", "jak často má slovo na `k` po slově na `-y` podobu `qok`", GROUPS[2]),
    "k-stems: ok after -n": ("share", "`ok` po `-n`", "jak často má slovo na `k` po slově na `-n` podobu `ok`", GROUPS[2]),
    "ch-stems with a prefix": ("share", "`ch` s předponou", "jak často má slovo na `ch` před sebou `o` nebo `qo`", GROUPS[2]),
    "ending -> next core (bits)": ("bits", "koncovka → další jádro", "co koncovka slova říká o jádru dalšího slova", GROUPS[2]),
    "word-bigram gain (bits)": ("bits", "návaznost slov", "co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak", GROUPS[3]),
    "core gain (bits)": ("bits", "návaznost jader", "totéž pro jádra slov", GROUPS[3]),
    "repeated bigrams vs shuffled": ("times", "opakované dvojice", "kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu", GROUPS[3]),
    "ABA vs last-glyph chain": ("times", "slovo ob jedno", "kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev", GROUPS[3]),
    "ending agreement (neighbours)": ("times", "shoda koncovek sousedů", "kolikrát častěji mají sousední slova stejnou koncovku než náhodou", GROUPS[3]),
    "frequent words in bursts": ("times", "shluky častých slov", "drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí", GROUPS[4]),
    "ending climate (mbit)": ("mbit", "obliba koncovek", "co blok sta slov říká o koncovce slova", GROUPS[4]),
    "sheet -> back piece (bits)": ("bits", "arch → zadní kus", "co blok 300 slov říká o zadním kusu slova", GROUPS[4]),
    "own repeated words": ("share", "vlastní opakovaná slova", "kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma)", GROUPS[4]),
    "words bound to a paragraph": ("times", "slova vázaná na úsek", "kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma", GROUPS[4]),
    "once: line start / inside": ("times", "jednou: začátek řádku", "kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř", GROUPS[4]),
}


if __name__ == "__main__":
    main()
