"""
Try to read the column of line-initial glyphs as a message under a simple substitution.

The column (first glyphs of lines 2+ of paragraphs, in page order, no spaces) is solved with the strict
solver against the no-space letter trigram model of the first text of every language group. For each
language: the solved score of the column, the same for SIMULATIONS streams made by a pure one-line habit with
the column's own transition table, and for the column shuffled inside paragraphs. A message would score
clearly better (lower) than the habit streams, since the habit has no structure beyond pairs.
Calibration: a stretch of the language's own text of the same length, enciphered, solved the same way:
share of letters recovered and its score next to habit streams built from that text; and the same text with
its letters merged into as many classes as the column has, with the column's frequencies (a message that
has to live in the few glyphs a line can start with).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/acrostic_solve.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from lm_gain import read_text
from line_initials import read
from collections import defaultdict
from multiprocessing import Pool
from substitution_solver import Model
from substitution_solver import solve
from substitution_solver import LETTERS

SIMULATIONS = 12


def main() -> None:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 250_000:
            groups.setdefault(path.stem.split("_")[0], path)
    for language in ("A", "B"):
        columns = [[g for g, _ in p[1:]] for _, lang, p in read() if lang == language and len(p) >= 3]
        with Pool(4) as pool:
            rows = [r for r in pool.imap_unordered(scan, [(path, columns) for path in sorted(groups.values())]) if r]
        print(f"\n  language {language}: {sum(map(len, columns))} lines, {len({g for c in columns for g in c})} different glyphs; {len(rows)} language groups")
        z = sorted(r[1] for r in rows)
        print(f"     column against its own habit streams (standard deviations below their mean; a message is far above 2): 5 % {z[len(z) // 20]:.2f}, median {statistics.median(z):.2f}, 95 % {z[-len(z) // 20]:.2f}, highest {z[-1]:.2f}")
        print(f"     column against the column shuffled inside paragraphs (bits per symbol better): median {statistics.median(r[2] for r in rows):.3f}")
        recovered = sorted(r[3] for r in rows)
        real = sorted(r[4] for r in rows)
        print(f"     calibration, real text of the same length: letters recovered 5 % {recovered[len(recovered) // 20]:.0%}, median {statistics.median(recovered):.0%}; against its own habit streams: 5 % {real[len(real) // 20]:.2f}, median {statistics.median(real):.2f}")
        narrow = sorted(r[7] for r in rows)
        print(f"     calibration, the same text with its letters merged to the column's classes and frequencies: against its own habit streams: 5 % {narrow[len(narrow) // 20]:.2f}, median {statistics.median(narrow):.2f}, 95 % {narrow[-len(narrow) // 20]:.2f}; share of languages where it stands out by more than the column's highest value: {sum(v > z[-1] for v in narrow) / len(narrow):.0%}")
        best = sorted(rows, key=lambda r: -r[1])[:5]
        print("     languages where the column stands out most from the habit: " + "; ".join(f"{r[0][:26]} {r[1]:.2f} (solved {r[5]:.2f}, plain {r[6]:.2f})" for r in best))


def scan(job: tuple[Path, list[list[str]]]) -> tuple | None:
    path, columns = job
    words = read_text(path.stem)
    if len(words) < 30_000:
        return None
    rng = random.Random(path.stem)
    half = len(words) // 2
    letters = [c for w in words[:half] for c in w]
    alphabet = [c for c, _ in Counter(letters).most_common(LETTERS)]
    keep = set(alphabet)
    model = Model([tuple(c for c in letters if c in keep)], alphabet)
    size = sum(map(len, columns))

    def score(stream: list[str]) -> float:
        return solve(model, [tuple(stream)], rng)[0]

    flat = [g for c in columns for g in c]
    column = score(flat)
    habit = [score(simulate(columns, rng)) for _ in range(SIMULATIONS)]
    shuffled = score([g for c in columns for g in rng.sample(c, len(c))])

    own = [c for w in words[half:] for c in w if c in keep][:size]
    names = dict(zip(sorted(set(own)), rng.sample(range(1000), len(set(own)))))
    cipher = [f"#{names[c]}" for c in own]
    solved, key = solve(model, [tuple(cipher)], rng)
    recovered = sum(key[f"#{names[c]}"] == c for c in own) / len(own)
    chunks, start = [], 0
    for c in columns:
        chunks.append(cipher[start : start + len(c)])
        start += len(c)
    own_habit = [score(simulate(chunks, rng)) for _ in range(SIMULATIONS)]

    profile = [n / size for _, n in Counter(flat).most_common()]
    counts = Counter(own)
    filled = [0.0] * len(profile)
    classes = {}
    for letter, count in counts.most_common():
        target = max(range(len(profile)), key=lambda i: profile[i] - filled[i])
        classes[letter] = f"*{target}"
        filled[target] += count / len(own)
    merged = [classes[c] for c in own]
    merged_chunks, start = [], 0
    for c in columns:
        merged_chunks.append(merged[start : start + len(c)])
        start += len(c)
    merged_habit = [score(simulate(merged_chunks, rng)) for _ in range(SIMULATIONS)]
    narrow = (statistics.fmean(merged_habit) - score(merged)) / max(statistics.pstdev(merged_habit), 1e-9)
    return (
        path.stem,
        (statistics.fmean(habit) - column) / max(statistics.pstdev(habit), 1e-9),
        shuffled - column,
        recovered,
        (statistics.fmean(own_habit) - solved) / max(statistics.pstdev(own_habit), 1e-9),
        column,
        model.score_plain([tuple(own)]),
        narrow,
    )


def simulate(columns: list[list[str]], rng: random.Random) -> list[str]:
    table = defaultdict(Counter)
    starts = Counter()
    for c in columns:
        if c:
            starts[c[0]] += 1
        for a, b in zip(c, c[1:]):
            table[a][b] += 1
    out = []
    for c in columns:
        if not c:
            continue
        current = rng.choices(list(starts), weights=list(starts.values()))[0]
        out.append(current)
        for _ in c[1:]:
            row = table[current] or starts
            current = rng.choices(list(row), weights=list(row.values()))[0]
            out.append(current)
    return out


if __name__ == "__main__":
    main()
