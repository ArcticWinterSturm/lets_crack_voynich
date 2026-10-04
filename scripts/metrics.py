"""
One set of measures on every form of the corpus, stored as tables that machines are tested against (RemoteFox, 4 Oct 2026)

    corpora (scripts/corpus.py)  ->  one set of measures  ->  a table for each corpus  <-  machines

The corpora are stacks of layers of the normalized corpus: the text as written, cleaned (noise and the letters in
front of lines and paragraphs taken off), cut carefully, cut loosely; the free variants are merged in all of
them, as the old readers do. The measures are the 21 facts of the sieve (scripts/facts.py) and the numbers of
the summary of machines (scripts/unglued_machines.py), taken by one function on any text given as paragraphs of
lines of words. A table holds every measure on languages A and B, on their halves and on hands 1 to 3, and a
range for A and for B: from the lowest to the highest of the language and its two halves, widened on both
sides by that spread, at least by PAD of the value. A machine is tested against a table after its text went
through the same layers as the corpus of the table: the letters by the rule learned on its own text, the cut by
the pieces of the manuscript.

The size of the vocabulary is taken on the first VOCABULARY words, so that a half and a whole text compare.

Modes:
tables    Measure the corpora and write metrics/tables/<corpus>.tsv.
machines  Run the machines of scripts/unglued_machines.py (codes as arguments, all by default) on their texts
          and store every measure in every corpus in metrics/machines.jsonl; runs already stored are kept.
summary   For every corpus: the machines by the number of measures inside the range of B (medians over the
          texts), written to metrics/machines_<corpus>.tsv.
markdown  The tables and the summary as docs/system/tabulky.md and docs/system/vysledky_stroju.md.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/metrics.py tables > metrics/tables_run.txt
"""

from __future__ import annotations

import sys
import json
import math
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
DOCS = Path("../docs/system")
STACKS = {
    "written": ("unreadable",),
    "clean": ("noise", "letters"),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
}
SAMPLES = ("A", "A1", "A2", "B", "B1", "B2", "hand 1", "hand 2", "hand 3")
LANGUAGES = ("B", "A")
PAD = 0.05
VOCABULARY = 10000
SHEET = 300
DOCUMENT = 90
LONG_LINE = 5
WORKERS = 3
SHOWN = 20
UNRANGED = ("words", "words found in B")

Word = tuple[str, ...]
Text = list[list[list[Word]]]


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "tables"
    STORE.mkdir(exist_ok=True)
    if mode == "tables":
        tables()
    elif mode == "machines":
        machines(sys.argv[2:])
    elif mode == "summary":
        summary()
    elif mode == "markdown":
        markdown()
    else:
        raise ValueError(f"unknown mode {mode}")


def tables() -> None:
    TABLES.mkdir(exist_ok=True)
    jobs = [(stack, sample) for stack in STACKS for sample in SAMPLES]
    with Pool(WORKERS) as pool:
        found = dict(zip(jobs, pool.map(sample_row, jobs)))

    for stack in STACKS:
        rows = {sample: found[stack, sample] for sample in SAMPLES}
        names = list(rows["B"])
        head = ["measure", *SAMPLES, *(f"{language} {end}" for language in LANGUAGES for end in ("low", "high"))]
        lines = ["\t".join(head)]
        for name in names:
            ends = [end for language in LANGUAGES for end in range_of([rows[language][name], rows[language + "1"][name], rows[language + "2"][name]])]
            lines.append("\t".join([name, *(shown(rows[sample][name]) for sample in SAMPLES), *(shown(end) for end in ends)]))
        (TABLES / f"{stack}.tsv").write_text("\n".join(lines) + "\n")
        print(f"\n{stack}: layers {', '.join(STACKS[stack])}, free variants merged")
        print(f"  {'':<34}" + "".join(f"{sample:>9}" for sample in SAMPLES) + f"{'range of B':>22}")
        for line in lines[1:]:
            cells = line.split("\t")
            print(f"  {cells[0]:<34}" + "".join(f"{cell:>9}" for cell in cells[1 : len(SAMPLES) + 1]) + f"{cells[len(SAMPLES) + 1]:>11} {cells[len(SAMPLES) + 2]:>10}")


def sample_row(job: tuple[str, str]) -> dict[str, float]:
    stack, sample = job
    return measured(sample_text(stack, sample), known_words(stack))


def sample_text(stack: str, sample: str) -> Text:
    layers = STACKS[stack] + ("merged",)
    if sample.startswith("hand"):
        return corpus.paragraphs(layers, hands=sample[-1])

    text = corpus.paragraphs(layers, language=sample[0])
    half = len(text) // 2
    return {"": text, "1": text[:half], "2": text[half:]}[sample[1:]]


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


