"""
Do the extra glyphs in front of lines carry information about the words of the line beyond the first word?

Question  FAKTA A23: the extra glyph in front of a line (508 in 174 paragraphs, hands 1 2 3) goes with the first
          glyph of the word behind it, 0.447 bit against 0.039 shuffled. An ordinary seam explains that. If the
          glyph is the setting of the wheel for the line, it must tell something about the words of the whole
          line; if it is a word of the text (or the seam), the information ends with the first word (words do not
          follow each other, F1).
Measure   I(glyph; X) in bits with the Miller-Madow correction, X a feature of a word of the line from the
          second word on, pairs (glyph of the line, feature of word k) pooled over the words. "Given the first
          word" is carried by null (3), which keeps what the glyph says about the first word: the measure
          I(glyph; X | C) itself, with C the class of the first word, sits 9 sd BELOW null (1) on the manuscript
          and loses a planted setting of strength 0.20 (test run: a permutation cuts glyph <-> C and that changes
          the bias of the sparse cells, 43 classes x 5 glyphs), so it is printed once and not used. Features,
          fixed before the run:
            first   the first unit of word 2 (only k = 2)
            front   the front frame of words 2..n (units before the core)
            back    the back frame of words 2..n (units after the core)
            core    the core of words 2..n: the first high unit (k t p f; bench marked) and the number of e in it
          The core is lamac_ramstav.core_span as page_colour_core_echo cuts it (from the first to the last high
          unit with the runs of e beside it; a word without a high unit has its first run of e as the core, a
          word without either is all front frame). A unit is the set of its readings with letters sorted
          (ch = ee, sh = dee|eer|ees, cth = eet), so every reading of a unit is one value. Categories of X and of
          the two halves of C met fewer than RARE times in the set are one value "other". S = the sum of the
          four, and S3 = front + back + core over words 3..n only (beyond the seam of the first word).
          C = the first unit and the last unit of the first word with the glyph taken off.
Nulls     The glyphs permuted among the lines and the features left where they are, NULL_DRAWS times each:
          (1) among the lines of the same page (the main null: keeps page and hand, cuts glyph <-> line),
          (2) among the lines of the same hand across pages,
          (3) among the lines of the same hand with the same class C (keeps what the glyph says about the first
          word: the excess over it is what the glyph says beyond the first word),
          (4) among the lines of the same page with the same last unit of the first word (holds the seam and the
          colour of the page at once; added after the review of 26 Oct 2026, own random generator).
          Verdict per set: p = (1 + nulls >= real) / (1 + draws).
Control   A planted setting in the real text: every glyph value has a target front frame (or a target core),
          drawn from the eight commonest; in a marked line every word from the second on is, with probability
          STRENGTH, replaced by a word of the same set whose front frame (core) is the target; the glyph that
          drives it is a random one in PLANT_NOISE of the lines. Measured with the same code against nulls (1)
          and (3).
Merged    Nothing beyond the canon (alphabet of the wheel, alternatives per unit as one value). r and s apart;
          the book is also given with canon_alphabet rs_hook (bare r and s one value).
Sets      book: the occurrences of A23 exactly (marks_order.marked_paragraphs: the extra glyph in front of the
          lines after the first of paragraphs of hands 1 2 3 with two marked lines or more), and all "L" marks of
          every hand; per hand 1, 2, 3. The glyph and the words of the line come from box.sources under the
          battery's transcription and alphabet (Word.sign: corpus's letters layer on ZL, the same locus on his
          pages; the words his reading where he read the page, ZL elsewhere), the glyph taken off the first word.
          f66r: the signs of the column and their lines as his reading from paper pairs them (box.sources.f66r
          paper_rows and lines("paper")), descriptive. f49v: the signs of the column (loci f49v.1, .3 ...) with
          the line under each (his reading of the scan, box.sources.page), descriptive.

Labels    Second part (RemoteFox, 26 Oct 2026: "maybe the first letter is not a setting but an artefact of how
          one copies from the wheel; ask what would make ok- every time"). Thesis: copying starts on the start
          line (308 deg), where place 0 of the row of seventeen is o, and o l r k t stand on places 0 1 3 6 10
          (row_shift_geometry). Prediction: after o a label prefers places 1 to 3 and 6, 10 (l d r k t) more than
          text does and more than line beginnings do; places 4, 5 (v x) are not written. Labels = loci of kind L
          with one word of two units or more that begins with o (box.sources). Their second unit against (a) the
          second unit of words inside lines (not first, not last) that begin with o and (b) the first unit of the
          first word of lines, both in the hands of the labels mixed by their shares. Statistic: the share of
          second units on l d r k t (a bench unit counts as a bench, not as its letter) and of v x. Null: every
          label replaced by a word in o of the same number of units from the same page (any kind of locus,
          labels included; where none, the same page any length, then the same hand), LABEL_DRAWS times;
          p = share of draws at least as high (l d r k t) / as low (v x). By hand.

Draws     one random stream per set (box.control.streams).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/f66r/column_char_line_info.py [--transcription zl] [--alphabet rs_hook] > column_char_line_info_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import numpy as np
from collections import Counter
from dataclasses import dataclass
from box.language import reading_units

from box import result
from box import sources
from box.sources import f66r
from box.control import streams
from box.sources.alphabet import Alphabet

COST = "heavy"
SEED = 23
A23_HANDS = "123"
A23_COUNT = 508
RARE = 5
NULL_DRAWS = 1000
PLANT_DRAWS = 1000
SMALL_DRAWS = 2000
STRENGTHS = (0.05, 0.10, 0.20)
SMALL_STRENGTHS = (0.20, 0.50)
PLANT_NOISE = 0.3
TARGETS = 8
FEATURES = ("first", "front", "back", "core")
BANDS = ("2", "3", "4+")
HIGH = set("kptf")

Units = tuple[tuple[tuple[str, ...], ...], ...]


@dataclass(frozen=True, slots=True)
class Line:
    glyph: str
    page: str
    hand: str
    first: Units
    rest: tuple[Units, ...]


@dataclass(frozen=True, slots=True)
class Coded:
    """The pairs of a set as integer arrays: one row per (line, word k >= 2)."""

    glyph: np.ndarray
    line: np.ndarray
    place: np.ndarray
    cond: np.ndarray
    n_cond: int
    n_glyph: int
    features: dict[str, tuple[np.ndarray, np.ndarray, int]]


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; S and S3 of the A23 set against nulls (1), (3) and (4), the plants, the labels."""
    found = analyse(setting)
    a23, seam, plants, labels = found["a23"], found["seam"], found["plants"], found["labels"]
    passed = all(plants.values())
    page, hand_c = a23["page"], a23["hand x C"]
    nulls = (page, hand_c, seam)
    along = all(row["S3"]["p"] < 0.01 for row in nulls)
    verdict = result.HOLDS if along else result.NO if seam["S"]["p"] > 0.05 else result.WEAK
    numbers = []
    for null, row in (("page", page), ("hand x C", hand_c), ("page x last", seam)):
        for stat in ("S", "S3"):
            numbers.append(result.Number(f"{stat} excess {null}", row[stat]["excess"], "bitu", f"{stat} nad nulou {null}, sada A23"))
            numbers.append(result.Number(f"{stat} z {null}", row[stat]["z"], "", f"z {stat} nad nulou {null}"))
    numbers += [result.Number(f"labels {key}", value, "", f"popisky v o, {label}") for key, label, value in labels]
    said = lambda row: f"S +{result.czech(row['S']['excess'])} bitu (z {result.czech(row['S']['z'])}), S3 z {result.czech(row['S3']['z'])}"  # noqa: E731
    word = {result.HOLDS: "znak nese slova řádku i od 3. slova", result.NO: "znak o dalších slovech řádku za švem nic neřekne", result.WEAK: "nadbytek nese 2. slovo (šev), od 3. slova ne"}[verdict]
    return result.Result(
        name="column_char_line_info",
        title="Znak před řádkem a slova řádku",
        question="Nese znak navíc před řádkem (A23) informaci o slovech řádku za prvním slovem (za švem)?",
        sentence=f"Sada A23 ({found['lines']} řádků): proti nule stránky {said(page)}; proti nule ruka × třída prvního slova {said(hand_c)}; proti nule stránka × poslední jednotka prvního slova {said(seam)}: {word}.",
        numbers=tuple(numbers),
        null="znaky permutované mezi řádky téže stránky (1), téže ruky se stejnou třídou prvního slova (3), téže stránky se stejnou poslední jednotkou prvního slova (4); 1000 losů",
        check=result.Check(passed, "zasazené nastavení síly 0,10 (přední rám / jádro) musí dát S s p < 0,01 proti nulám (1) a (3): " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in plants.items()) + ".", bounds=found["bounds"]),
        verdict=verdict if passed else result.CHECK_FAILED,
        facts=("I210", "A23"),
        reads="znak před řádkem a slova řádku z box.sources (Word.sign), jednotky hlavní podoby; f66r a f49v popisně; popisky v o",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    return parser.parse_args()


