"""
The targets of the sieve of machines (catalog of conditions, 22 Oct 2026, M1 to M27): every fixed finding that can be
measured on a generated text, measured on the manuscript in ONE alphabet that a machine's text and the manuscript
share, by hand, stack and alternate half, with a tolerance; machine-readable for sieve_grammar.py.

Question  what value does the manuscript give for each condition in the wheel's alphabet (the canon), and how far
          does it move between hands, stacks and halves, so that a sieve can cut machines whose text lies outside?
Alphabet  the canon (remotefox/remotefox_abeceda.md) through canon_alphabet.unit_readings: the a family one unit,
          ch = e e, a glyph written into a bench e + X + e in any order, sh the bench with s, r or d (nine readings),
          k and t apart, g = m, bare h and c = e, j = d, b = i n, u = an. A word of the manuscript has up to 19
          readings, a machine's word one, so both are projected into the COARSE alphabet (catalog, section 2) in
          which the alternatives of the canon fall together: a function of a string of the wheel's units, the same
          for both sides (coarse()): left to right, any three units that are e, e and one X in any order become
          one symbol, the bench with X ([k] [t] [p] [f], and [S] for X in s r d, since sh links all nine); with
          rs_hook a bare r and s are one symbol (rs) (canon rule 6: the transcription mixes them up); f -> p only
          with merge_pf (open, default apart). The manuscript's word is read in its canonical reading (the first
          of every unit) and then coarsened; how many word types still change their coarse form with the reading
          is printed (a residue of the greedy cut, not a merge of the canon). The price of the quotient: k + ch
          and ckh are one symbol, d + ch and sh too; the canon itself cannot tell them apart.
Measures  measures() on pages of lines of coarse words, the same code for the manuscript and for a machine's text;
          every value with a null computed by the same code on the same text (deals inside a line, lines dealt
          inside a page or across pages). One row per condition in CONDITIONS (what it measures, its floor in the
          sieve, its direction). Not measured here, and why: M5 (the extra glyph of a line is a mark of the
          corpus's letters layer, which a generated text does not have; its share is printed as a target only),
          M10 (renaming per quire needs profiles of endings and cores per sheet, no cheap form), M12, M18, M25
          (expensive, catalog), M17 (the grammar of the wheel has no transposition, catalog: drop), M23, M24, M26
          (M24 depends on the key, M26 is the reading of k and t plus the scribe, M23 needs the glyph stream).
Text      the six stacks of metrics.STACKS, hands 1, 2, 3, 2+3 and 1 to 3; every value on all pages and on the even and
          the odd pages (alternate pages in the corpus's order).
Tolerance per condition: tol = max(2 * the largest |even - odd| over stacks and hands 1, 2, 3, 2+3; REL * |median|;
          the condition's floor); band = [min - tol, max + tol] over every stack and hands 1, 2, 3 (all pages).
          A one-sided condition uses one end. The sieve's own check (sieve_grammar.py) uses the same tol around a
          planted machine's own text.
Control   none here: these are descriptions of the manuscript; the check of each condition is the planted machines
          of sieve_grammar.py.

M28 M28c M28w (23 Oct 2026, word_link.py) the word -> next word link inside a line above the in-line permutation,
          of the inner parts, the cores and whole words; its null draws from a generator of its own (WORD_LINK_SEED), so the
          other conditions keep their values bit by bit. --add M28 M28w measures only the codes named and merges
          them into the existing sieve_targets.json (values of every stack, hand and half; the targets recomputed
          from the values, the old ones the same).
Bench     (23 Oct 2026, RemoteFox: the bare bench ch read as e e or as e is an alternative of the same word, not an
          axis; bench_reading_axis.py: the wheel does not tell them apart) --bench-e measures every condition with
          the bare bench read as one e (canonical_units bench "e", every other unit as before) into the variants
          plain_bench_e and rs_hook_bench_e beside the old ones, which stay bit by bit. The sieve's band per hand is
          the HULL of the two readings' bands (sieve_axes.bands): a word takes either reading, a text with some
          benches read e e and others e lies between the two pure readings (the measures move with the share of
          benches read e), so the hull holds every mixture at the price of one targets run; the pool pays nothing.
          The machine's side (the wheel's pieces, the nulls drawn from the manuscript) stays in the canonical
          reading e e: it is one end of the hull, the same conversion on both sides. --add does not touch the
          bench variants: after a new --add run --bench-e again (bands() fails loud on a code it lacks).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_targets.py > sieve_targets_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_targets.py --add M28 M28c M28w > sieve_targets_m28_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_targets.py --bench-e > sieve_targets_bench_e_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_targets.py --reading remotefox > sieve_targets_remotefox_run.txt
(writes scripts/sieve_targets.json, shipped in the code bundle: sieve_data.py)
"""

from __future__ import annotations

import sys
import json
import math
import random
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import word_link as wl  # noqa: E402
import canon_alphabet as canon  # noqa: E402
import native_sieve  # noqa: E402

