"""
Take out of the manuscript what the seam carries (the start of a word chosen by the end of the word before), merge
such variants into one core word, and see whether the vocabulary of the cores looks like Latin words (a fixed
substitution per word: a code book or nomenclator), like Latin syllables (a syllabic substitution), or like neither
(the seam carries more than the frame).

RemoteFox, 6 Oct 2026: "maybe before you write it down you put it through some transposition"; hypothesis: a fixed
substitution plus the seam as a mechanical print of the order of writing. Step 4 of stavebni_kameny (c37da991,
52edd90d, 4083eada): the start carries the seam in 25 to 50 % of the words or as a partial transfer, the start is not
independent of the rest, the end is partly given by the core, a full remap per word is out.

Said by RemoteFox: fixed substitution + the seam as a print of the order. Prescribed by the controller: merge the
start variants chosen by the end of the word before, derived from the seam table; measures types / tokens (Heaps),
lengths in units, Zipf, hapaxes, repetition in the line / on the page, entropy inside the word; Latin from all texts
of data/period as words and as syllables, other languages beside; a planted check and a shuffled null. Added by the
agent (axes, not fixed choices): the candidates are the start column of the seam table (I145: qo, o, q, d, y, s, the
prefixes of word_parts); the test that picks them; the two merge levels; the syllabifier; the plant's substitution
(a Latin letter -> one unit of the manuscript) and its three seam modes; the verdict rule.

Reading  one loader, cipher_units_slots.manuscript_docs(setting): box.sources (his readings of the scan where he
         made them, f49v and f66r; ZL elsewhere; --alphabet a profile), stack "without noise", every word the units
         of its main spelling (the a family one unit, ch = e e, a sign in a bench e + X + e in three orders, sh the
         bench with s, r, d or y, k and t apart, f and p apart; until 30 Oct 2026 corpus with sh as s, r or d); a word type takes the reading the MDL inventory of cipher_units codes cheapest (as in
         cipher_units_slots). A section at the end repeats the manuscript with rs_hook (a bare r or s read as either).
What is merged   a word w = p + R with p a start of the seam table and R not empty (the first matching start in the
         order qo, o, q, d, y, s). A start p is merged only when the seam chooses it: among the tokens of the
         groups {R, p + R} (R and p + R both words of the text) the conditional mutual information I(seam; p or
         bare | R) between the last unit of the word before in the line ("<" at a line start) and the choice of
         the variant is above its null (words shuffled inside their line, DRAWS draws) by z > Z_PASS, on at least
         MIN_TOKENS tokens in MIN_GROUPS groups; only tokens with a word before them in the line count (the first
         word of a line is a place, not the seam; the z with the line start as one more value is printed beside). The test runs on every text with the same code (manuscript, plants,
         nulls). Levels: M0 nothing merged; M1 p + R -> R only when R is itself a word of the text (variants of an
         attested core); M2 every p + R -> R for the merged starts; M3 every p + R -> R for all six starts, the test
         aside (the upper bound of what the start column can carry, line starts included). The five pages take the starts derived on hands
         1 to 3 pooled (their own test has too few tokens; it is printed too).
Measures at a fixed number of tokens N (the first N in reading order; sizes five 1237 = the five pages, half 4000,
         hand 10000): vocabulary (decides words against syllables): types, Heaps slope (log types against log tokens
         at N/8, N/4, N/2, N), hapax share of types and of tokens, share of the 10 commonest types, Zipf slope of
         ranks 1 to ZIPF_RANKS, plug-in entropy of the tokens, a token equal to the one before, a type seen earlier
         in the same window of LINE_WINDOW tokens ("line") and of PAGE_WINDOW tokens ("page"); spelling (says how a
         token is written, not what it is): mean and sd of the length (units of the wheel; letters for the
         references), share of length 1 and of 7+, entropy of a unit given the unit before inside the token (with
         start and end marks). The windows are the same for every text (the manuscript's real lines are given beside).
References  every text of data/period (up to READ_LIMIT words; NFKD, lower case, letters, no folding) as words and as
         syllables (an orthographic syllabifier: a run of vowels is one nucleus only as a diphthong, one consonant
         goes to the next syllable, of a cluster the last one or a stop + liquid, ch / ph / th one consonant, qu / gu
         before a vowel and i before a vowel at the start consonants; texts in another script or with a vowel share
         outside 0.25 to 0.7 have no syllables). Latin (25 texts) apart from the other languages; a measure of a size
         is the median over windows at WINDOWS that fit.
Verdict  per merge level against the Latin bands (and beside it which cloud of plants after M2 the text is nearer): "words" when at least 7 of the 10 vocabulary measures lie inside
         the range of Latin words and the median over the measures of the robust z (distance to the band's median
         over the largest of IQR / 1.349, range / 4 and SPREAD_FLOOR of the median) to Latin words is below the one to
         Latin syllables; "syllables" the other way round; otherwise "neither", with the nearer band. Given against the
         clean Latin bands and against the bands of the same Latin with the plants' errors on the core (2/3 of ERRORS
         of the tokens: one letter miswritten or left out); the plants are judged against the latter.
Null     (1) the text with its words shuffled inside their lines: the seam is gone, the test must merge nothing.
         (2) the units of the cores shuffled across the text and cut again into the same lengths: where a vocabulary
         of random strings with the manuscript's units falls.
Checks   (planted, in the shape of the manuscript: on the lines of hand 2)
         every Latin text of data/period (its first 10000 words or syllables, at least 4000), enciphered by a fixed substitution (each letter of the text one
         unit of the manuscript's commonest units, a random bijection per text) as words (plant W) or as syllables,
         one syllable a token (plant S); every token gets a start of the seam table in front of it (the empty start
         included), chosen by the last unit of the token before from the manuscript's own table P(start | last unit)
         (hands 1 to 3; the plant's last units take the manuscript's rows by rank of frequency, its commonest last
         unit the row of -y and so on, line starts the row of the line start, so that the seam is as strong as the
         book's and not lost on units the book never ends a word with): "table" draws the start from that row for
         every token (the partial transfer), "rule phi" uses one fixed draw per last unit in a share phi of the
         tokens (0.25 and 0.5: the 25 to 50 % of step 4) and no start in the rest (the hypothesis: the start is the
         seam's print, not a free choice). The merge is derived on the whole plant; size five is its first 1237
         tokens (as the five pages take the starts derived on the hands). Local scribal errors in ERRORS of the tokens: one unit miswritten, one
         unit left out, the start drawn wrong; never a slipped state. Must hold: the test merges a start in the plant
         and nothing in its shuffled null; after the merge plant W comes out "words" and plant S "syllables" against
         the Latin bands without the plant's own source text, and the merged vocabulary of plant W is near the
         source's (types merged / types of the Latin words, purity and completeness of the cores against the words).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/core_vocabulary.py > core_vocabulary_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import time
import random
import argparse
import word_parts
import numpy as np
import cipher_units as cu
import cipher_units_slots as cus
from box import sources
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

SEED = 26
DRAWS = 50
Z_PASS = 3.0
MIN_TOKENS = 30
MIN_GROUPS = 3
SIZES = {"five": 1237, "half": 4000, "hand": 10000}
WINDOWS = (0, 4000, 8000)
READ_LIMIT = 30000
LINE_WINDOW = 8
PAGE_WINDOW = 200
ZIPF_RANKS = 50
ERRORS = 0.04
PHIS = (0.25, 0.5)
MODES = ("table", "rule 0.25", "rule 0.5")
SEAM_FLOOR = 30
INSIDE_NEEDED = 7
SPREAD_FLOOR = 0.02
START = "<"
PERIOD = Path("period")
PREFIXES = word_parts.PREFIXES
VOWELS = frozenset("aeiouyæœ")
DIPHTHONGS = frozenset(("ae", "au", "oe", "ei", "eu", "ui", "ou", "ai", "oi"))
STOPS = frozenset("bcdgptf")
LIQUIDS = frozenset("lr")
LATIN_SCRIPT = re.compile(r"[a-zæœ]")
VOCABULARY = ("types", "heaps", "hapax types", "hapax tokens", "top10", "zipf", "H tokens", "repeat adjacent", "repeat line", "repeat page")
SPELLING = ("length mean", "length sd", "length 1", "length 7+", "H inside")
MEASURES = VOCABULARY + SPELLING
GROUPS = ("latin words", "latin syllables", "latin words, errors", "latin syllables, errors", "other words", "other syllables")
LEVELS = ("M0", "M1", "M2", "M3")
PREDICTION = """\
Prediction (written before the run):
  derivation: on the hands qo, o, d and y pass (the start column of I145 has z 6 to 47 for them), s and q weaker; on
      the five pages alone little or nothing passes (1237 tokens); in every shuffled null nothing passes.
  checks: plant W merges its starts, after M1 / M2 it comes out "words" in most Latin texts (M0 less often, its types
      inflated by the starts), types merged / source near 1, purity above 0.9; plant S comes out "syllables".
  manuscript: the merge takes 10 to 25 % of the types away (M2) and raises the share of the 10 commonest. The cores
      lie between Latin words and Latin syllables on the vocabulary: types and hapaxes per token below the band of
      Latin words (the book's vocabulary is smaller and more repetitive than Latin at the same N), far above the
      syllables; Zipf head steeper than the words; repetition in the window of a line and of a page above both bands;
      length in units about 4 (below Latin words' 5 to 6 letters, above syllables' 2.5 to 3); entropy inside the word
      below both. Verdict: neither, nearer the words than the syllables; what the start merge does not remove (the
      repetition, the low entropy inside the word, the ends bound to the core) is carried by more than the start.
Added after test runs of the tool that already showed the manuscript (not predictions): the seam test without the first
  word of a line, the Latin bands with the plants' errors, the level M3, the clouds of plants after M2, the plants'
  last units mapped to the book's rows by rank and no start outside the rule share (both fixes of the check)."""

TOOL_CHANGES = """\
Changes of the tool after test runs had shown the manuscript (the verdict is weak because of them):
  1. the seam test leaves out the first word of a line (y- and most of s- turned out to be the line start, not the seam);
  2. the Latin bands also with the plants' local errors (the syllable plant fell on hapaxes the errors make, not on the merge);
  3. the plants fixed: their last units take the book's rows of the seam table by rank of frequency (the seam was lost on units
     the book never ends a word with), and no start outside the rule share in "rule phi".
  Added beside, not changing a verdict: the level M3, the clouds of plants, the nearest period texts; after the review
  (voynich-24): the distance to the plant clouds as the main measure (M1 main, M2 upper bound, M3 ceiling), the manuscript
  against the W cloud per measure, the one-unit cores as a diagnostic of merging too much, the d start apart.
  Every plant of this output ran with the final tool, in this one run."""

Units = tuple[str, ...]


def main() -> None:
    args = parse_args()
    started = time.time()
    rng = random.Random(SEED)
    setting = sources.using("remotefox", args.alphabet)
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, stack {cu.STACK}, MDL reading per type; draws {args.draws}\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    texts = manuscript_texts(setting)
    seam = SeamTable.of(texts["hands 1-3"])
    print("\n" + "=" * 110 + "\nTHE SEAM TABLE THE PLANTS USE (hands 1 to 3, start of the next word by the last unit of the word before)")
    seam.report()

    print("\n" + "=" * 110 + "\nREFERENCE BANDS (data/period, words and syllables)")
    bands = reference_bands(args.stride)
    report_bands(bands)
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS: planted Latin (fixed substitution + start chosen by the seam table, local errors)")
    for size, extra in run_checks(bands, seam, texts, rng, args.draws).items():
        bands[size].update(extra)
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nMANUSCRIPT")
    run_manuscript(texts, bands, rng, args.draws, full=True)
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nMANUSCRIPT WITH rs_hook (a bare r or s read as either; canon rule 6)")
    run_manuscript(manuscript_texts(setting.hooked()), bands, rng, args.draws, full=False)
    print(f"\n[done in {time.time() - started:.0f} s]")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--stride", type=int, default=1, help="every k-th text of data/period only (a quick test)")
    return parser.parse_args()


def manuscript_texts(setting: sources.Sources) -> dict[str, Lines]:
    """The five pages and hands 1, 2, 3 in the reading the MDL inventory of each text picks, and hands 1 to 3 pooled."""
    out = {}
    for name, doc in cus.manuscript_docs(setting).items():
        cut = cu.segment(cu.Text(name, doc.lines))
        out[name] = Lines(name, [[cut.best[key][0] for key in line] for line in doc.lines], [m.page for m in doc.meta])
    hands = [out[f"hand {h}"] for h in cu.HANDS]
    out["hands 1-3"] = Lines("hands 1-3", [line for t in hands for line in t.lines], [f"{t.name}:{p}" for t in hands for p in t.pages])
    return out


def split_start(word: Units, starts: tuple[Units, ...]) -> tuple[Units, Units]:
    """The first of `starts` the word begins with (something left after it) and the rest; no start: ((), word)."""
    for start in starts:
        if len(word) > len(start) and word[: len(start)] == start:
            return start, word[len(start) :]
    return (), word


def derive(text: Lines, rng: random.Random, draws: int) -> Derivation:
    """
    Which starts the seam chooses: per candidate start p, I(seam; p + R or R | R) over the tokens of the groups
    where both are words, against the words shuffled inside their lines.
    """
    tokens = text.tokens()
    line_ids = np.array([k for k, line in enumerate(text.lines) for _ in line], dtype=np.int64)
    lasts = {u: i for i, u in enumerate(dict.fromkeys(w[-1] for w in tokens))}
    lasts[START] = len(lasts)
    last = np.array([lasts[w[-1]] for w in tokens], dtype=np.int64)
    order = np.arange(len(tokens))
    seam_of = seam_values(last, line_ids, order, lasts[START])
    attested = set(tokens)
    split = [split_start(w, PREFIXES) for w in tokens]
    nrng = np.random.default_rng(rng.randrange(2**32))
    null_orders = [np.lexsort((nrng.random(len(tokens)), line_ids)) for _ in range(draws)]
    null_seams = [seam_values(last, line_ids, o, lasts[START]) for o in null_orders]
    names = {i: u for u, i in lasts.items()}

    rows = []
    for p in PREFIXES:
        rests = {r for s, r in set(split) if s == p and r in attested}
        member, variant, group = [], [], []
        group_ids: dict[Units, int] = {}
        for i, (w, (s, r)) in enumerate(zip(tokens, split)):
            if s == p and r in rests:
                member.append(i)
                variant.append(1)
                group.append(group_ids.setdefault(r, len(group_ids)))
            elif w in rests:
                member.append(i)
                variant.append(0)
                group.append(group_ids.setdefault(w, len(group_ids)))
        if len(member) < MIN_TOKENS or len(rests) < MIN_GROUPS:
            rows.append(DerivationRow(p, len(rests), len(member), math.nan, math.nan, math.nan, math.nan, False, ""))
            continue

        idx = np.array(member)
        y = np.array(variant, dtype=np.int64)
        g = np.array(group, dtype=np.int64)
        start_code = lasts[START]
        excess, z = excess_and_z(seam_only_mi(seam_of[idx], y, g, start_code), [seam_only_mi(s[idx], y, g, start_code) for s in null_seams])
        _, z_line = excess_and_z(conditional_mi(seam_of[idx], y, g), [conditional_mi(s[idx], y, g) for s in null_seams])
        lifts = []
        for code in np.unique(seam_of[idx]):
            here = seam_of[idx] == code
            if here.sum() >= 15:
                lifts.append((y[here].mean() / max(y.mean(), 1e-9), names[int(code)], int(here.sum())))
        lifts.sort(reverse=True)
        shown = "  ".join(f"-{cu.show((u,)) if u != START else START}:{lift:.2f}" for lift, u, _ in lifts[:3]) + "  ...  " + "  ".join(f"-{cu.show((u,)) if u != START else START}:{lift:.2f}" for lift, u, _ in lifts[-2:])
        rows.append(DerivationRow(p, len(rests), len(member), float(y.mean()), excess, z, z_line, bool(z > Z_PASS and excess > 0), shown))
    return Derivation(text.name, tuple(row.start for row in rows if row.passed), rows)


def seam_only_mi(x: np.ndarray, y: np.ndarray, g: np.ndarray, start_code: int) -> float:
    """I(seam; variant | group) over the tokens that have a word before them in the line (the line start is a place, not the seam)."""
    kept = x != start_code
    return conditional_mi(x[kept], y[kept], g[kept])


def excess_and_z(observed: float, null: list[float]) -> tuple[float, float]:
    values = np.array(null)
    excess = observed - values.mean()
    return excess, excess / (values.std() or 1e-9)


def seam_values(last: np.ndarray, line_ids: np.ndarray, order: np.ndarray, start_code: int) -> np.ndarray:
    """The last unit of the word before in the line, per token, when the tokens stand in `order`."""
    previous = np.roll(last[order], 1)
    in_line = line_ids[order]
    first = np.r_[True, in_line[1:] != in_line[:-1]]
    previous[first] = start_code
    out = np.empty_like(previous)
    out[order] = previous
    return out


def conditional_mi(x: np.ndarray, y: np.ndarray, g: np.ndarray) -> float:
    """I(x; y | g) in bits, plug-in."""
    nx = int(x.max()) + 1
    xg = g * nx + x
    yg = g * 2 + y
    xyg = xg * 2 + y
    return entropy_of(xg) + entropy_of(yg) - entropy_of(xyg) - entropy_of(g)


def entropy_of(codes: np.ndarray) -> float:
    counts = np.unique(codes, return_counts=True)[1]
    p = counts / counts.sum()
    return float(-(p * np.log2(p)).sum())


def merge(text: Lines, starts: tuple[Units, ...], level: str) -> tuple[Lines, dict[Units, Counter]]:
    """The cores of a text at a merge level, and per core the words merged into it."""
    attested = set(text.tokens())
    ordered = PREFIXES if level == "M3" else tuple(p for p in PREFIXES if p in starts)
    groups: dict[Units, Counter] = {}
    lines = []
    for line in text.lines:
        out = []
        for w in line:
            p, rest = split_start(w, ordered) if level != "M0" else ((), w)
            core = rest if p and (level in ("M2", "M3") or rest in attested) else w
            groups.setdefault(core, Counter())[w] += 1
            out.append(core)
        lines.append(out)
    return Lines(f"{text.name} {level}", lines, text.pages), groups


def measure(tokens: list[tuple], n: int) -> dict[str, float] | None:
    """The vocabulary and spelling measures of the first n tokens (None when the text is shorter)."""
    if len(tokens) < n:
        return None

    t = tokens[:n]
    counts = Counter(t)
    freqs = sorted(counts.values(), reverse=True)
    points = [n // 8, n // 4, n // 2, n]
    seen, curve = set(), {}
    for i, w in enumerate(t, 1):
        seen.add(w)
        if i in points:
            curve[i] = len(seen)
    ranks = np.arange(1, min(ZIPF_RANKS, len(freqs)) + 1)
    hapaxes = sum(1 for c in freqs if c == 1)
    p = np.array(freqs) / n
    lengths = np.array([len(w) for w in t])
    pairs, heads = Counter(), Counter()
    for w in t:
        marked = (START, *w, ">")
        for a, b in zip(marked, marked[1:]):
            pairs[a, b] += 1
            heads[a] += 1
    return {
        "types": float(len(counts)),
        "heaps": float(np.polyfit(np.log(points), np.log([curve[k] for k in points]), 1)[0]),
        "hapax types": hapaxes / len(counts),
        "hapax tokens": hapaxes / n,
        "top10": sum(freqs[:10]) / n,
        "zipf": float(np.polyfit(np.log(ranks), np.log(freqs[: len(ranks)]), 1)[0]),
        "H tokens": float(-(p * np.log2(p)).sum()),
        "repeat adjacent": sum(1 for a, b in zip(t, t[1:]) if a == b) / (n - 1),
        "repeat line": repeated_in_windows(t, LINE_WINDOW),
        "repeat page": repeated_in_windows(t, PAGE_WINDOW),
        "length mean": float(lengths.mean()),
        "length sd": float(lengths.std()),
        "length 1": float((lengths == 1).mean()),
        "length 7+": float((lengths >= 7).mean()),
        "H inside": entropy_counts(pairs) - entropy_counts(heads),
    }


def repeated_in_windows(tokens: list[tuple], size: int) -> float:
    repeats = 0
    for k in range(0, len(tokens), size):
        seen = set()
        for w in tokens[k : k + size]:
            repeats += w in seen
            seen.add(w)
    return repeats / len(tokens)


def entropy_counts(counts: Counter) -> float:
    c = np.array(list(counts.values()), dtype=float)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def reference_bands(stride: int) -> dict[str, dict[str, list[tuple[str, dict[str, float]]]]]:
    """size -> group -> (text, measures) for every text of data/period that reaches the size."""
    bands = {size: {group: [] for group in GROUPS} for size in SIZES}
    rng = random.Random(SEED + 1)
    files = sorted(PERIOD.glob("*.txt"))
    for path in files[::stride]:
        words = cus.read_words(path, READ_LIMIT)
        streams = {"words": [tuple(w) for w in words]}
        if alphabetic(words):
            streams["syllables"] = [tuple(s) for w in words for s in syllabify(w)]
        side = "latin" if path.stem.startswith("latin_") else "other"
        if side == "latin":
            for kind in ("words", "syllables"):
                streams[f"{kind}, errors"] = scribal_errors(streams[kind], rng)
        for kind, tokens in streams.items():
            for size, n in SIZES.items():
                values = windowed(tokens, n)
                if values is not None:
                    bands[size][f"{side} {kind}"].append((path.stem, values))
    return bands


def scribal_errors(tokens: list[tuple], rng: random.Random) -> list[tuple]:
    """The plants' local errors on the core: in 2/3 of ERRORS of the tokens one letter miswritten or left out."""
    letters = sorted({c for t in tokens for c in t})
    out = []
    for t in tokens:
        roll = rng.random()
        k = rng.randrange(len(t))
        if roll < ERRORS / 3:
            t = t[:k] + (rng.choice(letters),) + t[k + 1 :]
        elif roll < 2 * ERRORS / 3 and len(t) > 1:
            t = t[:k] + t[k + 1 :]
        out.append(t)
    return out


def windowed(tokens: list[tuple], n: int) -> dict[str, float] | None:
    found = [measure(tokens[start:], n) for start in WINDOWS if start + n <= len(tokens)]
    if not found:
        return None
    return {m: float(np.median([f[m] for f in found])) for m in MEASURES}


def alphabetic(words: list[str]) -> bool:
    """A text the syllabifier can cut: Latin script and a vowel share of a language written with vowels."""
    letters = "".join(words[:5000])
    if not letters:
        return False
    latin = sum(1 for c in letters if LATIN_SCRIPT.match(c)) / len(letters)
    vowels = sum(1 for c in letters if c in VOWELS) / len(letters)
    return latin > 0.9 and 0.25 <= vowels <= 0.7


def syllabify(word: str) -> list[str]:
    """
    Orthographic syllables (the docstring of the module): nuclei are vowels, a run of two only as a diphthong; of the
    consonants between two nuclei one goes to the next syllable, a stop + liquid or ch / ph / th both.
    """
    n = len(word)
    vowel = [c in VOWELS for c in word]
    for i, c in enumerate(word):
        if c == "u" and 0 < i < n - 1 and word[i - 1] in "qg" and vowel[i + 1]:
            vowel[i] = False
        if c in "ij" and i == 0 and n > 1 and word[1] in VOWELS:
            vowel[i] = False
    nuclei: list[tuple[int, int]] = []
    i = 0
    while i < n:
        if not vowel[i]:
            i += 1
            continue
        if i + 1 < n and vowel[i + 1] and word[i : i + 2] in DIPHTHONGS:
            nuclei.append((i, i + 2))
            i += 2
        else:
            nuclei.append((i, i + 1))
            i += 1
    if len(nuclei) < 2:
        return [word]

    cuts = []
    for (_, end), (start, _) in zip(nuclei, nuclei[1:]):
        cluster = word[end:start]
        if len(cluster) <= 1:
            cuts.append(end)
        elif len(cluster) >= 2 and cluster[-1] == "h" and cluster[-2] in "cpt":
            cuts.append(start - 2)
        elif len(cluster) >= 2 and cluster[-2] in STOPS and cluster[-1] in LIQUIDS:
            cuts.append(start - 2)
        else:
            cuts.append(start - 1)
    bounds = [0, *cuts, n]
    return [word[a:b] for a, b in zip(bounds, bounds[1:]) if b > a]


def report_bands(bands: dict) -> None:
    for size, n in SIZES.items():
        print(f"\n  size {size} ({n} tokens): " + ", ".join(f"{group} {len(bands[size][group])}" for group in GROUPS))
        print(f"    {'measure':16}" + "".join(f"{group:>28}" for group in GROUPS))
        for m in MEASURES:
            cells = []
            for group in GROUPS:
                values = [v[m] for _, v in bands[size][group]]
                cells.append(f"{fmt(min(values))} {fmt(float(np.median(values)))} {fmt(max(values))}" if values else "-")
            print(f"    {m:16}" + "".join(f"{c:>28}" for c in cells))
    print("    (each cell: min median max over the texts)")


def fmt(x: float) -> str:
    if math.isnan(x):
        return "nan"
    if abs(x) >= 100:
        return f"{x:.0f}"
    return f"{x:.3f}" if abs(x) < 10 else f"{x:.2f}"


def place(values: dict[str, float], bands_of_size: dict, without: str | None = None) -> dict[str, Placement]:
    """Per reference group: vocabulary and spelling measures inside its range, and the median robust z to its medians."""
    out = {}
    for group, band in bands_of_size.items():
        rows = [v for stem, v in band if stem != without and not stem.startswith(f"{without} ")]
        if len(rows) < 3:
            continue

        inside, distance = {}, {}
        for m in MEASURES:
            column = np.array([r[m] for r in rows])
            low, high = column.min(), column.max()
            q1, q3 = np.percentile(column, (25, 75))
            median = float(np.median(column))
            spread = max((q3 - q1) / 1.349, (high - low) / 4, SPREAD_FLOOR * max(abs(median), 0.5))
            inside[m] = bool(low <= values[m] <= high)
            distance[m] = abs(values[m] - median) / spread
        out[group] = Placement(
            tuple(m for m in VOCABULARY if not inside[m]),
            sum(inside[m] for m in VOCABULARY),
            sum(inside[m] for m in SPELLING),
            float(np.median([distance[m] for m in VOCABULARY])),
            float(np.median([distance[m] for m in SPELLING])),
        )
    return out


def report_against_plants(rows: dict[str, dict[str, float]], bands_of_size: dict) -> None:
    """
    The main measure (review voynich-24, 26 Oct): the distance to the clouds of the plants (rule modes, all Latin
    texts) at the same merge level, M1 the main level, M2 the upper bound, M3 the ceiling; the measures inside a
    range only as a description; per measure the manuscript at M1 against the W and S clouds at M1; the share of
    cores of one unit per level against the W cloud as the diagnostic of merging too much.
    """
    if "plant W, M1" not in bands_of_size or len(bands_of_size["plant W, M1"]) < 3:
        return

    roles = {"M0": "nothing merged", "M1": "MAIN", "M2": "upper bound", "M3": "ceiling"}
    print("    MAIN MEASURE, distance to the clouds of the plants (median robust z over the 10 vocabulary measures; inside the range only as description):")
    for level in LEVELS:
        placement = place(rows[level], bands_of_size)
        w, s = placement[f"plant W, {level}"], placement[f"plant S, {level}"]
        print(f"      {level} ({roles[level]:14}): to W z {w.vocabulary_z:5.2f} ({w.vocabulary_inside}/10 inside), to S z {s.vocabulary_z:5.2f} ({s.vocabulary_inside}/10 inside) -> nearer {'W' if w.vocabulary_z < s.vocabulary_z else 'S'}")
    print(f"    the manuscript at M1 against the clouds at M1 (min - max over the plants):  {'measure':16}{'M1':>10}{'W cloud':>22}{'S cloud':>22}  vs W")
    for m in MEASURES:
        w = [v[m] for _, v in bands_of_size["plant W, M1"]]
        s = [v[m] for _, v in bands_of_size["plant S, M1"]]
        x = rows["M1"][m]
        side = "inside W" if min(w) <= x <= max(w) else ("below W" if x < min(w) else "above W")
        print(f"      {'':72}{m:16}{fmt(x):>10}{fmt(min(w)) + ' - ' + fmt(max(w)):>22}{fmt(min(s)) + ' - ' + fmt(max(s)):>22}  {side}")
    cells = []
    for level in LEVELS:
        w = [v["length 1"] for _, v in bands_of_size[f"plant W, {level}"]]
        cells.append(f"{level} {rows[level]['length 1']:.3f} (W {min(w):.3f} - {max(w):.3f})")
    print("    merging too much? share of cores of one unit, manuscript (W cloud): " + "  ".join(cells))


def nearer_plant(placement: dict[str, Placement], level: str = "M2") -> str:
    """Which cloud of plants at the level (W words, S syllables, rule modes) the text is nearer, by the median robust z."""
    if f"plant W, {level}" not in placement or f"plant S, {level}" not in placement:
        return "no plant bands at this size"
    w, s = placement[f"plant W, {level}"], placement[f"plant S, {level}"]
    return f"nearer plant {'W' if w.vocabulary_z < s.vocabulary_z else 'S'} (W {w.vocabulary_inside}/10 z {w.vocabulary_z:.2f}, S {s.vocabulary_inside}/10 z {s.vocabulary_z:.2f})"


def verdict(placement: dict[str, Placement], errors: bool = False) -> str:
    suffix = ", errors" if errors else ""
    words, syllables = placement[f"latin words{suffix}"], placement[f"latin syllables{suffix}"]
    if words.vocabulary_inside >= INSIDE_NEEDED and words.vocabulary_z < syllables.vocabulary_z:
        return "words"
    if syllables.vocabulary_inside >= INSIDE_NEEDED and syllables.vocabulary_z < words.vocabulary_z:
        return "syllables"
    return "neither (nearer " + ("words" if words.vocabulary_z < syllables.vocabulary_z else "syllables") + ")"


class SeamTable:
    """P(start of the next word | last unit of the word before) of the manuscript, starts as in split_start."""

    def __init__(self, rows: dict[str, Counter], overall: Counter):
        self.rows = rows
        self.overall = overall

    @classmethod
    def of(cls, text: Lines) -> SeamTable:
        rows: dict[str, Counter] = {}
        overall = Counter()
        for line in text.lines:
            previous = START
            for w in line:
                start, _ = split_start(w, PREFIXES)
                rows.setdefault(previous, Counter())[start] += 1
                overall[start] += 1
                previous = w[-1]
        return cls(rows, overall)

    def ranked(self) -> list[str]:
        """The last units of the manuscript by how often they end a word followed by another one in the line."""
        return [last for last, row in sorted(self.rows.items(), key=lambda kv: -sum(kv[1].values())) if last != START]

    def row(self, last: str | None) -> Counter:
        row = self.rows.get(last) if last is not None else None
        return row if row is not None and sum(row.values()) >= SEAM_FLOOR else self.overall

    def draw(self, last: str | None, rng: random.Random) -> Units:
        row = self.row(last)
        return rng.choices(list(row), list(row.values()))[0]

    def draw_overall(self, rng: random.Random) -> Units:
        return rng.choices(list(self.overall), list(self.overall.values()))[0]

    def report(self) -> None:
        starts = [s for s, _ in self.overall.most_common()]
        total = sum(self.overall.values())
        print(f"  {'last':8}{'tokens':>8}" + "".join(f"{(cu.show(s) or '-'):>8}" for s in starts))
        print(f"  {'all':8}{total:8d}" + "".join(f"{self.overall[s] / total:8.3f}" for s in starts))
        for last, row in sorted(self.rows.items(), key=lambda kv: -sum(kv[1].values()))[:14]:
            n = sum(row.values())
            print(f"  -{(cu.show((last,)) if last != START else START):7}{n:8d}" + "".join(f"{row[s] / n:8.3f}" for s in starts))


def plant(source: list[tuple[str, ...]], shape: Lines, seam: SeamTable, mode: str, units: list[str], rng: random.Random) -> tuple[Lines, list[tuple[str, ...]]]:
    """
    The source tokens enciphered letter by letter into units, a start chosen by the seam in front of each, laid on
    the lines of the shape; local scribal errors. Returns the text and the source token of every written token.
    """
    letters = sorted({c for t in source for c in t})
    if len(letters) > len(units):
        raise ValueError(f"{len(letters)} letters for {len(units)} units")
    substitution = dict(zip(letters, rng.sample(units, len(letters))))
    phi = float(mode.split()[1]) if mode.startswith("rule") else None
    ends = Counter(substitution[t[-1]] for t in source)
    row_of = {u: last for (u, _), last in zip(ends.most_common(), seam.ranked())}
    row_of[START] = START
    rule = {u: seam.draw(row_of.get(u), rng) for u in [*units, START]}
    lines, pages, truth = [], [], []
    at = 0
    cycle = 0
    while at < len(source):
        for length, page in zip((len(line) for line in shape.lines), shape.pages):
            if at >= len(source):
                break

            previous = START
            line = []
            for _ in range(length):
                if at >= len(source):
                    break

                plain = source[at]
                at += 1
                core = tuple(substitution[c] for c in plain)
                if phi is None:
                    start = seam.draw(row_of.get(previous), rng)
                elif rng.random() < phi:
                    start = rule[previous]
                else:
                    start = ()
                roll = rng.random()
                if roll < ERRORS / 3:
                    k = rng.randrange(len(core))
                    core = core[:k] + (rng.choice(units),) + core[k + 1 :]
                elif roll < 2 * ERRORS / 3 and len(core) > 1:
                    k = rng.randrange(len(core))
                    core = core[:k] + core[k + 1 :]
                elif roll < ERRORS:
                    start = seam.draw_overall(rng)
                word = start + core
                line.append(word)
                truth.append(plain)
                previous = word[-1]
            lines.append(line)
            pages.append(f"{cycle}:{page}")
        cycle += 1
    return Lines("plant", lines, pages), truth


def shuffled_in_lines(text: Lines, rng: random.Random) -> Lines:
    lines = []
    for line in text.lines:
        line = list(line)
        rng.shuffle(line)
        lines.append(line)
    return Lines(f"{text.name}, shuffled in lines", lines, text.pages)


def units_shuffled(text: Lines, rng: random.Random) -> Lines:
    """The units of the text dealt anew across it and cut again into the same lengths."""
    pool = [u for w in text.tokens() for u in w]
    rng.shuffle(pool)
    lines, at = [], 0
    for line in text.lines:
        out = []
        for w in line:
            out.append(tuple(pool[at : at + len(w)]))
            at += len(w)
        lines.append(out)
    return Lines(f"{text.name}, units shuffled", lines, text.pages)


def start_seam_bits(text: Lines, rng: random.Random, draws: int) -> tuple[float, float]:
    """I(last unit of the word before; start of the word) minus its in-line null, and its z: the seam's strength."""
    tokens = text.tokens()
    line_ids = np.array([k for k, line in enumerate(text.lines) for _ in line], dtype=np.int64)
    lasts = {u: i for i, u in enumerate(dict.fromkeys(w[-1] for w in tokens))}
    lasts[START] = len(lasts)
    last = np.array([lasts[w[-1]] for w in tokens], dtype=np.int64)
    starts = {}
    start = np.array([starts.setdefault(split_start(w, PREFIXES)[0], len(starts)) for w in tokens], dtype=np.int64)
    zero = np.zeros(len(tokens), dtype=np.int64)
    observed = conditional_mi(seam_values(last, line_ids, np.arange(len(tokens)), lasts[START]), start, zero)
    nrng = np.random.default_rng(rng.randrange(2**32))
    null = np.array([conditional_mi(seam_values(last, line_ids, np.lexsort((nrng.random(len(tokens)), line_ids)), lasts[START]), start, zero) for _ in range(draws)])
    return observed - null.mean(), (observed - null.mean()) / (null.std() or 1e-9)


def run_checks(bands: dict, seam: SeamTable, texts: dict[str, Lines], rng: random.Random, draws: int) -> dict[str, dict[str, list]]:
    """The planted checks; returns the bands of the plants after M2 (rule modes) per size, to place the manuscript against."""
    hand_units = Counter(u for w in texts["hands 1-3"].tokens() for u in w)
    units = [u for u, _ in hand_units.most_common(30)]
    print(f"  substitution targets: the {len(units)} commonest units of hands 1 to 3: " + " ".join(cu.show((u,)) for u in units))
    bits, z = start_seam_bits(texts["hand 2"], rng, draws)
    bits_five, z_five = start_seam_bits(texts["five pages"], rng, draws)
    print(f"  the manuscript's start seam (I(last unit before; start) minus the in-line null): hand 2 {bits:.3f} bits (z {z:+.1f}), five pages {bits_five:.3f} (z {z_five:+.1f})")
    shape = texts["hand 2"]
    summary: dict[tuple, list] = {}
    plant_bands: dict[str, dict[str, list]] = {size: {f"plant {kind}, {level}": [] for kind in "WS" for level in LEVELS} for size in SIZES}
    print(f"\n  each plant: up to {SIZES['hand']} tokens of the source on the lines of {shape.name}; the merge derived on the whole plant; five = its first {SIZES['five']} tokens, hand = its first {SIZES['hand']}")
    print(f"  verdicts against the Latin bands with errors, leaving the plant's own source text out (W words, S syllables, nw / ns neither, nearer words / syllables)")
    print(f"    {'text':44}{'plant':6}{'mode':10}{'size':6}{'seam bits':>11}{'merged':>14}{'null':>7}{'types src/' + '/'.join(LEVELS):>27}{'purity M2':>11}{'compl M2':>10}   verdict " + " / ".join(LEVELS))
    for path in sorted(PERIOD.glob("latin_*.txt")):
        words = cus.read_words(path, READ_LIMIT)
        sources = {"W": [tuple(w) for w in words], "S": [tuple(s) for w in words for s in syllabify(w)]}
        for kind, tokens in sources.items():
            source = tokens[: SIZES["hand"]]
            if len(source) < SIZES["half"]:
                continue

            for mode in MODES:
                text, truth = plant(source, shape, seam, mode, units, rng)
                bits, _ = start_seam_bits(text, rng, draws // 2)
                found = derive(text, rng, draws)
                null = derive(shuffled_in_lines(text, rng), rng, draws)
                for size in ("five", "hand"):
                    n = SIZES[size]
                    if len(source) < n:
                        continue

                    target = "words" if kind == "W" else "syllables"
                    verdicts, types, outside = [], [], ()
                    for level in LEVELS:
                        values = measure(merge(text, found.passed, level)[0].tokens(), n)
                        placement = place(values, bands[size], without=path.stem)
                        verdicts.append(verdict(placement, errors=True))
                        types.append(int(values["types"]))
                        if mode != "table":
                            plant_bands[size][f"plant {kind}, {level}"].append((f"{path.stem} {mode}", values))
                        if level == "M2":
                            outside = placement[f"latin {target}, errors"].outside
                    purity, completeness = agreement(merge(text, found.passed, "M2")[0].tokens()[:n], truth[:n])
                    sources_types = len(set(source[:n]))
                    summary.setdefault((size, kind, mode), []).append((verdicts, bool(found.passed), bool(null.passed), [t / sources_types for t in types], purity, target, outside))
                    print(f"    {path.stem[:43]:44}{kind:6}{mode:10}{size:6}{bits:11.3f}{show_starts(found.passed):>14}{show_starts(null.passed):>7}{sources_types:>9}/{'/'.join(str(t) for t in types)}{purity:11.3f}{completeness:10.3f}   {' / '.join(short(v) for v in verdicts)}")
    print("\n  ##### did the checks pass? (per size, plant and mode: texts; a start merged in the plant; any start merged in its shuffled null; the target verdict per level; the target or nearer the target per level; types / source types per level; purity M2)")
    print("  pass = merged in 80 % of the texts, merged in at most 10 % of the shuffled nulls, the target verdict at M1 or M2 in 80 %")
    for (size, kind, mode), rows in summary.items():
        k = len(rows)
        target = rows[0][5]
        hits = [sum(1 for r in rows if r[0][i] == target) for i in range(len(LEVELS))]
        toward = [sum(1 for r in rows if r[0][i] == target or r[0][i].endswith(f"{target})")) for i in range(len(LEVELS))]
        merged_share = sum(r[1] for r in rows) / k
        null_share = sum(r[2] for r in rows) / k
        passed = merged_share >= 0.8 and null_share <= 0.1 and max(hits[1], hits[2]) >= 0.8 * k
        missed = Counter(m for r in rows for m in r[6]).most_common(4)
        ratios = "/".join(f"{np.median([r[3][i] for r in rows]):.2f}" for i in range(len(LEVELS)))
        print(f"    {size:5} {kind} {mode:10} texts {k:2}: merged {merged_share:.2f}, null merged {null_share:.2f}; target {'/'.join(map(str, hits))}, toward {'/'.join(map(str, toward))} of {k}; types/source {ratios}; purity {np.median([r[4] for r in rows]):.3f}  -> {'pass' if passed else 'FAIL'};  out of the target band at M2: " + ", ".join(f"{m} {c}" for m, c in missed))
    return plant_bands


def agreement(cores: list[Units], truth: list[tuple[str, ...]]) -> tuple[float, float]:
    """Purity (tokens whose core's commonest source token is theirs) and completeness (the same from the source's side)."""
    by_core: dict[Units, Counter] = {}
    by_source: dict[tuple, Counter] = {}
    for core, plain in zip(cores, truth):
        by_core.setdefault(core, Counter())[plain] += 1
        by_source.setdefault(plain, Counter())[core] += 1
    n = len(cores)
    return sum(c.most_common(1)[0][1] for c in by_core.values()) / n, sum(c.most_common(1)[0][1] for c in by_source.values()) / n


def show_starts(starts: tuple[Units, ...]) -> str:
    return ",".join(cu.show(s) for s in starts) or "-"


def short(v: str) -> str:
    return {"words": "W", "syllables": "S"}.get(v, "n" + ("w" if v.endswith("words)") else "s"))


def run_manuscript(texts: dict[str, Lines], bands: dict, rng: random.Random, draws: int, full: bool) -> None:
    derived = {}
    for name in ("hands 1-3", "hand 1", "hand 2", "hand 3", "five pages"):
        derived[name] = derive(texts[name], rng, draws)
        null = derive(shuffled_in_lines(texts[name], rng), rng, draws)
        print(f"\n  ##### which starts the seam chooses: {name} ({len(texts[name].tokens())} tokens); merged: {show_starts(derived[name].passed)}; in its shuffled null: {show_starts(null.passed)}")
        if full or name == "hands 1-3":
            print(f"    {'start':6}{'groups':>8}{'tokens':>8}{'p+R share':>11}{'excess bits':>13}{'z seam':>8}{'z +line':>9}  pass   lift of p+R by the last unit before, < = line start (top 3 ... bottom 2)")
            for row in derived[name].rows:
                print(f"    {cu.show(row.start):6}{row.groups:8d}{row.tokens:8d}{row.share:11.3f}{row.excess:13.4f}{row.z:+8.1f}{row.z_line:+9.1f}  {'yes' if row.passed else 'no ':4}  {row.lifts}")
    derived["five pages"] = Derivation("five pages", derived["hands 1-3"].passed, derived["five pages"].rows)

    print("\n  ##### the cores against the bands (vocabulary inside the range of / mean robust z to: Latin words, Latin syllables, other words, other syllables)")
    for name in ("five pages", "hand 1", "hand 2", "hand 3"):
        size = "five" if name == "five pages" else "hand"
        n = SIZES[size]
        text = texts[name]
        starts = derived[name].passed if name != "five pages" else derived["hands 1-3"].passed
        print(f"\n  == {name}, size {size} ({n} tokens), merged starts {show_starts(starts)}")
        rows = {}
        for level in LEVELS:
            merged, _ = merge(text, starts, level)
            rows[level] = measure(merged.tokens(), n)
        merged, _ = merge(text, starts, "M2")
        rows["M2 units shuffled"] = measure(units_shuffled(merged, rng).tokens(), n)
        print(f"    {'measure':16}" + "".join(f"{k:>10}" for k in rows) + "".join(f"{g:>26}" for g in GROUPS))
        for m in MEASURES:
            cells = []
            for group in GROUPS:
                values = [v[m] for _, v in bands[size][group]]
                q1, q3 = np.percentile(values, (25, 75)) if values else (math.nan, math.nan)
                cells.append(f"{fmt(min(values))} [{fmt(q1)} {fmt(q3)}] {fmt(max(values))}" if values else "-")
            print(f"    {m:16}" + "".join(f"{fmt(r[m]):>10}" for r in rows.values()) + "".join(f"{c:>26}" for c in cells))
        print(f"    {'(band cells: min [q1 q3] max)':16}")
        print(f"    real lines: repeat in the line " + "  ".join(f"{level} {repeat_in_real_lines(merge(text, starts, level)[0]):.3f}" for level in LEVELS))
        for level, values in rows.items():
            placement = place(values, bands[size])
            shown = {g: p for g, p in placement.items() if not g.startswith("plant ")}
            print(f"    {level:18} " + "  ".join(f"{g}: {p.vocabulary_inside}/10 z {p.vocabulary_z:.2f} (spelling {p.spelling_inside}/5 z {p.spelling_z:.2f})" for g, p in shown.items()) + f"  -> {verdict(placement)};  against the bands with errors: {verdict(placement, errors=True)};  {nearer_plant(placement, level.split()[0])}")
        report_against_plants(rows, bands[size])
        for level in ("M0", "M2"):
            print(f"    where {level} lies: " + "  ".join(f"{m} {position([v[m] for _, v in bands[size]['latin words']], [v[m] for _, v in bands[size]['latin syllables']], rows[level][m])}" for m in MEASURES))
        if full:
            for half, sub in halves(text).items():
                tokens_half = len(sub.tokens())
                if tokens_half < SIZES["half"]:
                    print(f"    {half}: {tokens_half} tokens, under the size half")
                    continue

                out = []
                for level in LEVELS:
                    values = measure(merge(sub, starts, level)[0].tokens(), SIZES["half"])
                    out.append(f"{level} {verdict(place(values, bands['half']))} / {verdict(place(values, bands['half']), errors=True)} (types {values['types']:.0f}, hapax types {values['hapax types']:.3f})")
                print(f"    {half} ({tokens_half} tokens, size half): " + ";  ".join(out))
    if full:
        print("\n  ##### merged groups of the manuscript (canon units; core <- words merged into it with their counts; M1 on the left of |, what M2 adds on the right)")
        for name in ("hand 2", "hand 3", "hand 1", "five pages"):
            starts = derived[name].passed if name != "five pages" else derived["hands 1-3"].passed
            show_groups(texts[name], starts)
        print("\n  ##### the nearest period texts to the cores (vocabulary measures, each standardised by its spread over all reference texts of the size; Euclidean)")
        for name in ("five pages", "hand 1", "hand 2", "hand 3"):
            size = "five" if name == "five pages" else "hand"
            starts = derived[name].passed if name != "five pages" else derived["hands 1-3"].passed
            for level in ("M0", "M2"):
                values = measure(merge(texts[name], starts, level)[0].tokens(), SIZES[size])
                print(f"    {name:10} {level}: " + "  ".join(f"{stem} {d:.2f}" for stem, d in nearest(values, bands[size])))


def position(words: list[float], syllables: list[float], x: float) -> str:
    """Where a value lies against the ranges of Latin words (LW) and Latin syllables (LS)."""
    in_words = min(words) <= x <= max(words)
    in_syllables = min(syllables) <= x <= max(syllables)
    if in_words and in_syllables:
        return "LW+LS"
    if in_words or in_syllables:
        return "LW" if in_words else "LS"
    toward = np.median(syllables) - np.median(words)
    if (x - np.median(words)) * toward < 0:
        return "beyondLW"
    if (x - np.median(syllables)) * toward > 0:
        return "beyondLS"
    return "between"


def nearest(values: dict[str, float], bands_of_size: dict, k: int = 6) -> list[tuple[str, float]]:
    """The k reference texts nearest the values, words or syllables of any language (errors and plants left out)."""
    rows = [(f"{stem} ({group.split()[-1]})", v) for group in ("latin words", "latin syllables", "other words", "other syllables") for stem, v in bands_of_size[group]]
    matrix = np.array([[v[m] for m in VOCABULARY] for _, v in rows])
    spread = matrix.std(axis=0)
    spread[spread == 0] = 1.0
    target = np.array([values[m] for m in VOCABULARY])
    distance = np.sqrt((((matrix - target) / spread) ** 2).sum(axis=1))
    order = np.argsort(distance)[:k]
    return [(rows[i][0], float(distance[i])) for i in order]


def repeat_in_real_lines(text: Lines) -> float:
    repeats = total = 0
    for line in text.lines:
        seen = set()
        for w in line:
            repeats += w in seen
            seen.add(w)
            total += 1
    return repeats / total


def halves(text: Lines) -> dict[str, Lines]:
    pages = list(dict.fromkeys(text.pages))
    out = {}
    for k, label in enumerate(("half 1", "half 2")):
        kept = set(pages[k::2])
        pairs = [(line, p) for line, p in zip(text.lines, text.pages) if p in kept]
        out[label] = Lines(f"{text.name}, {label}", [line for line, _ in pairs], [p for _, p in pairs])
    return out


def show_groups(text: Lines, starts: tuple[Units, ...]) -> None:
    m1 = merge(text, starts, "M1")[1]
    m2 = merge(text, starts, "M2")[1]
    sized = sorted(((sum(c.values()), core) for core, c in m2.items() if len(c) > 1), reverse=True)
    types = {level: len(merge(text, starts, level)[1]) for level in LEVELS}
    merged_by = Counter()
    by_d = Counter()
    rest_of_d = Counter()
    for core, words in m2.items():
        for w, c in words.items():
            if w == core:
                continue

            bench = w[0] == "d" and core[:2] == ("e", "e")
            merged_by["d + bench (sh read d e e)" if bench else cu.show(w[: len(w) - len(core)])] += c
            if w[: len(w) - len(core)] == ("d",):
                kind = "sh/ch (core e e...)" if bench else "a family (core starts with one)" if cu.canon.A_FAMILY.fullmatch(core[0]) else "rest"
                by_d[kind] += c
                if kind == "rest":
                    rest_of_d[w] += c
    print(f"\n  == {text.name}: types M0 {types['M0']}, M1 {types['M1']}, M2 {types['M2']}, M3 {types['M3']}; groups of 2+ words at M2: {len(sized)}")
    print(f"    tokens merged at M2 by start: " + ", ".join(f"{k} {c}" for k, c in merged_by.most_common()))
    total_d = sum(by_d.values())
    if total_d:
        print(f"    the d start apart ({total_d} tokens): " + ", ".join(f"{k} {c} ({c / total_d:.0%})" for k, c in by_d.most_common()) + ";  commonest of the rest: " + "  ".join(f"{cu.show(w)} {c}" for w, c in rest_of_d.most_common(8)))
    for _, core in sized[:14]:
        kept = m1.get(core, Counter())
        left = "  ".join(f"{cu.show(w)} {c}" for w, c in kept.most_common(6))
        added = Counter({w: c for w, c in m2[core].items() if w not in kept})
        right = "  ".join(f"{cu.show(w)} {c}" for w, c in added.most_common(5))
        print(f"    {cu.show(core):12} <- {left}" + (f"  |  {right}" if right else ""))


@dataclass
class Lines:
    name: str
    lines: list[list[Units]]
    pages: list[str]

    def tokens(self) -> list[Units]:
        return [w for line in self.lines for w in line]


@dataclass(frozen=True)
class DerivationRow:
    start: Units
    groups: int
    tokens: int
    share: float
    excess: float
    z: float
    z_line: float
    passed: bool
    lifts: str


@dataclass(frozen=True)
class Derivation:
    name: str
    passed: tuple[Units, ...]
    rows: list[DerivationRow]


@dataclass(frozen=True)
class Placement:
    outside: tuple[str, ...]
    vocabulary_inside: int
    spelling_inside: int
    vocabulary_z: float
    spelling_z: float


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
