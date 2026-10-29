"""
Keywords without the order of speech, written in a script whose word-initial shape follows the end of the word before.

Joins two open branches (2 Oct 2026): "a list of keywords" and "a script with several shapes per letter".
Real texts of every language group are written in a script and put through the fact sieve, as in
variant_script_sieve.py, with two new switches:
- "list": the words are shuffled inside blocks of 300 (the content has no order of speech),
- "seam": the first sign of a word has three shapes and the last sign of the previous word in the line picks
  one (by its number modulo 3); the first word of a line has a fourth shape. "soft seam" applies the rule in
  60 % of cases and takes a random shape otherwise.

Reported for every combination: facts passed (median and best text) and every general fact with the number of
texts inside the Voynich range.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_script_sieve.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from facts import FACTS
from lm_gain import read_text
from sieve_scan import WORDS
from collections import Counter
from sieve_scan import GENERAL
from multiprocessing import Pool
from variant_script_sieve import passed
from variant_script_sieve import measure

LINE = 10
BLOCK = 300
SCRIPTS = {
    "text, positional": (False, 0, 0.0, 0.0),
    "text, positional + seam": (False, 0, 1.0, 0.0),
    "list, plain order only": (True, -1, 0.0, 0.0),
    "list, positional": (True, 0, 0.0, 0.0),
    "list, positional + seam": (True, 0, 1.0, 0.0),
    "list, positional + soft seam": (True, 0, 0.6, 0.0),
    "list, merged 12 + positional + seam": (True, 12, 1.0, 0.0),
    "list, merged 8 + positional + seam": (True, 8, 1.0, 0.0),
    "list, merged 8 + positional + soft seam": (True, 8, 0.6, 0.0),
    "list, merged 8 + positional + soft seam + variants 80:20": (True, 8, 0.6, 0.2),
}

Word = tuple[str, ...]


def main() -> None:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 250_000:
            groups.setdefault(path.stem.split("_")[0], path)
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(groups.values())) if r]

    lines = ["text\tscript\tpassed\t" + "\t".join(GENERAL)]
    for name, results in sorted(rows):
        for script, result in results.items():
            lines.append(f"{name}\t{script}\t{passed(result)}\t" + "\t".join(f"{result[f][0]:.4f}" for f in GENERAL))
    Path("seam_script_sieve.tsv").write_text("\n".join(lines) + "\n")

    print(f"  {len(rows)} texts, {len(GENERAL)} general facts; Voynich B passes all")
    for script in SCRIPTS:
        counts = sorted((passed(results[script]), name) for name, results in rows)
        best = counts[-1]
        failed = [f for f in GENERAL if not dict(rows)[best[1]][script][f][1]]
        print(f"\n  {script}: passed 5 % {counts[len(counts) // 20][0]}, median {statistics.median(c for c, _ in counts)}, best {best[0]} ({best[1][:40]}; fails: {', '.join(failed)})")
        for fact in FACTS:
            if fact.name in GENERAL:
                values = sorted(v for v in (results[script][fact.name][0] for _, results in rows) if not math.isnan(v)) or [math.nan]
                inside = sum(results[script][fact.name][1] for _, results in rows)
                print(f"     {fact.name:<34}{f'{fact.low:g}–{fact.high:g}':>14}{inside:>4} of {len(values)}   5 % {values[len(values) // 20]:.3f}, median {statistics.median(values):.3f}, 95 % {values[-len(values) // 20 - 1]:.3f}")


def scan(path: Path) -> tuple[str, dict] | None:
    words = read_text(path.stem)
    if len(words) < WORDS:
        return None
    words = [tuple(w) for w in words[:WORDS]]
    results = {}
    for script, (listed, classes, seam, variant) in SCRIPTS.items():
        rng = random.Random(path.stem + script)
        source = shuffled(words, rng) if listed else words
        written = write(source, classes, seam, variant, rng)
        lines = [written[i : i + LINE] for i in range(0, len(written), LINE)]
        results[script] = measure([lines[i : i + 8] for i in range(0, len(lines), 8)])
    return path.stem, results


def shuffled(words: list[Word], rng: random.Random) -> list[Word]:
    out = []
    for start in range(0, len(words), BLOCK):
        block = words[start : start + BLOCK]
        rng.shuffle(block)
        out += block
    return out


def write(words: list[Word], classes: int, seam: float, variant: float, rng: random.Random) -> list[Word]:
    """
    The text in a script; classes -1 leaves the letters as they are, 0 gives every letter its own sign with
    shapes by place in the word, a positive number makes the letters share that many signs.
    """
    if classes < 0:
        return words
    order = [c for c, _ in Counter(c for w in words for c in w).most_common()]
    sign = {c: (i % classes if classes else i) for i, c in enumerate(order)}
    names = {}
    out = []
    previous = None
    for number, word in enumerate(words):
        shapes = []
        for position, letter in enumerate(word):
            place = "f" if position == len(word) - 1 else "m"
            if position == 0 and len(word) > 1:
                place = "i"
                if seam:
                    if number % LINE == 0:
                        place = "i3"
                    elif rng.random() < seam:
                        place = f"i{previous % 3}"
                    else:
                        place = f"i{rng.randrange(3)}"
            shape = (sign[letter], place, variant > 0 and rng.random() < variant)
            shapes.append(names.setdefault(shape, chr(0x4E00 + len(names))))
        previous = sign[word[-1]]
        out.append(tuple(shapes))
    return out


if __name__ == "__main__":
    main()