def analyse(setting: sources.Sources) -> dict:
    """The whole run as the printout shows it; returns the A23 set's rows, null (4), the plants' checks and the labels."""
    alphabet, hooked = setting.alphabet, setting.hooked().alphabet
    text = setting.pages()
    banner = sources.banner(text)
    print(banner)
    print("glyphs in front of lines: box.sources Word.sign (corpus's letters layer 'L:' on ZL, the same locus on his pages), as marks_order.py loads them for A23")
    print_prediction()

    a23 = book_lines(text, A23_HANDS, True, alphabet)
    if len(a23) != A23_COUNT:
        raise ValueError(f"A23 has {A23_COUNT} occurrences, loaded {len(a23)}")

    started = time.time()
    print("\n== Book ==")
    print(header())
    rows = report("A23 set, hands 1 2 3", a23, ("page", "hand", "hand x C"), streams.rng(SEED, "A23"))
    report("all L: marks, every hand", book_lines(text, "", False, alphabet), ("page", "hand", "hand x C"), streams.rng(SEED, "all marks"))
    for hand in "123":
        report(f"A23 set, hand {hand}", [line for line in a23 if line.hand == hand], ("page", "hand x C"), streams.rng(SEED, "A23", hand))
    report("A23 set, rs_hook", book_lines(text, A23_HANDS, True, hooked), ("page", "hand x C"), streams.rng(SEED, "A23 rs_hook"))
    report("A23 set, I(glyph; X | C) (not used)", a23, ("page",), streams.rng(SEED, "A23 conditional"), conditional=True)
    bands("A23 set, by the place of the word", a23, streams.rng(SEED, "bands"))

    seam = seam_page_null(a23)

    print("\n== Control: planted setting in the A23 set ==")
    print(header())
    plants, bounds = {}, []
    for kind in ("front", "core"):
        for strength in STRENGTHS:
            rng = streams.rng(SEED, "plant", kind, strength)
            found = report(f"plant {kind}, strength {strength:.2f}", planted(a23, kind, strength, rng), ("page", "hand x C"), rng, PLANT_DRAWS)
            if strength == 0.10:
                plants[f"plant {kind}"] = found["page"]["S"]["p"] < 0.01 and found["hand x C"]["S"]["p"] < 0.01
                bounds += [result.bound(f"plant {kind} {null}", found[null]["S"]["p"], "< 0.01", label=f"p zasazeného nastavení {kind} proti nule {null}", sigma=result.share_sigma(found[null]["S"]["p"], PLANT_DRAWS)) for null in ("page", "hand x C")]

    print("\n== f66r: the column signs of his paper reading and their lines (descriptive) ==")
    paper = f66r_lines()
    print(sources.banner(f66r.paper_text()[1]))
    print(f"{len(paper)} lines with a sign and text; signs: " + " ".join(f"{g} {n}" for g, n in Counter(line.glyph for line in paper).most_common()))
    small_page("f66r", paper, streams.rng(SEED, "f66r"))

    print("\n== f49v: the column signs and the line under each (his reading, descriptive) ==")
    page = setting.page("f49v", kind="LP")
    print(sources.banner(page))
    column = f49v_lines(page)
    print(f"{len(column)} lines with a sign; signs: " + " ".join(f"{g} {n}" for g, n in Counter(line.glyph for line in column).most_common()))
    small_page("f49v", column, streams.rng(SEED, "f49v"))

    labels = labels_section(setting, text, streams.rng(SEED, "labels"))
    print(f"\ntime {time.time() - started:.0f} s")
    return {"a23": rows, "seam": seam, "plants": plants, "bounds": tuple(bounds), "labels": labels, "lines": len(a23), "banner": banner}


