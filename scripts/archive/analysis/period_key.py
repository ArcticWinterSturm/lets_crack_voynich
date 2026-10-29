"""
A key that moves with every word (a table worked column after column).

Under a cipher whose key repeats with period P, the units taken P apart were all written with the same
column of the table: within such a stream the same symbols come back more often than in the text as a whole.
For P from 1 to MAX_PERIOD: the chance that two units standing a multiple of P apart (inside one stretch)
are equal, divided by the same chance for any two units of the stretch. 1.0 = no period.
Units: whole words, cores, endings, beginnings. The key may restart at the page, the paragraph or the line.

Calibration: every period text as a stream of letters under a Vigenere table with a key of 7, restarted
every 150 letters; and the same text unenciphered.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/period_key.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from extra_letter import read
from word_parts import split
from lm_gain import read_text
from multiprocessing import Pool

MAX_PERIOD = 40
KEY = 7


def main() -> None:
    paragraphs = read()
    views = {
        "whole word": lambda w: "".join(w),
        "core": lambda w: "".join(split(w)[1]),
        "ending": lambda w: "".join(split(w)[2]),
        "beginning": lambda w: "".join(split(w)[0]),
    }
    print("  ratio of coincidence at multiples of the period to coincidence overall; the five highest periods and the range")
    for language in ("A", "B"):
        pages = {}
        for index, (lang, paragraph) in enumerate(paragraphs):
            if lang == language:
                pages.setdefault(index, paragraph)
        for name, view in views.items():
            stretches = {
                "paragraph": [[view(w) for line in p for w in line] for p in pages.values()],
                "line": [[view(w) for w in line] for p in pages.values() for line in p],
            }
            for restart, units in stretches.items():
                ratios = profile(units, 12 if restart == "line" else MAX_PERIOD)
                top = sorted(ratios.items(), key=lambda kv: -kv[1])[:5]
                print(f"  Voynich {language}, {name:<11} key restarts at the {restart:<10} " + ", ".join(f"{p}: {r:.3f}" for p, r in top) + f"   (all periods {min(ratios.values()):.3f}–{max(ratios.values()):.3f})")

    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    print(f"\n  {len(rows)} texts as letter streams, ratio at the true period {KEY} and the highest ratio at any other period")
    for index, label in ((0, "under a moving key of 7"), (1, "plain")):
        at_key = sorted(r[index][0] for r in rows)
        other = sorted(r[index][1] for r in rows)
        print(f"     {label:<26} at period {KEY}: 5 % {at_key[len(at_key) // 20]:.3f}, median {statistics.median(at_key):.3f}; best other period: median {statistics.median(other):.3f}, 95 % {other[-len(other) // 20]:.3f}")


def profile(stretches: list[list[str]], limit: int) -> dict[int, float]:
    same_any = pairs_any = 0
    for s in stretches:
        counts = Counter(s)
        same_any += sum(c * (c - 1) // 2 for c in counts.values())
        pairs_any += len(s) * (len(s) - 1) // 2
    base = same_any / max(pairs_any, 1)
    out = {}
    for period in range(1, limit + 1):
        same = pairs = 0
        for s in stretches:
            for phase in range(period):
                column = s[phase::period]
                if len(column) < 2:
                    continue
                counts = Counter(column)
                same += sum(c * (c - 1) // 2 for c in counts.values())
                pairs += len(column) * (len(column) - 1) // 2
        if pairs >= 200:
            out[period] = same / pairs / base
    return out


def scan(path: Path) -> tuple[tuple[float, float], tuple[float, float]] | None:
    words = read_text(path.stem)
    if len(words) < 10_000:
        return None
    letters = [c for w in words[:6000] for c in w][:20_000]
    alphabet = sorted(set(letters))
    index = {c: i for i, c in enumerate(alphabet)}
    rng = random.Random(path.stem)
    key = [rng.randrange(len(alphabet)) for _ in range(KEY)]
    stretches = [letters[i : i + 150] for i in range(0, len(letters), 150)]
    enciphered = [[alphabet[(index[c] + key[k % KEY]) % len(alphabet)] for k, c in enumerate(s)] for s in stretches]
    out = []
    for units in (enciphered, stretches):
        ratios = profile(units, MAX_PERIOD)
        out.append((ratios[KEY], max(r for p, r in ratios.items() if p % KEY and p > 1)))
    return out[0], out[1]


if __name__ == "__main__":
    main()