HANDS = ("1", "2", "3", "23", "123")
BAND_HANDS = ("1", "2", "3")
SPREAD_HANDS = ("1", "2", "3", "23")
GALLOWS = ("k", "t", "p", "f")
BENCH_LETTERS = {"s": "[S]", "r": "[S]", "d": "[S]", "k": "[k]", "t": "[t]", "p": "[p]", "f": "[f]"}
GALLOWS_SYMBOLS = frozenset({"k", "t", "p", "f", "[k]", "[t]", "[p]", "[f]"})
TWO_LOOP = frozenset({"t", "p", "[t]", "[p]"})
ONE_LOOP = frozenset({"k", "f", "[k]", "[f]"})
DEALS = 10
PAGE_DEALS = 20
BLOCK = 200
TOP_WORDS = 20
PERIODS = range(2, 11)
REL = 0.1
SEED = 1
READING_CHECK = 64
WORD_LINK_DRAWS = 10
WORD_LINK_SEED = 28
BENCHES = ("ee", "e")
BENCH_E_UNIT = (("e", "e"), ("e",))
BENCH_VARIANTS = {"plain": "plain_bench_e", "rs_hook": "rs_hook_bench_e"}

Word = tuple[str, ...]
Page = list[list[Word]]


@dataclass(frozen=True)
class Condition:
    code: str
    name: str
    floor: int
    direction: str
    floor_tol: float
    note: str


CONDITIONS = (
    Condition("M1", "seam bits: last symbol -> first symbol of the next word in the line, above words dealt in the line", 2, "range", 0.02, "inv in size, cells depend on the key"),
    Condition("M2", "shallow seam: seam bits to the SECOND symbol of the next word / seam bits to the first", 2, "max", 0.1, "inv"),
    Condition("M3a", "next word has a gallows after -l: share / share in dealt lines", 3, "range", 0.05, "K (key)"),
    Condition("M3y", "next word has a gallows after -y: share / share in dealt lines", 3, "range", 0.05, "K (key)"),
    Condition("M4", "seam over the line end: bits last of line -> first of next line, above pairs dealt", 2, "max", 0.02, "inv"),
    Condition("M6", "first symbol of a line equal to the one above it / expected with lines dealt in the page", 2, "max", 0.1, "inv"),
    Condition("M7", "words with an a-family unit: share at the penultimate place - share at the first place", 2, "range", 0.03, "inv for a walking wheel"),
    Condition("M8", "t of k|t words (benches counted): share in the last third of a line - first third", 3, "range", 0.03, "K"),
    Condition("M9e", "page colour: R2 of pages for e per word over lines, above lines dealt across pages", 2, "min", 0.01, "inv that a colour is"),
    Condition("M9a", "page colour: R2 of pages for the share of a-family words, above null", 2, "min", 0.01, "inv that a colour is"),
    Condition("M11", "top 20 words clump in blocks of 200: mean variance / mean of counts", 3, "range", 0.1, "J + K"),
    Condition("M13", "word bigram gain (bits) above words shuffled over the text", 2, "max", 0.01, "inv"),
    Condition("M14", "the same word twice in a row / shuffled", 3, "range", 0.1, "J"),
    Condition("M14b", "the same word one apart (ABA) / shuffled", 3, "range", 0.1, "J"),
    Condition("M15", "first symbols at distance d (2..10) agree / shuffled, the largest", 2, "max", 0.03, "inv"),
    Condition("M16", "neighbours in a line end alike / dealt in the line", 3, "range", 0.03, "J"),
    Condition("M19", "share of words with two or more gallows (benches counted)", 2, "max", 0.01, "inv; static on the pieces too"),
    Condition("M20q", "share of q that stands first in its word", 2, "range", 0.05, "inv"),
    Condition("M20y", "share of y that stands last in its word", 2, "range", 0.05, "inv"),
    Condition("M20e", "share of e that stands inside its word (neither first nor last)", 2, "range", 0.05, "inv"),
    Condition("M21", "endings (last two symbols) that cover 90 % of the words", 3, "range", 2.0, "J weakly"),
    Condition("M22", "mean word length in coarse symbols", 2, "range", 0.2, "J"),
    Condition("M22cv", "word length: sd / mean", 2, "range", 0.03, "J"),
    Condition("M27h", "word entropy (bits, plug-in)", 3, "range", 0.3, "J strongly"),
    Condition("M27x", "share of word types seen once", 3, "range", 0.03, "J strongly"),
    Condition("M27t", "share of the 10 commonest words in the tokens", 3, "range", 0.03, "J strongly"),
    Condition("M28", "word link: MI of the inner parts (edges off) of neighbouring words in a line above the in-line permutation (word_link)", 2, "range", 0.02, "inv; RemoteFox 23 Oct: the manuscript does not predict words"),
    Condition("M28c", "word link: MI of the cores (two units off each side) of neighbouring words in a line above the in-line permutation (word_link)", 2, "range", 0.02, "inv; the seam reaches the second unit"),
    Condition("M28w", "word link: MI of neighbouring whole words in a line above the in-line permutation (word_link)", 2, "range", 0.02, "inv; M13 with the null inside the line"),
)
BY_CODE = {c.code: c for c in CONDITIONS}


