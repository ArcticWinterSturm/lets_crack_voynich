"""
Do common word types have neighbours of their own above the seam, and is it the word or its shape that has them?

RemoteFox, 6 Oct 2026: take the text as a cipher. In a decodable table cipher (every word type always the same
letter, or always a null) a common type that stands for a letter is followed by the words of the letters that
follow that letter: its neighbours differ from the neighbours of the whole text by what one letter says about
the next, whatever the table is, and no solver is needed to see it. The measures of word order used so far
(held-out gain of a bigram model) return a fraction of such a tie.

Measure   For the TOP commonest types u and the word v at distance d to the right inside the line (v among the
          TOP types or "other"): G = 2 * sum N(u, v) * ln(N(u, v) / E(u, v)), E the mean of the null. The tie is
          the excess of G over the null, in thousandths of a bit per occurrence of the TOP types; z against
          the sd of the null. Direction: how unequal N(u, v) and N(v, u) are, above the null.
Nulls     The words permuted only among places whose word has the same key, inside the paragraph (or the page):
            edges     first and last glyph (the seam, the null of order_beyond_seam.py)
            ending    first glyph, the ending of word_parts and the last glyph
            frame     beginning, first glyph of the core, ending and last glyph
            frame+e   the same and the number of e (0, 1, 2 and more)
          A tie made by an arbitrary table is blind to glyphs and survives every key as far as words are still
          moved; a tie made by a rule on the shapes of neighbouring words dies when the null keeps the shape.
Planted   table_cipher_bench.planted: a Latin text one letter per word with the types and frequencies of the
          manuscript, no nulls and half of the tokens nulls; the same measure, the same nulls. At the end the
          table is dealt anew several times for three shares of nulls, to show how much one deal says.
Texts     The five forms of the text, hands 1, 2, 3 and 2 with 3; once more among full words only (tokens of
          one or two glyphs left out before pairs are taken). Free variants merged.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/type_neighbours.py > type_neighbours_run.txt
"""

from __future__ import annotations

import numpy as np
from lines import GLYPHS
from word_parts import parts
from collections import Counter
from dataclasses import dataclass
from table_cipher_bench import Line
from table_cipher_bench import text
from table_cipher_bench import planted
from table_cipher_bench import letters_of
from collections.abc import Callable

TOP = 150
SHUFFLES = 200
LAGS = (1, 2, 3)
SHORT = 2
SHOWN_PAIRS = 40
PAIR_FLOOR = 8
HANDS = ("1", "2", "3", "23")
PLAIN = "latin_platearius_practica"
NULL_SHARES = (0.0, 0.5)
DEALS = 5
DEALT_NULL_SHARES = (0.0, 0.25, 0.5)
FORMS = (
    ("as written", ("unreadable", "merged")),
    ("cleaned", ("noise", "letters", "merged")),
    ("cut carefully", ("noise", "letters", "careful", "merged")),
    ("cut loosely", ("noise", "letters", "loose", "merged")),
    ("standing words", ("noise", "letters", "standing", "merged")),
)

Key = Callable[[str], tuple]


def main() -> None:
    rng = np.random.default_rng(3)
    latin = letters_of(PLAIN)

    print(f"tie of the {TOP} commonest types to the word at distance 1 / 2 / 3: thousandths of a bit per occurrence above the null that keeps the seam inside the paragraph (z at distance 1); direction z")
    print(f"{'form':<15} {'hand':<4} {'words':>6} | {'all tokens':<34} | full words only")
    for form, layers in FORMS:
        for hands in HANDS:
            lines = text(layers, hands)
            print(f"{form:<15} {hands:<4} {sum(len(line.words) for line in lines):>6} | {by_distance(lines, rng):<34} | {by_distance(without_short(lines), rng)}", flush=True)

    written = text(FORMS[0][1], "23")
    for nulls in NULL_SHARES:
        made, _ = planted(written, latin, nulls, 0.0, rng)
        print(f"{'planted, nulls ' + str(nulls):<20} {sum(len(line.words) for line in made):>6} | {by_distance(made, rng):<34} |", flush=True)

    print(f"\nthe same tie at distance 1 under nulls that keep more of the shape of the word, inside the page: thousandths of a bit (z), share of places where the null puts another word")
    print(f"{'text':<34} " + " | ".join(f"{name:<22}" for name in KEYS))
    for form, layers in (FORMS[0], FORMS[2], FORMS[4]):
        for hands in ("23", "1"):
            lines = text(layers, hands)
            print(f"{form + ', hands ' + hands:<34} " + " | ".join(by_key(lines, key, rng) for key in KEYS.values()), flush=True)

            if form == FORMS[0][0]:
                for nulls in NULL_SHARES:
                    made, _ = planted(lines, latin, nulls, 0.0, rng)
                    print(f"{'   planted, nulls ' + str(nulls):<34} " + " | ".join(by_key(made, key, rng) for key in KEYS.values()), flush=True)

    pairs_that_carry(written, rng)

    print(f"\nplanted tables dealt anew {DEALS} times (hands 2 and 3, as written): the tie at distance 1 inside the page under the null that keeps the seam | the frame and the number of e")
    for nulls in DEALT_NULL_SHARES:
        for deal in range(DEALS):
            made, _ = planted(written, latin, nulls, 0.0, rng)
            print(f"   nulls {nulls:<4} deal {deal + 1}: {by_key(made, edges, rng)} | {by_key(made, frame_and_e, rng)}", flush=True)


