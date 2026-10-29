"""
Is the table turned by the seam: does the last glyph of the word before decide how a word is read?

RemoteFox bets that the wheel on f57v is the instruction of the text. In its rings stand items "marks and a
word", and the group of marks ends with the last glyph of the word before it more often than by chance (7 of
29, FAKTA I31). That is the shape an example of a table with a state would have: "this sign, after a word that
ends so, is written as this word". A cipher of that kind hides the order of speech by construction. The same
word is another letter after another word, so the tie of neighbouring word types is a fraction of what one
table leaves, and a solver of one table finds nothing. The reader still reads it: the state is the last glyph
of the word before, and he sees it. The seam (last glyph -> first glyph of the next word) is the only tie of
neighbours the manuscript has; here it would be the wheel being turned.

Measure   Triples a b c of neighbouring inner words of a line. X is the class of the last glyph of a (the
          STATES commonest last glyphs and "other"), Y the type of b (one of the TOP commonest), Z the type of
          c (the TOP commonest and "other"). G of the table X x Z inside every stratum of Y, summed: what the
          last glyph of a tells of c once b is known. Thousandths of a bit per triple above the null.
          Mirrored: the lines read from the end and the state made by the first glyph, "what the first glyph
          of c tells of a once b is known"; which side of the seam is the one that changes is not known
          (FAKTA D6).
Null      The states permuted among the triples of the same b: the tables X x Y (the seam) and Y x Z (the tie
          of neighbours) stay exactly as they are, so does the sparseness of the counts. What is left in the
          measure besides the cipher is what a line is made of (the colour of the line: the last glyph of a
          and the word c come from the same line), so the same is measured on the same lines with their inner
          words in random order (SCRAMBLES times); the order is the difference. The repetition of hand 2 at
          distance 2 is order too and counts: for hand 2 a difference is not yet a table.
First     A first measure (G of the three-way interaction after iterative proportional fitting, against the
          words permuted among places with the same edges) was wrong: the permutation changes the pairwise
          tables and with them the bias of a sparse G, and one planted table for all states came out at -57
          thousandths of a bit (z -4.8). No output of it is kept.
Planted   A Latin text one letter per word, the table another for every state (the class of the last glyph
          of the word written before, nulls included; the first word of a line has a state of its own), dealt
          at random over the types of the manuscript, in the lines of hands 2 and 3 and of every hand, with 0,
          25 and 50 % of null words. The same with FINER states in the cipher, while the measure still looks
          at STATES: the reader of the text does not know how many states the scribe had. One table for all
          states (it shows only what three letters of a language in a row leave), and a Latin text word for
          word. With every text the tie of neighbouring word types (type_neighbours.Coded.tie_per_pair): how
          much of it the state hides.
Text      Five forms; hands 2 and 3 together, and 1, 2, 3. Free variants merged. First and last word of a line
          left out, lines with fewer than INNER inner words too.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_from_seam.py > state_from_seam_run.txt
"""

from __future__ import annotations

import numpy as np
from collections import Counter
from dataclasses import dataclass
from type_neighbours import Coded
from table_cipher_bench import Key
from collections import defaultdict
from table_cipher_bench import Line
from table_cipher_bench import NULL
from table_cipher_bench import text
from table_cipher_bench import edges
from tie_by_distance import words_of
from tie_by_distance import laid_into
from table_cipher_bench import planted
from table_cipher_bench import letters_of

TOP = 150
STATES = 4
SHUFFLES = 200
REFERENCE_SHUFFLES = 100
SCRAMBLES = 10
INNER = 3
START = "^"
OTHER = "*"
PLAIN = "latin_platearius_practica"
FINER = 8
NULL_SHARES = (0.0, 0.25, 0.5)
PLANTED_HANDS = ("23", "1", "2", "3")
HANDS = ("23", "1", "2", "3")
FORMS = (
    ("as written", ("unreadable", "merged")),
    ("cleaned", ("noise", "letters", "merged")),
    ("cut carefully", ("noise", "letters", "careful", "merged")),
    ("cut loosely", ("noise", "letters", "loose", "merged")),
    ("standing words", ("noise", "letters", "standing", "merged")),
)

Draw = dict[str, tuple[list[str], np.ndarray]]