def main() -> None:
    if sys.argv[1:2] == ["--add"]:
        add(sys.argv[2:])
        return
    if sys.argv[1:2] == ["--bench-e"]:
        add_bench_e()
        return
    if sys.argv[1:2] == ["--reading"]:
        add_reading(sys.argv[2])
        return
    rng = random.Random(SEED)
    print("Sieve targets in the coarse alphabet of the wheel (canon_alphabet.unit_readings, canonical reading, coarse())")
    print("PREDICTION (written before the numbers): seam M1 0.15 to 0.25 bits for hands 2 and 3, under 0.1 for hand 1;")
    print("  M13 under 0.02; M15 about 1.0; M19 a few %; M6 well under 1 (about 0.5); M4 near 0; mean length 3 to 4 symbols.")
    out: dict = {"alphabet": "canon unit_readings, canonical reading, coarse(): benches one symbol ([k] [t] [p] [f], [S] for s r d)", "conditions": {}, "variants": {}}
    for hook in (False, True):
        variant = "rs_hook" if hook else "plain"
        print(f"\n######## variant {variant} (rs_hook {hook}, merge_pf False)")
        changed, total = reading_residue(hook)
        print(f"  word types whose coarse form changes with the reading (first {READING_CHECK} combinations): {changed} of {total}")
        values: dict = {}
        for stack, layers in metrics.STACKS.items():
            for hands in HANDS:
                pages = manuscript(layers, hands, hook)
                values.setdefault(stack, {})[hands] = {
                    "all": measures(pages, rng),
                    "even": measures(pages[0::2], rng),
                    "odd": measures(pages[1::2], rng),
                    "words": sum(len(line) for page in pages for line in page),
                    "pages": len(pages),
                }
            print(f"  stack {stack:9}: " + ", ".join(f"hands {h} {values[stack][h]['words']} words" for h in HANDS), flush=True)
        extra = {"M5_written_first_word_with_letter": letter_share(hook)}
        out["variants"][variant] = {"values": values, "targets": targets(values), "extra": extra, "reading_residue": [changed, total]}
        report(values, out["variants"][variant]["targets"], extra)
    for c in CONDITIONS:
        out["conditions"][c.code] = {"name": c.name, "floor": c.floor, "direction": c.direction, "note": c.note}
    out["not_measured"] = {
        "M5": "the extra glyph of a line is a mark of the corpus's letters layer; target printed only",
        "M10": "renaming per quire needs profiles of endings and cores per sheet",
        "M12": "expensive (catalog)", "M17": "the wheel's grammar has no transposition (catalog: drop)",
        "M18": "expensive (catalog)", "M23": "needs the glyph stream, not coarse words", "M24": "depends on the key",
        "M25": "expensive (catalog)", "M26": "reading of k/t and the scribe",
    }
    import sieve_data

    sieve_data.put("sieve_targets", out)
    print("\nwritten scripts/sieve_targets.json")


def add(codes: list[str]) -> None:
    """Measure only `codes` and merge them into scripts/sieve_targets.json (module, M28)."""
    import sieve_data

    unknown = [c for c in codes if c not in BY_CODE]
    if not codes or unknown:
        raise ValueError(f"--add needs codes of CONDITIONS, unknown: {unknown}")
    out = sieve_data.load("sieve_targets")
    rng = random.Random(SEED)
    print(f"Sieve targets: adding {' '.join(codes)} to scripts/sieve_targets.json")
    for variant, hook in (("plain", False), ("rs_hook", True)):
        values = out["variants"][variant]["values"]
        for stack, layers in metrics.STACKS.items():
            for hands in HANDS:
                pages = manuscript(layers, hands, hook)
                for half, part in (("all", pages), ("even", pages[0::2]), ("odd", pages[1::2])):
                    values[stack][hands][half] |= measures(part, rng, set(codes))
        old = out["variants"][variant]["targets"]
        new = targets(values)
        changed = [c for c in old if c in new and old[c] != new[c]]
        if changed:
            raise ValueError(f"recomputing the targets changed {changed}: the stored values and targets() disagree")
        out["variants"][variant]["targets"] = new
        print(f"\n######## variant {variant}")
        report(values, new, out["variants"][variant]["extra"])
    for c in CONDITIONS:
        out["conditions"][c.code] = {"name": c.name, "floor": c.floor, "direction": c.direction, "note": c.note}
    sieve_data.put("sieve_targets", out)
    print("\nwritten scripts/sieve_targets.json")