def without_short(lines: list[Line]) -> list[Line]:
    return [Line(line.page, line.paragraph, [word for word in line.words if len(GLYPHS.findall(word)) > SHORT]) for line in lines]


def by_distance(lines: list[Line], rng: np.random.Generator) -> str:
    coded = Coded.of(lines, edges, "paragraph")
    runs = [coded.mixed(rng) for _ in range(SHUFFLES)]
    out = []
    for lag in LAGS:
        tie, z, way = coded.tie(runs, lag)
        out.append(f"{tie:5.1f}")
        if lag == 1:
            tail = f"({z:+5.1f}) dir {way:+5.1f}"

    return " ".join(out) + " " + tail


def by_key(lines: list[Line], key: Key, rng: np.random.Generator) -> str:
    coded = Coded.of(lines, key, "page")
    runs = [coded.mixed(rng) for _ in range(SHUFFLES)]
    tie, z, _ = coded.tie(runs, 1)
    moved = np.mean([(run != coded.types).mean() for run in runs[:20]])
    return f"{tie:5.1f} ({z:+5.1f}) {moved:4.0%}".ljust(22)


def pairs_that_carry(lines: list[Line], rng: np.random.Generator) -> None:
    coded = Coded.of(lines, edges, "paragraph")
    runs = [coded.mixed(rng) for _ in range(SHUFFLES)]
    seen = coded.pairs(coded.types, 1)
    nulls = np.array([coded.pairs(run, 1) for run in runs])
    expected, spread = nulls.mean(0), nulls.std(0)
    cells = g_cells(seen, expected)[:TOP, :TOP]
    order = np.dstack(np.unravel_index(np.argsort(-np.abs(cells), axis=None), cells.shape))[0]
    print(f"\npairs with the largest share of G at distance 1 (hands 2 and 3, as written), null keeps the seam inside the paragraph: seen / expected (z), the reverse pair")
    shown = 0
    for i, j in order:
        if seen[i, j] + expected[i, j] < PAIR_FLOOR:
            continue

        z = (seen[i, j] - expected[i, j]) / max(spread[i, j], 0.5)
        print(f"   {coded.names[i]:>10} {coded.names[j]:<10} {int(seen[i, j]):>4} / {expected[i, j]:6.1f} ({z:+5.1f})   reverse {int(seen[j, i]):>4} / {expected[j, i]:6.1f}")
        shown += 1
        if shown >= SHOWN_PAIRS:
            break

    same_end = np.array([[a[-2:] == b[-2:] for b in coded.names[:TOP]] for a in coded.names[:TOP]])
    square, awaited = seen[:TOP, :TOP], expected[:TOP, :TOP]
    print(f"   pairs with the same last two letters of the transliteration: seen {square[same_end].sum():.0f}, expected {awaited[same_end].sum():.0f}; the same word twice: seen {np.trace(square):.0f}, expected {np.trace(awaited):.0f}")


def g_cells(seen: np.ndarray, expected: np.ndarray) -> np.ndarray:
    """
    The cells of G. An expectation under 0.02 counts as 0.02: it keeps the logarithm of rare cells finite and
    understates them.
    """
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * np.where(seen > 0, seen * np.log(seen / np.maximum(expected, 0.02)), 0.0)


def direction(seen: np.ndarray) -> float:
    forth, back = seen[:TOP, :TOP], seen[:TOP, :TOP].T
    both = forth + back
    with np.errstate(divide="ignore", invalid="ignore"):
        g = 2 * (np.where(forth > 0, forth * np.log(2 * forth / both), 0.0) + np.where(back > 0, back * np.log(2 * back / both), 0.0))

    return float(np.triu(g, 1).sum())