def print_prediction() -> None:
    print("\nPrediction, written before the measurement:")
    print("  Fable: glyph = setting of the wheel for the line -> S above null (1) and (3), and S3 (words 3..n) above too;")
    print("         glyph = word of the text / seam -> S and S3 ~ null.")
    print("  author (Claude): ~ null beyond the first word. A23 ties the glyph to the word behind it, the five glyphs")
    print("         (y d t s p) are common word beginnings, and F1 has no tie between words of a line.")
    print("  Rule: 'carries' = S p < 0.01 against null (1) page and (3) hand x C; 'holds along the line' = also S3")
    print("        p < 0.01 against both; 'no' = S p > 0.05 against (1) with the control passed; else 'weak'.")
    print("  Control passes when both plants at strength 0.10 give S p < 0.01 against null (1) and (3).")
    print("  Measure: I(glyph; X) against the nulls; 'given the first word' = null (3) (see the docstring).")


def book_lines(text: sources.Text, hands: str, a23: bool, alphabet: Alphabet) -> list[Line]:
    """
    The marked lines with their words. a23: only the lines marks_order.marked_paragraphs keeps (lines after the
    first of a paragraph, paragraphs with two marked lines or more); otherwise every 'L' mark.
    """
    out = []
    for words in marked_lines(text, hands, a23):
        glyph = words[0].sign
        first = taken_off(words[0], glyph, alphabet)
        rest = tuple(alphabet.units(w.written) for w in words[1:])
        out.append(Line(key_of(alphabet.units(glyph)[0]) if alphabet.rs_hook else glyph, words[0].page, words[0].hand, first, rest))
    return out


