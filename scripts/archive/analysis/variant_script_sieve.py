"""
Can a normal running text, written in a script with several shapes per letter, look like Voynich B?

The open branch after the night of 2 Oct 2026. Instead of trying to break such a script, write real texts in
it and put them through the fact sieve (facts.py), the same way sieve_scan.py does with plain texts.

The family of scripts, applied to the first long text of every language group:
- "plain": one sign per letter,
- "variants 80:20" / "variants 50:50": every letter has a second shape used in a fifth / a half of cases,
- "final forms": the last letter of a word has its own shape,
- "positional": every letter has its own shape at the start, inside and at the end of a word,
- "merged 12" / "merged 8": letters share signs, 12 / 8 signs in all (letter number i by frequency gets sign i mod N),
- "merged 12 + positional", "merged 8 + positional",
- "merged 8 + positional + variants 80:20".

Reported for every script: facts passed out of the general ones (median and best text), and for every fact
the number of texts inside the Voynich range with the median value.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/variant_script_sieve.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from facts import FACTS
from facts import Context
from lm_gain import read_text
from sieve_scan import WORDS
from collections import Counter
from sieve_scan import GENERAL
from multiprocessing import Pool

SCRIPTS = {
    "plain": (0, False, False, 0.0),
    "variants 80:20": (0, False, False, 0.2),
    "variants 50:50": (0, False, False, 0.5),
    "final forms": (0, False, True, 0.0),
    "positional": (0, True, True, 0.0),
    "merged 12": (12, False, False, 0.0),
    "merged 8": (8, False, False, 0.0),
    "merged 12 + positional": (12, True, True, 0.0),
    "merged 8 + positional": (8, True, True, 0.0),
    "merged 8 + positional + variants 80:20": (8, True, True, 0.2),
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
    Path("variant_script_sieve.tsv").write_text("\n".join(lines) + "\n")

    print(f"  {len(rows)} texts, {len(GENERAL)} general facts; Voynich B passes all")
    for script in SCRIPTS:
        counts = sorted((passed(results[script]), name) for name, results in rows)
        best = counts[-1]
        failed = [f for f in GENERAL if not dict(rows)[best[1]][script][f][1]]
        print(f"\n  {script}: passed median {statistics.median(c for c, _ in counts)}, best {best[0]} ({best[1][:40]}; fails: {', '.join(failed)})")
        for fact in FACTS:
            if fact.name in GENERAL:
                values = sorted(v for v in (results[script][fact.name][0] for _, results in rows) if not math.isnan(v)) or [math.nan]
                inside = sum(results[script][fact.name][1] for _, results in rows)
                print(f"     {fact.name:<34}{f'{fact.low:g}–{fact.high:g}':>14}{inside:>4} of {len(values)}   5 % {values[len(values) // 20]:.3f}, median {statistics.median(values):.3f}, 95 % {values[-len(values) // 20 - 1]:.3f}")


def passed(result: dict) -> int:
    return sum(result[f][1] for f in GENERAL)


def scan(path: Path) -> tuple[str, dict] | None:
    words = read_text(path.stem)
    if len(words) < WORDS:
        return None
    words = [tuple(w) for w in words[:WORDS]]
    results = {}
    for script, settings in SCRIPTS.items():
        written = write(words, *settings, random.Random(path.stem + script))
        lines = [written[i : i + 10] for i in range(0, len(written), 10)]
        results[script] = measure([lines[i : i + 8] for i in range(0, len(lines), 8)])
    return path.stem, results


def measure(paragraphs: list) -> dict[str, tuple[float, bool]]:
    """
    facts.score, except that a fact whose control never occurs in the text (division by zero) counts as failed.
    """
    context = Context(paragraphs)
    results = {}
    for fact in FACTS:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        results[fact.name] = (value, fact.low <= value <= fact.high)
    return results


def write(words: list[Word], classes: int, initial: bool, final: bool, variant: float, rng: random.Random) -> list[Word]:
    """
    The text in a script: letters share signs, a sign has shapes by place in the word and a free second shape.
    """
    order = [c for c, _ in Counter(c for w in words for c in w).most_common()]
    sign = {c: (i % classes if classes else i) for i, c in enumerate(order)}
    names = {}
    out = []
    for word in words:
        shapes = []
        for position, letter in enumerate(word):
            place = "m"
            if final and position == len(word) - 1:
                place = "f"
            elif initial and position == 0:
                place = "i"
            shape = (sign[letter], place, variant > 0 and rng.random() < variant)
            shapes.append(names.setdefault(shape, chr(0x4E00 + len(names))))
        out.append(tuple(shapes))
    return out


if __name__ == "__main__":
    main()
