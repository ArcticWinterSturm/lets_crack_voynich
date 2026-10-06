"""
Does the wheel on f57v say which glyphs are the letters? Words reduced to the signs of the wheel, and to the rest.

RemoteFox, 6 Oct 2026: the wheel on f57v is the instruction, perhaps not a decoder one to one. The plainest thing
the page says is which signs stand alone: the row of seventeen has o l d r k m p/f t y (and signs the text does
not use) and leaves out the glyphs that form chains: e, a, i, n, ch, sh, q, s. Read as an instruction: "these
are the letters, the rest is filling" (or the other way round). If one of the two skeletons carries the plain
text, the words that share a skeleton are homophones, and after the reduction the order of speech must show:
the tie of a skeleton to the next skeleton is then far stronger than the tie of whole words, because the
filling no longer hides it.

Measure   The tie of the TOP commonest reduced types to the reduced type at distance 1, 2, 3 inside the line:
          excess of G over the null, thousandths of a bit per occurrence (type_neighbours.py). The null permutes
          WHOLE words among places with the same first and last glyph inside the paragraph, then reduces.
Skeletons wheel         the signs of the row in the order they stand in the word: o l d r k p m y
          wheel no o y  the same without o and y (which also stand where vowels would)
          tall          the tall sign only (k or p, or none)
          chain         what the row leaves out: q e a i n ch s (a bench with a tall sign counts as ch)
          chain counted the chain glyphs as counts: how many e, how many i strokes, a or not, ch or not
Planted   For every skeleton: a Latin text one letter per word, the table dealt over the REDUCED types of the
          manuscript (table_cipher_bench.dealt), the word written for a letter drawn among the whole words that
          have the reduced type. That is the cipher the instruction would describe; it shows what the measure
          gives when the skeleton is the carrier.
Text      Hands 2 and 3 and hand 1, as written and cut carefully; free variants merged (t -> k, f -> p,
          sh -> ch, ii -> i).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_skeleton.py > wheel_skeleton_run.txt
"""

from __future__ import annotations

import numpy as np
from lines import GLYPHS
from collections import Counter
from collections import defaultdict
from table_cipher_bench import Line
from table_cipher_bench import NULL
from table_cipher_bench import text
from table_cipher_bench import dealt
from table_cipher_bench import edges
from type_neighbours import g_cells
from collections.abc import Callable
from table_cipher_bench import letters_of

TOP = 150
SHUFFLES = 200
LAGS = (1, 2, 3)
PLAIN = "latin_platearius_practica"
WHEEL = {"o": "o", "l": "l", "d": "d", "r": "r", "k": "k", "p": "p", "m": "m", "y": "y", "ckh": "k", "cph": "p"}
BENCHED = ("ckh", "cph")
TEXTS = (
    ("as written, hands 2 and 3", ("unreadable", "merged"), "23"),
    ("as written, hand 1", ("unreadable", "merged"), "1"),
    ("cut carefully, hands 2 and 3", ("noise", "letters", "careful", "merged"), "23"),
)

Reduced = Callable[[str], str]


def main() -> None:
    rng = np.random.default_rng(17)
    latin = letters_of(PLAIN)
    print(f"tie of the {TOP} commonest reduced types to the reduced type at distance 1 / 2 / 3, thousandths of a bit per occurrence (z at distance 1); null: whole words permuted keeping the seam inside the paragraph")
    for name, layers, hands in TEXTS:
        lines = [line for line in text(layers, hands) if len(line.words) >= 2]
        print(f"\n== {name}: {sum(len(line.words) for line in lines)} words")
        print(f"{'skeleton':<14} {'types':>6} {'top covers':>10} | {'manuscript':<30} | planted on this skeleton: {'whole words':<30} | reduced")
        for label, reduce in SKELETONS.items():
            types = Counter(reduce(word) for line in lines for word in line.words)
            covered = sum(n for _, n in types.most_common(TOP)) / sum(types.values())
            made = planted_on(lines, reduce, latin, rng)
            print(f"{label:<14} {len(types):>6} {covered:>10.0%} | {tie(lines, reduce, rng):<30} | {' ' * 26}{tie(made, whole, rng):<30} | {tie(made, reduce, rng)}", flush=True)


