"""
The corpus in stacks of layers and the ranges a text is measured against (RemoteFox, 4 Oct 2026): the layers of the
normalized corpus (STACKS, STUDIED, LAYERS, CZECH_STACKS: as written, cleaned, cut carefully or loosely, cut into
standing words or buckets; the free variants merged), the samples of the manuscript (SAMPLES: A, B, their halves,
hands, alternate pages, the layouts of FAKTA A35, the dense text), a text of a sample (sample_text), the texts of
languages in the shape of the manuscript (language_words), the range of a sample (ranged, range_of, PAD) and
whether a value lies inside it (inside), and the stored tables (stored_table).

The modes that measured the corpora and the machines against these tables (tables, machines, verify, languages,
compare, summary, markdown) and their measures (the 21 facts of the sieve, the summary of machines) were cut out in
phase 1b of the refactor (30 Oct 2026) with the generators they take them from: scripts/archive/metrics_machines.py.
"""

from __future__ import annotations

import re
import json
import math
import corpus
import random
import functools
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

from box.sources.glue import Cutter
from box.sources.glue import manuscript_cutter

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


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


def range_of(values: list[float]) -> tuple[float, float]:
    low, high = min(values), max(values)
    pad = max(high - low, PAD * abs(values[0]))
    return low - pad, high + pad


def shown(value: float) -> str:
    return f"{value:.0f}" if abs(value) >= 1000 else f"{value:.4g}"


def same(a: float, b: float) -> bool:
    return a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b))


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
    from box.sources import glue

    lines = [[sum(parts, ()) for parts in line] for paragraph in stuck for line in paragraph]
    pattern, glue.fits = glue.fits, one_syllable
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
        glue.fits = pattern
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


def machine_source(row: dict, stack: str) -> Source:
    """
    A stored run of a machine as a text to be compared; it has no halves and cannot be a reference.
    """
    return Source(f"{row['machine']}, {row['name']}", row[stack], None)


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


def language_page() -> None:
    """
    docs/distributed/korpusy/vysledky_jazyku.md: the texts of languages against the tables, form by form.
    """
    every = [row for row in stored_languages() if not row.get("skipped")]
    rows = [row for row in every if not row.get("null")]
    if not rows:
        return

    out = ["# Languages against the tables", "", "Made by the script `scripts/archive/metrics_machines.py markdown` from `data/metrics/languages.jsonl`; not edited by hand. How the texts of languages are measured is in the [description](stroje.md#languages-by-the-same-route), what follows from it in the [extreme corpora](../../pozorovani/krajni_korpusy.md).", ""]
    out += [f"Measured {len(rows)} texts from {len({row['group'] for row in rows})} language groups (the first {count(LANGUAGE_WORDS)} words, in lines and paragraphs as long as in language B). Each text in three forms: as it is; glued by the habit of the manuscript (a space after a word drops out as often as the manuscript leaves it out after a word of the same length); glued and split again by a careful cut (Latin letters only). The first two are read against the table \"as written\", the third against \"carefully split\". Reference of the scale: a homogeneous sample of the manuscript 36 of 36, another part of the manuscript 21 to 28, language A against B 17 to 24.", ""]
    out += ["Eleven measures are tailored to the signs of the manuscript (`qok` after `-y`, cores, front and back piece) and say little in another script; they are marked with a dagger and the second count is without them.", ""]
    for form, stack in FORMS.items():
        have = [row for row in rows if row.get(form)]
        if not have:
            continue

        bounds = ranges(stack)
        free = [name for name in bounds if name not in SCRIPT_BOUND]
        counts = sorted(len(inside(row[form], bounds)) for row in have)
        apart = sorted(len([name for name in inside(row[form], bounds) if name in free]) for row in have)
        out += [f"## {CZECH_FORMS[form]}", "", f"{len(have)} texts against the table \"{CZECH_STACKS[stack].lower()}\". Measures in the range of B out of {len(bounds)}: median {statistics.median(counts):.0f}, nine texts of ten between {counts[len(counts) // 20]} and {counts[len(counts) * 19 // 20]}, at most {counts[-1]}. Without the measures tailored to the signs of the manuscript, out of {len(free)}: median {statistics.median(apart):.0f}, at most {apart[-1]}.", ""]
        out += ["| measure | manuscript B | range of B | texts: median | 5 % to 95 % of texts | texts in range |", "|---|---|---|---|---|---|"]
        table = stored_table(stack)
        for name, (low, high) in bounds.items():
            kind, czech_name = MEASURES[name][0], MEASURES[name][1]
            found = sorted(row[form][name] for row in have if not math.isnan(row[form][name]))
            within_ = sum(low <= value <= high for value in found)
            out.append(f"| {czech_name}{' †' if name in SCRIPT_BOUND else ''} | {told(table[name]['B'], kind)} | {several([low, high], kind, ' to ', floor=True)} | {told(statistics.median(found), kind)} | {several([found[len(found) // 20], found[len(found) * 19 // 20]], kind, ' to ')} | {within_} of {len(found)} |")
        out.append("")
    nulls = [row for row in every if row.get("null")]
    if nulls:
        out += ["## Checks without words and without order", "", "The largest text of each group with the words shuffled and with the signs shuffled inside each word, by the same route. Measures in the range of B (median):", "", "| check | as it is | glued | glued and split |", "|---|---|---|---|"]
        for null, label in (("words", "words shuffled"), ("letters", "signs shuffled within words")):
            mine = [row for row in nulls if row["null"] == null]
            cells = " | ".join(f"{statistics.median(len(inside(row[form], ranges(FORMS[form]))) for row in mine if row.get(form)):.0f}" if any(row.get(form) for row in mine) else "–" for form in BY_LENGTH)
            out.append(f"| {label} ({len(mine)} texts) | {cells} |")
        out.append("")
    (DOCS / "vysledky_jazyku.md").write_text("\n".join(out))


