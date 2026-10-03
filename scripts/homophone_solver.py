"""
A solver for a script in which a letter has more than one sign.

substitution_solver.py insists on one sign per letter; a real language written with free variants of signs
or with separate forms at the end of a word defeats it (review of 2 Oct 2026). Here the key is any function
sign -> letter (several signs may share a letter), found by annealing against the letter trigram model of
the candidate language.

Calibration, on a sample of corpus texts: the second half of the text written
- "plain": one sign per letter,
- "variants 80:20": the five most frequent letters have two signs each, the second used in a fifth of cases,
- "variants 50:50": the same, used evenly,
- "final forms": the last letter of every word has its own sign,
- "both": variants 80:20 and final forms;
reported: share of signs given their true letter, and the score in bits per character next to the plain text.

Then Voynich B (glyphs as read; with free variants merged; with spaces made regular, p written as k in the
first line of a paragraph and the first glyph of the paragraph dropped) and the content-free recipe gen_e, against the first text of every
language group of the corpus.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/homophone_solver.py [calibrate]
"""

from __future__ import annotations

import sys
import math
import random
import statistics
from pathlib import Path
from collections import Counter
from gen_e import BEST
from gen_e import generate
from lines import voynich_paragraphs
from extra_letter import read
from lm_gain import read_text
from multiprocessing import Pool
from order_beyond_seam import merge
from order_beyond_seam import respace
from substitution_solver import WORDS
from substitution_solver import Model
from substitution_solver import LETTERS

import numpy

RESTARTS = 3
STEPS = 6000
WEIGHT = 1.0
HOT = 40.0
COLD = 0.5
KINDS = ("plain", "variants 80:20", "variants 50:50", "final forms", "both")

Sequence = list[tuple[str, ...]]


def main() -> None:
    paths = [p for p in sorted(Path("period").glob("*.txt"))]
    if len(sys.argv) > 1 and sys.argv[1] == "calibrate":
        with Pool(4) as pool:
            rows = [r for r in pool.imap_unordered(calibrate, paths[::30]) if r]
        print(f"  {len(rows)} texts; share of signs given their true letter (5 % / median) and score solved | plain (median)")
        for k, kind in enumerate(KINDS):
            recovered = sorted(r[1][k][0] for r in rows)
            print(f"     {kind:<16} {recovered[len(recovered) // 20]:.0%} / {statistics.median(recovered):.0%}     {statistics.median(r[1][k][1] for r in rows):.2f} | {statistics.median(r[2] for r in rows):.2f}")
        return

    groups = {}
    for path in paths:
        groups.setdefault(path.stem.split("_")[0], path)
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(groups.values())) if r]
    names = list(texts())
    print(f"  {len(rows)} texts; solved score in bits per character under each text's model (plain second half: median {statistics.median(r[1] for r in rows):.2f})")
    for k, name in enumerate(names):
        column = sorted(r[2][k] for r in rows)
        closest = sorted((r[2][k] - r[1], r[0], r[1], r[2][k]) for r in rows)[:4]
        print(f"     {name:<44} 5 % {column[len(column) // 20]:.2f}, median {statistics.median(column):.2f}; closest: " + "; ".join(f"{t[:28]} {p:.2f} -> {s:.2f}" for _, t, p, s in closest))


def texts() -> dict[str, Sequence]:
    paragraphs = [p for language, p in read() if language == "B"]
    raw = [w for p in paragraphs for line in p for w in line][:WORDS]
    merged = [merge(w) for w in raw]
    pages = [[line for line in p] for p in paragraphs]
    plain_lines = []
    for p in respace(pages):
        for number, line in enumerate(p):
            line = [merge(w) for w in line]
            if number == 0:
                line = [tuple("k" if g == "p" else g for g in w) for w in line]
                if len(line[0]) > 2:
                    line[0] = line[0][1:]
            plain_lines.append(line)
    undone = [w for line in plain_lines for w in line if w][:WORDS]
    template = voynich_paragraphs("B")
    recipe = [w for p in generate(template, random.Random(8), *BEST) for line in p for w in line][:WORDS]
    real_merged = [w for p in template for line in p for w in line][:WORDS]
    return {"Voynich B, glyphs as read": raw, "Voynich B, free variants merged": merged, "Voynich B, + spaces regular, first line undone": undone, "Voynich B (merged alphabet of the recipe)": real_merged, "recipe without content": recipe}