def add_reading(reading: str) -> None:
    """
    The variants plain and plain_bench_e with the text of corpus.use_reading(reading) (RemoteFox's own reading of the
    pages he has read from the scan, ZL elsewhere; skill voynich: where he has read a page his reading is measured)
    as "<variant>@<reading>" beside the old ones, which stay bit by bit; every condition. sieve_axes.band_readings
    names them for the measures that read so (measure 4).
    """
    import sieve_data

    out = sieve_data.load("sieve_targets")
    corpus.use_reading(reading)
    _WORDS.clear()
    print(f"Sieve targets with the text of the reading {reading!r} (corpus.use_reading): variants plain and plain_bench_e")
    print("PREDICTION (written before the numbers): hands 2 and 3 as ZL (their pages are not among his five, or read alike);")
    print("  hand 1 moves by under a fifth of a tolerance (one stack of hand 1 moved M14 by 0.15 tol, M16 0.14, M6 0.05).")
    for variant, bench in (("plain", "ee"), ("plain_bench_e", "e")):
        rng = random.Random(SEED)
        values: dict = {}
        for stack, layers in metrics.STACKS.items():
            for hands in HANDS:
                pages = manuscript(layers, hands, False, bench)
                values.setdefault(stack, {})[hands] = {
                    "all": measures(pages, rng),
                    "even": measures(pages[0::2], rng),
                    "odd": measures(pages[1::2], rng),
                    "words": sum(len(line) for page in pages for line in page),
                    "pages": len(pages),
                }
            print(f"  stack {stack:9}: " + ", ".join(f"hands {h} {values[stack][h]['words']} words" for h in HANDS), flush=True)
        new = targets(values)
        name = f"{variant}@{reading}"
        out["variants"][name] = {"values": values, "targets": new, "extra": out["variants"][variant]["extra"], "reading": reading, **({"bench": "e"} if bench == "e" else {})}
        old = out["variants"][variant]
        print(f"\n######## variant {name}: per hand the conditions whose value (all pages, any stack) moved against {variant}, |change| / tol")
        for h in ("1", "2", "3"):
            moved = []
            for c in new:
                d = max((abs(values[st_][h]["all"][c] - old["values"][st_][h]["all"][c]) for st_ in values if values[st_][h]["all"][c] == values[st_][h]["all"][c] and old["values"][st_][h]["all"][c] == old["values"][st_][h]["all"][c]), default=0.0)
                if d > 0:
                    moved.append((d / old["targets"][c]["tol"], c))
            print(f"   hand {h}: " + (", ".join(f"{c} {x:.3f}" for x, c in sorted(moved, reverse=True)[:8]) or "nothing moved"))
    sieve_data.put("sieve_targets", out)
    print("\nwritten scripts/sieve_targets.json")


def add_bench_e() -> None:
    """
    The variants with the bare bench read as e (BENCH_VARIANTS) beside the old ones, every condition, merged into
    scripts/sieve_targets.json; the old variants are not touched. The sieve's band is the hull over both readings
    (sieve_axes.bands): the bench is an alternative of every word, and a text read with some benches as e e and
    others as e lies between the two (module, Bench).
    """
    import sieve_data

    out = sieve_data.load("sieve_targets")
    print("Sieve targets with the bare bench read as e (canon_alphabet.unit_readings bench_e, the second reading of ch)")
    print("PREDICTION (written before the numbers): M22 shorter by ~0.3 symbols, M20e lower, the seam M1 a little")
    print("  different; the conditions without e (M3, M7, M19, M20q) the same up to the null's noise.")
    for variant, hook in (("plain", False), ("rs_hook", True)):
        rng = random.Random(SEED)
        values: dict = {}
        for stack, layers in metrics.STACKS.items():
            for hands in HANDS:
                pages = manuscript(layers, hands, hook, "e")
                values.setdefault(stack, {})[hands] = {
                    "all": measures(pages, rng),
                    "even": measures(pages[0::2], rng),
                    "odd": measures(pages[1::2], rng),
                    "words": sum(len(line) for page in pages for line in page),
                    "pages": len(pages),
                }
            print(f"  stack {stack:9}: " + ", ".join(f"hands {h} {values[stack][h]['words']} words" for h in HANDS), flush=True)
        new = targets(values)
        name = BENCH_VARIANTS[variant]
        out["variants"][name] = {"values": values, "targets": new, "extra": out["variants"][variant]["extra"], "bench": "e"}
        print(f"\n######## variant {name} (rs_hook {hook}, bench e)")
        report(values, new, out["variants"][variant]["extra"])
        old = out["variants"][variant]["targets"]
        print(f"\n  the band of {variant} (bench e e) and {name} (bench e), all stacks, hands 1-3; hull = the sieve's band:")
        for c in CONDITIONS:
            if c.code in old and c.code in new:
                a, b = old[c.code], new[c.code]
                lo = None if a["lo"] is None else min(a["lo"], b["lo"])
                hi = None if a["hi"] is None else max(a["hi"], b["hi"])
                print(f"  {c.code:6} ee [{fmt_end(a['lo'])}, {fmt_end(a['hi'])}]  e [{fmt_end(b['lo'])}, {fmt_end(b['hi'])}]  hull [{fmt_end(lo)}, {fmt_end(hi)}]")
    sieve_data.put("sieve_targets", out)
    print("\nwritten scripts/sieve_targets.json")


def fmt_end(x: float | None) -> str:
    return "   -inf/+inf" if x is None else f"{x:7.3f}"


def coarse(units: Word, hook: bool = False, merge_pf: bool = False) -> Word:
    """A string of the wheel's units in the coarse alphabet (module docstring); the same function for both sides."""
    u = [("p" if x == "f" else x) if merge_pf else x for x in units]
    out: list[str] = []
    i = 0
    while i < len(u):
        window = u[i : i + 3]
        if len(window) == 3 and window.count("e") == 2:
            x = next(c for c in window if c != "e")
            if x in BENCH_LETTERS:
                out.append(BENCH_LETTERS[x])
                i += 3
                continue
        x = u[i]
        out.append("rs" if hook and x in ("r", "s") else x)
        i += 1
    return tuple(out)


