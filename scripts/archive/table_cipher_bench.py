"""
Bench for solvers of a table cipher: is the manuscript "one unit of the plain text per word, read from a table"?

RemoteFox, 6 Oct 2026: take the text as a cipher that hides the order of speech by construction. One family does
it with nothing but a table: every word type is always the same letter (or pair of letters) of the plain text, or
always a null, and the scribe is free to choose among the many types of a letter. Such a text has no word order
that the measures of the project see (the HMM attack of 30 Sep was blind once half of the words were nulls), but
the reader reads it with the table, so the table can be searched for. This module is what every solver of that
family is tried on, so that two solvers measure the same thing.

text(layers, hands)    The manuscript as lines of words with the page and the paragraph of the line.
planted(...)           A plain text written into the lines of the manuscript with the word types and the
                       frequencies of the manuscript itself: a share of the token mass is dealt to null types,
                       the other types are dealt to the letters (and to pairs of letters) by frequency, the
                       type of a unit is drawn by the frequency the type has in the manuscript. The key comes
                       back with the text. Nothing of the seam or of the shape of the words is used: the
                       planted table is blind to glyphs, as an arbitrary table would be.
planted_over(...)      The same with the table dealt over a shape of the word (its core and ending, a
                       skeleton): the shape carries the letter, the word is drawn among the words of the
                       manuscript that have the shape.
seam_shuffled(...)     The null of the project that keeps the seam: the words of a page (or of a paragraph)
                       permuted only among the places with the same first and last glyph ("edges"), or with
                       the same beginning, first glyph of the core, ending and last glyph ("frame": the tie that the
                       shapes of neighbouring words make stays in the null as well, FAKTA F24).
plain_of(language)     The text of data/period that is written as the plain text of a planted cipher, and
model_texts(language)  the other texts of the same language a solver may learn its language model from. A
                       solver must never learn from the text it is asked to read.
right_share(...)       How much of a key a solver found: the share of tokens, among the types that stand
                       at least FLOOR times, whose type got the unit it has in the key.
read_with(...)         The text read through a key.
letters_of(name)       The letters a to z of a text of data/period.

Free variants are merged when the layer "merged" is asked for. A word is its glyphs joined into a string.

Run from data/ (prints the sizes and one planted line as a check):
PYTHONPATH=../scripts uv run --project .. python ../scripts/table_cipher_bench.py
"""

from __future__ import annotations

import corpus
import numpy as np
import unicodedata
from lines import GLYPHS
from pathlib import Path
from word_parts import parts
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict
from collections.abc import Callable

FLOOR = 4
NULL = ""
WRITTEN = ("unreadable", "merged")
PLAIN = "latin_platearius_practica"
MODEL_TEXTS = 10
GROUPS = {
    "latin": ("latin",),
    "italian": ("italianmed", "italian", "northitalian", "venetian", "lombard"),
    "german": ("mhg", "enhg"),
    "czech": ("oldczech",),
    "occitan": ("occitan",),
    "castilian": ("castilian",),
}
PLAINS = {"latin": PLAIN, "italian": "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento"}

Key = dict[str, str]


def main() -> None:
    rng = np.random.default_rng(1)
    lines = text(WRITTEN, "23")
    counts = Counter(word for line in lines for word in line.words)
    print(f"hands 2 and 3 as written: {len(lines)} lines, {sum(counts.values())} words, {len(counts)} types, {sum(1 for n in counts.values() if n >= FLOOR)} types standing {FLOOR} times and more")
    for nulls, pairs in ((0.0, 0.0), (0.5, 0.0), (0.3, 0.4)):
        made, key = planted(lines, letters_of(PLAIN), nulls, pairs, rng)
        seen = Counter(word for line in made for word in line.words)
        null_mass = sum(n for word, n in seen.items() if key[word] == NULL) / sum(seen.values())
        print(f"planted, nulls {nulls}, pairs {pairs}: null share of tokens {null_mass:.2f}, units {len(set(key.values()) - {NULL})}, types {len(seen)}")
        print("   " + " ".join(made[0].words))
        print("   " + read_with(made[:3], key))

    for keep in ("edges", "frame"):
        mixed = seam_shuffled(lines, rng, "page", keep)
        moved = sum(a != b for old, new in zip(lines, mixed) for a, b in zip(old.words, new.words)) / sum(counts.values())
        print(f"null that keeps the {keep}: another word at {moved:.0%} of the places; first and last glyph kept: {all(edges(a) == edges(b) for old, new in zip(lines, mixed) for a, b in zip(old.words, new.words))}")

    for language in GROUPS:
        print(f"{language}: plain {plain_of(language)} ({len(letters_of(plain_of(language)))} letters), model from {len(model_texts(language))} texts")


def text(layers: tuple[str, ...] = WRITTEN, hands: str | None = None, language: str | None = None) -> list[Line]:
    out = []
    for number, paragraph in enumerate(corpus.paragraph_tokens(language=language, hands=hands)):
        for line in paragraph:
            words = ["".join(word) for token in line for word in corpus.words_of(token, layers)]
            if words:
                out.append(Line(line[0].page, number, words))

    return out


def letters_of(name: str) -> str:
    raw = Path(f"period/{name}.txt").read_text(errors="ignore").lower()
    return "".join(c for c in unicodedata.normalize("NFD", raw) if "a" <= c <= "z")


def texts_of(language: str) -> list[str]:
    names = sorted(path.stem for path in Path("period").glob("*.txt"))
    return [name for group in GROUPS[language] for name in names if name.split("_")[0] == group]


def plain_of(language: str) -> str:
    return PLAINS.get(language) or texts_of(language)[0]


def model_texts(language: str) -> list[str]:
    return [name for name in texts_of(language) if name != plain_of(language)][:MODEL_TEXTS]