def scan(path: Path) -> tuple[str, float, list[float]] | None:
    words = read_text(path.stem)
    if len(words) < 2 * WORDS + 2000:
        return None
    rng = random.Random(path.stem)
    half = len(words) // 2
    alphabet = [c for c, _ in Counter(c for w in words[:half] for c in w).most_common(LETTERS)]
    model = Model(words[:half], alphabet)
    own = [tuple(c for c in w if c in model.index) for w in words[half : half + WORDS]]
    plain = model.score_plain([w for w in own if w])
    return path.stem, plain, [solve(model, text, rng)[0] for text in texts().values()]


def calibrate(path: Path) -> tuple[str, list[tuple[float, float]], float] | None:
    words = read_text(path.stem)
    if len(words) < 2 * WORDS + 2000:
        return None
    rng = random.Random(path.stem)
    half = len(words) // 2
    alphabet = [c for c, _ in Counter(c for w in words[:half] for c in w).most_common(LETTERS)]
    model = Model(words[:half], alphabet)
    own = [tuple(c for c in w if c in model.index) for w in words[half : half + WORDS]]
    own = [w for w in own if w]
    out = []
    for kind in KINDS:
        cipher, truth = encode(own, kind, alphabet, rng)
        score, key = solve(model, cipher, rng)
        counts = Counter(s for w in cipher for s in w)
        out.append((sum(n for s, n in counts.items() if key[s] == truth[s]) / sum(counts.values()), score))
    return path.stem, out, model.score_plain(own)


def encode(words: Sequence, kind: str, alphabet: list[str], rng: random.Random) -> tuple[Sequence, dict[str, str]]:
    top = set(alphabet[:5])
    share = {"variants 80:20": 0.2, "both": 0.2, "variants 50:50": 0.5}.get(kind, 0.0)
    final = kind in ("final forms", "both")
    truth = {}
    out = []
    for word in words:
        signs = []
        for position, letter in enumerate(word):
            sign = letter
            if letter in top and rng.random() < share:
                sign += "2"
            if final and position == len(word) - 1:
                sign += "$"
            truth[sign] = letter
            signs.append(sign)
        out.append(tuple(signs))
    names = dict(zip(sorted(truth), rng.sample(range(1000), len(truth))))
    return [tuple(f"#{names[s]}" for s in w) for w in out], {f"#{names[s]}": letter for s, letter in truth.items()}


def solve(model: Model, words: Sequence, rng: random.Random) -> tuple[float, dict[str, str]]:
    symbols = [s for s, _ in Counter(c for w in words for c in w).most_common()]
    position = {s: i for i, s in enumerate(symbols)}
    k = len(symbols)
    stream = [k]
    for w in words:
        stream += [position[c] for c in w] + [k]
    stream = numpy.array(stream)
    counts = numpy.zeros((k + 1, k + 1, k + 1))
    numpy.add.at(counts, (stream[:-2], stream[1:-1], stream[2:]), 1)
    total = counts.sum()
    space = model.space
    log = model.log
    sign_share = numpy.bincount(stream[stream < k], minlength=k) / (stream < k).sum()
    letter_share = numpy.maximum(model.share, 1e-6)

    def evaluate(mapping: numpy.ndarray) -> float:
        """
        Log-probability of the decoded text, minus a charge when its letter frequencies leave those of the language.
        """
        full = numpy.append(mapping, space)
        decoded = numpy.bincount(mapping, weights=sign_share, minlength=space)
        used = decoded > 0
        divergence = float((decoded[used] * numpy.log2(decoded[used] / letter_share[used])).sum())
        return float((counts * log[numpy.ix_(full, full, full)]).sum()) - WEIGHT * total * divergence

    best_score, best_map = -numpy.inf, None
    for restart in range(RESTARTS):
        mapping = numpy.array([min(i, space - 1) for i in range(k)]) if restart == 0 else numpy.array([rng.randrange(space) for _ in range(k)])
        current = evaluate(mapping)
        for step in range(STEPS):
            temperature = HOT * (COLD / HOT) ** (step / STEPS)
            i = rng.randrange(k)
            old = mapping[i]
            if rng.random() < 0.5:
                j = rng.randrange(k)
                mapping[i], mapping[j] = mapping[j], mapping[i]
                undo = (i, j)
            else:
                mapping[i] = rng.randrange(space)
                undo = None
            candidate = evaluate(mapping)
            if candidate >= current or rng.random() < math.exp((candidate - current) / temperature):
                current = candidate
            elif undo:
                mapping[undo[0]], mapping[undo[1]] = mapping[undo[1]], mapping[undo[0]]
            else:
                mapping[i] = old
        if current > best_score:
            best_score, best_map = current, mapping.copy()
    full = numpy.append(best_map, space)
    return -float((counts * log[numpy.ix_(full, full, full)]).sum()) / total, {s: model.alphabet[m] for s, m in zip(symbols, best_map)}


if __name__ == "__main__":
    main()