def canonical_units(written: str, bench: str = "ee") -> Word:
    """
    The canonical reading of a written word (the first reading of every unit), flattened into the wheel's units;
    bench "e" takes the other reading of a bare ch (canon_alphabet.unit_readings bench_e), every other unit as before.
    """
    if bench not in BENCHES:
        raise ValueError(f"bench reads as one of {BENCHES}, not {bench!r}")
    units = canon.unit_readings(written, bench_e=bench == "e")
    return tuple(s for unit in units for s in (unit[1] if bench == "e" and unit == BENCH_E_UNIT else unit[0]))


_WORDS: dict[tuple[str, bool, str], Word] = {}


def coarse_word(written: str, hook: bool, bench: str = "ee") -> Word:
    key = (written, hook, bench)
    if key not in _WORDS:
        _WORDS[key] = coarse(canonical_units(written, bench), hook)
    return _WORDS[key]


def reading_residue(hook: bool) -> tuple[int, int]:
    import itertools

    types = {"".join(w) for p in corpus.paragraphs(metrics.STACKS["written"]) for line in p for w in line}
    changed = 0
    for written in types:
        units = canon.unit_readings(written)
        forms = {coarse(tuple(s for part in combo for s in part), hook) for combo in itertools.islice(itertools.product(*units), READING_CHECK)}
        changed += len(forms) > 1
    return changed, len(types)


def manuscript(layers: tuple[str, ...], hands: str, hook: bool, bench: str = "ee") -> list[Page]:
    """Pages (corpus order) of lines of coarse words: paragraphs of the hands under the layers, lines kept apart."""
    pages: dict[str, Page] = {}
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for line in paragraph:
            words = [coarse_word("".join(w), hook, bench) for token in line for w in corpus.words_of(token, layers)]
            words = [w for w in words if w]
            if words:
                pages.setdefault(line[0].page, []).append(words)
    return list(pages.values())


def letter_share(hook: bool) -> float:
    first = with_letter = 0
    for paragraph in corpus.paragraph_tokens(hands="123"):
        for line in paragraph:
            first += 1
            with_letter += line[0].letter != "-"
    return with_letter / first


def mutual_information(pairs: Counter) -> float:
    n = sum(pairs.values())
    if not n:
        return 0.0
    left, right = Counter(), Counter()
    for (a, b), c in pairs.items():
        left[a] += c
        right[b] += c
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in pairs.items())


def entropy(counts: Counter) -> float:
    n = sum(counts.values())
    return -sum(c / n * math.log2(c / n) for c in counts.values() if c) if n else 0.0


def dealt_lines(lines: list[list[Word]], rng: random.Random) -> list[list[Word]]:
    out = []
    for line in lines:
        line = list(line)
        rng.shuffle(line)
        out.append(line)
    return out


def in_line_pairs(lines: list[list[Word]], left, right) -> Counter:
    pairs: Counter = Counter()
    for line in lines:
        for a, b in zip(line, line[1:]):
            x, y = left(a), right(b)
            if x is not None and y is not None:
                pairs[x, y] += 1
    return pairs


def seam_above_null(lines: list[list[Word]], right, rng: random.Random) -> float:
    last = lambda w: w[-1]  # noqa: E731
    observed = mutual_information(in_line_pairs(lines, last, right))
    null = statistics.fmean(mutual_information(in_line_pairs(dealt_lines(lines, rng), last, right)) for _ in range(DEALS))
    return observed - null


def measures(pages: list[Page], rng: random.Random, only: set[str] | None = None) -> dict[str, float]:
    """Every condition of CONDITIONS (or those in `only`) on pages of lines of coarse words."""
    lines = [line for page in pages for line in page]
    words = [w for line in lines for w in line]
    first = lambda w: w[0]  # noqa: E731
    second = lambda w: w[1] if len(w) > 1 else None  # noqa: E731
    afam = lambda w: any(canon.A_FAMILY.fullmatch(s) for s in w)  # noqa: E731
    want = (lambda code: True) if only is None else (lambda code: code in only)
    out: dict[str, float] = {}
    if want("M1") or want("M2"):
        m1 = seam_above_null(lines, first, rng)
        out["M1"] = m1
        if want("M2"):
            out["M2"] = seam_above_null(lines, second, rng) / m1 if m1 > 0.005 else float("nan")
    if want("M3a"):
        out["M3a"] = gallows_after(lines, lambda w: w[-1] == "l", rng)
    if want("M3y"):
        out["M3y"] = gallows_after(lines, lambda w: w[-1] == "y", rng)
    if want("M4"):
        out["M4"] = line_cross(pages, rng)
    if want("M6"):
        out["M6"] = first_above(pages, rng)
    if want("M7"):
        out["M7"] = place_drift(lines, afam)
    if want("M8"):
        out["M8"] = t_drift(lines)
    if want("M9e"):
        out["M9e"] = page_r2(pages, lambda w: sum(s == "e" for s in w), rng)
    if want("M9a"):
        out["M9a"] = page_r2(pages, lambda w: float(afam(w)), rng)
    if want("M11"):
        out["M11"] = clumping(words)
    if want("M13"):
        out["M13"] = bigram_gain(words, rng)
    if want("M14") or want("M14b"):
        out["M14"], out["M14b"] = repeats(words, rng)
    if want("M15"):
        out["M15"] = periodic(words, rng)
    if want("M16"):
        out["M16"] = endings_alike(lines, rng)
    if want("M19"):
        out["M19"] = sum(sum(s in GALLOWS_SYMBOLS for s in w) >= 2 for w in words) / len(words)
    if want("M20q") or want("M20y") or want("M20e"):
        out["M20q"], out["M20y"], out["M20e"] = places(words)
    if want("M21"):
        out["M21"] = endings_cover(words)
    if want("M22") or want("M22cv"):
        lengths = [len(w) for w in words]
        mean = statistics.fmean(lengths)
        out["M22"] = mean
        out["M22cv"] = statistics.pstdev(lengths) / mean
    if want("M28") or want("M28c") or want("M28w"):
        named = {"M28": "inner", "M28c": "core", "M28w": "word"}
        link = wl.word_link(lines, tuple(v for c, v in named.items() if want(c)), WORD_LINK_DRAWS, WORD_LINK_SEED)
        for c, v in named.items():
            out[c] = link[v].excess if v in link else math.nan
    if want("M27h") or want("M27x") or want("M27t"):
        counts = Counter(words)
        out["M27h"] = entropy(counts)
        out["M27x"] = sum(1 for c in counts.values() if c == 1) / len(counts)
        out["M27t"] = sum(c for _, c in counts.most_common(10)) / len(words)
    return out