def tie(lines: list[Line], reduce: Reduced, rng: np.random.Generator) -> str:
    """
    The tie of reduced types at the distances of LAGS, above whole words permuted with the seam kept.
    """
    words = sorted({word for line in lines for word in line.words})
    index = {word: i for i, word in enumerate(words)}
    reduced_counts = Counter(reduce(word) for line in lines for word in line.words)
    names = [name for name, _ in reduced_counts.most_common(TOP)]
    reduced_index = {name: i for i, name in enumerate(names)}
    to_reduced = np.array([reduced_index.get(reduce(word), TOP) for word in words])

    pools: dict[tuple, int] = {}
    token, line_of, pool = [], [], []
    for number, line in enumerate(lines):
        for word in line.words:
            token.append(index[word])
            line_of.append(number)
            pool.append(pools.setdefault((line.paragraph, edges(word)), len(pools)))

    token, line_of, pool = np.array(token), np.array(line_of), np.array(pool)
    places = np.argsort(pool, kind="stable")
    runs = []
    for _ in range(SHUFFLES):
        mixed = np.empty_like(token)
        mixed[places] = token[np.lexsort((rng.random(len(pool)), pool))]
        runs.append(to_reduced[mixed])

    occurrences = sum(reduced_counts[name] for name in names)
    out = []
    for lag in LAGS:
        left = np.flatnonzero(line_of[:-lag] == line_of[lag:])
        seen = pairs(to_reduced[token], left, lag)
        nulls = np.array([pairs(run, left, lag) for run in runs])
        expected = nulls.mean(0)
        g = g_cells(seen, expected)[:TOP].sum()
        g_null = np.array([g_cells(run, (expected * SHUFFLES - run) / (SHUFFLES - 1))[:TOP].sum() for run in nulls])
        out.append(f"{(g - g_null.mean()) / (2 * np.log(2) * occurrences) * 1000:6.1f}")
        if lag == 1:
            z = (g - g_null.mean()) / g_null.std()

    return " ".join(out) + f" ({z:+5.1f})"


def pairs(types: np.ndarray, left: np.ndarray, lag: int) -> np.ndarray:
    size = TOP + 1
    return np.bincount(types[left] * size + types[left + lag], minlength=size * size).reshape(size, size).astype(float)


def planted_on(lines: list[Line], reduce: Reduced, plain: str, rng: np.random.Generator, nulls: float = 0.0) -> list[Line]:
    """
    The Latin text written one letter per word; the letter is carried by the reduced type, the whole word is
    drawn among the words of the manuscript with that reduced type by their frequency. A share of the tokens
    may be nulls: reduced types that never stand for a letter.
    """
    counts = Counter(word for line in lines for word in line.words)
    by_reduced: dict[str, list[str]] = defaultdict(list)
    for word in counts:
        by_reduced[reduce(word)].append(word)

    reduced_counts = Counter({name: sum(counts[word] for word in members) for name, members in by_reduced.items()})
    key = dealt(reduced_counts, Counter(plain), nulls, rng)
    of_letter: dict[str, list[str]] = defaultdict(list)
    for name, letter in key.items():
        of_letter[letter].extend(by_reduced[name])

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

    return out


def whole(word: str) -> str:
    return word


def wheel(word: str) -> str:
    return "".join(WHEEL[glyph] for glyph in GLYPHS.findall(word) if glyph in WHEEL) or "-"


def wheel_without_o_y(word: str) -> str:
    return "".join(sign for sign in wheel(word) if sign not in "oy-") or "-"


def tall(word: str) -> str:
    return "".join(sign for sign in wheel(word) if sign in "kp") or "-"


def chain(word: str) -> str:
    out = []
    for glyph in GLYPHS.findall(word):
        if glyph in BENCHED:
            out.append("ch")
        elif glyph not in WHEEL:
            out.append(glyph)

    return "".join(out) or "-"


def chain_counted(word: str) -> str:
    glyphs = ["ch" if glyph in BENCHED else glyph for glyph in GLYPHS.findall(word)]
    return f"{min(glyphs.count('e'), 3)}e{min(glyphs.count('i'), 3)}i{int('a' in glyphs)}a{int('ch' in glyphs)}c"


SKELETONS: dict[str, Reduced] = {
    "whole words": whole,
    "wheel": wheel,
    "wheel no o y": wheel_without_o_y,
    "tall": tall,
    "chain": chain,
    "chain counted": chain_counted,
}


if __name__ == "__main__":
    main()