def marked_lines(text: sources.Text, hands: str, a23: bool) -> list[list[sources.Word]]:
    """The lines with a glyph in front (box.sources Word.sign), as marks_order.marked_paragraphs groups them."""
    if not a23:
        return [line for line in text.lines() if line[0].sign_kind == "L" and (not hands or line[0].hand in hands)]

    out = []
    for page in text:
        for paragraph in page.paragraphs:
            marked = [line for line in paragraph[1:] if line[0].sign and line[0].hand in hands]
            if len(marked) >= 2:
                out += marked
    return out


def taken_off(word, glyph: str, alphabet: Alphabet) -> Units:
    """The first word without the glyph in front (his spelling may not start with it: then the word as it is)."""
    spelling = next((v for v in word.variants if v.startswith(glyph) and len(v) > len(glyph)), None)
    return alphabet.units(spelling[len(glyph) :] if spelling else word.written)


def f66r_lines() -> list[Line]:
    rows = [row for row in f66r.paper_rows() if row.text]
    lines = f66r.lines("paper")
    if len(rows) != len(lines):
        raise ValueError(f"f66r: {len(rows)} rows with text, {len(lines)} lines")
    return [Line(row.sign, "f66r", "5", line[0].units, tuple(w.units for w in line[1:])) for row, line in zip(rows, lines)]


def f49v_lines(page: sources.Text) -> list[Line]:
    by_locus = {line[0].line: line for line in page.lines() if line}
    out = []
    for number, line in sorted(by_locus.items()):
        below = by_locus.get(number + 1)
        if line[0].kind != "L" or below is None or below[0].kind != "P":
            continue
        out.append(Line(line[0].written, "f49v", below[0].hand, below[0].units, tuple(w.units for w in below[1:])))
    return out


def key_of(readings: tuple[tuple[str, ...], ...]) -> str:
    return "|".join(sorted({"".join(sorted(r)) for r in readings}))


def is_high(readings: tuple[tuple[str, ...], ...]) -> bool:
    return bool(HIGH & set(readings[0]))


def is_e(readings: tuple[tuple[str, ...], ...]) -> bool:
    return len(readings) == 1 and set(readings[0]) == {"e"}


def split(word: Units) -> tuple[Units, Units, Units]:
    kinds = ["high" if is_high(u) else "e" if is_e(u) else "other" for u in word]
    span = reading_units.core_span(kinds, "he", False, "erun")
    if span is None:
        return word, (), ()
    lo, hi = span
    return word[:lo], word[lo:hi], word[hi:]


def features_of(word: Units) -> dict[str, str]:
    front, core, back = split(word)
    high = next((u for u in core if is_high(u)), None)
    gallows = "-" if high is None else "".join(sorted(HIGH & set(high[0]))) + ("b" if len(high[0]) > 1 else "")
    e_count = sum(r[0].count("e") for r in core)
    return {
        "front": " ".join(key_of(u) for u in front) or "0",
        "back": " ".join(key_of(u) for u in back) or "0",
        "core": "none" if not core else f"{gallows}{min(e_count, 4)}",
    }


def coded(lines: list[Line]) -> Coded:
    glyphs = sorted({line.glyph for line in lines})
    firsts = lumped([key_of(line.first[0]) if line.first else "0" for line in lines])
    lasts = lumped([key_of(line.first[-1]) if line.first else "0" for line in lines])
    conds = [f"{a}/{b}" for a, b in zip(firsts, lasts)]
    cond_index = {c: k for k, c in enumerate(sorted(set(conds)))}

    rows_line, rows_place, values = [], [], {name: [] for name in FEATURES}
    for k, line in enumerate(lines):
        for place, word in enumerate(line.rest, start=2):
            rows_line.append(k)
            rows_place.append(place)
            shown = features_of(word)
            values["first"].append(key_of(word[0]) if place == 2 else None)
            for name in ("front", "back", "core"):
                values[name].append(shown[name])
    line_index = np.array(rows_line, dtype=np.int64)
    place = np.array(rows_place, dtype=np.int64)
    features = {}
    for name, column in values.items():
        keep = np.array([v is not None for v in column], dtype=bool)
        kept = lumped([v for v in column if v is not None])
        index = {v: k for k, v in enumerate(sorted(set(kept)))}
        features[name] = (np.flatnonzero(keep), np.array([index[v] for v in kept], dtype=np.int64), len(index))
    glyph_line = np.array([glyphs.index(line.glyph) for line in lines], dtype=np.int64)
    cond_line = np.array([cond_index[c] for c in conds], dtype=np.int64)
    return Coded(glyph_line, line_index, place, cond_line, len(cond_index), len(glyphs), features)