def machines(codes: list[str]) -> None:
    import unglued_machines

    done = {(row["machine"], row["name"]) for row in stored_runs()}
    jobs = [(m.code, name) for m in unglued_machines.MACHINES if not codes or m.code in codes for name in m.texts() if (m.code, name) not in done]
    print(f"{len(jobs)} runs to do, {len(done)} kept", flush=True)
    with Pool(WORKERS) as pool, RUNS.open("a") as store:
        for row in pool.imap_unordered(machine_row, jobs):
            if row is None:
                continue

            store.write(json.dumps(row) + "\n")
            store.flush()
            print(f"  {row['machine']:<14}{row['name'][:40]:<42}" + "  ".join(f"{stack} {len(inside(row[stack], ranges(stack)))}" for stack in STACKS), flush=True)


def machine_row(job: tuple[str, str]) -> dict | None:
    import unglued_machines

    code, name = job
    text = next(m for m in unglued_machines.MACHINES if m.code == code).write(name)
    if text is None:
        return None
    return {"machine": code, "name": name, **{stack: measured(in_stack(text, stack), known_words(stack)) for stack in STACKS}}


def in_stack(text: Text, stack: str) -> Text:
    """
    The text of a machine taken through the layers of a corpus: the letters by the rule learned on the text
    itself, the cut by the pieces of the manuscript and the words of the text. A machine writes no noise.
    """
    layers = STACKS[stack]
    if "letters" in layers:
        text = corpus.letters_off(text)

    form = next((layer for layer in layers if layer in ("careful", "loose")), None)
    if form is None:
        return text

    cutter = Cutter([line for paragraph in text for line in paragraph], pieces=manuscript_cutter().pieces)
    rule = cutter.loose if form == "loose" else cutter.careful
    return [[[part for w in line for part in rule(w)] for line in paragraph] for paragraph in text]


def stored_runs() -> list[dict]:
    return [json.loads(line) for line in RUNS.read_text().splitlines()] if RUNS.exists() else []


@functools.lru_cache
def ranges(stack: str, language: str = "B") -> dict[str, tuple[float, float]]:
    lines = [line.split("\t") for line in (TABLES / f"{stack}.tsv").read_text().splitlines()]
    low, high = lines[0].index(f"{language} low"), lines[0].index(f"{language} high")
    return {cells[0]: (float(cells[low]), float(cells[high])) for cells in lines[1:] if cells[0] not in UNRANGED}


def inside(values: dict[str, float], bounds: dict[str, tuple[float, float]]) -> list[str]:
    return [name for name, (low, high) in bounds.items() if low <= values[name] <= high]


def summary() -> None:
    runs = stored_runs()
    codes = sorted({row["machine"] for row in runs})
    for stack in STACKS:
        bounds = ranges(stack)
        placed = []
        for code in codes:
            rows = [row[stack] for row in runs if row["machine"] == code]
            medians = {name: statistics.median(row[name] for row in rows) for name in bounds}
            held = inside(medians, bounds)
            placed.append((len(held), code, len(rows), [name for name in bounds if name not in held], medians))
        placed.sort(key=lambda item: -item[0])
        head = ["machine", "texts", "inside", "of", "outside the range", *bounds]
        lines = ["\t".join(head)] + ["\t".join([code, str(texts), str(held), str(len(bounds)), "; ".join(out), *(shown(medians[name]) for name in bounds)]) for held, code, texts, out, medians in placed]
        (STORE / f"machines_{stack}.tsv").write_text("\n".join(lines) + "\n")
        print(f"\n{stack}: machines by the number of the {len(bounds)} measures inside the range of B (medians over their texts)")
        for held, code, texts, out, _ in placed[:SHOWN]:
            print(f"  {code:<14} {held:>2}  ({texts} texts)  outside: {', '.join(out)}")


