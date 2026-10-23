"""
Does one word tell something about the next, as in a language? (RemoteFox, 23 Oct 2026: put it everywhere, even
where it should not be, just to verify; a goulash of half-words still gives a language away when one word says
something about the next. In the manuscript whole words are not predicted, the seam is only one unit wide, so a
true decipherment would show as a jump.)

Measure  word_link(lines): the mutual information (bits, plug-in) of two neighbouring words inside a line (a
         first-order Markov chain over the line; = the drop of the conditional entropy of the next word), in
         VARIANTS: word (whole words), inner (the word without its first and last unit: the edges carry the seam;
         a word of at most two units is the empty inner), core (two units off each side: on the manuscript the
         seam reaches the second unit, 2nd-last -> 2nd z 38 in hands 2+3, and inner carries it, +0.058 z 6; core
         +0.006 z 1.3), length (the word's length in units), top (the TOP
         commonest words of the text, every other word one class). And predict: the share of neighbouring pairs
         whose next word is the commonest successor of the word before (leave-one-out: the pair itself not
         counted; ties shared; only words seen at least twice on the left): the predictability of the next word in
         per cent, the plain face of "100 % = garbage". A None in a line splits it (a word the reader gave no
         turn).
Null     on the SAME text: the words of every line permuted (each line keeps its length and its words), DRAWS
         draws; excess = observed - mean null, z = excess / sd of the null. Plug-in MI on sparse words is far
         above zero by itself; only the excess means anything. null="seam" (for the manuscript; the measuring rules:
         a null keeps what is known, and the seam is) replaces every word by a random word of the text with the
         same first and last unit (order_beyond_seam.seam_shuffle without pages): the seam stays bit by bit, the
         excess is what the words carry beyond it.
Guard    (RemoteFox 23 Oct: degenerate outputs like `aiai aiaia aiai`, `iiiii`, `_ n e n n` came out "readable"
         before; a period breaks under the in-line permutation and stands far above the null) diversity(lines):
         word entropy, types per token, share of the commonest word; and language_band(lines): the same measures
         on texts of data/period of the SAME shape (every language of LANGUAGES, WINDOWS windows at random
         offsets, two cuts: natural words filling the lines' word counts, and the letter stream recut into the
         tested text's word lengths, position by position, a goulash of the same lengths; an empty word counts
         one letter, else a reading of mostly empty words brings its own degenerate band); the band is the min and
         max over them widened by SLACK of its width on both sides (the bare min and max of 54 samples cut a fresh
         window of a language in about one text of ten); the diversity's band by a factor, DIVERSITY_FACTOR: entropy
         and types per token down to the lowest language's / 2, the commonest word's share up to the highest x 2 (a
         read Latin plant of 600 words had et at 0.117 against a high end of 0.115 with the additive slack; the
         degenerate readings stand at 0.4 to 0.86 and 0.7 to 2.3 bits; an additive slack over a band that spans
         natural words and one-letter goulash, 4 to 13 bits, went below zero). classify():
           degenerate  diversity under the band (entropy or types per token below its low end, or the commonest
                       word's share above its high end): never promoted, whatever the link;
           garbage     the predictability (observed) or the excess of word, inner, core or top above the band's high
                       end (RemoteFox: when you see something like 100 %, you know it is garbage): ignored;
           language    the excess of word, inner, core or top with z >= Z_MIN and inside the band;
           none        otherwise.
         The length variant is printed, never classified: a reader's word lengths follow the cipher words.
What it cannot see: the measure is invariant to any relabelling of the words, so a monoalphabetic key (a
         bijection cells -> letters) changes nothing; a wrong key that merges letters changes it little. What
         destroys it is a wrong STATE (turn, setting): the same plain word read differently at different places.
         The check (word_link_check.py) shows both axes.

Library only; the check, the manuscript and the retro reading are in word_link_check.py.
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from typing import Hashable
from typing import Iterable
from typing import Sequence

from language_model import WORD
from language_model import FOLDS
from language_model import strip_diacritics

VARIANTS = ("word", "inner", "core", "length", "top", "predict")
CLASSIFIED = ("word", "inner", "core", "top")
DIVERSITY = ("entropy", "types", "top_share")
LANGUAGES = ("latin", "castilian", "enhg", "frm", "italianmed", "me", "mhg", "occitan", "oldczech")
CUTS = ("natural", "recut")
TOP = 20
DRAWS = 20
WINDOWS = 3
Z_MIN = 3.0
SLACK = 0.25
DIVERSITY_FACTOR = 2.0
PERIOD_CHARS = 400_000
OTHER = "*"

Word = Sequence[Hashable]
Lines = Sequence[Sequence[Word | None]]


def word_link(lines: Lines, variants: Sequence[str] = VARIANTS, draws: int = DRAWS, seed: int = 0, top: int = TOP, null: str = "line") -> dict[str, Link]:
    """
    The link of every variant on `lines` against the in-line permutation of the same lines.

    Args:
        lines: lines of words; a word is any sequence of units (a string or a tuple), None splits the line.
        variants: names from VARIANTS.
        draws: permutations of the null.
        seed: the null's generator.
        top: the number of classes of the top variant.
        null: "line" (the words of a line permuted) or "seam" (every word swapped for one with its edges).

    Returns:
        variant -> Link.
    """
    segments = split_lines(lines)
    tokens = {v: tokens_of(segments, v, top) for v in variants}
    statistic = {v: predictability if v == "predict" else mutual_information for v in variants}
    observed = {v: statistic[v](neighbour_pairs(tokens[v])) for v in variants}
    if null not in ("line", "seam"):
        raise ValueError(f"null {null!r}: line or seam")
    rng = random.Random(seed)
    nulls: dict[str, list[float]] = {v: [] for v in variants}
    for _ in range(draws):
        if null == "seam":
            swapped = seam_swapped(segments, rng)
            drawn = {v: tokens_of(swapped, v, top) for v in variants}
        else:
            orders = [rng.sample(range(len(s)), len(s)) for s in segments]
            drawn = {v: [[row[i] for i in order] for row, order in zip(tokens[v], orders)] for v in variants}
        for v in variants:
            nulls[v].append(statistic[v](neighbour_pairs(drawn[v])))

    pairs = sum(max(0, len(s) - 1) for s in segments)
    return {v: Link(observed[v], *mean_and_sd(nulls[v]), pairs) for v in variants}


def seam_swapped(segments: list[list[Word]], rng: random.Random) -> list[list[Word]]:
    """Every word replaced by a word of the text with the same first and last unit, drawn without replacement."""
    pools: dict[tuple, list[Word]] = {}
    for s in segments:
        for w in s:
            pools.setdefault(edges(w), []).append(w)
    for pool in pools.values():
        rng.shuffle(pool)
    return [[pools[edges(w)].pop() for w in s] for s in segments]


def edges(word: Word) -> tuple:
    return (word[0], word[-1]) if len(word) else ()


def mean_and_sd(values: list[float]) -> tuple[float, float]:
    """Mean and sd of the finite values (a statistic is nan on a text without pairs); nan when too few."""
    xs = [x for x in values if math.isfinite(x)]
    return (statistics.fmean(xs) if xs else math.nan, statistics.stdev(xs) if len(xs) > 1 else math.nan)


def split_lines(lines: Lines) -> list[list[Word]]:
    """Every line cut at its None words into runs of words; runs of one word kept (they carry no pair)."""
    out: list[list[Word]] = []
    for line in lines:
        run: list[Word] = []
        for w in line:
            if w is None:
                out.append(run)
                run = []
                continue
            run.append(w)
        out.append(run)
    return [run for run in out if run]


def tokens_of(segments: list[list[Word]], variant: str, top: int = TOP) -> list[list[Hashable]]:
    if variant in ("word", "predict"):
        return [[as_key(w) for w in s] for s in segments]
    if variant == "inner":
        return [[as_key(w[1:-1]) if len(w) > 2 else () for w in s] for s in segments]
    if variant == "core":
        return [[as_key(w[2:-2]) if len(w) > 4 else () for w in s] for s in segments]
    if variant == "length":
        return [[len(w) for w in s] for s in segments]
    if variant == "top":
        counts = Counter(as_key(w) for s in segments for w in s)
        kept = {w for w, _ in counts.most_common(top)}
        return [[as_key(w) if as_key(w) in kept else OTHER for w in s] for s in segments]
    raise ValueError(f"variant {variant!r}: one of {VARIANTS}")


def as_key(word: Word) -> Hashable:
    return word if isinstance(word, (str, tuple)) else tuple(word)


def neighbour_pairs(token_lines: Iterable[Sequence[Hashable]]) -> Counter:
    pairs: Counter = Counter()
    for row in token_lines:
        pairs.update(zip(row, row[1:]))
    return pairs


def mutual_information(pairs: Counter) -> float:
    """Plug-in mutual information (bits) of the left and right member of the pairs."""
    n = sum(pairs.values())
    if not n:
        return math.nan
    left: Counter = Counter()
    right: Counter = Counter()
    for (a, b), c in pairs.items():
        left[a] += c
        right[b] += c
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in pairs.items())


def predictability(pairs: Counter) -> float:
    """The share of pairs whose right member is the commonest right member of its left one, leave-one-out (module)."""
    successors: dict[Hashable, Counter] = {}
    for (a, b), c in pairs.items():
        successors.setdefault(a, Counter())[b] += c
    hits = 0.0
    n = 0
    for counts in successors.values():
        if sum(counts.values()) < 2:
            continue
        ranked = counts.most_common()
        for b, c in ranked:
            n += c
            rest = [k for x, k in ranked if x != b]
            best_other = max(rest, default=0)
            own = c - 1
            if own > best_other:
                hits += c
            elif own == best_other and own > 0:
                hits += c / (1 + rest.count(best_other))
    return hits / n if n else math.nan


def diversity(lines: Lines) -> dict[str, float]:
    """Word entropy (bits, plug-in), types per token and the share of the commonest word, over whole words."""
    counts = Counter(as_key(w) for s in split_lines(lines) for w in s)
    n = sum(counts.values())
    if not n:
        return {"entropy": math.nan, "types": math.nan, "top_share": math.nan}
    entropy = -sum(c / n * math.log2(c / n) for c in counts.values())
    return {"entropy": entropy, "types": len(counts) / n, "top_share": counts.most_common(1)[0][1] / n}


def language_band(lines: Lines, groups: Sequence[str] = LANGUAGES, windows: int = WINDOWS, draws: int = DRAWS, seed: int = 0) -> Band:
    """
    The band of the excess of every variant and of the diversity over period texts of the shape of `lines`.

    Args:
        lines: the tested text; its words per line and its word lengths (units) are the shape.
        groups: languages of data/period (the part of the file name before the first `_`).
        windows: random windows per language and cut.
        draws: permutations of the null for every period text.
        seed: the windows' and nulls' generator.

    Returns:
        Band over len(groups) * windows * 2 texts.
    """
    shape = [[max(1, len(w)) for w in s] for s in split_lines(lines)]
    rng = random.Random(seed)
    samples: list[Sample] = []
    for group in groups:
        words = period_words(group)
        for _ in range(windows):
            for cut in CUTS:
                text = period_text(words, shape, cut, rng)
                link = word_link(text, VARIANTS, draws, rng.randrange(1 << 30))
                samples.append(Sample(group, cut, {v: band_value(v, link[v]) for v in VARIANTS}, diversity(text)))
    return Band(samples)


def band_value(variant: str, link: Link) -> float:
    """What the band holds for a variant: the observed predictability, the excess of every MI variant."""
    return link.observed if variant == "predict" else link.excess


def period_text(words: list[str], shape: list[list[int]], cut: str, rng: random.Random) -> list[list[str]]:
    """A window of the language in `shape`: natural words filling the lines' word counts, or the letters recut into its word lengths."""
    n_words = sum(len(row) for row in shape)
    if cut == "natural":
        at = rng.randrange(max(1, len(words) - n_words))
        flat = words[at : at + n_words]
        flat += words[: n_words - len(flat)]
        out, i = [], 0
        for row in shape:
            out.append(flat[i : i + len(row)])
            i += len(row)
        return out

    n_letters = sum(sum(row) for row in shape)
    at = rng.randrange(max(1, len(words) - n_letters))
    stream = "".join(words[at : at + n_letters])
    while len(stream) < n_letters:
        stream += "".join(words[: n_letters - len(stream)])
    out, i = [], 0
    for row in shape:
        line = []
        for k in row:
            line.append(stream[i : i + k])
            i += k
        out.append(line)
    return out


