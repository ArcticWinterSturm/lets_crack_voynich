"""
The decryption battery (README.md beside this file; the VM2 brief, docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md:
"Skórování odříznout od VM ... langdetect baterie, bigramy"). RemoteFox 2 Nov 2026: "primárně mě teď zajímá
dešifrovací výstup na kole 2. každému znaku pak zkoušíme hledat latinku"; "rozhodně nenapsali abecedu prostě jen
tak abcdef, na to je to moc fucky"; "latinské slovo nebude nic. bude to nějak přeházené latinské slovo".

Input     a Reading: per section (a paragraph, where the wheel's setting is one) its words, each the places of row 2
          (0..16, the seventeen signs of ring 2 in the row's order) the reading put there, or None (a slip: the word
          was not read).
Cascade   every test is cheaper than the next and runs on the top-k of the one before (README, "Kaskáda"):
  A  languages(): the log-likelihood ratio of every period language against the pooled model in the 17 classes of
     the row (bigram or trigram, box.battery.models), the alphabet laid on the row from a start in a direction (34
     ways, the best per section and language): the reference, "abeceda od startu".
  B  solve(): the free substitution place -> Latin letter (one table for the page, letters may repeat), plus per
     section a start (shift) of the row; iterated local search with restarts (coordinate ascent over all letters
     of a place at once, kicks) on the Latin trigram of the full alphabet, optionally plus a bonus per word that
     is a Latin form after the substitution.
  C  the Latin text of B and its log-likelihood per letter.
  D  the dictionary of Latin forms (held out as the models): d1 the pattern of repeated places in a word (an
     isomorph, `ille` = ABBC, invariant to any substitution: on the places, before B); d2 the sorted letters of a
     word after B (invariant to the order inside the word); d3 the sorted counts of repeated places (invariant to
     both). The share of words (3 places and more) whose form the dictionary has.
  E  segment(): the Latin text of B run together per section (the manuscript's spaces are not the plain text's,
     RemoteFox 2 Nov 2026: "asi to nebude mít mezery že?") and split into Latin forms by dynamic programming
     (log2 of a form's share, UNKNOWN_BITS a letter outside forms); the share of letters inside forms of 3 letters
     and more, and the bits per letter.
  F  word_pairs(): of the split of E, the share of neighbouring forms that are a pair of the Latin corpus (only
     over finalists: on ~100 words of f58r it is sparse; it reads the corpora, so not on the pool).
Null      every test by the same code on the reading dealt (dealt()): the places of a section dealt among its read
          words, the words' lengths, the slips and the sections kept. A test's gain = text minus null; z against the
          spread of the nulls' differences (pairs of null draws, median / MAD as lang_power). measure(null="words"):
          the read words of a section, whole, in a new order (dealt_words()): what a word holds inside stays, only
          what runs across words goes. A reading of the manuscript stands over `dealt` whatever the program (its words
          have a rigid inner order, short_programs.scoring); over `words` only an order across words does.
          `words` is blind to a cipher that keeps a plain word as a word of the cipher (the null keeps every Latin
          form the solver reads: a substitution of Latin word by word stands at z 0). Two nulls that see it:
          `inside` (shuffled_inside(): every word's places in a new order, the word as a heap of places kept) and
          `chain` (drawn_by_pairs(): every place drawn by the place before it, as the reading has them inside a
          word and over a space; the pairs of places stay, every longer shape goes).
"""

from __future__ import annotations

import math
import time
import itertools
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box import result
from box import sources
from box.control import streams
from box.battery import models
from box.plaintext import latin17

NP = latin17.NPLACE
TRANSFORMS = np.array([[(d * (p - s)) % NP for p in range(NP)] for d in (1, -1) for s in range(NP)])
ORDERS = ("bigram", "trigram")
NULLS = ("dealt", "words", "inside", "chain")
MIN_WORD = 3
UNKNOWN_BITS = -10.0
LONGEST_FORM = 16
SEED = 20261102
NULL_DRAWS = 6
LANGUAGE_NULLS = 40
RESTARTS = 4
KICKS = 20
KICK = 3
MAD = 1.4826

Word = tuple[int, ...] | None


