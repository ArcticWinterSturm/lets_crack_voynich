"""
Attack on a verbose homophonic cipher: every part of a Voynich word writes one plaintext letter.

Reading "parts": a word is prefix + core + ending (word_parts.py) and each non-empty part is one cipher symbol,
so a word carries 2-3 letters and the spaces mean nothing. Many symbols may write the same letter (homophones).
Other readings for comparison: every glyph a symbol, every word a symbol.

The attack is a hidden Markov model per candidate language: hidden states are the language's letters, the
transitions are fixed to its letter bigrams, only the emissions P(symbol | letter, slot) are learned (EM on half
of the lines). The slot of every symbol (prefix, core or ending) is given to the model for free: without that
the prefix-core-ending rhythm alone fits the consonant-vowel rhythm of any language (first run, 1 Oct 2026:
the calibration cipher scored Italian last). Score: held-out bits per symbol gained over a model without
transitions.

Controls that must stay low:
- the same language read backwards (same strength of letter coupling, wrong direction),
- the content-free generator gen_a.py read the same way (word structure alone must not look like language).
Calibration that must come out high: Italian enciphered with the symbol inventory of Voynich B, every symbol
type dealt to a random letter (heavy homophony), laid out in Voynich's own slot pattern.

Lines are independent sequences (batched), so the plaintext is assumed to restart at every line.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/parts_hmm.py [all]
"""

from __future__ import annotations

import sys
import random
import unicodedata
import numpy as np
from pathlib import Path
from gen_a import generate
from collections import Counter
from word_parts import split
from multiprocessing import Pool
from collections import defaultdict
from lines import voynich_paragraphs
from period_battery import load_period_samples

ITERATIONS = 30
RESTARTS = 2
ALPHA = 0.1
RARE = 5
QUICK = ("italian", "latin", "occitan", "castilian", "mhg", "oldczech")
READINGS = ("parts", "glyphs", "words")

Symbol = tuple[str, str]
Line = list[Symbol]


def main() -> None:
    wide = "all" in sys.argv
    samples = load_period_samples(Path("period"))
    languages = sorted(samples) if wide else list(QUICK)
    models = {name: transitions(samples[name]) for name in languages}

    B = [line for p in voynich_paragraphs("B") for line in p]
    A = [line for p in voynich_paragraphs("A") for line in p]
    generated = [line for p in generate(voynich_paragraphs("B"), random.Random(101)) for line in p]
    italian = [c for w in samples["italian"] for c in letters(w)]

    texts = {}
    for reading in ("parts",) if wide or "parts" in sys.argv else READINGS:
        texts[f"{reading}: cipher of Italian (calibration)"] = cipher(read(B, reading), italian, random.Random(3), nulls=0.0)
        texts[f"{reading}: cipher of Italian, 30 % nulls"] = cipher(read(B, reading), italian, random.Random(3), nulls=0.3)
        texts[f"{reading}: Voynich B"] = read(B, reading)
        texts[f"{reading}: Voynich A"] = read(A, reading)
        texts[f"{reading}: generator gen_a (control)"] = read(generated, reading)

    jobs = [(text_name, lines, name, model) for text_name, lines in texts.items() for name, model in models.items()]
    with Pool(4) as pool:
        results = pool.map(job, jobs)
    table = defaultdict(dict)
    for (text_name, _, name, _), value in zip(jobs, results):
        table[text_name][name] = value

    rows = ["text\tlanguage\tforward\tbackward"]
    for text_name, by_language in table.items():
        lines = texts[text_name]
        symbols = sum(map(len, lines))
        print(f"\n== {text_name}: {symbols} symbols, {symbols / len(lines):.1f} per line; held-out gain in bits per symbol, forward / backward")
        ranked = sorted(by_language.items(), key=lambda item: -item[1][0])
        for name, (forward, backward) in ranked[: 12 if wide else len(ranked)]:
            print(f"   {name:<16}{forward:+.3f} / {backward:+.3f}   forward − backward {forward - backward:+.3f}")
        if wide:
            values = [f for f, _ in by_language.values()]
            margins = [f - b for f, b in by_language.values()]
            print(f"   all {len(values)} languages: forward median {np.median(values):+.3f}, maximum {max(values):+.3f}; forward − backward median {np.median(margins):+.3f}, maximum {max(margins):+.3f}")
        rows.extend(f"{text_name}\t{name}\t{f:.4f}\t{b:.4f}" for name, (f, b) in by_language.items())
    Path("parts_hmm_all.tsv" if wide else "parts_hmm.tsv").write_text("\n".join(rows) + "\n")