_PERIOD: dict[str, list[str]] = {}


def period_words(group: str) -> list[str]:
    """
    The words of the group's texts in data/period, medieval fold, no diacritics: an equal share of PERIOD_CHARS
    from the start of every file, so the windows span the genres (the first files of latin alone are hexameters,
    whose word link is ~0 on a few thousand words, and a glossary, whose link is high).
    """
    if group not in _PERIOD:
        fold = FOLDS["medieval"]
        paths = sorted(Path("period").glob(f"{group}_*.txt"))
        share = PERIOD_CHARS // max(1, len(paths))
        words: list[str] = []
        for path in paths:
            with path.open(errors="ignore") as f:
                text = f.read(share)
            words += ["".join(fold.get(c, c) for c in w) for w in WORD.findall(strip_diacritics(text.lower()))]
        if not words:
            raise ValueError(f"no words for group {group!r} in period/")
        _PERIOD[group] = words
    return _PERIOD[group]


def classify(link: dict[str, Link], div: dict[str, float], band: Band, z_min: float = Z_MIN) -> str:
    """degenerate / garbage / language / none (module docstring)."""
    lo, hi = band.low, band.high
    if div["entropy"] < lo["entropy"] or div["types"] < lo["types"] or div["top_share"] > hi["top_share"]:
        return "degenerate"
    classified = [v for v in CLASSIFIED if v in link]
    if any(link[v].excess > hi[v] for v in classified) or ("predict" in link and link["predict"].observed > hi["predict"]):
        return "garbage"
    if any(link[v].z >= z_min and link[v].excess >= lo[v] for v in classified):
        return "language"
    return "none"