@dataclass
class Reading:
    """Per section its words: the places of row 2 (0..16) each read word put there, None for a slip."""

    sections: list[list[Word]]

    @classmethod
    def of_letters(cls, sections: list[list[Word]], starts: list[int], directions: list[int]) -> Reading:
        """Letters of a VM run (0..16 from the alphabet's start) as places: start + direction x letter, per section."""
        out = []
        for words, s, d in zip(sections, starts, directions):
            out.append([None if w is None else tuple((s + d * x) % NP for x in w) for w in words])
        return cls(out)

    def chains(self, section: int) -> list[np.ndarray]:
        """The places of a section in runs of read words (a slip breaks the run)."""
        out, run = [], []
        for w in self.sections[section]:
            if w is None:
                if run:
                    out.append(np.array(run, dtype=np.int64))
                run = []
                continue
            run += list(w)
        if run:
            out.append(np.array(run, dtype=np.int64))
        return out

    def letters(self) -> int:
        return sum(len(w) for words in self.sections for w in words if w is not None)

    def words(self) -> list[tuple[int, ...]]:
        return [w for words in self.sections for w in words if w]

    def dealt(self, rng: np.random.Generator) -> Reading:
        """The null: a section's places dealt among its read words, the lengths and the slips kept."""
        out = []
        for words in self.sections:
            pool = np.array([x for w in words if w is not None for x in w], dtype=np.int64)
            rng.shuffle(pool)
            at, row = 0, []
            for w in words:
                if w is None:
                    row.append(None)
                    continue
                row.append(tuple(int(x) for x in pool[at : at + len(w)]))
                at += len(w)
            out.append(row)
        return Reading(out)

    def dealt_words(self, rng: np.random.Generator) -> Reading:
        """The null `words`: a section's read words, whole, dealt among the places of its read words, the slips kept."""
        out = []
        for words in self.sections:
            read = [w for w in words if w is not None]
            order = iter(rng.permutation(len(read)).tolist())
            out.append([None if w is None else read[next(order)] for w in words])
        return Reading(out)

    def shuffled_inside(self, rng: np.random.Generator) -> Reading:
        """The null `inside`: every read word's places in a new order; which places a word holds, where it stands and the slips kept."""
        return Reading([[None if w is None else tuple(int(x) for x in rng.permutation(np.array(w, dtype=np.int64))) for w in words] for words in self.sections])

    def drawn_by_pairs(self, rng: np.random.Generator) -> Reading:
        """
        The null `chain`: every place drawn by the place before it, from the places that follow it in the whole
        reading, inside a word and over a space between two words apart (pair_tables()); the first place of a
        section and after a slip from the places that stand there. The words' lengths, the slips and the sections
        kept. A place with no follower of the kind asked takes any place that follows one inside a word (over a
        space: any first place).
        """
        firsts, inside, across = self.pair_tables()
        seconds = [x for followers in inside.values() for x in followers]
        out = []
        for words in self.sections:
            row: list[Word] = []
            before = None
            for w in words:
                if w is None:
                    row.append(None)
                    before = None
                    continue

                drawn = []
                for at in range(len(w)):
                    if before is None:
                        pool = firsts
                    elif at == 0:
                        pool = across.get(before) or firsts
                    else:
                        pool = inside.get(before) or seconds
                    before = int(pool[rng.integers(len(pool))])
                    drawn.append(before)
                row.append(tuple(drawn))
            out.append(row)
        return Reading(out)

    def pair_tables(self) -> tuple[list[int], dict[int, list[int]], dict[int, list[int]]]:
        """
        The pairs of neighbouring places of the reading, every occurrence: the places that start a section or stand
        after a slip, per place the places after it inside a word, per place the places after it over a space.
        """
        firsts: list[int] = []
        inside: dict[int, list[int]] = {}
        across: dict[int, list[int]] = {}
        for words in self.sections:
            before = None
            for w in words:
                if w is None:
                    before = None
                    continue
                if not w:
                    continue

                if before is None:
                    firsts.append(w[0])
                else:
                    across.setdefault(before, []).append(w[0])
                for one, other in itertools.pairwise(w):
                    inside.setdefault(one, []).append(other)
                before = w[-1]
        return firsts, inside, across

    def null(self, kind: str, rng: np.random.Generator) -> Reading:
        """
        Raises:
            ValueError: A null that is none of NULLS.
        """
        if kind not in NULLS:
            raise ValueError(f"a null is one of {NULLS}, not {kind!r}")
        draws = {"dealt": self.dealt, "words": self.dealt_words, "inside": self.shuffled_inside, "chain": self.drawn_by_pairs}
        return draws[kind](rng)


