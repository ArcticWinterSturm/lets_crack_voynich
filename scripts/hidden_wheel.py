"""
Is a class of the word a step on a wheel whose position (the last letter written) stays hidden?

RemoteFox, 6 Oct 2026: take the text as a cipher that hides the order of speech by construction; the scribe
"makes up a sign at the start of the line and enciphers on from it". The simplest machine of that kind is a wheel
turned from the last letter to the next one. What gets written is the step; the position is kept by the wheel
and is never on the page. Steps of a text are nearly independent pair by pair, so every measure of word order
made so far (pairs at a distance, classes, the HMM over letters, the keys read from visible state) is blind to
it. One thing such a cipher cannot hide: two steps in a row say more about the position than one, so the stream
of steps has more information of the second order, H(c | one before) - H(c | two before), than a chain of the
first order with the same pairs.

Measure   Plug-in entropies of the stream of classes inside lines, the first and the last word of the line left
          out, all on the same places: I1 = H0 - H1, I2 = H1 - H2.
Nulls     (a) chains of the first order with the transitions of the stream and the lengths of its lines: what I2
          the plug-in shows when nothing of the second order is there; the excess of the text over them is
          the measure. (b) The words of every line in random order: the same excess when only the make-up of
          the line is left (the colour of the line, the echo), no order.
Planted   A Latin text, its letters on a wheel of as many places as the stream has classes, in random order; the
          steps written inside the lines of the manuscript, every line from a random place; the step of
          frequency rank k written as the class of rank k; 0, 30 and 60 % of the places replaced by a class
          drawn from the stream (errors or nulls). Measured against both nulls: the conclusion stands on
          null (b), so the planted wheel must lose its excess when its own lines are shuffled.
Classes   The ending (word_parts), endings grouped, the core (the commonest CORES and the rest), the beginning,
          the last glyph, the first glyph. Free variants merged by the corpus layer "merged".
Texts     The five forms of the text (corpus.py), hands 1, 2 and 3 apart.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/hidden_wheel.py > hidden_wheel_run.txt
"""

from __future__ import annotations

import corpus
import numpy as np
import unicodedata
from pathlib import Path
from word_parts import parts
from collections import Counter
from collections.abc import Callable

RUNS = 200
SHUFFLED = 20
SHUFFLED_RUNS = 40
CORES = 14
NOISE = (0.0, 0.3, 0.6)
HANDS = ("1", "2", "3")
PLAIN = "latin_platearius_practica"
PLANTED_FORM = "cleaned"
FORMS = (
    ("as written", ("unreadable", "merged")),
    ("cleaned", ("noise", "letters", "merged")),
    ("cut carefully", ("noise", "letters", "careful", "merged")),
    ("cut loosely", ("noise", "letters", "loose", "merged")),
    ("standing words", ("noise", "letters", "standing", "merged")),
)
GROUPS = {"edy": "dy", "eedy": "dy", "dy": "dy", "ey": "y", "eey": "y", "y": "y", "ain": "ain", "aiin": "ain", "ol": "ol", "or": "or", "al": "al", "ar": "ar", "am": "am", "n": "n", "l": "l", "r": "r"}
LAST = "ynlrmsod"
FIRST = ("o", "q", "ch", "d", "a", "y", "l", "k", "s", "r", "p")

Word = tuple[str, ...]
Stream = list[np.ndarray]


def main() -> None:
    rng = np.random.default_rng(7)
    latin = letters_of(PLAIN)
    print("second-order information of the stream of classes inside lines, bits; excess = I2 of the text - I2 of first-order chains")
    for form, layers in FORMS:
        for hand in HANDS:
            lines = [line[1:-1] for paragraph in corpus.paragraphs(layers, hands=hand) for line in paragraph if len(line) >= 5]
            print(f"\n== {form}, hand {hand}: {len(lines)} lines, {sum(map(len, lines))} words inside lines")
            for name, class_of in classes_of(lines).items():
                stream = coded([[class_of(word) for word in line] for line in lines])
                report(name, stream, rng, shuffled=True)

                if form == PLANTED_FORM:
                    for noise in NOISE:
                        report(f"   planted wheel, {noise:.0%} of places random", planted(stream, latin, noise, rng), rng, shuffled=True)


def classes_of(lines: list[list[Word]]) -> dict[str, Callable[[Word], str]]:
    cores = Counter(parts(word)[1] for line in lines for word in line)
    common = {core for core, _ in cores.most_common(CORES)}
    return {
        "ending": lambda word: parts(word)[2],
        "endings grouped": lambda word: GROUPS.get(parts(word)[2], "-"),
        "core": lambda word: parts(word)[1] if parts(word)[1] in common else "*",
        "beginning": lambda word: parts(word)[0],
        "last glyph": lambda word: word[-1] if word[-1] in LAST else "*",
        "first glyph": lambda word: word[0] if word[0] in FIRST else "*",
    }


