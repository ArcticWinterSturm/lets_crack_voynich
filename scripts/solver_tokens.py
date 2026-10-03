"""
The substitution solver again, with the Voynich text cut into signs in other ways.

substitution_solver.py reads the text as EVA glyphs with ch, sh, the bench gallows and i-runs as single signs.
If a letter of the plain language is another unit, that run would miss it. Here Voynich B is solved against
the first text of every language group of the corpus (the full corpus does not finish in two hours) under
four cuttings:
- "eva": every EVA character on its own (c, h, i separate),
- "glyphs": as before (ch, sh, cth, ckh, cph, cfh, i-runs),
- "merged": glyphs with the free variants merged (t as k, f as p, sh as ch, bench gallows alike, ii as i),
- "groups": glyphs with frequent groups as single signs (qo, e-runs, ain / aiin / air / aiir, ol, or, ar, al, dy).
Reported per cutting: the solved score against the plain score of each text, and the texts that come closest.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/solver_tokens.py
"""

from __future__ import annotations

import re
import random
import statistics
from pathlib import Path
from collections import Counter
from extra_letter import read
from lm_gain import read_text
from multiprocessing import Pool
from substitution_solver import WORDS
from substitution_solver import Model
from substitution_solver import solve
from substitution_solver import LETTERS

GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
GROUP = re.compile(r"qo|e+|ai+[nr]|ol|or|ar|al|dy|c[ktpf]h|ch|sh|i+|.")
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph", "ii": "i", "iii": "i"}
CUTS = {
    "eva": lambda word: tuple(word),
    "glyphs": lambda word: tuple(GLYPH.findall(word)),
    "merged": lambda word: tuple(MERGE.get(g, g) for g in GLYPH.findall(word)),
    "groups": lambda word: tuple(GROUP.findall(word)),
}


def main() -> None:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        groups.setdefault(path.stem.split("_")[0], path)
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(groups.values())) if r]
    for k, name in enumerate(CUTS):
        gaps = sorted((r[2][k] - r[1], r[0], r[1], r[2][k]) for r in rows)
        solved = sorted(r[2][k] for r in rows)
        print(f"  {name:<8} solved Voynich B: 5 % {solved[len(solved) // 20]:.2f}, median {statistics.median(solved):.2f}; smallest gaps to the plain text: " + "; ".join(f"{text[:34]} {plain:.2f} -> {score:.2f}" for _, text, plain, score in gaps[:5]))
    plain = sorted(r[1] for r in rows)
    print(f"  plain texts under their own model: 5 % {plain[len(plain) // 20]:.2f}, median {statistics.median(plain):.2f}, 95 % {plain[-len(plain) // 20]:.2f}; {len(rows)} texts")


def voynich(cut) -> list[tuple[str, ...]]:
    words = ["".join(w) for language, p in read() if language == "B" for line in p for w in line]
    return [cut(w) for w in words[:WORDS]]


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
    return path.stem, plain, [solve(model, voynich(cut), rng)[0] for cut in CUTS.values()]


if __name__ == "__main__":
    main()