# The steps of measures() that draw from its rng, in the order it draws; a code -> its step.
RNG_STEPS = ("M1", "M2", "M3a", "M3y", "M4", "M6", "M9e", "M9a", "M13", "M14", "M16")
STEP_OF = {**{s: s for s in RNG_STEPS}, "M14b": "M14"}
# The codes measures() computes together without its rng (one call gives them all).
FREE_GROUPS = (("M7",), ("M8",), ("M11",), ("M15",), ("M19",), ("M20q", "M20y", "M20e"), ("M21",), ("M22", "M22cv"), ("M28", "M28c", "M28w"), ("M27h", "M27x", "M27t"))
GROUP_OF = {c: g for g in FREE_GROUPS for c in g}
assert random.Random._randbelow is random.Random._randbelow_with_getrandbits, "burn() replays _randbelow_with_getrandbits"


def burn(rng: random.Random, lengths) -> None:
    """Draw from rng what rng.shuffle draws for lists of these lengths, without a list (random.Random.shuffle)."""
    if native_sieve.active():
        native_sieve.burn(rng, lengths)
        return
    getrandbits = rng.getrandbits
    for length in lengths:
        for n in range(length, 1, -1):
            k = n.bit_length()
            while getrandbits(k) >= n:
                pass


class Lazy:
    """
    measures(pages, rng, only) one condition at a time, in any order: value(code) is the value measures() gives, and
    finish() leaves rng where measures() leaves it, so a scan can stop measuring a text at its first failing
    condition and the next text draws the same random numbers. A step of RNG_STEPS not measured is burned: its
    draws taken without the statistic (a shuffle's draws depend on the list's length only), its rng state at the
    start kept, so it can still be measured later from there. M1 is never burned: whether M2 draws depends on its
    value. The codes outside RNG_STEPS draw nothing (word_link has a generator of its own).
    """

    def __init__(self, pages: list[Page], rng: random.Random, only: set[str]) -> None:
        self.pages, self.rng, self.only = pages, rng, set(only)
        self.lines = [line for page in pages for line in page]
        self.words = [w for line in self.lines for w in line]
        self.steps = [s for s in RNG_STEPS if any(c in self.only for c, t in STEP_OF.items() if t == s) or (s == "M1" and "M2" in self.only)]
        self.at = 0
        self.starts: dict[str, tuple] = {}
        self.values: dict[str, float] = {}
        self.measured: set[str] = set()

    def value(self, code: str) -> float:
        if code not in self.values:
            step = STEP_OF.get(code)
            if step is None:
                self.free(GROUP_OF[code])
            else:
                self.step(step)
        return self.values[code]

    def step(self, step: str) -> None:
        i = self.steps.index(step)
        while self.at < i:
            self.skip()
        if self.at == i:
            self.at += 1
            self.measure(step, self.rng)
        else:
            rng = random.Random()
            rng.setstate(self.starts[step])
            self.measure(step, rng)

    def skip(self) -> None:
        step = self.steps[self.at]
        self.at += 1
        if step == "M1":
            self.measure(step, self.rng)
            return
        self.starts[step] = self.rng.getstate()
        burn(self.rng, self.draws(step))

    def finish(self) -> None:
        while self.at < len(self.steps):
            self.skip()

    def draws(self, step: str) -> list[int]:
        """The lengths of the lists the step shuffles, in its order (the functions measure() calls)."""
        lines, words = self.lines, self.words
        dealt = [len(line) for line in lines] * DEALS
        if step == "M2":
            return dealt if self.values["M1"] > 0.005 else []
        if step in ("M3a", "M3y", "M16"):
            return dealt
        if step == "M4":
            pairs = sum(len(page) - 1 for page in self.pages if page)
            return [pairs] * DEALS if pairs >= 50 else []
        if step == "M6":
            return [len(page) for page in self.pages] * (DEALS * 2)
        if step in ("M9e", "M9a"):
            return [len(lines)] * PAGE_DEALS
        if step == "M13":
            return [len(words)] * 3
        if step == "M14":
            return [len(words)] * DEALS
        raise ValueError(step)

    def measure(self, step: str, rng: random.Random) -> None:
        if step in self.measured:
            return
        self.measured.add(step)
        if native_sieve.lazy_step(self, step, rng):
            return
        lines, pages, words, out = self.lines, self.pages, self.words, self.values
        afam = lambda w: any(canon.A_FAMILY.fullmatch(s) for s in w)  # noqa: E731
        if step == "M1":
            out["M1"] = seam_above_null(lines, lambda w: w[0], rng)
        elif step == "M2":
            m1 = out["M1"]
            out["M2"] = seam_above_null(lines, lambda w: w[1] if len(w) > 1 else None, rng) / m1 if m1 > 0.005 else float("nan")
        elif step == "M3a":
            out["M3a"] = gallows_after(lines, lambda w: w[-1] == "l", rng)
        elif step == "M3y":
            out["M3y"] = gallows_after(lines, lambda w: w[-1] == "y", rng)
        elif step == "M4":
            out["M4"] = line_cross(pages, rng)
        elif step == "M6":
            out["M6"] = first_above(pages, rng)
        elif step == "M9e":
            out["M9e"] = page_r2(pages, lambda w: sum(s == "e" for s in w), rng)
        elif step == "M9a":
            out["M9a"] = page_r2(pages, lambda w: float(afam(w)), rng)
        elif step == "M13":
            out["M13"] = bigram_gain(words, rng)
        elif step == "M14":
            out["M14"], out["M14b"] = repeats(words, rng)
        elif step == "M16":
            out["M16"] = endings_alike(lines, rng)

    def free(self, group: tuple[str, ...]) -> None:
        if native_sieve.lazy_free(self, group):
            return
        want = [c for c in group if c in self.only]
        self.values.update(measures(self.pages, random.Random(0), set(want)))


