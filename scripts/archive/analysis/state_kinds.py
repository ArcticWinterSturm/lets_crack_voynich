"""
The wheel theory layer by layer, and inside the sheet: does a state change what follows a word?

The theory of remotefox_analyza_kola.md has a state of several parts: the last glyph of the word written before (K2), a glyph
made up at the start of the line (z0), perhaps the place in the line (K3), and a wheel set by the page or the
sheet (K1). The table turned by the seam alone was measured (state_from_seam.py, FAKTA I36) and is not in
hands 2 and 3; but that test pooled all sheets, and a table that also changes with the sheet would average
out. Here the same measure with every kind of state, and with the sheet held fixed.

Measure   Neighbouring inner words b c of a line, with a state x of the place. G of the table x by c inside
          every stratum of b, summed: what the state tells of the next word once the word is known. Under a
          cipher with a state the same word b is another unit in another state, and the unit says what comes
          next. Thousandths of a bit per pair above the null.
States    seam          the class of the last glyph of the word before b (COMMON commonest and "other")
          line start    the class of the first glyph of the line as written (the made-up glyph of the theory)
          place         the place of b among the inner words of the line (PLACES first places and "further")
          sheet         the sheet (quire and bifolio) the line stands on
          "in sheet"    the same with the strata made of the sheet and b together: the sheet held fixed
Null      The states permuted among the pairs of the same stratum. What a line or a sheet is made of stays in
          the measure (the state and the word c come from the same line), so the same is measured on the same
          lines with their inner words in random order (SCRAMBLES times); the order is the difference, given
          as z against the spread of the scrambled.
Planted   A Latin text one letter per word, the table another for every state, dealt at random over the types
          of the manuscript, in the lines of the manuscript (hands 2 and 3 together, and hand 1), with 0 and
          25 % of null words. One planted text for every kind of state, and one where the table changes with
          the sheet and the last glyph together: the case the pooled test of I36 could not see.
Text      Five forms; hands 2 and 3 together, and 1, 2, 3. Free variants merged. First lines of paragraphs
          left out (they start otherwise), first and last word of a line left out, lines with fewer than INNER
          inner words too. The first glyph of the line is taken from the word as written in every form.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_kinds.py > state_kinds_run.txt
"""

from __future__ import annotations

import corpus
import label_pages
import numpy as np
from collections import Counter
from dataclasses import dataclass
from state_from_seam import drawn_by
from table_cipher_bench import letters_of
from state_from_seam import dealt_at_random

TOP = 150
COMMON = 4
PLACES = 4
SHUFFLES = 200
REFERENCE_SHUFFLES = 60
SCRAMBLES = 20
INNER = 3
PLAIN = "latin_platearius_practica"
NULL_SHARES = (0.0, 0.25)
PLANTED_HANDS = ("23", "1")
HANDS = ("23", "1", "2", "3")
KINDS = ("seam", "seam in sheet", "line start", "line start in sheet", "place", "sheet")
PLANTED_KINDS = ("seam", "line start", "place", "sheet", "sheet and seam")
FORMS = (
    ("as written", ("unreadable", "merged")),
    ("cleaned", ("noise", "letters", "merged")),
    ("cut carefully", ("noise", "letters", "careful", "merged")),
    ("cut loosely", ("noise", "letters", "loose", "merged")),
    ("standing words", ("noise", "letters", "standing", "merged")),
)

Word = tuple[str, ...]


@dataclass
class Line:
    sheet: str
    start: str
    words: list[Word]


def main() -> None:
    rng = np.random.default_rng(13)
    latin = letters_of(PLAIN)
    print(f"what the state tells of the next word once the word is known: thousandths of a bit per pair above the states permuted inside the strata (z) | the same lines scrambled, mean ± spread of {SCRAMBLES} | z of the difference")
    for hands in PLANTED_HANDS:
        lines = text(FORMS[0][1], hands)
        print(f"\n##### planted in the lines of hands {hands}: {len(lines)} lines, {len({line.sheet for line in lines})} sheets")
        for kind in PLANTED_KINDS:
            for nulls in NULL_SHARES:
                report(f"table by {kind}, nulls {nulls}", planted(lines, latin, nulls, kind, rng), rng)

    for form, layers in FORMS:
        for hands in HANDS:
            print(f"\n##### {form}, hands {hands}")
            report("manuscript", text(layers, hands), rng)