def letters(word: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", word.lower()) if c.isalpha())


def transitions(words: list[str]) -> tuple[np.ndarray, np.ndarray]:
    stream = [c for w in words for c in letters(w)]
    common = [c for c, n in Counter(stream).most_common() if n >= len(stream) / 2000]
    index = {c: i for i, c in enumerate(common)}
    stream = [index[c] for c in stream if c in index]
    counts = np.full((len(common), len(common)), 0.5)
    np.add.at(counts, (stream[:-1], stream[1:]), 1)
    start = np.bincount(stream, minlength=len(common)).astype(float)
    return counts / counts.sum(1, keepdims=True), start / start.sum()


def read(lines: list[list[tuple[str, ...]]], reading: str) -> list[Line]:
    out = []
    for line in lines:
        symbols: Line = []
        for word in line:
            if reading == "words":
                symbols.append(("w", "".join(word)))
            elif reading == "glyphs":
                symbols.extend(("g", g) for g in word)
            else:
                symbols.extend((slot, "".join(part)) for slot, part in zip("pce", split(word)) if part)
        if len(symbols) >= 2:
            out.append(symbols)
    return out


def cipher(template: list[Line], plaintext: list[str], rng: random.Random, nulls: float) -> list[Line]:
    """
    Italian letters written with the template's own symbols: every symbol type belongs to one random letter,
    a letter is written with one of its symbols of the slot the template has at that place.
    """
    alphabet = sorted(set(plaintext))
    frequency = Counter(s for line in template for s in line)
    by_slot = defaultdict(lambda: defaultdict(list))
    everything = defaultdict(list)
    for symbol in frequency:
        by_slot[symbol[0]][rng.choice(alphabet)].append(symbol)
        everything[symbol[0]].append(symbol)
    feed = iter(plaintext)
    out = []
    for line in template:
        symbols = []
        for slot, _ in line:
            options = everything[slot] if rng.random() < nulls else by_slot[slot][next(feed)] or everything[slot]
            symbols.append(rng.choices(options, weights=[frequency[s] for s in options])[0])
        out.append(symbols)
    return out


def job(arguments: tuple) -> tuple[float, float]:
    _, lines, _, (transition, start) = arguments
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    counts = Counter(s for line in train for s in line)
    vocabulary = {}
    for symbol, count in counts.items():
        vocabulary.setdefault(symbol if count >= RARE else (symbol[0], "<rare>"), len(vocabulary))
    for slot in {s[0] for line in lines for s in line}:
        vocabulary.setdefault((slot, "<rare>"), len(vocabulary))
    train_batch = batch(train, vocabulary)
    test_batch = batch(test, vocabulary)
    slots = sorted({symbol[0] for symbol in vocabulary})
    groups = [np.array([i for symbol, i in vocabulary.items() if symbol[0] == slot]) for slot in slots]

    rng = np.random.default_rng(7)
    reverse = (transition * start[:, None]).T / start[:, None]
    reverse /= reverse.sum(1, keepdims=True)
    independent = np.tile(start, (len(start), 1))
    baseline = held_out(train_batch, test_batch, groups, independent, start, rng, restarts=1)
    return tuple(held_out(train_batch, test_batch, groups, matrix, start, rng, RESTARTS) - baseline for matrix in (transition, reverse))


def batch(lines: list[Line], vocabulary: dict) -> tuple[np.ndarray, np.ndarray]:
    longest = max(map(len, lines))
    observed = np.zeros((len(lines), longest), dtype=int)
    mask = np.zeros((len(lines), longest), dtype=bool)
    for i, line in enumerate(lines):
        ids = [vocabulary.get(s, vocabulary[s[0], "<rare>"]) for s in line]
        observed[i, : len(ids)] = ids
        mask[i, : len(ids)] = True
    return observed, mask


def within_slots(counts: np.ndarray, groups: list[np.ndarray]) -> np.ndarray:
    """
    Emissions P(symbol | letter, slot): the slot of every symbol is given, so each slot's symbols sum to one.
    """
    emission = np.zeros_like(counts)
    for group in groups:
        emission[:, group] = counts[:, group] / counts[:, group].sum(1, keepdims=True)
    return emission


def held_out(train, test, groups: list[np.ndarray], transition: np.ndarray, start: np.ndarray, rng, restarts: int) -> float:
    size = sum(map(len, groups))
    best_emission, best_likelihood = None, -np.inf
    for _ in range(restarts):
        emission = within_slots(rng.dirichlet(np.ones(size), size=len(start)), groups)
        likelihood = -np.inf
        for _ in range(ITERATIONS):
            posterior, likelihood = forward_backward(train, transition, start, emission)
            counts = np.full((len(start), size), ALPHA / size)
            observed, mask = train
            np.add.at(counts.T, observed[mask], posterior[mask])
            emission = within_slots(counts, groups)
        if likelihood > best_likelihood:
            best_emission, best_likelihood = emission, likelihood
    return forward_backward(test, transition, start, best_emission)[1] / test[1].sum()


def forward_backward(data: tuple[np.ndarray, np.ndarray], transition: np.ndarray, start: np.ndarray, emission: np.ndarray) -> tuple[np.ndarray, float]:
    """
    Scaled forward-backward over all lines at once; returns state posteriors (lines x time x states) and total log2 likelihood.
    """
    observed, mask = data
    lines, length = observed.shape
    states = len(start)
    likelihood = emission.T[observed]
    alpha = np.zeros((lines, length, states))
    scale = np.ones((lines, length))
    alpha[:, 0] = start * likelihood[:, 0]
    scale[:, 0] = alpha[:, 0].sum(1)
    alpha[:, 0] /= scale[:, 0, None]
    for t in range(1, length):
        step = (alpha[:, t - 1] @ transition) * likelihood[:, t]
        total = step.sum(1)
        live = mask[:, t]
        scale[live, t] = total[live]
        alpha[:, t] = np.where(live[:, None], step / np.maximum(total, 1e-300)[:, None], alpha[:, t - 1])
    beta = np.ones((lines, length, states))
    for t in range(length - 2, -1, -1):
        live = mask[:, t + 1]
        step = (likelihood[:, t + 1] * beta[:, t + 1]) @ transition.T / scale[:, t + 1, None]
        beta[:, t] = np.where(live[:, None], step, beta[:, t + 1])
    posterior = alpha * beta
    posterior /= np.maximum(posterior.sum(2, keepdims=True), 1e-300)
    return posterior, float(np.log2(scale[mask]).sum())


if __name__ == "__main__":
    main()