def lumped(values: list[str]) -> list[str]:
    seen = Counter(values)
    return [v if seen[v] >= RARE else "other" for v in values]


def cmi(m: np.ndarray, x: np.ndarray, c: np.ndarray, n_m: int, n_x: int, n_c: int) -> float:
    """I(M; X | C) in bits, plug-in minus the Miller-Madow bias of its four entropies."""
    n = len(m)
    if n == 0:
        return 0.0
    cmx = np.bincount((c * n_m + m) * n_x + x, minlength=n_c * n_m * n_x).reshape(n_c, n_m, n_x)
    cm = cmx.sum(axis=2)
    cx = cmx.sum(axis=1)
    cc = cm.sum(axis=1)
    nz = cmx > 0
    ci, mi, xi = np.nonzero(nz)
    counts = cmx[nz].astype(float)
    plug = float(np.sum(counts * np.log(counts * cc[ci] / (cm[ci, mi] * cx[ci, xi])))) / n
    bias = ((cm > 0).sum() - 1 + (cx > 0).sum() - 1 - (nz.sum() - 1) - ((cc > 0).sum() - 1)) / (2 * n)
    return (plug - bias) / np.log(2)


def measures(data: Coded, glyph_line: np.ndarray, conditional: bool = False) -> dict[str, float]:
    """Every feature pooled, by band of the place of the word, S and S3."""
    place = data.place
    cond_rows = data.cond[data.line] if conditional else np.zeros(len(data.line), dtype=np.int64)
    n_c = data.n_cond if conditional else 1
    out = {}
    for name in FEATURES:
        rows, x, n_x = data.features[name]
        lines = data.line[rows]
        out[name] = cmi(glyph_line[lines], x, cond_rows[rows], data.n_glyph, n_x, n_c)
        if name == "first":
            continue

        for band in BANDS:
            sel = place[rows] == int(band) if band != "4+" else place[rows] >= 4
            out[f"{name}@{band}"] = cmi(glyph_line[lines[sel]], x[sel], cond_rows[rows][sel], data.n_glyph, n_x, n_c)
        sel = place[rows] >= 3
        out[f"{name}@3+"] = cmi(glyph_line[lines[sel]], x[sel], cond_rows[rows][sel], data.n_glyph, n_x, n_c)
    out["S"] = sum(out[name] for name in FEATURES)
    out["S3"] = sum(out[f"{name}@3+"] for name in ("front", "back", "core"))
    return out


def strata(lines: list[Line], data: Coded, null: str) -> np.ndarray:
    keys = {
        "page": [line.page for line in lines],
        "hand": [line.hand for line in lines],
        "hand x C": [f"{line.hand}/{c}" for line, c in zip(lines, data.cond)],
        "page x last": [f"{line.page}/{last}" for line, last in zip(lines, last_units(lines))],
    }[null]
    index = {k: n for n, k in enumerate(sorted(set(keys)))}
    return np.array([index[k] for k in keys], dtype=np.int64)


def last_units(lines: list[Line]) -> list[str]:
    """The last unit of the first word of every line, the rare ones (< RARE) one value."""
    return lumped([key_of(line.first[-1]) if line.first else "0" for line in lines])


def null_draws(data: Coded, groups: np.ndarray, draws: int, rng: random.Random, conditional: bool = False) -> list[dict[str, float]]:
    gen = np.random.default_rng(rng.randrange(2**32))
    base = np.argsort(groups, kind="stable")
    out = []
    for _ in range(draws):
        shuffled = np.lexsort((gen.random(len(groups)), groups))
        glyph = np.empty_like(data.glyph)
        glyph[base] = data.glyph[shuffled]
        out.append(measures(data, glyph, conditional))
    return out


def told(real: float, nulls: list[float]) -> str:
    mean, spread = float(np.mean(nulls)), float(np.std(nulls)) or 1e-12
    p = (1 + sum(v >= real for v in nulls)) / (1 + len(nulls))
    return f"{mean:>8.4f} ±{spread:.4f} {real - mean:>+8.4f} {(real - mean) / spread:>+6.1f} {p:>7.4f}"


