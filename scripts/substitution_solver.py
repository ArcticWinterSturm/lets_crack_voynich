"""
Simple substitution, solved by brute search, against every text of the corpus. (RemoteFox, 2 Oct 2026: "map the
glyphs to our alphabet, rotate letters until it starts to sound like a language")

For every period text: a letter trigram model (with the space) from its first half. A hill-climbing solver
looks for the one-to-one map glyph -> letter under which the ciphertext is most probable. Per text four
ciphertexts of the same size (WORDS words):
- own: the second half of the same text under a random substitution (the solver must get it back; the
  share of letters recovered is reported),
- foreign: a text of another language under a random substitution (what a real language that is NOT this
  one reaches),
- Voynich B and Voynich A (raw EVA glyphs).
Score = bits per character of the solved text under the model (lower = more like the language); "plain" is
the second half of the text itself, unenciphered.

Writes substitution_solver.tsv and, for every text, the solved Voynich B sample to substitution/<text>.txt.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/substitution_solver.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from extra_letter import read
from lm_gain import read_text
from multiprocessing import Pool

import numpy

WORDS = 6000
LETTERS = 36
RESTARTS = 4
STEPS = 3500
SMOOTHING = 0.05
FOREIGN = ("latin_herbarium_egerton747", "italianmed_aldobrandino_libro_cura_malattie")

Sequence = list[tuple[str, ...]]


def main() -> None:
    paths = sorted(Path("period").glob("*.txt"))
    Path("substitution").mkdir(exist_ok=True)
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, paths) if r]
    rows.sort(key=lambda r: r[5] - r[2])
    header = ("text", "plain", "own solved", "own letters recovered", "foreign solved", "Voynich B solved", "Voynich A solved")
    Path("substitution_solver.tsv").write_text("\n".join(["\t".join(header)] + ["\t".join(str(round(v, 3)) if isinstance(v, float) else v for v in r) for r in rows]) + "\n")

    print(f"  {len(rows)} texts; bits per character under the text's own trigram model")
    for index, label in ((1, "plain second half"), (2, "own text, enciphered and solved"), (4, "foreign language, enciphered and solved"), (5, "Voynich B solved"), (6, "Voynich A solved")):
        column = sorted(r[index] for r in rows)
        print(f"     {label:<42} 5 % {column[len(column) // 20]:.2f}, median {statistics.median(column):.2f}, 95 % {column[-len(column) // 20]:.2f}")
    recovered = sorted(r[3] for r in rows)
    print(f"     letters of the own text recovered: 5 % {recovered[len(recovered) // 20]:.0%}, median {statistics.median(recovered):.0%}; texts solved to 90 % or more: {sum(v >= 0.9 for v in recovered)} of {len(recovered)}")
    print(f"     texts where solved Voynich B scores better than the solved foreign language: {sum(r[5] < r[4] for r in rows)}; better than the solved own text: {sum(r[5] < r[2] for r in rows)}")
    print("\n  texts where Voynich B comes closest to the solved own text (bits per character)")
    print(f"     {'text':<58}{'plain':>7}{'own':>7}{'foreign':>9}{'Voy B':>7}{'Voy A':>7}")
    for r in rows[:25]:
        print(f"     {r[0][:56]:<58}{r[1]:>7.2f}{r[2]:>7.2f}{r[4]:>9.2f}{r[5]:>7.2f}{r[6]:>7.2f}")


def scan(path: Path) -> tuple | None:
    words = read_text(path.stem)
    if len(words) < 2 * WORDS + 2000:
        return None
    rng = random.Random(path.stem)
    half = len(words) // 2
    alphabet = [c for c, _ in Counter(c for w in words[:half] for c in w).most_common(LETTERS)]
    model = Model(words[:half], alphabet)
    own = [tuple(c for c in w if c in model.index) for w in words[half : half + WORDS]]
    own = [w for w in own if w]
    plain = model.score_plain(own)
    solved_own, key = solve(model, scramble(own, rng), rng)
    truth = {cipher: letter for letter, cipher in scramble.key.items()}
    recovered = sum(count for (cipher, count) in Counter(c for w in scramble(own, None) for c in w).items() if key.get(cipher) == truth[cipher]) / sum(map(len, own))
    foreign_name = FOREIGN[1] if path.stem.startswith("latin") else FOREIGN[0]
    foreign = [tuple(w) for w in read_text(foreign_name)[:WORDS]]
    solved_foreign, _ = solve(model, scramble(foreign, rng), rng)
    results = []
    for language in ("B", "A"):
        voynich = [w for lang, p in read() if lang == language for line in p for w in line][:WORDS]
        score, key = solve(model, voynich, rng)
        results.append(score)
        if language == "B":
            Path("substitution").mkdir(exist_ok=True)
            Path(f"substitution/{path.stem}.txt").write_text(" ".join("".join(key.get(g, "?") for g in w) for w in voynich[:400]) + "\n")
    return path.stem, plain, solved_own, recovered, solved_foreign, results[0], results[1]


def scramble(words: Sequence, rng: random.Random | None) -> Sequence:
    """
    A random one-to-one substitution; with rng None the last key is reused.
    """
    if rng is not None:
        letters = sorted({c for w in words for c in w})
        scramble.key = dict(zip(letters, rng.sample([f"#{i}" for i in range(len(letters))], len(letters))))
    return [tuple(scramble.key[c] for c in w) for w in words]


class Model:
    def __init__(self, words: list[str], alphabet: list[str]) -> None:
        self.alphabet = alphabet
        self.index = {c: i for i, c in enumerate(alphabet)}
        self.space = len(alphabet)
        size = self.space + 1
        counts = numpy.full((size, size, size), SMOOTHING)
        stream = self.encode([tuple(c for c in w if c in self.index) for w in words])
        numpy.add.at(counts, (stream[:-2], stream[1:-1], stream[2:]), 1)
        self.log = numpy.log2(counts / counts.sum(axis=2, keepdims=True))
        letters = numpy.bincount(stream[stream < self.space], minlength=self.space)
        self.share = letters / letters.sum()

    def encode(self, words: Sequence) -> numpy.ndarray:
        out = [self.space]
        for w in words:
            out += [self.index[c] for c in w] + [self.space]
        return numpy.array(out)

    def score_plain(self, words: Sequence) -> float:
        stream = self.encode(words)
        return -float(self.log[stream[:-2], stream[1:-1], stream[2:]].mean())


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
    letters = max(model.space, k)
    log = numpy.full((letters + 1, letters + 1, letters + 1), float(model.log.min()))
    log[: model.space, : model.space, : model.space] = model.log[: model.space, : model.space, : model.space]
    for axis_space in range(3):
        source = [slice(0, model.space)] * 3
        target = [slice(0, model.space)] * 3
        source[axis_space] = model.space
        target[axis_space] = letters
        log[tuple(target)] = model.log[tuple(source)]
    log[: model.space, letters, letters] = model.log[: model.space, model.space, model.space]
    log[letters, : model.space, letters] = model.log[model.space, : model.space, model.space]
    log[letters, letters, : model.space] = model.log[model.space, model.space, : model.space]

    def evaluate(mapping: numpy.ndarray) -> float:
        full = numpy.append(mapping, letters)
        return float((counts * log[numpy.ix_(full, full, full)]).sum())

    best_score, best_map = -numpy.inf, None
    for restart in range(RESTARTS):
        mapping = numpy.arange(letters)
        if restart:
            rng.shuffle(mapping)
        current = evaluate(mapping[:k])
        for _ in range(STEPS):
            i, j = rng.randrange(k), rng.randrange(letters)
            if i == j:
                continue
            mapping[i], mapping[j] = mapping[j], mapping[i]
            candidate = evaluate(mapping[:k])
            if candidate > current:
                current = candidate
            else:
                mapping[i], mapping[j] = mapping[j], mapping[i]
        if current > best_score:
            best_score, best_map = current, mapping[:k].copy()
    key = {s: (model.alphabet[m] if m < model.space else "?") for s, m in zip(symbols, best_map)}
    return -best_score / total, key


if __name__ == "__main__":
    main()
