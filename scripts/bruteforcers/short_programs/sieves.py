"""
The third sieve of item 10 (Fable 6 Nov 2026, the gate for every next proposal): the shape of a plant, not its content.
RemoteFox 6 Nov 2026: Voynichese can be read aloud, has the rhythm of a language without being one, "imho je to právě
tím, jak to řeže ty slova z kola"; sign by sign would give `kllmt`, a cut gives `qokal`. Latin in 17 classes is written
through a program (one setting per paragraph; the scribe's choice among the pieces of a letter, its quarter or its
point, at random; no filler, no slips; words shaped by the glyph lengths of the page's words: pieces are added until
the word is as long or longer), and compared with the manuscript on shape alone (shape()):
  real_words    share of plant word tokens that are a word type of the manuscript (hands 1 to 3, his reading where it is)
  bigrams       share of glyph bigrams inside plant words that the manuscript writes at least MIN_BIGRAM times
  q_initial     of the plant's q glyphs, the share at the start of a word (the manuscript: nearly all)
  starts, ends  share of plant words whose first (last) glyph is among the manuscript's TOP most frequent first (last)
  babble        share of neighbouring plant words equal or one glyph apart (the manuscript: f58r 0.05, f66r 0.04)
  left_out      share of Latin letters the program could not write under the setting
Null: the same Latin glyph by glyph through a random substitution of the 17 classes onto the manuscript's 17 most
frequent glyphs (`kllmt`, kllmt_plant). From Fable's ~/.cache/fable_kola/plant_shape.py (7 Nov 2026), the same rules,
here as the component the measurements share; span books (a piece runs to the next letter's thread) are written by
spans.write, the copies the scribe's choice.
"""

from __future__ import annotations

import re
import random
import collections
from dataclasses import dataclass

import numpy as np

from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

GLYPH = re.compile(r"@\d+;|c[ktpf]h|ch|sh|[a-z]")
BENCH = {"[k]": "ckh", "[t]": "cth", "[p]": "cph", "[f]": "cfh"}
MIN_BIGRAM = 5
TOP = 5
SEEDS = (1, 2, 3)
PLAIN_LETTERS = 20000


@dataclass
class Reference:
    """The manuscript's word types, frequent glyph bigrams and most frequent first and last glyphs."""

    types: set[str]
    bigrams: set[tuple[str, str]]
    starts: list[str]
    ends: list[str]

    @classmethod
    def of(cls, words: list[str]) -> Reference:
        glyphed = [glyphs_of(w) for w in words]
        bigrams = collections.Counter(b for g in glyphed for b in zip(g, g[1:]))
        starts = collections.Counter(g[0] for g in glyphed if g)
        ends = collections.Counter(g[-1] for g in glyphed if g)
        return cls(
            set(words),
            {b for b, n in bigrams.items() if n >= MIN_BIGRAM},
            [g for g, _ in starts.most_common(TOP)],
            [g for g, _ in ends.most_common(TOP)],
        )

    @classmethod
    def manuscript(cls) -> Reference:
        """Hands 1 to 3 (box.sources, his reading where there is one)."""
        words = []
        for page in sources.pages(hands="123"):
            for paragraph in page.paragraphs:
                for line in paragraph:
                    words += [w.written for w in line]
        return cls.of(words)

    def frequent_glyphs(self, n: int = st.NP) -> list[str]:
        counts = collections.Counter(g for w in self.types for g in glyphs_of(w))
        return [g for g, _ in counts.most_common(n)]


def glyphs_of(word: str) -> tuple[str, ...]:
    return tuple(GLYPH.findall(word))


def page_lengths(page: str) -> list[list[int]]:
    """Per paragraph of the page (reading.manuscript_words) the glyph length of every word."""
    return [
        [len(glyphs_of(w.written)) for w in paragraph]
        for paragraph in rd.manuscript_words(page)
    ]