def header() -> str:
    return f"  {'set':<36}{'lines':>6}{'pairs':>7} {'stat':<5}{'real':>8}  {'null':<10}{'mean':>8} {'sd':<7}{'excess':>9}{'z':>7}{'p':>8}   per feature (real bits: first front back core)"


def report(label: str, lines: list[Line], nulls: tuple[str, ...], rng: random.Random, draws: int = NULL_DRAWS, conditional: bool = False) -> dict[str, dict[str, dict[str, float]]]:
    """Prints S and S3 against every null; returns them per null and statistic (real, excess, z, p)."""
    data = coded(lines)
    real = measures(data, data.glyph, conditional)
    per = " ".join(f"{real[name]:.4f}" for name in FEATURES)
    out: dict[str, dict[str, dict[str, float]]] = {}
    for k, null in enumerate(nulls):
        drawn = null_draws(data, strata(lines, data, null), draws, rng, conditional)
        out[null] = {}
        for stat in ("S", "S3"):
            lead = f"  {label:<36}{len(lines):>6}{len(data.line):>7}" if k == 0 and stat == "S" else " " * 51
            tail = f"   {per}" if k == 0 and stat == "S" else ""
            print(f"{lead} {stat:<5}{real[stat]:>8.4f}  {null:<10}" + told(real[stat], [d[stat] for d in drawn]) + tail)
            out[null][stat] = summary(real[stat], [d[stat] for d in drawn])
    return out


def summary(real: float, nulls: list[float]) -> dict[str, float]:
    mean, spread = float(np.mean(nulls)), float(np.std(nulls)) or 1e-12
    return {"real": real, "excess": real - mean, "z": (real - mean) / spread, "p": (1 + sum(v >= real for v in nulls)) / (1 + len(nulls))}


def bands(label: str, lines: list[Line], rng: random.Random, nulls: tuple[str, ...] = ("page", "hand x C")) -> None:
    data = coded(lines)
    real = measures(data, data.glyph)
    drawn = {null: null_draws(data, strata(lines, data, null), NULL_DRAWS, rng) for null in nulls}
    print(f"\n  {label}: excess over null " + " / ".join(nulls) + " in bits, z in brackets")
    print(f"    {'feature':<8}" + "".join(f"{'k=' + band:>32}" for band in BANDS + ("3+",)))
    for name in ("front", "back", "core"):
        cells = []
        for band in BANDS + ("3+",):
            stat = f"{name}@{band}"
            parts = []
            for null in nulls:
                values = [d[stat] for d in drawn[null]]
                mean, spread = float(np.mean(values)), float(np.std(values)) or 1e-12
                parts.append(f"{real[stat] - mean:+.4f} ({(real[stat] - mean) / spread:+.1f})")
            cells.append(" / ".join(parts))
        print(f"    {name:<8}" + "".join(f"{c:>32}" for c in cells))
    parts = []
    for null in nulls:
        values = [d["first"] for d in drawn[null]]
        mean, spread = float(np.mean(values)), float(np.std(values)) or 1e-12
        parts.append(f"{real['first'] - mean:+.4f} ({(real['first'] - mean) / spread:+.1f})")
    print(f"    {'first':<8}" + f"{' / '.join(parts):>32}" + "   (first unit of word 2, k=2 only)")


def seam_page_null(a23: list[Line]) -> dict[str, dict[str, float]]:
    """
    Null (4), asked by the review of 26 Oct: glyphs permuted among the lines of the same page with the same last
    unit of the first word. It holds the seam (end of the first word -> start of the second) and the colour of the
    page at once, which null (1) and null (3) each hold only half of. Its own random generator, so that the
    numbers of the other sections stay as they were.
    """
    rng = streams.rng(SEED, "page x last")
    lasts = last_units(a23)
    groups = Counter(f"{line.page}/{last}" for line, last in zip(a23, lasts))
    glyphs: dict[str, set[str]] = {}
    for line, last in zip(a23, lasts):
        glyphs.setdefault(f"{line.page}/{last}", set()).add(line.glyph)
    moving = sum(n for key, n in groups.items() if n >= 2 and len(glyphs[key]) >= 2)
    print("\n== Book: null (4) page x last unit of the first word (holds the seam and the page) ==")
    print("  last unit of the first word: " + " ".join(f"{u} {n}" for u, n in Counter(lasts).most_common()))
    print(f"  {len(groups)} cells (page x last unit); lines in cells of two lines or more with two glyphs or more (the lines the null can move): {moving} of {len(a23)}")
    print(header())
    found = report("A23 set, hands 1 2 3", a23, ("page x last",), rng)
    bands("A23 set, by the place of the word", a23, rng, ("page x last",))
    print("\n  control against null (4):")
    for kind in ("front", "core"):
        for strength in STRENGTHS:
            report(f"plant {kind}, strength {strength:.2f}", planted(a23, kind, strength, rng), ("page x last",), rng, PLANT_DRAWS)
    return found["page x last"]