def gallows_after(lines: list[list[Word]], before, rng: random.Random) -> float:
    def share(ls):
        hit = n = 0
        for line in ls:
            for a, b in zip(line, line[1:]):
                if before(a):
                    n += 1
                    hit += any(s in GALLOWS_SYMBOLS for s in b)
        return hit / n if n else float("nan")

    observed = share(lines)
    null = statistics.fmean(share(dealt_lines(lines, rng)) for _ in range(DEALS))
    return observed / null if null else float("nan")


def line_cross(pages: list[Page], rng: random.Random) -> float:
    pairs = [(a[-1][-1], b[0][0]) for page in pages for a, b in zip(page, page[1:])]
    if len(pairs) < 50:
        return float("nan")
    observed = mutual_information(Counter(pairs))
    left, right = [p[0] for p in pairs], [p[1] for p in pairs]
    null = []
    for _ in range(DEALS):
        rng.shuffle(right)
        null.append(mutual_information(Counter(zip(left, right))))
    return observed - statistics.fmean(null)


def first_above(pages: list[Page], rng: random.Random) -> float:
    def same(ps):
        return sum(a[0][0] == b[0][0] for page in ps for a, b in zip(page, page[1:]))

    observed = same(pages)
    null = []
    for _ in range(DEALS * 2):
        dealt = []
        for page in pages:
            page = list(page)
            rng.shuffle(page)
            dealt.append(page)
        null.append(same(dealt))
    mean = statistics.fmean(null)
    return observed / mean if mean else float("nan")


def place_drift(lines: list[list[Word]], has) -> float:
    first = [has(line[0]) for line in lines if len(line) >= 3]
    penultimate = [has(line[-2]) for line in lines if len(line) >= 3]
    return statistics.fmean(penultimate) - statistics.fmean(first)


def t_drift(lines: list[list[Word]]) -> float:
    early, late = [], []
    for line in lines:
        n = len(line)
        if n < 3:
            continue
        for i, w in enumerate(line):
            g = [s for s in w if s in GALLOWS_SYMBOLS and s not in ("p", "f", "[p]", "[f]")]
            if not g:
                continue
            t = float(any(s in ("t", "[t]") for s in g))
            if i < n / 3:
                early.append(t)
            elif i >= 2 * n / 3:
                late.append(t)
    return statistics.fmean(late) - statistics.fmean(early) if early and late else float("nan")


def page_r2(pages: list[Page], value, rng: random.Random) -> float:
    rows = [(p, statistics.fmean(value(w) for w in line)) for p, page in enumerate(pages) for line in page]

    def r2(rs):
        grand = statistics.fmean(v for _, v in rs)
        total = sum((v - grand) ** 2 for _, v in rs)
        groups: dict[int, list[float]] = {}
        for p, v in rs:
            groups.setdefault(p, []).append(v)
        between = sum(len(g) * (statistics.fmean(g) - grand) ** 2 for g in groups.values())
        return between / total if total else 0.0

    observed = r2(rows)
    keys = [p for p, _ in rows]
    vals = [v for _, v in rows]
    null = []
    for _ in range(PAGE_DEALS):
        rng.shuffle(vals)
        null.append(r2(list(zip(keys, vals))))
    return observed - statistics.fmean(null)


def clumping(words: list[Word]) -> float:
    top = [w for w, _ in Counter(words).most_common(TOP_WORDS)]
    blocks = [words[i : i + BLOCK] for i in range(0, len(words) - BLOCK + 1, BLOCK)]
    if len(blocks) < 5:
        return float("nan")
    ratios = []
    for w in top:
        counts = [b.count(w) for b in blocks]
        mean = statistics.fmean(counts)
        if mean > 0:
            ratios.append(statistics.pvariance(counts) / mean)
    return statistics.fmean(ratios)