def main() -> None:
    rng = np.random.default_rng(11)
    latin = letters_of(PLAIN)
    written = FORMS[0][1]
    print(f"what the last glyph of a tells of the word c once the word b between them is known, triples of inner words: thousandths of a bit per triple above the states permuted among the triples of the same b (z) | the same lines scrambled, mean ± spread of {SCRAMBLES} | z of the difference || the same mirrored, what the first glyph of c tells of a || tie of neighbouring word types per pair above the null that keeps the seam (z)")
    for hands in PLANTED_HANDS:
        lines = text(written, hands)
        for nulls in NULL_SHARES:
            report(f"table turned by the seam, lines of hands {hands}, nulls {nulls}", planted_with_state(lines, latin, nulls, rng)[0], rng)

        report(f"the same with {FINER} states, lines of hands {hands}, nulls 0.0", planted_with_state(lines, latin, 0.0, rng, FINER)[0], rng)
        report(f"one table, lines of hands {hands}, nulls 0.0", planted(lines, latin, 0.0, 0.0, rng)[0], rng)

    report("latin, word for word", laid_into(text(written, "23"), words_of(PLAIN)), rng)
    for form, layers in FORMS:
        for hands in HANDS:
            report(f"{form}, hands {hands}", text(layers, hands), rng)


def report(name: str, lines: list[Line], rng: np.random.Generator) -> None:
    inner = [Line(line.page, line.paragraph, line.words[1:-1]) for line in lines if len(line.words) >= INNER + 2]
    words = Coded.of(inner, edges, "paragraph")
    tie, tie_z = words.tie_per_pair([words.mixed(rng) for _ in range(SHUFFLES)], 1)
    print(f"{name:<56} | {against_scrambled(Triples.of(inner), rng)} || {against_scrambled(Triples.of(inner, mirrored=True), rng)} || {tie:6.1f} ({tie_z:+5.1f})", flush=True)


def against_scrambled(triples: Triples, rng: np.random.Generator) -> str:
    true, z, size = triples.told(SHUFFLES, rng)
    mixed = np.array([triples.scrambled(rng).told(REFERENCE_SHUFFLES, rng)[0] for _ in range(SCRAMBLES)])
    mean, spread = mixed.mean(), mixed.std(ddof=1)
    return f"{size:>6} triples {true:6.1f} ({z:+5.1f}) | {mean:6.1f} ± {spread:4.1f} | {(true - mean) / spread:+5.1f}"


def planted_with_state(lines: list[Line], plain: str, nulls: float, rng: np.random.Generator, kinds: int = STATES) -> tuple[list[Line], Key]:
    """
    One letter per word from a table that is another for every state. The state is the class of the last glyph
    of the word written before, nulls included; the first word of a line has a state of its own. Null types
    are the same in every state. The kinds commonest last glyphs make a state each, the others one together.

    Returns:
        The planted text and its key: the word with its state before it (with_state) -> the letter or NULL.
    """
    counts = Counter(word for line in lines for word in line.words)
    states = states_of(counts, kinds=kinds)
    empty = null_types(counts, nulls, rng)
    rest = Counter({word: n for word, n in counts.items() if word not in empty})
    tables = {state: dealt_at_random(rest, Counter(plain), rng) for state in (*states, OTHER, START)}
    draws = {state: drawn_by(table, counts) for state, table in tables.items()}
    written = set.intersection(*(set(draw) for draw in draws.values()))
    feed = iter(letter for letter in plain if letter in written)
    fill = drawn_by(dict.fromkeys(empty, NULL), counts).get(NULL)
    out = []
    for line in lines:
        made, state = [], START
        for _ in line.words:
            members, steps = fill if fill is not None and rng.random() < nulls else draws[state][next(feed)]
            made.append(members[min(int(np.searchsorted(steps, rng.random())), len(members) - 1)])
            state = state_after(made[-1], states)

        out.append(Line(line.page, line.paragraph, made))

    key = {f"{state}|{word}": unit for state, table in tables.items() for word, unit in table.items()}
    key.update({f"{state}|{word}": NULL for state in tables for word in empty})
    return out, key


def with_state(lines: list[Line]) -> list[Line]:
    """
    Every word with the state before it: the class of the last glyph of the word before in the line.
    """
    states = states_of(Counter(word for line in lines for word in line.words))
    out = []
    for line in lines:
        made, state = [], START
        for word in line.words:
            made.append(f"{state}|{word}")
            state = state_after(word, states)

        out.append(Line(line.page, line.paragraph, made))

    return out


def states_of(counts: Counter, edge: int = 1, kinds: int = STATES) -> list[str]:
    """
    The commonest last glyphs of the words (first glyphs with edge 0), as many as there are kinds; every
    other glyph makes the state OTHER.
    """
    seen: Counter = Counter()
    for word, n in counts.items():
        seen[edges(word)[edge]] += n

    return [glyph for glyph, _ in seen.most_common(kinds)]