def planted(lines: list[Line], kind: str, strength: float, rng: random.Random) -> list[Line]:
    """A setting planted into the real lines: the glyph pulls words 2..n to its target front frame or core."""
    pool: dict[str, list[Units]] = {}
    for line in lines:
        for word in line.rest:
            pool.setdefault(features_of(word)[kind], []).append(word)
    common = [v for v, _ in sorted(pool.items(), key=lambda item: -len(item[1]))[:TARGETS]]
    glyphs = sorted({line.glyph for line in lines})
    target = {g: rng.choice(common) for g in glyphs}
    out = []
    for line in lines:
        drive = rng.choice(glyphs) if rng.random() < PLANT_NOISE else line.glyph
        rest = tuple(rng.choice(pool[target[drive]]) if rng.random() < strength else word for word in line.rest)
        out.append(Line(line.glyph, line.page, line.hand, line.first, rest))
    return out


def small_page(name: str, lines: list[Line], rng: random.Random) -> None:
    print(f"  {'set':<36}{'lines':>6}{'pairs':>7} {'stat':<5}{'real':>8}  {'null':<10}{'mean':>8} {'sd':<7}{'excess':>9}{'z':>7}{'p':>8}")
    data = coded(lines)
    real = measures(data, data.glyph)
    drawn = null_draws(data, np.zeros(len(lines), dtype=np.int64), SMALL_DRAWS, rng)
    for stat in ("S", "S3"):
        lead = f"  {f'{name}, I(sign; X)':<36}{len(lines):>6}{len(data.line):>7}" if stat == "S" else " " * 51
        print(f"{lead} {stat:<5}{real[stat]:>8.4f}  {'page':<10}" + told(real[stat], [d[stat] for d in drawn]))
    for kind in ("front", "core"):
        for strength in SMALL_STRENGTHS:
            plant = planted(lines, kind, strength, rng)
            data = coded(plant)
            real = measures(data, data.glyph)
            drawn = null_draws(data, np.zeros(len(plant), dtype=np.int64), SMALL_DRAWS, rng)
            print(f"  {f'{name} plant {kind} {strength:.2f}':<36}{len(plant):>6}{len(data.line):>7} {'S':<5}{real['S']:>8.4f}  {'page':<10}" + told(real["S"], [d["S"] for d in drawn]))


PREFERRED = ("l", "d", "r", "k", "t")
UNWRITTEN = ("v", "x")
LABEL_DRAWS = 2000
SHOWN = 8


def labels_section(setting: sources.Sources, text, rng: random.Random) -> list[tuple[str, str, float]]:
    """Prints the labels in o against the null and the references; returns the shares of all hands (key, label, value)."""
    labels_text = setting.pages(kind="L")
    loci = labels_text.lines()
    labels = [line[0] for line in loci if len(line) == 1 and len(line[0].units) >= 2]
    in_o = [w for w in labels if key_of(w.units[0]) == "o"]
    print("\n== Labels: what follows o in a label (copying from the start line of the wheel?) ==")
    print(sources.banner(labels_text))
    print(f"label loci {len(loci)}, of one word {sum(1 for line in loci if len(line) == 1)}, of one word with two units or more {len(labels)}, of those beginning with o {len(in_o)}")
    print("hands of the labels in o: " + " ".join(f"{h} {n}" for h, n in Counter(w.hand for w in in_o).most_common()))
    print("Prediction, written before the measurement:")
    print("  controller (thesis 'copying starts on the start line'): share of l d r k t after o in labels above text")
    print("         inside lines and above line beginnings, and above the null; v x never.")
    print("  author (Claude): labels in o look like the o-words of the text of their pages (ot ok ol or); no excess")
    print("         over the null; v x ~0 everywhere because v x are rare in the whole text.")
    print("  Rule: 'holds' = share of l d r k t above the null with p < 0.01 (all hands) and above both references.")

    every = setting.pages(kind="PLCR")
    out: list[tuple[str, str, float]] = []
    pool = o_pool(every)
    mid, starts = reference_tables(text)
    gen = random.Random(rng.randrange(2**32))
    for hands in ("all", *sorted({w.hand for w in in_o})):
        chosen = [w for w in in_o if hands == "all" or w.hand == hands]
        if len(chosen) < 10:
            continue

        shares = Counter(w.hand for w in chosen)
        second = Counter(key_of(w.units[1]) for w in chosen)
        refs = {"(a) inside lines, after o": mixed(mid, shares, "o"), "(b) first unit of lines": mixed_whole(starts, shares)}
        print(f"\n  hand {hands}: {len(chosen)} labels in o")
        print(f"    labels, second unit:          {top(second)}")
        for name, row in refs.items():
            print(f"    {name:<30}{top(row)}")
        real_pref, real_unw = share(second, PREFERRED), share(second, UNWRITTEN)
        drawn, fallback = label_null(chosen, pool, LABEL_DRAWS, gen)
        pref = np.array([share(d, PREFERRED) for d in drawn])
        unw = np.array([share(d, UNWRITTEN) for d in drawn])
        print(f"    share l d r k t: labels {real_pref:.3f}; " + "; ".join(f"{name.split(')')[0]}) {share(row, PREFERRED):.3f}" for name, row in refs.items()) + f"; null mean {pref.mean():.3f} sd {pref.std():.3f}, p {(1 + np.sum(pref >= real_pref)) / (1 + LABEL_DRAWS):.4f}")
        print(f"    share v x:       labels {real_unw:.3f}; " + "; ".join(f"{name.split(')')[0]}) {share(row, UNWRITTEN):.3f}" for name, row in refs.items()) + f"; null mean {unw.mean():.3f}, p(low) {(1 + np.sum(unw <= real_unw)) / (1 + LABEL_DRAWS):.4f}")
        per = "  ".join(f"{u} {second[u] / len(chosen):.3f}/{np.mean([d[u] for d in drawn]) / len(chosen):.3f}" for u in PREFERRED)
        print(f"    per unit, labels/null: {per}; null fallbacks {fallback}")
        if hands == "all":
            out += [("ldrkt", "podíl l d r k t za o", real_pref), ("ldrkt null", "podíl l d r k t v nule", float(pref.mean())), ("ldrkt p", "p podílu l d r k t", float((1 + np.sum(pref >= real_pref)) / (1 + LABEL_DRAWS)))]
    return out