def coded(lines: list[list[str]]) -> Stream:
    index = {name: i for i, name in enumerate(sorted({c for line in lines for c in line}))}
    return [np.array([index[c] for c in line]) for line in lines if len(line) >= 3]


def report(name: str, stream: Stream, rng: np.random.Generator, shuffled: bool) -> None:
    size = 1 + max(int(line.max()) for line in stream)
    h0, h1, h2 = entropies(stream, size)
    mean, spread = chain_null(stream, size, rng, RUNS)
    excess = h1 - h2 - mean
    out = f"{name:<36} classes {size:<3} H0 {h0:.3f}  I1 {h0 - h1:.3f}  I2 {h1 - h2:.3f}  chains {mean:.3f} ± {spread:.3f}  excess {excess:+.3f} ({excess / spread:+.1f} sd)"

    if shuffled:
        out += f"  lines shuffled {shuffled_excess(stream, size, rng):+.3f}"

    print(out, flush=True)


def entropies(stream: Stream, size: int) -> tuple[float, float, float]:
    a = np.concatenate([line[:-2] for line in stream])
    b = np.concatenate([line[1:-1] for line in stream])
    c = np.concatenate([line[2:] for line in stream])
    h0 = entropy(np.bincount(c, minlength=size))
    h1 = entropy(np.bincount(b * size + c, minlength=size**2)) - entropy(np.bincount(b, minlength=size))
    h2 = entropy(np.bincount((a * size + b) * size + c, minlength=size**3)) - entropy(np.bincount(a * size + b, minlength=size**2))
    return h0, h1, h2


def entropy(counts: np.ndarray) -> float:
    counts = counts[counts > 0].astype(float)
    share = counts / counts.sum()
    return float(-(share * np.log2(share)).sum())


def chain_null(stream: Stream, size: int, rng: np.random.Generator, runs: int) -> tuple[float, float]:
    """
    Mean and sd of I2 over first-order chains with the transitions, the first classes and the line lengths of the stream.
    """
    first = np.bincount(np.array([line[0] for line in stream]), minlength=size).astype(float)
    pairs = np.full((size, size), 1e-9)
    for line in stream:
        np.add.at(pairs, (line[:-1], line[1:]), 1)

    steps = np.cumsum(pairs / pairs.sum(1, keepdims=True), axis=1)
    lengths = np.array([len(line) for line in stream])
    seen = []
    for _ in range(runs):
        made = np.zeros((len(stream), lengths.max()), dtype=int)
        made[:, 0] = rng.choice(size, size=len(stream), p=first / first.sum())
        for place in range(1, lengths.max()):
            made[:, place] = np.minimum((steps[made[:, place - 1]] < rng.random(len(stream))[:, None]).sum(1), size - 1)

        _, h1, h2 = entropies([row[:length] for row, length in zip(made, lengths)], size)
        seen.append(h1 - h2)

    return float(np.mean(seen)), float(np.std(seen))


def shuffled_excess(stream: Stream, size: int, rng: np.random.Generator) -> float:
    """
    The excess of I2 over first-order chains when the words of every line stand in random order.
    """
    seen = []
    for _ in range(SHUFFLED):
        mixed = [rng.permutation(line) for line in stream]
        _, h1, h2 = entropies(mixed, size)
        seen.append(h1 - h2 - chain_null(mixed, size, rng, SHUFFLED_RUNS)[0])

    return float(np.mean(seen))


def planted(stream: Stream, text: str, noise: float, rng: np.random.Generator) -> Stream:
    """
    The steps of the Latin text on a wheel, written in the lines of the stream with its classes by frequency rank.
    """
    size = 1 + max(int(line.max()) for line in stream)
    by_rank = [c for c, _ in Counter(np.concatenate(stream).tolist()).most_common()]
    kept = [letter for letter, _ in Counter(text).most_common(size)]
    place = {letter: i for i, letter in enumerate(rng.permutation(kept))}
    letters = np.array([place[c] for c in text if c in place])
    steps, at = [], 0
    for line in stream:
        chunk = letters[at : at + len(line) + 1]
        at += len(line) + 1
        steps.append((chunk[1:] - chunk[:-1]) % size)

    ranked = [step for step, _ in Counter(np.concatenate(steps).tolist()).most_common()]
    written = np.full(size, by_rank[-1])
    for rank, step in enumerate(ranked):
        written[step] = by_rank[min(rank, len(by_rank) - 1)]

    pool = np.concatenate(stream)
    out = []
    for line in steps:
        made = written[line]
        wrong = rng.random(len(made)) < noise
        made[wrong] = pool[rng.integers(len(pool), size=int(wrong.sum()))]
        out.append(made)

    return out


def letters_of(name: str) -> str:
    text = Path(f"period/{name}.txt").read_text(errors="ignore").lower()
    return "".join(c for c in unicodedata.normalize("NFD", text) if "a" <= c <= "z")


if __name__ == "__main__":
    main()