def judge(lines: Lines, band: Band | None = None, draws: int = DRAWS, seed: int = 0, band_windows: int = WINDOWS, band_draws: int = DRAWS) -> Verdict:
    """word_link, diversity and the class of `lines`; the band of its own shape unless given."""
    link = word_link(lines, VARIANTS, draws, seed)
    div = diversity(lines)
    if band is None:
        band = language_band(lines, windows=band_windows, draws=band_draws, seed=seed)
    return Verdict(link, div, band, classify(link, div, band))


def record_fields(verdict: Verdict) -> dict:
    """The verdict as flat JSON fields of a record (wl_ prefix), rounded."""
    out: dict = {"wl_class": verdict.label}
    for v, link in verdict.link.items():
        out[f"wl_{v}"] = round(band_value(v, link), 4)
        out[f"wl_{v}_z"] = round(link.z, 2) if math.isfinite(link.z) else None
        out[f"wl_{v}_band"] = [round(verdict.band.low[v], 4), round(verdict.band.high[v], 4)]
    for k, x in verdict.div.items():
        out[f"wl_div_{k}"] = round(x, 4)
    return out


def describe(verdict: Verdict) -> str:
    """One line: the class, every variant's excess (z) [band], the diversity [band]."""
    parts = [f"word link {verdict.label}:"]
    for v, link in verdict.link.items():
        parts.append(f"{v} {band_value(v, link):+.3f} (z {link.z:.1f}) [{verdict.band.low[v]:+.3f}, {verdict.band.high[v]:+.3f}]")
    for k in DIVERSITY:
        parts.append(f"{k} {verdict.div[k]:.3f} [{verdict.band.low[k]:.3f}, {verdict.band.high[k]:.3f}]")
    return " | ".join(parts)


