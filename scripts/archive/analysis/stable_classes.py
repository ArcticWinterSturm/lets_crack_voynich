"""
What a letter cipher cannot hide: the total of all shapes of one letter is spread evenly through the text.

However many homophones a letter has and however the scribe's taste among them drifts from sheet to sheet,
the sum of their counts in a block follows the letter's steady frequency (coin-toss noise only). So among
the symbol counts per block there must be as many "quiet" directions as there are letters.

Method: counts of every symbol (rare ones pooled) in blocks of SIZE symbols, each standardized by its
coin-toss noise. The eigenvalues of their covariance say how much every independent direction swings relative
to a coin toss; the same stream shuffled gives the band of pure noise. Reported: how many directions are
quiet (inside that band, up to QUIET x its upper edge). Comparing rank by rank undercounts: the loud directions
push the quiet ones to ranks where the noise band is at its bottom (second run, 1 Oct 2026).

Only exhaustive symbol sets are tested (every word has exactly one ending and one prefix): pooling part of a
letter's shapes into "other" would tear its group apart (first run, 1 Oct 2026).

Calibration: a letter cipher whose preference among a letter's shapes is redrawn for every sheet (must keep
about one quiet direction per letter); letters, last letters and first letters of every single period text.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/stable_classes.py
"""

from __future__ import annotations

import random
import statistics
import numpy as np
from pathlib import Path
from gen_a import generate
from word_parts import parts
from lm_gain import read_text
from pages import voynich_pages
from collections import Counter
from lines import voynich_paragraphs

MINIMUM_SHARE = 0.004
SIZE = 150
SHUFFLES = 20
QUIET = 1.15
LIMIT = 24_000
GROUPS = (("H", "A", "1"), ("S", "B", "3"), ("B", "B", "2"))
SHEET = 1100


def main() -> None:
    rng = random.Random(53)
    print(f"  symbols with a share of at least {MINIMUM_SHARE:.1%} + other, blocks of {SIZE}; quiet = eigenvalue inside the band of the shuffled stream (up to {QUIET} x its largest)")
    print(f"  {'':<44}{'blocks':>7}{'quiet':>7}{'of':>4}   swing of the 5 quietest and 3 loudest directions (x shuffled)")

    italian = [c for w in read_text("italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento") for c in w]
    for homophones in (1, 3, 6):
        report(f"drifting cipher, {homophones} shapes per letter", drifting_cipher(italian, rng, 0.0, homophones), rng)
    report("drifting cipher, 3 shapes, 40 % nulls", drifting_cipher(italian, rng, 0.4, 3), rng)

    pages = voynich_pages()
    for group in GROUPS:
        words = [parts(w) for p in pages if (p.section, p.language, p.hand) == group for w in p.words]
        for index, slot in ((2, "endings"), (0, "prefixes")):
            report(f"Voynich {'/'.join(group)} {slot}", [t[index] for t in words], rng)
    for language in ("B", "A"):
        words = [parts(w) for p in voynich_paragraphs(language) for line in p for w in line]
        for index, slot in ((2, "endings"), (0, "prefixes")):
            report(f"Voynich {language} {slot}", [t[index] for t in words], rng)
    generated = [parts(w) for p in generate(voynich_paragraphs("B"), random.Random(101)) for line in p for w in line]
    report("generator gen_a endings", [t[2] for t in generated], rng)

    rows = {"letters": [], "last letter of the word": [], "first letter of the word": []}
    for path in sorted(Path("period").glob("*.txt")):
        words = read_text(path.stem)
        if len(words) < 12_000:
            continue
        rows["letters"].append(report("", [c for w in words[:8000] for c in w], rng, show=False))
        rows["last letter of the word"].append(report("", [w[-1] for w in words], rng, show=False))
        rows["first letter of the word"].append(report("", [w[0] for w in words], rng, show=False))
    for label, values in rows.items():
        shares = sorted(q / n for q, n in values)
        print(f"  {len(values)} single texts, {label}: share of quiet directions 5 % {shares[len(shares) // 20]:.0%}, median {statistics.median(shares):.0%}, 95 % {shares[-len(shares) // 20]:.0%}; texts with at most a tenth quiet: {sum(s <= 0.1 for s in shares)}", flush=True)


def drifting_cipher(plaintext: list[str], rng: random.Random, nulls: float, homophones: int) -> list[str]:
    """
    Every letter has `homophones` symbols; for every sheet the preference among them is redrawn. Nulls are 10 shared filler symbols.
    """
    alphabet = sorted(set(plaintext))
    out = []
    feed = iter(plaintext)
    while len(out) < LIMIT:
        preference = {c: [rng.gammavariate(0.5, 1) for _ in range(homophones)] for c in alphabet}
        fillers = [rng.gammavariate(0.5, 1) for _ in range(10)]
        for _ in range(SHEET):
            if rng.random() < nulls:
                out.append(f"null{rng.choices(range(10), weights=fillers)[0]}")
                continue
            c = next(feed)
            out.append(f"{c}{rng.choices(range(homophones), weights=preference[c])[0]}")
    return out


def report(name: str, stream: list, rng: random.Random, show: bool = True) -> tuple[int, int]:
    stream = stream[:LIMIT]
    observed = spectrum(stream)
    shuffled = np.array([spectrum(rng.sample(stream, len(stream))) for _ in range(SHUFFLES if show else 8)])
    ratio = (observed / shuffled.mean(0))[1:]
    quiet = int((observed[1:] <= QUIET * np.quantile(shuffled[:, -1], 0.95)).sum())
    if show:
        print(f"  {name:<44}{len(stream) // SIZE:>7}{quiet:>7}{len(ratio):>4}   " + " ".join(f"{r:.2f}" for r in ratio[:5]) + "  …  " + " ".join(f"{r:.1f}" for r in ratio[-3:]), flush=True)
    return quiet, len(ratio)


def spectrum(stream: list) -> np.ndarray:
    """
    Sorted eigenvalues of the covariance of block counts standardized by coin-toss noise (smallest first).
    """
    top = [s for s, n in Counter(stream).most_common() if n >= MINIMUM_SHARE * len(stream)]
    index = {s: i for i, s in enumerate(top)}
    blocks = len(stream) // SIZE
    counts = np.zeros((blocks, len(top) + 1))
    for b in range(blocks):
        for s in stream[b * SIZE : (b + 1) * SIZE]:
            counts[b, index.get(s, len(top))] += 1
    share = counts.sum(0) / counts.sum()
    keep = share > 0
    standardized = (counts[:, keep] - SIZE * share[keep]) / np.sqrt(SIZE * share[keep])
    return np.linalg.eigvalsh(np.cov(standardized.T))


if __name__ == "__main__":
    main()