@dataclass
class Counts:
    """The sparse n-gram counts of a section's chains: starts, the first pairs, every pair, every triple."""

    starts: tuple[np.ndarray, np.ndarray]
    first_pairs: tuple[np.ndarray, np.ndarray, np.ndarray]
    pairs: tuple[np.ndarray, np.ndarray, np.ndarray]
    triples: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]

    @classmethod
    def of(cls, chains: list[np.ndarray]) -> Counts:
        starts = [c[0] for c in chains]
        first = [c[0] * NP + c[1] for c in chains if len(c) > 1]
        pairs = np.concatenate([c[:-1] * NP + c[1:] for c in chains if len(c) > 1] or [np.zeros(0, dtype=np.int64)])
        triples = np.concatenate(
            [c[:-2] * NP * NP + c[1:-1] * NP + c[2:] for c in chains if len(c) > 2] or [np.zeros(0, dtype=np.int64)]
        )
        u, cu = np.unique(np.array(starts, dtype=np.int64), return_counts=True)
        f, cf = np.unique(np.array(first, dtype=np.int64), return_counts=True)
        p, cp = np.unique(pairs, return_counts=True)
        t, ct = np.unique(triples, return_counts=True)
        return cls(
            (u, cu.astype(float)),
            (f // NP, f % NP, cf.astype(float)),
            (p // NP, p % NP, cp.astype(float)),
            (t // (NP * NP), (t // NP) % NP, t % NP, ct.astype(float)),
        )


def languages(reading: Reading, order: str = "trigram", lang: models.Languages17 | None = None) -> tuple[np.ndarray, np.ndarray]:
    """
    Test A: per section and language the best log2 P_L / P_pooled of the section's chains over the 34 ways of laying
    the alphabet on the row (start, direction), and which way (index into TRANSFORMS). Bigram: unigram start + every
    pair; trigram: unigram start + the first pair's bigram + every triple (lang_power.ratios).

    Returns:
        values [sections, languages] (bits), ways [sections, languages].

    Raises:
        ValueError: An unknown order.
    """
    if order not in ORDERS:
        raise ValueError(f"order is one of {ORDERS}, not {order!r}")

    lang = lang or models.languages17()
    n_lang = len(lang.names)
    values = np.zeros((len(reading.sections), n_lang))
    ways = np.zeros((len(reading.sections), n_lang), dtype=np.int64)
    for s in range(len(reading.sections)):
        chains = reading.chains(s)
        if not chains:
            continue
        c = Counts.of(chains)
        u, cu = c.starts
        per_way = lang.d_uni[:, TRANSFORMS[:, u]] @ cu
        if order == "bigram":
            a, b, cnt = c.pairs
            per_way = per_way + lang.d_bi[:, TRANSFORMS[:, a] * NP + TRANSFORMS[:, b]] @ cnt
        else:
            a, b, cnt = c.first_pairs
            per_way = per_way + lang.d_bi[:, TRANSFORMS[:, a] * NP + TRANSFORMS[:, b]] @ cnt
            a, b, d, cnt = c.triples
            index = TRANSFORMS[:, a] * NP * NP + TRANSFORMS[:, b] * NP + TRANSFORMS[:, d]
            per_way = per_way + lang.d_tri[:, index] @ cnt
        ways[s] = per_way.argmax(1)
        values[s] = per_way.max(1)
    return values, ways


@dataclass
class Solution:
    """Test B: the substitution place -> letter of models.LATIN, the start (shift) of every section, the score."""

    mapping: np.ndarray
    shifts: np.ndarray
    bits: float
    letters: int
    dictionary_words: int = 0

    @property
    def per_letter(self) -> float:
        return self.bits / max(1, self.letters)

    def table(self) -> str:
        """The substitution as `place:letter` over the row's 17 places (places from 1, as the row is counted)."""
        return " ".join(f"{p + 1}:{models.LATIN[int(x)]}" for p, x in enumerate(self.mapping))

    def text(self, reading: Reading) -> list[list[str | None]]:
        """Per section per word its Latin letters (None: a slip)."""
        out = []
        for s, words in enumerate(reading.sections):
            m = self.section_map(s)
            out.append([None if w is None else "".join(models.LATIN[int(m[x])] for x in w) for w in words])
        return out

    def section_map(self, s: int) -> np.ndarray:
        return self.mapping[(np.arange(NP) - self.shifts[s]) % NP]


@dataclass
class Solver:
    """The score of a substitution on one reading (sparse counts per section), and the annealing over it."""

    reading: Reading
    shifts: bool = True
    dictionary_weight: float = 0.0
    latin: models.Latin = field(default_factory=models.latin)

    def __post_init__(self) -> None:
        self.counts = [Counts.of(self.reading.chains(s)) for s in range(len(self.reading.sections))]
        self.place_counts = [
            np.bincount([x for w in words if w is not None for x in w], minlength=NP).astype(float)
            for words in self.reading.sections
        ]
        self.n_letters = self.reading.letters()
        self.word_places = [[w for w in words if w] for words in self.reading.sections]
        self.forms = set(self.latin.forms) if self.dictionary_weight else set()

    def score(self, mapping: np.ndarray, shifts: np.ndarray) -> float:
        return float(self.scores(mapping[None], shifts[None])[0])

    def scores(self, mappings: np.ndarray, shifts: np.ndarray) -> np.ndarray:
        """
        The score of K substitutions at once: mappings [K, 17], shifts [K, sections] -> [K] (bits). log2 P(the places
        | substitution) = log2 P(the Latin letters) + log2 P(each place | its letter), the second the homophones' channel:
        a letter that n places stand for writes each of them with 1/n (without it the likeliest substitution pours
        every place into a few frequent letters).
        """
        lat = self.latin
        total = np.zeros(len(mappings))
        rows = np.arange(len(mappings))[:, None]
        homophones = np.log2(np.maximum(1, np.stack([np.bincount(m, minlength=len(models.LATIN)) for m in mappings])))
        for s, c in enumerate(self.counts):
            m = mappings[rows, (np.arange(NP)[None, :] - shifts[:, s : s + 1]) % NP]
            u, cu = c.starts
            a, b, cf = c.first_pairs
            x, y, z, ct = c.triples
            total += lat.uni[m[:, u]] @ cu + lat.bi[m[:, a], m[:, b]] @ cf + lat.tri[m[:, x], m[:, y], m[:, z]] @ ct
            total -= homophones[rows, m] @ self.place_counts[s]
        if self.dictionary_weight:
            total += self.dictionary_weight * np.array([self.dictionary_hits(mp, sh) for mp, sh in zip(mappings, shifts)])
        return total

    def dictionary_hits(self, mapping: np.ndarray, shifts: np.ndarray) -> int:
        hits = 0
        for s, words in enumerate(self.word_places):
            m = mapping[(np.arange(NP) - shifts[s]) % NP]
            hits += sum("".join(models.LATIN[int(m[x])] for x in w) in self.forms for w in words if len(w) >= MIN_WORD)
        return hits

    def anneal(self, restarts: int = RESTARTS, kicks: int = KICKS, seed: int = SEED) -> Solution:
        """
        The best of `restarts` runs of iterated local search: coordinate ascent (every place in turn takes its best
        letter of all 23, every section its best start of all 17, until nothing improves), then `kicks` times a
        kick (KICK places to random letters) and ascent again, kept when it scores higher.
        """
        rng = streams.np_rng(SEED, "solve", seed)
        n_sections = len(self.reading.sections)
        best = None
        for restart in range(restarts):
            mapping = self.frequency_start() if restart == 0 else rng.integers(0, len(models.LATIN), NP)
            shifts = np.zeros(n_sections, dtype=np.int64)
            mapping, shifts, current = self.ascend(mapping, shifts, rng)
            for _ in range(kicks):
                trial = mapping.copy()
                trial[rng.choice(NP, KICK, replace=False)] = rng.integers(0, len(models.LATIN), KICK)
                trial, trial_shifts, value = self.ascend(trial, shifts.copy(), rng)
                if value > current:
                    mapping, shifts, current = trial, trial_shifts, value
            if best is None or current > best.bits:
                hits = self.dictionary_hits(mapping, shifts) if self.dictionary_weight else 0
                best = Solution(mapping, shifts, current, self.n_letters, hits)
        return best

    def ascend(self, mapping: np.ndarray, shifts: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray, float]:
        size = len(models.LATIN)
        current = self.score(mapping, shifts)
        while True:
            improved = False
            for place in rng.permutation(NP):
                trials = np.repeat(mapping[None], size, 0)
                trials[:, place] = np.arange(size)
                values = self.scores(trials, np.repeat(shifts[None], size, 0))
                k = int(np.argmax(values))
                if values[k] > current + 1e-9:
                    mapping, current, improved = trials[k], float(values[k]), True
            if self.shifts and len(shifts) > 1:
                for s in range(1, len(shifts)):
                    trials = np.repeat(shifts[None], NP, 0)
                    trials[:, s] = np.arange(NP)
                    values = self.scores(np.repeat(mapping[None], NP, 0), trials)
                    k = int(np.argmax(values))
                    if values[k] > current + 1e-9:
                        shifts, current, improved = trials[k], float(values[k]), True
            if not improved:
                return mapping, shifts, current

    def frequency_start(self) -> np.ndarray:
        """The places by frequency onto the Latin letters by frequency (the classic first guess)."""
        counts = np.bincount([x for w in self.reading.words() for x in w], minlength=NP)
        letters = np.argsort(-self.latin.uni)
        out = np.zeros(NP, dtype=np.int64)
        for rank, place in enumerate(np.argsort(-counts, kind="stable")):
            out[place] = letters[rank]
        return out


def solve(reading: Reading, restarts: int = RESTARTS, kicks: int = KICKS, seed: int = SEED, shifts: bool = True, dictionary_weight: float = 0.0) -> Solution:
    """Test B on one reading (Solver.anneal)."""
    return Solver(reading, shifts, dictionary_weight).anneal(restarts, kicks, seed)


def isomorph(word: tuple) -> tuple[int, ...]:
    """The pattern of repeats: per element the order of its first occurrence (`ille` -> 0 1 1 2)."""
    first: dict = {}
    return tuple(first.setdefault(x, len(first)) for x in word)


def repeats(word: tuple) -> tuple[int, ...]:
    """The sorted counts of repeated elements (`ille` -> 2 1 1)."""
    return tuple(sorted(np.unique(np.array(word), return_counts=True)[1].tolist(), reverse=True))


@dataclass
class Dictionary:
    """The Latin forms folded into the 17 classes: their isomorphs (with how many forms), alphagrams, repeat counts."""

    patterns: dict[tuple[int, ...], int]
    alphagrams: set[tuple[int, ...]]
    counts: set[tuple[int, ...]]

    @classmethod
    def of(cls, forms: dict[str, int]) -> Dictionary:
        folded = {tuple(latin17.fold(w)) for w in forms}
        folded = {w for w in folded if len(w) >= MIN_WORD}
        patterns: dict[tuple[int, ...], int] = {}
        for w in folded:
            key = isomorph(w)
            patterns[key] = patterns.get(key, 0) + 1
        return cls(patterns, {tuple(sorted(w)) for w in folded}, {repeats(w) for w in folded})


_DICTIONARY: list[Dictionary] = []


def dictionary() -> Dictionary:
    if not _DICTIONARY:
        _DICTIONARY.append(Dictionary.of(models.latin().forms))
    return _DICTIONARY[0]


def d1_isomorphs(reading: Reading) -> tuple[float, float]:
    """Test d1 on the places: the share of words (MIN_WORD and more) whose isomorph is a Latin form's, mean log10 forms."""
    d = dictionary()
    words = [w for w in reading.words() if len(w) >= MIN_WORD]
    found = [d.patterns.get(isomorph(w), 0) for w in words]
    hits = [n for n in found if n]
    return len(hits) / max(1, len(words)), float(np.mean(np.log10(hits))) if hits else 0.0


def d2_alphagrams(reading: Reading, solution: Solution) -> float:
    """Test d2 after B: the share of words whose sorted letters (folded to 17 classes) are a Latin form's."""
    d = dictionary()
    words = [w for section in solution.text(reading) for w in section if w and len(w) >= MIN_WORD]
    return sum(tuple(sorted(latin17.fold(w))) in d.alphagrams for w in words) / max(1, len(words))


def d3_repeats(reading: Reading) -> float:
    """Test d3 on the places: the share of words whose sorted repeat counts are a Latin form's."""
    d = dictionary()
    words = [w for w in reading.words() if len(w) >= MIN_WORD]
    return sum(repeats(w) in d.counts for w in words) / max(1, len(words))


@dataclass
class Segments:
    """Test E on one text: the forms of the best split, the share of letters inside forms of MIN_WORD and more, bits."""

    words: list[list[str]]
    covered: float
    bits_per_letter: float


_FORM_BITS: list[dict[str, float]] = []


def form_bits() -> dict[str, float]:
    if not _FORM_BITS:
        forms = models.latin().forms
        total = sum(forms.values())
        _FORM_BITS.append({w: math.log2(n / total) for w, n in forms.items()})
    return _FORM_BITS[0]


def segment(solution: Solution, reading: Reading) -> Segments:
    """Test E: every section's Latin letters run together (slips break the run), split by dynamic programming."""
    bits = form_bits()
    out, covered, letters, total = [], 0, 0, 0.0
    for section in solution.text(reading):
        runs, run = [], ""
        for w in section:
            if w is None:
                runs.append(run)
                run = ""
                continue
            run += w
        runs.append(run)
        words: list[str] = []
        for text in (r for r in runs if r):
            value, split = split_forms(text, bits)
            total += value
            letters += len(text)
            covered += sum(len(w) for w in split if w in bits and len(w) >= MIN_WORD)
            words += split
        out.append(words)
    return Segments(out, covered / max(1, letters), total / max(1, letters))


def split_forms(text: str, bits: dict[str, float]) -> tuple[float, list[str]]:
    """The best split of `text` into forms and single unknown letters (UNKNOWN_BITS each), its log2 value."""
    n = len(text)
    best = np.full(n + 1, -np.inf)
    back = np.zeros(n + 1, dtype=np.int64)
    best[0] = 0.0
    for end in range(1, n + 1):
        best[end], back[end] = best[end - 1] + UNKNOWN_BITS, end - 1
        for start in range(max(0, end - LONGEST_FORM), end - 1):
            value = bits.get(text[start:end])
            if value is not None and best[start] + value > best[end]:
                best[end], back[end] = best[start] + value, start
    words, at = [], n
    while at > 0:
        words.append(text[back[at] : at])
        at = int(back[at])
    return float(best[n]), words[::-1]


_PAIRS: list[set[tuple[str, str]]] = []


def corpus_pairs() -> set[tuple[str, str]]:
    """Neighbouring word pairs of the Latin corpus (box.sources.corpora, the held-out text out); read once, locally."""
    if not _PAIRS:
        pairs: set[tuple[str, str]] = set()
        for line in sources.corpora.words("latin", tokenizer="model", held_out=models.HELD_OUT["latin"]):
            words = [models.latin_letters(w) for w in line]
            pairs.update(zip(words, words[1:]))
        _PAIRS.append(pairs)
    return _PAIRS[0]


def word_pairs(segments: Segments) -> float:
    """Test F: the share of neighbouring forms of E (both forms of MIN_WORD letters and more) that the corpus has as a pair."""
    pairs = corpus_pairs()
    bits = form_bits()
    found = total = 0
    for words in segments.words:
        for a, b in zip(words, words[1:]):
            if a in bits and b in bits and len(a) >= MIN_WORD and len(b) >= MIN_WORD:
                total += 1
                found += (a, b) in pairs
    return found / total if total else 0.0


@dataclass
class Measured:
    """One test on the reading and on its nulls: the value, the nulls' values, gain and z."""

    name: str
    value: float
    nulls: list[float]

    @property
    def gain(self) -> float:
        return self.value - float(np.mean(self.nulls))

    @property
    def z(self) -> float:
        return z_against(self.value, np.array(self.nulls))


def z_against(value: float, nulls: np.ndarray) -> float:
    """
    The gain over the nulls' median in units of the nulls' sigma, estimated from the median of their absolute
    pairwise differences (Shamos): a difference of two draws spreads sigma times sqrt(2), so that is divided out, and
    the absolute value makes it independent of the order of the nulls.
    """
    if len(nulls) < 2:
        return float("nan")
    diffs = np.array([abs(a - b) for a, b in itertools.combinations(nulls, 2)])
    scale = MAD * float(np.median(diffs)) / np.sqrt(2)
    return (value - float(np.median(nulls))) / scale if scale > 0 else float("nan")


@dataclass
class Battery:
    """Every test of the cascade on one reading and its NULL_DRAWS dealt nulls (run())."""

    reading: Reading
    measured: dict[str, Measured]
    best_language: str
    solution: Solution
    seconds: dict[str, float]
    split: Segments


def measure(
    reading: Reading,
    null_draws: int = NULL_DRAWS,
    seed: int = SEED,
    restarts: int = RESTARTS,
    kicks: int = KICKS,
    language: str | None = None,
    pairs: bool = False,
    shifts: bool = True,
    null: str = "dealt",
) -> Battery:
    """
    The whole cascade on one reading (no top-k here: the caller chose this reading). A: the trigram ratio of the best
    language (or `language`) and of Latin; B/C: the Latin log-likelihood per letter after the solver; D: d1 d2 d3;
    each on the reading and on null_draws nulls (`null`, one of NULLS) with the same code. shifts: the solver may
    start the row anew in every section (off where the sections share one key, and where they are many: the solver
    tries every start of every section against every other).
    """
    lang = models.languages17()
    rng = streams.np_rng(SEED, "null", seed)
    nulls = [reading.null(null, rng) for _ in range(null_draws)]
    seconds: dict[str, float] = {}
    out: dict[str, Measured] = {}

    started = time.perf_counter()
    text_a = languages(reading, "trigram", lang)[0].sum(0)
    language_rng = streams.np_rng(SEED, "language null", seed)
    null_a = np.array([languages(reading.null(null, language_rng), "trigram", lang)[0].sum(0) for _ in range(LANGUAGE_NULLS)])
    seconds["A"] = (time.perf_counter() - started) / (1 + LANGUAGE_NULLS)
    z_by_language = np.array([z_against(text_a[j], null_a[:, j]) for j in range(len(lang.names))])
    k = lang.index(language) if language else int(np.nanargmax(z_by_language))
    latin_k = lang.index("latin")
    out["A_best"] = Measured(f"A trigram {lang.names[k]}", float(text_a[k]), null_a[:, k].tolist())
    out["A_latin"] = Measured("A trigram latin", float(text_a[latin_k]), null_a[:, latin_k].tolist())

    started = time.perf_counter()
    solution = solve(reading, restarts, kicks, seed, shifts)
    null_solutions = [solve(n, restarts, kicks, seed + 1 + j, shifts) for j, n in enumerate(nulls)]
    seconds["B"] = (time.perf_counter() - started) / (1 + null_draws)
    out["C_latin"] = Measured("C Latin bits per letter", solution.per_letter, [s.per_letter for s in null_solutions])

    started = time.perf_counter()
    d1 = d1_isomorphs(reading)
    null_d1 = [d1_isomorphs(n) for n in nulls]
    out["d1"] = Measured("d1 isomorphs in the dictionary", d1[0], [x[0] for x in null_d1])
    out["d1_forms"] = Measured("d1 mean log10 forms per isomorph", d1[1], [x[1] for x in null_d1])
    out["d2"] = Measured("d2 alphagrams in the dictionary", d2_alphagrams(reading, solution), [d2_alphagrams(n, s) for n, s in zip(nulls, null_solutions)])
    out["d3"] = Measured("d3 repeat counts in the dictionary", d3_repeats(reading), [d3_repeats(n) for n in nulls])
    seconds["D"] = (time.perf_counter() - started) / (1 + null_draws)

    started = time.perf_counter()
    split = segment(solution, reading)
    null_split = [segment(s, n) for n, s in zip(nulls, null_solutions)]
    seconds["E"] = (time.perf_counter() - started) / (1 + null_draws)
    out["E_covered"] = Measured("E letters inside Latin forms", split.covered, [x.covered for x in null_split])
    out["E_bits"] = Measured("E split bits per letter", split.bits_per_letter, [x.bits_per_letter for x in null_split])
    if pairs:
        started = time.perf_counter()
        corpus_pairs()
        seconds["F_load"] = time.perf_counter() - started
        started = time.perf_counter()
        out["F_pairs"] = Measured("F neighbouring forms a corpus pair", word_pairs(split), [word_pairs(x) for x in null_split])
        seconds["F"] = (time.perf_counter() - started) / (1 + null_draws)
    return Battery(reading, out, lang.names[k], solution, seconds, split)


def run(reading: Reading, name: str = "decrypt", banner: str = "", **kwargs) -> result.Result:
    """The cascade on one reading as a box.result.Result (a description: no control decides here)."""
    b = measure(reading, **kwargs)
    numbers = []
    for key, m in b.measured.items():
        numbers += [
            result.Number(f"{key}_value", round(m.value, 4), "", m.name),
            result.Number(f"{key}_gain", round(m.gain, 4), "", f"{m.name}: text minus the nulls' mean"),
            result.Number(f"{key}_z", round(m.z, 3), "z", f"{m.name}: z against the nulls"),
        ]
    c = b.measured["C_latin"]
    c, a, d1 = b.measured["C_latin"], b.measured["A_best"], b.measured["d1"]
    cz = result.czech
    sentence = (
        f"Čtení {b.reading.letters()} míst řady; nejlepší jazyk ve 17 třídách {b.best_language} (z {cz(a.z)}), "
        f"latina po volné záměně {cz(c.value)} bitu na písmeno proti nule {cz(float(np.mean(c.nulls)))} (z {cz(c.z)}), "
        f"izomorfy ve slovníku {cz(d1.value)} proti {cz(float(np.mean(d1.nulls)))}."
    )
    return result.Result(
        name=name,
        title="Dešifrovací baterie",
        question="Čte se posloupnost míst řady jako jazyk, po volné záměně jako latina, a mají slova tvar latinských slov?",
        sentence=sentence,
        numbers=tuple(numbers),
        null=f"Místa odstavce rozdaná mezi jeho přečtená slova ({len(next(iter(b.measured.values())).nulls)}×), stejný kód.",
        check=result.Check(None, "popis jednoho čtení; kontrola je zasazená latina v testech baterie"),
        verdict=result.DESCRIPTION,
        reads="místa řady (17 znaků kola 2) po slovech a odstavcích",
        banner=banner,
    )


def latin_words(n_letters: int, skip: int = 300) -> list[tuple[int, ...]]:
    """Words of the held-out Latin text (latin17.PLANT_TEXT) in the 17 classes, about n_letters letters, after `skip` words."""
    out, count = [], 0
    for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        for word in line:
            folded = tuple(latin17.fold(word))
            if not folded:
                continue
            if skip:
                skip -= 1
                continue
            out.append(folded)
            count += len(folded)
            if count >= n_letters:
                return out
    raise ValueError(f"{latin17.PLANT_TEXT} has fewer than {n_letters} letters after {skip} words")


def latin_plant(seed: int, letters: int = 500, shifts: tuple[int, ...] = (0, 5, 11), shares: tuple[int, ...] = (135, 94, 144)) -> tuple[Reading, list[list[tuple[int, ...]]]]:
    """
    The held-out Latin written by a substitution class -> place (a random permutation), in sections of the given
    shares (f58r's words per paragraph), each section's row started at its shift: the reading and the plain words.
    """
    perm = np.random.default_rng(seed).permutation(NP)
    words = iter(latin_words(letters + 40))
    sections, truth = [], []
    for share, shift in zip(shares, shifts):
        section, plain, count = [], [], 0
        while count < letters * share // sum(shares):
            w = next(words)
            section.append(tuple(int((perm[x] + shift) % NP) for x in w))
            plain.append(w)
            count += len(w)
        sections.append(section)
        truth.append(plain)
    return Reading(sections), truth


def letters_back(reading: Reading, solution: Solution, truth: list[list[tuple[int, ...]]]) -> float:
    """The share of plain letters (17 classes) the solution's Latin gives back, word by word."""
    good = total = 0
    for section, plain in zip(solution.text(reading), truth):
        for word, true in zip(section, plain):
            if word is not None:
                good += sum(a == b for a, b in zip(latin17.fold(word), true))
            total += len(true)
    return good / max(1, total)