def markdown() -> None:
    DOCS.mkdir(exist_ok=True)
    out = ["# Referenční tabulky měr", "", "Vyrobeno skriptem `scripts/metrics.py markdown` z `data/metrics/tables/`; ručně se neupravuje. Co která míra znamená, je v [seznamu měr](miry.md), co je který korpus, v [korpusech](korpusy.md).", ""]
    out += ["Sloupce: jazyk A a B, jejich první a druhá půlka, ruce 1 až 3. Rozsah je to, do čeho se musí vejít stroj: od nejnižší po nejvyšší hodnotu jazyka a jeho dvou půlek, na obě strany rozšířeno o jejich rozpětí, nejméně o 5 % hodnoty.", ""]
    for stack in STACKS:
        lines = [line.split("\t") for line in (TABLES / f"{stack}.tsv").read_text().splitlines()]
        out += [f"## {CZECH_STACKS[stack]}", "", "| míra | A | A1 | A2 | B | B1 | B2 | ruka 1 | ruka 2 | ruka 3 | rozsah B | rozsah A |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for cells in lines[1:]:
            values = [czech(cell) for cell in cells[1 : len(SAMPLES) + 1]]
            spans = ["–" if cells[0] in UNRANGED else f"{czech(cells[k])} až {czech(cells[k + 1])}" for k in (len(SAMPLES) + 1, len(SAMPLES) + 3)]
            out.append(f"| {CZECH.get(cells[0], cells[0])} | " + " | ".join(values + spans) + " |")
        out.append("")
    (DOCS / "tabulky.md").write_text("\n".join(out))

    if not (STORE / "machines_written.tsv").exists():
        return

    out = ["# Stroje proti tabulkám", "", "Vyrobeno skriptem `scripts/metrics.py markdown` z `data/metrics/machines_*.tsv`; ručně se neupravuje. Jak se stroj testuje, je v [popisu](stroje.md).", ""]
    out += ["U každého korpusu: kolik měr má stroj v rozsahu jazyka B (medián přes jeho texty) a které jsou mimo. Text stroje prošel stejnými vrstvami jako korpus.", ""]
    for stack in STACKS:
        lines = [line.split("\t") for line in (STORE / f"machines_{stack}.tsv").read_text().splitlines()]
        out += [f"## {CZECH_STACKS[stack]}", "", "| stroj | textů | v rozsahu | mimo rozsah |", "|---|---|---|---|"]
        for cells in lines[1:]:
            outside = ", ".join(CZECH.get(name, name) for name in cells[4].split("; ") if name)
            out.append(f"| {cells[0]} | {cells[1]} | {cells[2]} z {cells[3]} | {outside} |")
        out.append("")
    (DOCS / "vysledky_stroju.md").write_text("\n".join(out))


def czech(cell: str) -> str:
    return cell.replace(".", ",").replace("nan", "–").replace("-", "−")


CZECH_STACKS = {
    "written": "Jak je psán",
    "clean": "Očištěný",
    "careful": "Opatrně rozdělený",
    "loose": "Volně rozdělený",
}
CZECH = {
    "words": "slov",
    "bits per glyph": "bity na znak",
    "positional rigidity": "pevnost pozic znaků",
    "word length spread": "rozptyl délky slova (první část textu)",
    "hapax share": "podíl slov psaných jednou",
    "type/token (9000 words)": "různých slov na slovo (9 000 slov)",
    "word boundary coupling": "vazba přes mezeru",
    "ending agreement (neighbours)": "shoda koncovek sousedů",
    "coupling inside line (mbit)": "vazba uvnitř řádku (mbit)",
    "coupling across line (mbit)": "vazba přes konec řádku (mbit)",
    "last glyph / word as predictor": "poslední znak proti slovu",
    "Zipf top-20 length ratio": "délka dvaceti nejčastějších slov",
    "word entropy (bits)": "entropie slov (bity)",
    "top-10 word coverage": "pokrytí deseti nejčastějšími slovy",
    "k-stems: qok after -y": "`qok` po `-y`",
    "k-stems: ok after -n": "`ok` po `-n`",
    "ch-stems with a prefix": "`ch` s předponou",
    "repeated bigrams vs shuffled": "opakované dvojice proti zamíchaným",
    "word-bigram gain (bits)": "návaznost slov (bity)",
    "ABA vs last-glyph chain": "řetěz ABA",
    "frequent words in bursts": "shluky častých slov",
    "ending climate (mbit)": "obliba koncovek (mbit)",
    "core gain (bits)": "návaznost jader (bity)",
    "ending -> next core (bits)": "koncovka → další jádro (bity)",
    "four commonest cores": "čtyři nejčastější jádra",
    f"different words in {VOCABULARY}": "různých slov v prvních 10 000",
    "of them once": "z nich jednou",
    "words written once": "jednou ze všech slov",
    "once: line start / inside": "jednou: začátek řádku proti vnitřku",
    "word length": "délka slova",
    "word length spread (all words)": "rozptyl délky slova (celý text)",
    "outside the pattern": "mimo vzorec",
    "words found in B": "slov známých z B",
    "seam (bits)": "šev (bity)",
    "front ~ back piece (bits)": "vazba předního a zadního kusu (bity)",
    "own repeated words": "vlastní opakovaná slova",
    "words bound to a paragraph": "slova vázaná na odstavec",
    "sheet -> back piece (bits)": "arch → zadní kus (bity)",
}


if __name__ == "__main__":
    main()
