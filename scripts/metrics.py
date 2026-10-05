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
The text of a machine has its free variants merged after the layers, as the corpora are read. The count of
measures inside the range has no ceiling at the number of measures: held_out says how many a piece of the
manuscript has inside a range made by the same rule from another piece: alternate pages of B (a like sample of
the same text), the halves of B that follow one another (another part: another hand and section), language A.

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
SAMPLES = ("A", "A1", "A2", "B", "B1", "B2", "B11", "B12", "B21", "B22", "even", "odd", "q0", "q1", "q2", "q3", "hand 1", "hand 2", "hand 3")
STRIDES = {"even": (2, 0), "odd": (2, 1), "q0": (4, 0), "q1": (4, 1), "q2": (4, 2), "q3": (4, 3)}
HELD_OUT = {
    "odd pages of B against the range of the even pages": ("odd", ("even", "q0", "q2")),
    "even pages of B against the range of the odd pages": ("even", ("odd", "q1", "q3")),
    "odd pages of B against the range of B": ("odd", ("B", "B1", "B2")),
    "B2 against the range of B1": ("B2", ("B1", "B11", "B12")),
    "B1 against the range of B2": ("B1", ("B2", "B21", "B22")),
    "A against the range of B": ("A", ("B", "B1", "B2")),
    "hand 1 against the range of B": ("hand 1", ("B", "B1", "B2")),
}
LANGUAGES = ("B", "A")
PAD = 0.05
VOCABULARY = 9000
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

    if sample in STRIDES:
        step, rest = STRIDES[sample]
        return corpus.paragraphs(layers, language="B", pages=frozenset(page for k, page in enumerate(pages_of_b()) if k % step == rest))

    text = corpus.paragraphs(layers, language=sample[0])
    for half in sample[1:]:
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
    return {"machine": code, "name": name, **{stack: measured(merged(in_stack(text, stack)), known_words(stack)) for stack in STACKS}}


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


def merged(text: Text) -> Text:
    """
    The free variants merged, as the corpora are read; after the layers, which work on the text as written.
    """
    return [[[corpus.glyphs_of("".join(w), True) for w in line] for line in paragraph] for paragraph in text]


def middle(values: list[float]) -> float:
    kept = [value for value in values if not math.isnan(value)]
    return statistics.median(kept) if kept else math.nan


def held_out(stack: str) -> dict[str, int]:
    """
    How many measures a piece of the manuscript has inside a range made from another piece by the same rule.
    """
    table = stored_table(stack)
    names = [name for name in table if name not in UNRANGED]
    out = {}
    for label, (sample, pieces) in HELD_OUT.items():
        bounds = {name: range_of([table[name][piece] for piece in pieces]) for name in names}
        out[label] = sum(1 for name in names if bounds[name][0] <= table[name][sample] <= bounds[name][1])
    return out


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
            medians = {name: middle([row[name] for row in rows]) for name in bounds}
            held = inside(medians, bounds)
            placed.append((len(held), code, len(rows), [name for name in bounds if name not in held], medians))
        placed.sort(key=lambda item: -item[0])
        head = ["machine", "texts", "inside", "of", "outside the range", *bounds]
        lines = ["\t".join(head)] + ["\t".join([code, str(texts), str(held), str(len(bounds)), "; ".join(out), *(shown(medians[name]) for name in bounds)]) for held, code, texts, out, medians in placed]
        (STORE / f"machines_{stack}.tsv").write_text("\n".join(lines) + "\n")
        print(f"\n{stack}: machines by the number of the {len(bounds)} measures inside the range of B (medians over their texts)")
        print("  pieces of the manuscript against a range made from another piece: " + "; ".join(f"{label} {n}" for label, n in held_out(stack).items()))
        for held, code, texts, out, _ in placed[:SHOWN]:
            print(f"  {code:<14} {held:>2}  ({texts} texts)  outside: {', '.join(out)}")