def planted(lines: list[Line], plain: str, nulls: float, pairs: float, rng: np.random.Generator) -> tuple[list[Line], Key]:
    """
    The plain text written into the lines with the types of the manuscript.

    Args:
        lines: The manuscript; its lines, their lengths and its word types and frequencies are kept.
        plain: The letters of the plain text.
        nulls: The share of tokens that are nulls. Null types are drawn at random until they hold that mass.
        pairs: The share of the units (not nulls) that are a pair of letters written by one word.
        rng: The source of chance.

    Returns:
        The planted text and its key: word type -> the letter, the pair of letters, or NULL.
    """
    counts = Counter(word for line in lines for word in line.words)
    units = units_of(plain, pairs, rng, sum(counts.values()))
    key = dealt(counts, Counter(units), nulls, rng)
    by_unit = defaultdict(list)
    for word, unit in key.items():
        by_unit[unit].append(word)

    draw = {}
    for unit, members in by_unit.items():
        weights = np.array([counts[word] for word in members], dtype=float)
        draw[unit] = (members, np.cumsum(weights / weights.sum()))

    feed = iter(unit for unit in units if unit in draw)
    out = []
    for line in lines:
        made = []
        for _ in line.words:
            unit = NULL if NULL in draw and rng.random() < nulls else next(feed)
            members, steps = draw[unit]
            made.append(members[min(int(np.searchsorted(steps, rng.random())), len(members) - 1)])

        out.append(Line(line.page, line.paragraph, made))

    return out, key


def planted_over(lines: list[Line], shape: Callable[[str], str], plain: str, nulls: float, rng: np.random.Generator) -> tuple[list[Line], Key]:
    """
    The plain text written one letter per word; the letter is carried by the shape of the word, the whole word
    is drawn among the words of the manuscript with that shape by their frequency. A share of the tokens may be
    nulls: shapes that never stand for a letter.

    Returns:
        The planted text and its key: shape -> the letter or NULL.
    """
    counts = Counter(word for line in lines for word in line.words)
    by_shape: dict[str, list[str]] = defaultdict(list)
    for word in counts:
        by_shape[shape(word)].append(word)

    shape_counts = Counter({name: sum(counts[word] for word in members) for name, members in by_shape.items()})
    key = dealt(shape_counts, Counter(plain), nulls, rng)
    of_letter: dict[str, list[str]] = defaultdict(list)
    for name, letter in key.items():
        of_letter[letter].extend(by_shape[name])

    draw = {}
    for letter, members in of_letter.items():
        weights = np.array([counts[word] for word in members], dtype=float)
        draw[letter] = (members, np.cumsum(weights / weights.sum()))

    feed = iter(letter for letter in plain if letter in draw)
    out = []
    for line in lines:
        made = []
        for _ in line.words:
            members, steps = draw[NULL if NULL in draw and rng.random() < nulls else next(feed)]
            made.append(members[min(int(np.searchsorted(steps, rng.random())), len(members) - 1)])

        out.append(Line(line.page, line.paragraph, made))

    return out, key


def units_of(plain: str, pairs: float, rng: np.random.Generator, needed: int) -> list[str]:
    out, at = [], 0
    while len(out) < needed and at + 2 <= len(plain):
        size = 2 if rng.random() < pairs else 1
        out.append(plain[at : at + size])
        at += size

    return out


def dealt(counts: Counter, units: Counter, nulls: float, rng: np.random.Generator) -> Key:
    """
    Null types drawn at random up to the null mass; the other types, commonest first, each to the unit that is
    still shortest of its share. Units of the plain text that get no type are never written.
    """
    types = list(counts)
    total = sum(counts.values())
    key, mass = {}, 0
    for i in rng.permutation(len(types)):
        if mass >= nulls * total:
            break

        key[types[i]] = NULL
        mass += counts[types[i]]

    rest = sorted((word for word in types if word not in key), key=lambda word: -counts[word])
    whole = sum(units.values())
    owed = {unit: n / whole * sum(counts[word] for word in rest) for unit, n in units.items()}
    for word in rest:
        unit = max(owed, key=owed.get)
        key[word] = unit
        owed[unit] -= counts[word]

    return key


def seam_shuffled(lines: list[Line], rng: np.random.Generator, inside: str = "page", keep: str = "edges") -> list[Line]:
    key = {"edges": edges, "frame": frame}[keep]
    pools = defaultdict(list)
    for line in lines:
        for word in line.words:
            pools[getattr(line, inside), key(word)].append(word)

    for pool in pools.values():
        pool[:] = [pool[i] for i in rng.permutation(len(pool))]

    return [Line(line.page, line.paragraph, [pools[getattr(line, inside), key(word)].pop() for word in line.words]) for line in lines]


def edges(word: str) -> tuple[str, str]:
    glyphs = GLYPHS.findall(word)
    return glyphs[0], glyphs[-1]


def frame(word: str) -> tuple[str, str, str, str]:
    glyphs = tuple(GLYPHS.findall(word))
    beginning, core, ending = parts(glyphs)
    return beginning, GLYPHS.findall(core)[0] if core != "-" else "-", ending, glyphs[-1]


def right_share(found: Key, key: Key, lines: list[Line]) -> float:
    counts = Counter(word for line in lines for word in line.words)
    judged = {word: n for word, n in counts.items() if n >= FLOOR}
    return sum(n for word, n in judged.items() if found.get(word) == key[word]) / sum(judged.values())


def read_with(lines: list[Line], key: Key, unknown: str = "?") -> str:
    return " ".join("".join(key.get(word, unknown) for word in line.words) for line in lines)


@dataclass
class Line:
    page: str
    paragraph: int
    words: list[str]


if __name__ == "__main__":
    main()
