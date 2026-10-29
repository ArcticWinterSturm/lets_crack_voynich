"""
A message in the free variants? One bit per word, a fixed number of bits per letter.

Channels (one bit per word that has the feature): first gallows k or t; first bench ch or sh; ending ain or
aiin; beginning o or qo; e or ee before the ending. If the choices spell letters in groups of G choices
(G = 3..8, as in a biliteral cipher), the groups cut at the right offset have a far more uneven
distribution than the groups cut at the other offsets; for a habit (a biased coin with inertia) every
offset looks the same. Reported: entropy of the groups at the best offset minus the mean of the other
offsets, in bits per group (0 = no code; strongly negative = a code), the stream restarted at every page
and, apart, running through the whole text.

Calibration on every period text: its letters written as 5 choices each (the 24 most frequent letters,
codes dealt at random), the stream cut into pages of 300 choices; and a coin with the bias and inertia of
the Voynich k/t stream.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/bit_channel.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from collections import Counter
from extra_letter import read
from word_parts import split
from lm_gain import read_text
from multiprocessing import Pool

GROUPS = (3, 4, 5, 6, 7, 8)


def main() -> None:
    paragraphs = read()
    channels = {
        "k or t (first gallows)": lambda w: next((int(g == "t") for g in w if g in ("k", "t")), None),
        "ch or sh (first bench)": lambda w: next((int(g == "sh") for g in w if g in ("ch", "sh")), None),
        "ain or aiin": lambda w: {("a", "i", "n"): 0, ("a", "ii", "n"): 1}.get(tuple(w[-3:])),
        "o or qo (beginning)": lambda w: {("o",): 0, ("q", "o"): 1}.get(split(w)[0]),
        "edy or eedy, ey or eey": lambda w: {"edy": 0, "ey": 0, "eedy": 1, "eey": 1}.get("".join(split(w)[2])),
    }
    print(f"  entropy of groups at the best offset minus the other offsets (bits per group); restart at every page | no restart")
    print(f"  {'':<34}{'bits':>7}{'share of 1':>11}" + "".join(f"{'G=' + str(g):>16}" for g in GROUPS))
    for language in ("A", "B"):
        for name, bit in channels.items():
            pages = [[b for line in p for w in line if (b := bit(w)) is not None] for lang, p in paragraphs if lang == language]
            pages = [p for p in pages if p]
            flat = [b for p in pages for b in p]
            if len(flat) < 1500:
                continue
            print(f"  {language} {name:<32}{len(flat):>7}{sum(flat) / len(flat):>11.2f}" + "".join(f"{contrast(pages, g):>8.3f}{contrast([flat], g):>8.3f}" for g in GROUPS))

    flat = [b for lang, p in paragraphs if lang == "B" for line in p for w in line if (b := channels["k or t (first gallows)"](w)) is not None]
    share = sum(flat) / len(flat)
    stay = sum(a == b for a, b in zip(flat, flat[1:])) / (len(flat) - 1)
    rng = random.Random(97)
    coins = []
    for _ in range(40):
        stream = [int(rng.random() < share)]
        for _ in range(len(flat) - 1):
            stream.append(stream[-1] if rng.random() < (stay - (share**2 + (1 - share) ** 2)) / (1 - (share**2 + (1 - share) ** 2)) else int(rng.random() < share))
        coins.append([contrast([stream], g) for g in GROUPS])
    print(f"  {'coin with the bias and inertia of B k/t':<52}" + "".join(f"{'':>8}{min(c[k] for c in coins):>8.3f}" for k in range(len(GROUPS))) + "   (lowest of 40 coins)")

    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    for pick, label in ((lambda c: sorted(c)[-len(c) // 20], "95 % (weakest)"), (statistics.median, "median")):
        print(f"  {f'{len(rows)} texts as 5 choices per letter, {label}':<52}" + "".join(f"{pick([r[0][k] for r in rows]):>8.3f}{pick([r[1][k] for r in rows]):>8.3f}" for k in range(len(GROUPS))))


def contrast(pages: list[list[int]], size: int) -> float:
    entropies = []
    for offset in range(size):
        counts = Counter(tuple(p[offset + k * size : offset + (k + 1) * size]) for p in pages for k in range((len(p) - size + 1) // size))
        total = sum(counts.values())
        if total < 50:
            return 0.0
        entropies.append(-sum(c / total * math.log2(c / total) for c in counts.values()))
    best = min(entropies)
    others = [e for e in entropies if e is not best]
    return best - statistics.fmean(others)


def scan(path: Path) -> tuple[list[float], list[float]] | None:
    words = read_text(path.stem)
    if len(words) < 10_000:
        return None
    letters = [c for w in words for c in w]
    rng = random.Random(path.stem)
    frequent = [c for c, _ in Counter(letters).most_common(24)]
    codes = dict(zip(frequent, rng.sample(range(32), len(frequent))))
    stream = [int(bit) for c in letters[:4000] if c in codes for bit in format(codes[c], "05b")]
    pages = [stream[i : i + 300] for i in range(0, len(stream), 300)]
    return [contrast(pages, g) for g in GROUPS], [contrast([stream], g) for g in GROUPS]


if __name__ == "__main__":
    main()
