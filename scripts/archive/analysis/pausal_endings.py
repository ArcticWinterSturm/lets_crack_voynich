"""
Does the ending of a Voynich word depend on whether another word follows? (RemoteFox: "the same words come out differently")

Words with nothing after them (last word of a line, single-word labels) are compared with words in the middle
of a line. For every stem (prefix + core) seen in both positions the endings are tallied, and candidate
rewrites "medial ending X is written as Y when nothing follows" are scored: how much better the endings of the
final words are predicted from the same stems' medial endings after the rewrite than without it (bits per
final word, stems with at least MINIMUM medial and 1 final occurrence).

Calibration: every period text of at least 12k words laid out in lines of 10 words, with the last letter as
the ending: a language should gain nothing from any rewrite (its line breaks are arbitrary).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/pausal_endings.py
"""

from __future__ import annotations

import math
from pathlib import Path
from collections import Counter
from pages import voynich_pages
from word_parts import split
from lm_gain import read_text
from collections import defaultdict

MINIMUM = 5
ALPHA = 0.5


def main() -> None:
    pages = voynich_pages()
    for language in ("B", "A"):
        group = [p for p in pages if p.language == language]
        medial = [parts(w) for p in group for line in p.lines for w in line[1:-1]]
        final = [parts(w) for p in group for line in p.lines if len(line) > 2 for w in line[-1:]]
        labels = [parts(line[0]) for p in group for line in p.labels if len(line) == 1]
        print(f"\n=== Voynich {language}: {len(medial)} medial words, {len(final)} line-final, {len(labels)} single-word labels")
        for name, target in (("line-final", final), ("labels", labels)):
            report(name, medial, target)

    gains = []
    for path in sorted(Path("period").glob("*.txt")):
        words = read_text(path.stem)
        if len(words) < 12_000:
            continue
        words = words[:20_000]
        lines = [words[i : i + 10] for i in range(0, len(words), 10)]
        medial = [(w[:-1], w[-1]) for line in lines for w in line[1:-1] if len(w) > 1]
        final = [(w[:-1], w[-1]) for line in lines for w in line[-1:] if len(w) > 1]
        gains.append((best_rewrites(medial, final, limit=1)[0][0], path.stem))
    gains.sort(reverse=True)
    print(f"\n  calibration, {len(gains)} texts: gain of the single best rewrite, maximum {gains[0][0]:.3f} ({gains[0][1][:30]}), 95 % {gains[len(gains) // 20][0]:.3f}, median {gains[len(gains) // 2][0]:.3f} bits per final word")


def parts(word: tuple[str, ...]) -> tuple[tuple[str, ...], str]:
    prefix, core, ending = split(word)
    return core, "".join(ending) or "-"


def score(medial: dict, final: dict, endings: list[str], rewrite: dict[str, str]) -> float:
    """
    Bits per final word when the ending is predicted from the stem's medial endings passed through the rewrite.
    """
    total, cost = 0, 0.0
    for stem, counts in final.items():
        base = medial.get(stem)
        if not base or sum(base.values()) < MINIMUM:
            continue
        mapped = Counter()
        for ending, count in base.items():
            mapped[rewrite.get(ending, ending)] += count
        size = sum(mapped.values())
        for ending, count in counts.items():
            p = (mapped[ending] + ALPHA) / (size + ALPHA * len(endings))
            cost -= count * math.log2(p)
            total += count
    return cost / total if total else float("nan")


def best_rewrites(medial_list: list, final_list: list, limit: int = 8) -> list[tuple[float, str, str]]:
    medial, final = defaultdict(Counter), defaultdict(Counter)
    for stem, ending in medial_list:
        medial[stem][ending] += 1
    for stem, ending in final_list:
        final[stem][ending] += 1
    endings = sorted({e for c in medial.values() for e in c} | {e for c in final.values() for e in c})
    common = [e for e, _ in Counter(e for _, e in medial_list).most_common(14)]
    baseline = score(medial, final, endings, {})
    rows = []
    for source in common:
        for target in common:
            if source != target:
                rows.append((baseline - score(medial, final, endings, {source: target}), source, target))
    rows.sort(reverse=True)
    return rows[:limit] or [(0.0, "", "")]


def report(name: str, medial: list, target: list) -> None:
    rows = best_rewrites(medial, target)
    print(f"  {name}: best single rewrites (bits gained per word): " + ", ".join(f"{s}→{t} {g:+.3f}" for g, s, t in rows))
    medial_map, final_map = defaultdict(Counter), defaultdict(Counter)
    for stem, ending in medial:
        medial_map[stem][ending] += 1
    for stem, ending in target:
        final_map[stem][ending] += 1
    endings = sorted({e for c in medial_map.values() for e in c} | {e for c in final_map.values() for e in c})
    rewrite = {}
    current = score(medial_map, final_map, endings, {})
    start = current
    for _ in range(6):
        candidates = [(current - score(medial_map, final_map, endings, {**rewrite, s: t}), s, t) for _, s, t in best_rewrites(medial, target, limit=40) if s not in rewrite]
        if not candidates or max(candidates)[0] < 0.01:
            break
        gain, s, t = max(candidates)
        rewrite[s] = t
        current -= gain
    print(f"  {name}: greedy set {rewrite}: {start:.3f} → {current:.3f} bits per word")


if __name__ == "__main__":
    main()