def how_to_read(table: dict[str, dict[str, float]]) -> list[str]:
    seam = table["seam (bits)"]
    once = table["of them once"]
    return [
        "## How to read the tables",
        "",
        "Each row is one measure, each table one group of measures. What each measure computes in detail is in the [list of measures](miry.md).",
        "",
        "The page has two axes. The **corpus** says how the text is edited (as written, cleaned, carefully or loosely split, split into standalone words, bucket corpus); each corpus has its own section below. The **columns** inside a section say which part of the manuscript was measured:",
        "",
        "- **A, B:** the two \"languages\" of the manuscript, that is two groups of pages that differ in vocabulary and spelling (A is written mostly by hand 1, B by hands 2 and 3). Only the text of paragraphs is measured, without labels.",
        "- **Halves of B:** language B split in the middle into a first and a second part. The difference between them shows how much a measure varies inside one text.",
        "- **Hands 1 / 2 / 3:** the three scribes who wrote most of the text.",
        "- **Machine must be between:** the range a machine has to fit into to \"fit\" in that measure. It is taken from the lowest to the highest value of B and its two halves and widened on both sides by their spread, at least by 5 % of the value.",
        "- **Units:** percentages are shares; bits and millibits say how much information one thing carries about another (0 = nothing); \"times\" is a ratio against chance or against a shuffled text (1 = as chance).",
        "",
        f"An example, the seam in the form \"as written\": the last sign of a word says {told(seam['A'], 'bits')} about the first sign of the next one in language A and {told(seam['B'], 'bits')} in language B. The halves of B have {told(seam['B1'], 'bits')} and {told(seam['B2'], 'bits')}, so a machine fits when it has {told(seam['B low'], 'bits')} to {told(seam['B high'], 'bits')}. A machine without a seam (0 bits) fails on that measure.",
        "",
        f"A second example, words written once: in the first 9,000 words of B, {told(once['B'], 'share')} of the distinct words occur only once; a machine must have {told(once['B low'], 'share')} to {told(once['B high'], 'share')}.",
        "",
    ]