def o_pool(every) -> dict[tuple[str, int], list[str]]:
    """The second units of words in o by (page, number of units), by page (length -1) and by hand ("hand:" + h, -1)."""
    pool: dict[tuple[str, int], list[str]] = {}
    for word in every.words():
        if len(word.units) < 2 or key_of(word.units[0]) != "o":
            continue
        second = key_of(word.units[1])
        for key in ((word.page, len(word.units)), (word.page, -1), ("hand:" + word.hand, -1)):
            pool.setdefault(key, []).append(second)
    return pool


def label_null(labels: list, pool: dict, draws: int, gen: random.Random) -> tuple[list[Counter], Counter]:
    choices, fallback = [], Counter()
    for word in labels:
        for level, key in (("page+length", (word.page, len(word.units))), ("page", (word.page, -1)), ("hand", ("hand:" + word.hand, -1))):
            options = list(pool.get(key, []))
            options.remove(key_of(word.units[1])) if key_of(word.units[1]) in options else None
            if options:
                choices.append(options)
                fallback[level] += 1
                break
    return [Counter(gen.choice(options) for options in choices) for _ in range(draws)], fallback


def reference_tables(text) -> tuple[dict, dict]:
    """Per hand: the second unit of words inside lines by first unit; the first unit of the first word of lines."""
    mid: dict[str, dict[str, Counter]] = {}
    starts: dict[str, Counter] = {}
    for line in text.lines():
        starts.setdefault(line[0].hand, Counter())[key_of(line[0].units[0])] += 1
        for word in line[1:-1]:
            if len(word.units) >= 2:
                mid.setdefault(word.hand, {}).setdefault(key_of(word.units[0]), Counter())[key_of(word.units[1])] += 1
    return mid, starts


def mixed(table: dict[str, dict[str, Counter]], hands: Counter, g: str) -> Counter:
    """The row g of a table by hand, mixed over the hands by their shares (the whole book where a hand lacks it)."""
    return mixed_whole({hand: rows.get(g, Counter()) for hand, rows in table.items()}, hands)


def mixed_whole(table: dict[str, Counter], hands: Counter) -> Counter:
    whole = Counter()
    for row in table.values():
        whole.update(row)
    out: Counter = Counter()
    for hand, weight in hands.items():
        row = table.get(hand) or whole
        total = sum(row.values())
        for unit, n in row.items():
            out[unit] += weight * n / total
    return out


def share(row: Counter, units: tuple[str, ...]) -> float:
    total = sum(row.values())
    return sum(row[u] for u in units) / total if total else 0.0


def top(row: Counter) -> str:
    total = sum(row.values()) or 1
    return " ".join(f"{u} {n / total:.0%}" for u, n in row.most_common(SHOWN))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