def text(layers: tuple[str, ...], hands: str) -> list[Line]:
    sheets = {name: page.sheet for name, page in label_pages.read().items()}
    lines: list[Line] = []
    locus = None
    for token in corpus.tokens():
        if token.kind != "P" or token.hand not in hands:
            continue

        if (token.page, token.locus) != locus:
            locus = (token.page, token.locus)
            keep = not token.opens
            if keep:
                lines.append(Line(sheets[token.page], corpus.glyphs_of(token.written, True)[0], []))
        if keep:
            lines[-1].words.extend(tuple(word) for word in corpus.words_of(token, layers))

    return [line for line in lines if line.words]


def planted(lines: list[Line], plain: str, nulls: float, kind: str, rng: np.random.Generator) -> list[Line]:
    """
    One letter per word from a table that is another for every state of the kind. Null words are the same
    types in every state. The first word of a line is written from a table of its own.
    """
    counts = Counter(word for line in lines for word in line.words)
    lasts = commonest(counts, -1)
    firsts = commonest(counts, 0)
    empty = null_types(counts, nulls, rng)
    rest = Counter({word: n for word, n in counts.items() if word not in empty})
    letters = Counter(plain)
    fill = drawn_by(dict.fromkeys(sorted(empty), "-"), counts).get("-")
    draws: dict = {}
    feed = iter(plain * 3)
    out = []
    for line in lines:
        made: list[Word] = []
        for place in range(len(line.words)):
            state = planted_state(kind, line, place, made, lasts, firsts)
            if state not in draws:
                draws[state] = drawn_by(dealt_at_random(rest, letters, rng), counts)
            letter = next(feed)
            while letter not in draws[state]:
                letter = next(feed)
            members, steps = fill if fill is not None and rng.random() < nulls else draws[state][letter]
            made.append(members[min(int(np.searchsorted(steps, rng.random())), len(members) - 1)])
        out.append(Line(line.sheet, made[0][0], made))

    return out


def planted_state(kind: str, line: Line, place: int, made: list[Word], lasts: list[str], firsts: list[str]) -> tuple:
    if place == 0:
        return ("start", line.sheet) if kind.startswith("sheet") else ("start",)
    seam = made[-1][-1] if made[-1][-1] in lasts else "*"
    if kind == "seam":
        return (seam,)
    if kind == "line start":
        return (made[0][0] if made[0][0] in firsts else "*",)
    if kind == "place":
        return (min(place - 1, PLACES),)
    if kind == "sheet":
        return (line.sheet,)
    return (line.sheet, seam)


def commonest(counts: Counter, edge: int) -> list[str]:
    seen: Counter = Counter()
    for word, n in counts.items():
        seen[word[edge]] += n
    return [glyph for glyph, _ in seen.most_common(COMMON)]


def null_types(counts: Counter, nulls: float, rng: np.random.Generator) -> set[Word]:
    types = list(counts)
    total = sum(counts.values())
    out: set[Word] = set()
    mass = 0
    for i in rng.permutation(len(types)):
        if mass >= nulls * total:
            break

        out.add(types[i])
        mass += counts[types[i]]

    return out


def report(name: str, lines: list[Line], rng: np.random.Generator) -> None:
    pairs = Pairs.of(lines)
    for kind in KINDS:
        true, z, size = pairs.told(kind, SHUFFLES, rng)
        mixed = np.array([pairs.scrambled(rng).told(kind, REFERENCE_SHUFFLES, rng)[0] for _ in range(SCRAMBLES)])
        mean, spread = mixed.mean(), mixed.std(ddof=1)
        print(f"{name:<34} {kind:<20} {size:>6} pairs {true:7.1f} ({z:+5.1f}) | {mean:7.1f} ± {spread:4.1f} | {(true - mean) / spread:+6.1f}", flush=True)