def stored_table(stack: str) -> dict[str, dict[str, float]]:
    lines = [line.split("\t") for line in (TABLES / f"{stack}.tsv").read_text().splitlines()]
    return {cells[0]: {column: float(cell) for column, cell in zip(lines[0][1:], cells[1:])} for cells in lines[1:]}


def corpus_anchor(stack: str) -> str:
    return {"written": "as-written", "clean": "cleaned", "careful": "carefully-split", "loose": "loosely-split", "standing": "split-into-standalone-words", "pieces": "split-to-the-end-study-only", "bucket": "bucket-corpus"}[stack]


def several(values: list[float], kind: str, between: str = " / ", floor: bool = False) -> str:
    """
    Several values of one kind in one cell, with the unit written once at the end.
    """
    unit = UNITS.get(kind, "")
    bare = [told(value, kind, floor=floor and k == 0).removesuffix(unit) for k, value in enumerate(values)]
    return between.join(bare) + unit


def count(value: float) -> str:
    return f"{value:,.0f}"


def told(value: float, kind: str, floor: bool = False) -> str:
    """
    A value in the form of its kind; floor keeps the low end of a range of a share or a count at zero.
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
        shown_ = f"{value:.3f} bits"
    elif kind == "times":
        shown_ = f"{value:.2f} times"
    else:
        shown_ = f"{value:.2f}"
    return shown_.replace("-", "−")


CZECH_HELD = {
    "odd pages of B against the range of the even pages": "odd pages of B against the range of the even ones",
    "even pages of B against the range of the odd pages": "even pages of B against the range of the odd ones",
    "odd pages of B against the range of B": "odd pages of B against the range of B from the table",
    "B2 against the range of B1": "the second half of B against the range of the first",
    "B1 against the range of B2": "the first half of B against the range of the second",
    "A against the range of B": "language A against the range of B",
    "hand 1 against the range of B": "hand 1 against the range of B",
    "B continuous against the range of B": "B continuous against the range of B",
    "B against the range of B continuous": "B against the range of continuous B",
    "A against the range of B continuous": "A against the range of continuous B",
    "A unbroken against the range of B continuous": "A unbroken against the range of continuous B",
    "A broken against the range of B continuous": "A broken against the range of continuous B",
    "A unbroken against the range of B": "A unbroken against the range of B",
    "A broken against the range of B": "A broken against the range of B",
}
CZECH_STACKS = {
    "written": "As written",
    "clean": "Cleaned",
    "careful": "Carefully split",
    "loose": "Loosely split",
    "standing": "Split into standalone words",
    "pieces": "Split to the end (study only)",
    "bucket": "Bucket corpus",
}
CZECH_REASONS: dict[str, str] = {}
CZECH_FORMS = {
    "natural": "As it is",
    "glued": "Glued by the habit of the manuscript",
    "cut": "Glued and split again",
    "glued by rank": "Glued by the rank of short words",
    "cut by rank": "Glued by rank and split again",
}
UNITS = {"share": " %", "mbit": " mbit", "bits": " bits", "times": " times"}
GROUPS = ("Signs and the word", "Vocabulary", "The seam between words", "Word order", "Page and sheet")
MEASURES = {
    "bits per glyph": ("number", "bits per sign", "how much information one sign carries when the previous sign is known", GROUPS[0]),
    "positional rigidity": ("share", "firmness of sign positions", "how often a sign stands at its usual place in the word (beginning, inside, end)", GROUPS[0]),
    "word length": ("number", "word length", "average number of signs in a word", GROUPS[0]),
    "word length spread": ("number", "spread of word length", "how much the lengths of words differ (first part of the text)", GROUPS[0]),
    "word length spread (all words)": ("number", "spread of length, whole text", "the same on the whole text", GROUPS[0]),
    "Zipf top-20 length ratio": ("times", "length of the most frequent words", "length of the twenty most frequent words against the average; below 1 the frequent words are shorter", GROUPS[0]),
    "outside the pattern": ("share", "words outside the pattern", "words that cannot be written as front piece + number of `e` + back piece", GROUPS[0]),
    "four commonest cores": ("share", "four most frequent cores", "how many words have one of the four most frequent cores", GROUPS[0]),
    "front ~ back piece (bits)": ("bits", "coupling of front and back piece", "what the front piece of a word says about the back one", GROUPS[0]),
    "words": ("count", "words in the sample", "how many words were measured", GROUPS[1]),
    f"different words in {VOCABULARY}": ("count", "distinct words", "how many distinct words there are in the first 9,000 words", GROUPS[1]),
    "of them once": ("share", "of them once", "how many of those distinct words occur only once", GROUPS[1]),
    "words written once": ("share", "once of all words", "how often a reader meets a word that does not repeat", GROUPS[1]),
    "hapax share": ("share", "once of the distinct words (sieve)", "the same as \"of them once\", on the first 9,000 words", GROUPS[1]),
    "type/token (9000 words)": ("share", "distinct words per word of the text", "richness of the vocabulary on the first 9,000 words", GROUPS[1]),
    "word entropy (bits)": ("number", "entropy of words", "how evenly the words alternate, in bits per word", GROUPS[1]),
    "top-10 word coverage": ("share", "the ten most frequent words", "how much of the text the ten most frequent words make up", GROUPS[1]),
    "words found in B": ("share", "words known from B", "how many words of the sample also occur in language B", GROUPS[1]),
    "seam (bits)": ("bits", "seam", "what the last sign of a word says about the first sign of the next, over a shuffled text", GROUPS[2]),
    "word boundary coupling": ("bits", "coupling across the space (sieve)", "the same without subtracting chance", GROUPS[2]),
    "coupling inside line (mbit)": ("mbit", "seam inside a line", "the seam only between words of the same line", GROUPS[2]),
    "coupling across line (mbit)": ("mbit", "seam across the end of a line", "the seam between the last word of a line and the first word of the next", GROUPS[2]),
    "last glyph / word as predictor": ("times", "last sign against the word", "how many times better the last sign predicts the beginning of the next word than the whole word", GROUPS[2]),
    "k-stems: qok after -y": ("share", "`qok` after `-y`", "how often a word in `k` after a word in `-y` has the form `qok`", GROUPS[2]),
    "k-stems: ok after -n": ("share", "`ok` after `-n`", "how often a word in `k` after a word in `-n` has the form `ok`", GROUPS[2]),
    "ch-stems with a prefix": ("share", "`ch` with a prefix", "how often a word in `ch` has `o` or `qo` before it", GROUPS[2]),
    "ending -> next core (bits)": ("bits", "ending → next core", "what the ending of a word says about the core of the next word", GROUPS[2]),
    "word-bigram gain (bits)": ("bits", "word linkage", "what the previous word says about the next beyond what its first and last sign say", GROUPS[3]),
    "core gain (bits)": ("bits", "core linkage", "the same for the cores of words", GROUPS[3]),
    "repeated bigrams vs shuffled": ("times", "repeated pairs", "how many times more often a pair of neighbouring words repeats than in a shuffled text", GROUPS[3]),
    "ABA vs last-glyph chain": ("times", "word after one", "how many times more often a word returns after one than the seam alone would give", GROUPS[3]),
    "ending agreement (neighbours)": ("times", "agreement of neighbours' endings", "how many times more often neighbouring words have the same ending than by chance", GROUPS[3]),
    "frequent words in bursts": ("times", "clusters of frequent words", "do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss", GROUPS[4]),
    "ending climate (mbit)": ("mbit", "preference for endings", "what a block of a hundred words says about the ending of a word", GROUPS[4]),
    "sheet -> back piece (bits)": ("bits", "sheet → back piece", "what a block of 300 words says about the back piece of a word", GROUPS[4]),
    "own repeated words": ("share", "own repeated words", "how many sections of 90 words have a word that repeats only in them (the topic)", GROUPS[4]),
    "words bound to a paragraph": ("times", "words bound to a section", "how many times more the words keep to their section than when dealt by chance; 1 = no topic", GROUPS[4]),
    "once: line start / inside": ("times", "once: line beginning", "how many times more often a word written once stands at the beginning of a line than inside", GROUPS[4]),
}