def state_after(word: str, states: list[str]) -> str:
    last = edges(word)[1]
    return last if last in states else OTHER


def null_types(counts: Counter, nulls: float, rng: np.random.Generator) -> set[str]:
    types = list(counts)
    total = sum(counts.values())
    out, mass = set(), 0
    for i in rng.permutation(len(types)):
        if mass >= nulls * total:
            break

        out.add(types[i])
        mass += counts[types[i]]

    return out


def dealt_at_random(counts: Counter, units: Counter, rng: np.random.Generator) -> Key:
    """
    The types, commonest first, each to a unit drawn by what the unit is still short of its share: a table as
    balanced as table_cipher_bench.dealt makes, but another one every time.
    """
    names = sorted(units)
    owed = np.array([units[name] for name in names], dtype=float) / sum(units.values()) * sum(counts.values())
    key = {}
    for word, n in counts.most_common():
        short = np.maximum(owed, 0)
        at = int(rng.choice(len(names), p=short / short.sum())) if short.sum() > 0 else int(np.argmax(owed))
        key[word] = names[at]
        owed[at] -= n

    return key


def drawn_by(key: Key, counts: Counter) -> Draw:
    """
    For every unit of the key its types and the steps by which one of them is drawn by its frequency.
    """
    members: dict[str, list[str]] = defaultdict(list)
    for word, unit in key.items():
        members[unit].append(word)

    out = {}
    for unit, words in members.items():
        weights = np.array([counts[word] for word in words], dtype=float)
        out[unit] = (words, np.cumsum(weights / weights.sum()))

    return out


def g_inside(state: np.ndarray, middle: np.ndarray, after: np.ndarray) -> float:
    """
    G of the table state x after inside every stratum of the middle word, summed over the strata.
    """
    cells = (middle * (STATES + 1) + state) * (TOP + 1) + after
    seen = np.bincount(cells, minlength=TOP * (STATES + 1) * (TOP + 1)).reshape(TOP, STATES + 1, TOP + 1).astype(float)
    awaited = seen.sum(2, keepdims=True) * seen.sum(1, keepdims=True) / np.maximum(seen.sum((1, 2), keepdims=True), 1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(2 * np.where(seen > 0, seen * np.log(seen / awaited), 0.0).sum())


def mixed_inside(state: np.ndarray, middle: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """
    The states permuted among the triples with the same middle word.
    """
    places = np.argsort(middle, kind="stable")
    drawn = np.lexsort((rng.random(len(middle)), middle))
    out = np.empty_like(state)
    out[places] = state[drawn]
    return out


@dataclass
class Triples:
    """
    A text as arrays: the type of every token (TOP stands for every other type), the state its last glyph
    makes, and its line. Mirrored, the words of a line stand from the last to the first and the state is made
    by the first glyph.
    """

    types: np.ndarray
    state: np.ndarray
    line: np.ndarray

    @classmethod
    def of(cls, lines: list[Line], mirrored: bool = False) -> Triples:
        counts = Counter(word for line in lines for word in line.words)
        index = {word: i for i, (word, _) in enumerate(counts.most_common(TOP))}
        states = {glyph: i for i, glyph in enumerate(states_of(counts, 0 if mirrored else 1))}
        types, state, line_of = [], [], []
        for number, line in enumerate(lines):
            for word in reversed(line.words) if mirrored else line.words:
                types.append(index.get(word, TOP))
                state.append(states.get(edges(word)[0 if mirrored else 1], STATES))
                line_of.append(number)

        return cls(np.array(types), np.array(state), np.array(line_of))

    def scrambled(self, rng: np.random.Generator) -> Triples:
        """
        The same lines with the words of every line in random order.
        """
        drawn = np.lexsort((rng.random(len(self.line)), self.line))
        return Triples(self.types[drawn], self.state[drawn], self.line)

    def told(self, shuffles: int, rng: np.random.Generator) -> tuple[float, float, int]:
        """
        What the state of a tells of c inside the strata of b, in thousandths of a bit per triple above the
        null, its z, and the number of triples whose middle word is among the TOP types.
        """
        middle = np.flatnonzero((self.line[:-2] == self.line[2:]) & (self.types[1:-1] < TOP)) + 1
        state, between, after = self.state[middle - 1], self.types[middle], self.types[middle + 1]
        nulls = np.array([g_inside(mixed_inside(state, between, rng), between, after) for _ in range(shuffles)])
        excess = g_inside(state, between, after) - nulls.mean()
        return excess / (2 * np.log(2) * len(middle)) * 1000, excess / nulls.std(), len(middle)


if __name__ == "__main__":
    main()