def edges(word: str) -> tuple:
    glyphs = GLYPHS.findall(word)
    return glyphs[0], glyphs[-1]


def ending(word: str) -> tuple:
    glyphs = tuple(GLYPHS.findall(word))
    return glyphs[0], parts(glyphs)[2], glyphs[-1]


def frame(word: str) -> tuple:
    glyphs = tuple(GLYPHS.findall(word))
    beginning, core, end = parts(glyphs)
    return beginning, GLYPHS.findall(core)[0] if core != "-" else "-", end, glyphs[-1]


def frame_and_e(word: str) -> tuple:
    return frame(word) + (min(word.count("e"), 2),)


KEYS: dict[str, Key] = {"edges": edges, "ending": ending, "frame": frame, "frame+e": frame_and_e}


@dataclass
class Coded:
    """
    A text as arrays: the type of every token (TOP stands for every other type), its line and the pool of
    places it may be exchanged with under the null. With a shape the type of a token is the shape of its word.
    """

    names: list[str]
    types: np.ndarray
    line: np.ndarray
    pool: np.ndarray
    counts: np.ndarray

    @classmethod
    def of(cls, lines: list[Line], key: Key, inside: str, shape: Key | None = None) -> Coded:
        lines = [line for line in lines if len(line.words) >= 2]
        words = {word for line in lines for word in line.words}
        seen = {word: word if shape is None else shape(word) for word in words}
        counts = Counter(seen[word] for line in lines for word in line.words)
        names = [name for name, _ in counts.most_common(TOP)]
        index = {name: i for i, name in enumerate(names)}
        keys = {word: key(word) for word in words}
        pools: dict[tuple, int] = {}
        types, line_of, pool = [], [], []
        for number, line in enumerate(lines):
            for word in line.words:
                types.append(index.get(seen[word], TOP))
                line_of.append(number)
                pool.append(pools.setdefault((getattr(line, inside), keys[word]), len(pools)))

        return cls(names, np.array(types), np.array(line_of), np.array(pool), np.array([counts[name] for name in names], dtype=float))

    def mixed(self, rng: np.random.Generator) -> np.ndarray:
        places = np.argsort(self.pool, kind="stable")
        drawn = np.lexsort((rng.random(len(self.pool)), self.pool))
        out = np.empty_like(self.types)
        out[places] = self.types[drawn]
        return out

    def pairs(self, types: np.ndarray, lag: int) -> np.ndarray:
        left = np.flatnonzero(self.line[:-lag] == self.line[lag:])
        size = TOP + 1
        return np.bincount(types[left] * size + types[left + lag], minlength=size * size).reshape(size, size).astype(float)

    def tie_per_pair(self, runs: list[np.ndarray], lag: int) -> tuple[float, float]:
        """
        The tie at the distance in thousandths of a bit per pair whose left word is among the TOP types, and
        its z. Per pair, so that distances with fewer pairs inside a line compare with distance 1.
        """
        seen = self.pairs(self.types, lag)
        nulls = np.array([self.pairs(run, lag) for run in runs])
        expected = nulls.mean(0)
        g = g_cells(seen, expected)[:TOP].sum()
        g_null = np.array([g_cells(run, (expected * len(runs) - run) / (len(runs) - 1))[:TOP].sum() for run in nulls])
        excess = g - g_null.mean()
        return excess / (2 * np.log(2) * max(seen[:TOP].sum(), 1)) * 1000, excess / g_null.std()

    def tie(self, runs: list[np.ndarray], lag: int) -> tuple[float, float, float]:
        """
        The tie at the distance in thousandths of a bit per occurrence, its z, and the z of the direction of pairs.
        """
        seen = self.pairs(self.types, lag)
        nulls = np.array([self.pairs(run, lag) for run in runs])
        expected = nulls.mean(0)
        g = g_cells(seen, expected).sum(1)[:TOP].sum()
        g_null = np.array([g_cells(run, (expected * len(runs) - run) / (len(runs) - 1)).sum(1)[:TOP].sum() for run in nulls])
        excess = g - g_null.mean()
        ways = np.array([direction(run) for run in nulls])
        return excess / (2 * np.log(2) * self.counts.sum()) * 1000, excess / g_null.std(), (direction(seen) - ways.mean()) / ways.std()


if __name__ == "__main__":
    main()