def shape(words: list[tuple[str, ...]], reference: Reference, left_out: float) -> dict:
    """The shape of a plant's words (module); a bench unit [X] as the glyph cXh."""
    words = [tuple(BENCH.get(g, g) for g in w) for w in words if w]
    strings = ["".join(w) for w in words]
    bigrams = [b for w in words for b in zip(w, w[1:])]
    q_total = sum(g == "q" for w in words for g in w)
    q_first = sum(w[0] == "q" for w in words)
    babble = sum(near(a, b) for a, b in zip(words, words[1:]))
    return {
        "words": len(words),
        "real_words": round(sum(s in reference.types for s in strings) / len(words), 3),
        "bigrams": round(
            sum(b in reference.bigrams for b in bigrams) / max(1, len(bigrams)), 3
        ),
        "q_initial": round(q_first / q_total, 3) if q_total else None,
        "q_per_word": round(q_total / len(words), 3),
        "starts": round(sum(w[0] in reference.starts for w in words) / len(words), 3),
        "ends": round(sum(w[-1] in reference.ends for w in words) / len(words), 3),
        "babble": round(babble / max(1, len(words) - 1), 3),
        "glyphs_per_word": round(sum(len(w) for w in words) / len(words), 2),
        "left_out": round(left_out, 3),
    }


def near(a: tuple[str, ...], b: tuple[str, ...]) -> bool:
    """Equal, or one glyph substituted, inserted or deleted."""
    if a == b:
        return True
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if abs(len(a) - len(b)) == 1:
        longer, shorter = (a, b) if len(a) > len(b) else (b, a)
        return any(longer[:k] + longer[k + 1 :] == shorter for k in range(len(longer)))
    return False


def mean_shape(make, reference: Reference) -> dict:
    """shape() of make(seed) -> (words, left_out) for every seed of SEEDS, the mean of every number."""
    rows = [
        shape(words, reference, left_out)
        for words, left_out in (make(seed) for seed in SEEDS)
    ]
    out = {}
    for key in rows[0]:
        values = [r[key] for r in rows if r[key] is not None]
        numeric = values and isinstance(values[0], (int, float))
        out[key] = round(float(np.mean(values)), 3) if numeric else rows[0][key]
    return out


def codebook_plant(
    universe: rd.Universe,
    book: np.ndarray,
    settings: list[int],
    lengths: list[list[int]],
    plain: list[int],
    seed: int,
) -> tuple[list[tuple[str, ...]], float]:
    """Latin through a code book: per paragraph its setting, per letter one of its pieces at random (any choice)."""
    rng = random.Random(seed)
    permutation = np.random.default_rng(seed).permutation(st.NP)
    source = iter(plain)
    words, left_out, written = [], 0, 0
    for setting, paragraph in zip(settings, lengths):
        options = [
            sorted(set(book[setting, place][book[setting, place] >= 0].tolist()))
            for place in range(st.NP)
        ]
        for length in paragraph:
            glyphs: list[str] = []
            while len(glyphs) < length:
                place = int(permutation[next(source)])
                if not options[place]:
                    left_out += 1
                    continue
                written += 1
                glyphs += universe.pieces[rng.choice(options[place])]
            words.append(tuple(glyphs))
    return words, left_out / max(1, left_out + written)


def span_plant(
    universe: rd.Universe,
    book: np.ndarray,
    output: str,
    copies: int,
    settings: list[int],
    lengths: list[list[int]],
    plain: list[int],
    seed: int,
) -> tuple[list[tuple[str, ...]], float]:
    """Latin through a span book (spans.write; the copy of every thread the scribe's choice at random)."""
    permutation = np.random.default_rng(seed).permutation(st.NP)
    made = sp.write(
        universe,
        book,
        output,
        settings,
        lengths,
        plain,
        seed,
        permutation,
        copies=copies,
    )
    words = [
        tuple(u for unit in chains[0] for u in unit[0][0])
        for section in made.plant.sections
        for chains in section
    ]
    lost = made.plant.left_out / max(1, made.plant.left_out + made.plant.written)
    return words, lost


def kllmt_plant(
    reference: Reference, lengths: list[list[int]], plain: list[int], seed: int
) -> tuple[list[tuple[str, ...]], float]:
    """The null: glyph for letter, the 17 classes onto the manuscript's 17 most frequent glyphs at random."""
    rng = random.Random(seed)
    frequent = reference.frequent_glyphs()
    rng.shuffle(frequent)
    source = iter(plain)
    return [
        tuple(frequent[next(source)] for _ in range(n))
        for paragraph in lengths
        for n in paragraph
    ], 0.0


def latin(n: int = PLAIN_LETTERS) -> list[int]:
    return [int(x) for x in pl.latin_letters(n)]