@dataclass(frozen=True)
class Link:
    observed: float
    null: float
    null_sd: float
    pairs: int

    @property
    def excess(self) -> float:
        return self.observed - self.null

    @property
    def z(self) -> float:
        if not self.null_sd or self.null_sd != self.null_sd:
            return math.inf if self.excess > 0 else 0.0
        return self.excess / self.null_sd


@dataclass(frozen=True)
class Sample:
    group: str
    cut: str
    value: dict[str, float]
    div: dict[str, float]


class Band:
    """The low and high end (raw, and widened: SLACK for the link, DIVERSITY_FACTOR for the diversity) of every measure over period samples."""

    def __init__(self, samples: list[Sample]) -> None:
        self.samples = samples
        values = {v: [s.value[v] for s in samples] for v in VARIANTS} | {k: [s.div[k] for s in samples] for k in DIVERSITY}
        values = {k: [x for x in xs if x == x] for k, xs in values.items()}
        self.raw_low = {k: min(xs, default=math.nan) for k, xs in values.items()}
        self.raw_high = {k: max(xs, default=math.nan) for k, xs in values.items()}
        width = {k: SLACK * (self.raw_high[k] - self.raw_low[k]) for k in values}
        self.low = {k: self.raw_low[k] / DIVERSITY_FACTOR if k in DIVERSITY else self.raw_low[k] - width[k] for k in values}
        self.high = {k: self.raw_high[k] * DIVERSITY_FACTOR if k in DIVERSITY else self.raw_high[k] + width[k] for k in values}


@dataclass(frozen=True)
class Verdict:
    link: dict[str, Link]
    div: dict[str, float]
    band: Band
    label: str