def markdown() -> None:
    DOCS.mkdir(exist_ok=True)
    tables_ = {stack: stored_table(stack) for stack in STACKS}
    out = ["# Referenční tabulky měr", "", "Třetí box [systému měření](../../SYSTEM.md): co naměří stejná sada měr na každé ze čtyř podob rukopisu. Proti těmhle číslům se zkoušejí stroje. Stránku vyrábí `scripts/metrics.py markdown` z `data/metrics/tables/`; ručně se neupravuje.", ""]
    out += how_to_read(tables_["written"])
    out += ["## Čtyři korpusy vedle sebe", "", "Jazyk B (text odstavců), každý sloupec jedna podoba rukopisu. Tady je vidět, co která úprava textu s mírou udělá. Podrobné tabulky s jazykem A, půlkami, rukama a rozsahem pro stroje jsou pod tím, pro každý korpus zvlášť.", ""]
    for group in GROUPS:
        out += [f"### {group}", "", "| míra | co říká | " + " | ".join(CZECH_STACKS[stack].lower() for stack in STACKS) + " |", "|---|---|" + "---|" * len(STACKS)]
        out += [f"| {czech_name} | {meaning} | " + " | ".join(told(tables_[stack][name]["B"], kind) for stack in STACKS) + " |" for name, (kind, czech_name, meaning, where) in MEASURES.items() if where == group]
        out.append("")
    for stack in STACKS:
        out += [f"## {CZECH_STACKS[stack]}", "", f"Co tahle podoba je: [korpusy](korpusy.md#{corpus_anchor(stack)}). Slov v odstavcích: jazyk A {count(tables_[stack]['words']['A'])}, jazyk B {count(tables_[stack]['words']['B'])}.", ""]
        for group in GROUPS:
            out += [f"### {group}", "", "| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |", "|---|---|---|---|---|---|---|"]
            for name, (kind, czech_name, meaning, where) in MEASURES.items():
                if where != group or name not in tables_[stack]:
                    continue

                row = tables_[stack][name]
                span = "bez rozsahu" if name in UNRANGED else several([row["B low"], row["B high"]], kind, " až ", floor=True)
                halves = several([row["B1"], row["B2"]], kind)
                hands = several([row[f"hand {hand}"] for hand in "123"], kind)
                out.append(f"| {czech_name} | {meaning} | {told(row['A'], kind)} | {told(row['B'], kind)} | {halves} | {hands} | {span} |")
            out.append("")
    (DOCS / "tabulky.md").write_text("\n".join(out))

    if not (STORE / "machines_written.tsv").exists():
        return

    out = ["# Stroje proti tabulkám", "", "Vyrobeno skriptem `scripts/metrics.py markdown` z `data/metrics/machines_*.tsv`; ručně se neupravuje. Jak se stroj testuje, je v [popisu](stroje.md).", ""]
    out += ["U každého korpusu: kolik měr má stroj v rozsahu jazyka B (medián přes jeho texty) a které jsou mimo. Text stroje prošel stejnými vrstvami jako korpus.", ""]
    for stack in STACKS:
        lines = [line.split("\t") for line in (STORE / f"machines_{stack}.tsv").read_text().splitlines()]
        out += [f"## {CZECH_STACKS[stack]}", "", "Kus rukopisu proti rozsahu z jiného kusu (kolik měr projde): " + "; ".join(f"{CZECH_HELD[label]} {n}" for label, n in held_out(stack).items()) + ". První tři čísla jsou stejnorodý vzorek téhož textu (stránky střídavě), další dvě jiná část rukopisu (půlky jdou za sebou a liší se rukou a oddílem), poslední dvě jiný jazyk a jiná ruka.", "", "| stroj | textů | v rozsahu | mimo rozsah |", "|---|---|---|---|"]
        for cells in lines[1:]:
            outside = ", ".join(MEASURES[name][1] if name in MEASURES else name for name in cells[4].split("; ") if name)
            out.append(f"| {cells[0]} | {cells[1]} | {cells[2]} z {cells[3]} | {outside} |")
        out.append("")
    (DOCS / "vysledky_stroju.md").write_text("\n".join(out))


def how_to_read(table: dict[str, dict[str, float]]) -> list[str]:
    seam = table["seam (bits)"]
    once = table["of them once"]
    return [
        "## Jak tabulky číst",
        "",
        "Každý řádek je jedna míra, každá tabulka jedna skupina měr. Co která míra počítá podrobně, je v [seznamu měr](miry.md).",
        "",
        "Stránka má dvě osy. **Korpus** říká, jak je text upravený (jak je psán, očištěný, opatrně nebo volně rozdělený); každý korpus má níž vlastní oddíl. **Sloupce** uvnitř oddílu říkají, která část rukopisu se měřila:",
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
    return {"written": "jak-je-psan", "clean": "ocisteny", "careful": "opatrne-rozdeleny", "loose": "volne-rozdeleny"}[stack]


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
}
CZECH_STACKS = {
    "written": "Jak je psán",
    "clean": "Očištěný",
    "careful": "Opatrně rozdělený",
    "loose": "Volně rozdělený",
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