def bigram_gain(words: list[Word], rng: random.Random) -> float:
    def gain(ws):
        pairs = Counter(zip(ws, ws[1:]))
        return mutual_information(pairs)

    shuffled = list(words)
    null = []
    for _ in range(3):
        rng.shuffle(shuffled)
        null.append(gain(shuffled))
    return gain(words) - statistics.fmean(null)


def repeats(words: list[Word], rng: random.Random) -> tuple[float, float]:
    def rates(ws):
        return sum(a == b for a, b in zip(ws, ws[1:])), sum(a == b for a, b in zip(ws, ws[2:]))

    xx, aba = rates(words)
    shuffled = list(words)
    nx = na = 0
    for _ in range(DEALS):
        rng.shuffle(shuffled)
        a, b = rates(shuffled)
        nx, na = nx + a, na + b
    return xx / (nx / DEALS) if nx else float("nan"), aba / (na / DEALS) if na else float("nan")


def periodic(words: list[Word], rng: random.Random) -> float:
    firsts = [w[0] for w in words]
    counts = Counter(firsts)
    n = len(firsts)
    chance = sum(c * c for c in counts.values()) / (n * n)
    return max(sum(a == b for a, b in zip(firsts, firsts[d:])) / (n - d) / chance for d in PERIODS)


def endings_alike(lines: list[list[Word]], rng: random.Random) -> float:
    def same(ls):
        return sum(a[-1] == b[-1] for line in ls for a, b in zip(line, line[1:]))

    null = statistics.fmean(same(dealt_lines(lines, rng)) for _ in range(DEALS))
    return same(lines) / null if null else float("nan")


def places(words: list[Word]) -> tuple[float, float, float]:
    q = [i == 0 for w in words for i, s in enumerate(w) if s == "q"]
    y = [i == len(w) - 1 for w in words for i, s in enumerate(w) if s == "y"]
    e = [0 < i < len(w) - 1 for w in words for i, s in enumerate(w) if s == "e"]
    return tuple(statistics.fmean(v) if v else float("nan") for v in (q, y, e))


def endings_cover(words: list[Word]) -> float:
    counts = Counter(w[-2:] for w in words)
    need = 0.9 * len(words)
    covered = 0
    for k, (_, c) in enumerate(counts.most_common(), 1):
        covered += c
        if covered >= need:
            return float(k)
    return float(len(counts))


def finite(x: float) -> bool:
    return x == x and not math.isinf(x)


def targets(values: dict) -> dict:
    out = {}
    for c in CONDITIONS:
        band = [values[s][h]["all"][c.code] for s in values for h in BAND_HANDS if finite(values[s][h]["all"][c.code])]
        halves = [abs(values[s][h]["even"][c.code] - values[s][h]["odd"][c.code]) for s in values for h in SPREAD_HANDS if finite(values[s][h]["even"][c.code]) and finite(values[s][h]["odd"][c.code])]
        if not band:
            continue
        median = statistics.median(band)
        tol = max(2 * max(halves, default=0.0), REL * abs(median), c.floor_tol)
        lo, hi = min(band) - tol, max(band) + tol
        out[c.code] = {"median": median, "min": min(band), "max": max(band), "half_spread": max(halves, default=0.0), "tol": tol, "lo": lo if c.direction in ("range", "min") else None, "hi": hi if c.direction in ("range", "max") else None, "hands23_bucket": values["bucket"]["23"]["all"][c.code]}
    return out


def report(values: dict, tgt: dict, extra: dict) -> None:
    print("\n  condition  | bucket h1  h2  h3  h23 | all stacks min..max (hands 1-3) | max |even-odd| | tol | sieve band   (floor, direction)")
    for c in CONDITIONS:
        if c.code not in tgt:
            print(f"  {c.code:6} no value")
            continue
        t = tgt[c.code]
        b = values["bucket"]
        lo = "-inf" if t["lo"] is None else f"{t['lo']:.3f}"
        hi = "+inf" if t["hi"] is None else f"{t['hi']:.3f}"
        print(f"  {c.code:6} | {b['1']['all'][c.code]:7.3f} {b['2']['all'][c.code]:7.3f} {b['3']['all'][c.code]:7.3f} {b['23']['all'][c.code]:7.3f} | {t['min']:7.3f}..{t['max']:7.3f} | {t['half_spread']:6.3f} | {t['tol']:6.3f} | [{lo}, {hi}]  (floor {BY_CODE[c.code].floor}, {BY_CODE[c.code].direction})  {BY_CODE[c.code].name}")
    print(f"  M5 (target only): first word of a line with a removable letter, hands 1-3: {extra['M5_written_first_word_with_letter']:.3f}")
    print("\n  per stack, hands 2+3 (all / even / odd):")
    for c in CONDITIONS:
        row = "  ".join(f"{s[:5]} {values[s]['23']['all'][c.code]:.3f}/{values[s]['23']['even'][c.code]:.3f}/{values[s]['23']['odd'][c.code]:.3f}" for s in values)
        print(f"  {c.code:6} {row}")


if __name__ == "__main__":
    main()