@dataclass
class Pairs:
    """
    The inner words of a text as arrays: the type of every token (TOP stands for every other type), the class
    of its last glyph, its place in the line, its line, the sheet and the class of the first glyph of the line.
    """

    types: np.ndarray
    last: np.ndarray
    place: np.ndarray
    line: np.ndarray
    sheet: np.ndarray
    start: np.ndarray

    @classmethod
    def of(cls, lines: list[Line]) -> Pairs:
        kept = [line for line in lines if len(line.words) >= INNER + 2]
        counts = Counter(word for line in kept for word in line.words[1:-1])
        index = {word: i for i, (word, _) in enumerate(counts.most_common(TOP))}
        lasts = {glyph: i for i, glyph in enumerate(commonest(counts, -1))}
        starts = {glyph: i for i, (glyph, _) in enumerate(Counter(line.start for line in kept).most_common(COMMON))}
        sheets = {sheet: i for i, sheet in enumerate(sorted({line.sheet for line in kept}))}
        columns: list[list[int]] = [[], [], [], [], [], []]
        for number, line in enumerate(kept):
            for place, word in enumerate(line.words[1:-1]):
                row = (index.get(word, TOP), lasts.get(word[-1], COMMON), min(place, PLACES), number, sheets[line.sheet], starts.get(line.start, COMMON))
                for column, value in zip(columns, row):
                    column.append(value)

        return cls(*(np.array(column) for column in columns))

    def scrambled(self, rng: np.random.Generator) -> Pairs:
        """
        The same lines with the inner words of every line in random order; places, lines and sheets stay.
        """
        drawn = np.lexsort((rng.random(len(self.line)), self.line))
        return Pairs(self.types[drawn], self.last[drawn], self.place, self.line, self.sheet, self.start)

    def told(self, kind: str, shuffles: int, rng: np.random.Generator) -> tuple[float, float, int]:
        """
        What the state tells of the next word inside the strata, in thousandths of a bit per pair above the
        null, its z, and the number of pairs counted.
        """
        at = np.flatnonzero((self.line[:-2] == self.line[2:]) & (self.types[1:-1] < TOP)) + 1
        state = {"seam": self.last[at - 1], "line start": self.start[at], "place": self.place[at], "sheet": self.sheet[at]}[kind.replace(" in sheet", "")]
        stratum = self.types[at] + (TOP * self.sheet[at] if kind.endswith("in sheet") else 0)
        after = self.types[at + 1]
        nulls = np.array([g_inside(permuted_inside(state, stratum, rng), stratum, after) for _ in range(shuffles)])
        excess = g_inside(state, stratum, after) - nulls.mean()
        return excess / (2 * np.log(2) * len(at)) * 1000, excess / nulls.std(), len(at)


def g_inside(state: np.ndarray, stratum: np.ndarray, after: np.ndarray) -> float:
    """
    G of the table state x after inside every stratum, summed over the strata.
    """
    states, afters = int(state.max()) + 1, int(after.max()) + 1
    whole = np.unique((stratum * states + state) * afters + after, return_counts=True)[1]
    with_state = np.unique(stratum * states + state, return_counts=True)[1]
    with_after = np.unique(stratum * afters + after, return_counts=True)[1]
    alone = np.unique(stratum, return_counts=True)[1]
    return float(2 * (n_log_n(whole) - n_log_n(with_state) - n_log_n(with_after) + n_log_n(alone)))


def n_log_n(counts: np.ndarray) -> float:
    return float((counts * np.log(counts)).sum())


def permuted_inside(state: np.ndarray, stratum: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    places = np.argsort(stratum, kind="stable")
    drawn = np.lexsort((rng.random(len(stratum)), stratum))
    out = np.empty_like(state)
    out[places] = state[drawn]
    return out


if __name__ == "__main__":
    main()
