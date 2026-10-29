"""
Is the gallows (the tall "H"-like glyph) the real separator and the space something else? (RemoteFox, 1 Oct 2026)

The spaces of every line are thrown away and the glyph stream is cut anew:
- before every gallows (k, p, ckh, cph; t and f are already merged into k and p),
- the same with the gallows itself dropped (a pure separator),
- for comparison before another glyph of similar frequency (ch, d): is the gallows special?
For every cutting: number of different chunks, share of one-off chunks, bits per chunk, and the held-out gain of
lm_gain.py: how much the identity of the previous chunk helps to guess the next one beyond its first and last
glyph. Units that behave like words of a language have a gain of 0.03 and more.

Calibration: every period text of at least 12k words with its spaces deleted and cut before the letter whose
share is closest to the gallows share in Voynich. If real text keeps a clear gain under such a blind cut, a
gain near zero in Voynich means its gallows chunks are no more word-like than its space words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/gallows_split.py
"""

from __future__ import annotations

import statistics
from pathlib import Path
from lm_gain import evaluate
from collections import Counter
from lm_gain import read_text
from multiprocessing import Pool
from lines import voynich_paragraphs

GALLOWS = ("k", "p", "ckh", "cph")
MINIMUM = 12_000
WORDS = 12_000

Chunk = tuple[str, ...]


def main() -> None:
    print(f"  {'':<34}{'chunks':>8}{'types':>7}{'one-off':>9}{'glyphs':>8}{'bits':>7}{'class gain':>12}{'chunk gain':>12}")
    share = {}
    for language in ("B", "A"):
        lines = [[g for w in line for g in w] for p in voynich_paragraphs(language) for line in p]
        spaced = [line for p in voynich_paragraphs(language) for line in p]
        flat = [g for line in lines for g in line]
        share[language] = sum(g in GALLOWS for g in flat) / len(flat)
        report(f"Voynich {language}: spaces", spaced)
        report(f"Voynich {language}: cut before gallows", [cut(line, GALLOWS, False) for line in lines])
        report(f"Voynich {language}: gallows dropped", [cut(line, GALLOWS, True) for line in lines])
        report(f"Voynich {language}: gallows or space", [c for c in ([piece for w in line for piece in cut(list(w), GALLOWS, False)] for line in spaced)])
        for glyph in ("ch", "d"):
            report(f"Voynich {language}: cut before {glyph}", [cut(line, (glyph,), False) for line in lines])
    print(f"  gallows share of glyphs: B {share['B']:.1%}, A {share['A']:.1%}")

    paths = sorted(Path("period").glob("*.txt"))
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, [(path, share["B"]) for path in paths]) if r]
    Path("gallows_split.tsv").write_text("text\tletter\tglyphs_per_chunk\tone_off\tclass_gain\tchunk_gain\n" + "".join("\t".join(map(str, r)) + "\n" for r in sorted(rows)))
    gains = sorted((r[5], r[0]) for r in rows)
    print(f"\n  {len(rows)} single texts, spaces deleted, cut before the letter of similar share: chunk gain 5 % {gains[len(gains) // 20][0]:.3f}, median {statistics.median(g for g, _ in gains):.3f}, 95 % {gains[-len(gains) // 20][0]:.3f}")
    print("  lowest: " + ", ".join(f"{name[:36]} {g:.3f}" for g, name in gains[:8]))
    print(f"  chunk length median {statistics.median(r[2] for r in rows):.1f} letters, one-off share median {statistics.median(r[3] for r in rows):.2f}, class gain median {statistics.median(r[4] for r in rows):.3f}")


def cut(glyphs: list[str], separators: tuple[str, ...], drop: bool) -> list[Chunk]:
    chunks, current = [], []
    for g in glyphs:
        if g in separators:
            if current:
                chunks.append(tuple(current))
            current = [] if drop else [g]
        else:
            current.append(g)
    if current:
        chunks.append(tuple(current))
    return chunks


def gains(lines: list[list[Chunk]]) -> tuple[float, float, float]:
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    unigram, class_bigram, chunk_bigram = evaluate(train, test, lambda c: (c[0], c[-1]))
    return unigram, unigram - class_bigram, class_bigram - chunk_bigram


def report(name: str, lines: list[list[Chunk]]) -> None:
    lines = [line for line in lines if line]
    counts = Counter(c for line in lines for c in line)
    total = sum(counts.values())
    unigram, class_gain, chunk_gain = gains(lines)
    print(f"  {name:<34}{total:>8}{len(counts):>7}{sum(1 for v in counts.values() if v == 1) / len(counts):>9.2f}{sum(len(c) * v for c, v in counts.items()) / total:>8.2f}{unigram:>7.2f}{class_gain:>12.3f}{chunk_gain:>12.3f}", flush=True)


def scan(arguments: tuple[Path, float]) -> tuple | None:
    path, target = arguments
    words = read_text(path.stem)
    if len(words) < MINIMUM:
        return None
    words = words[:WORDS]
    letters = Counter(c for w in words for c in w)
    total = sum(letters.values())
    separator = min(letters, key=lambda c: abs(letters[c] / total - target))
    lines = [cut([c for w in words[i : i + 10] for c in w], (separator,), False) for i in range(0, len(words), 10)]
    lines = [line for line in lines if line]
    counts = Counter(c for line in lines for c in line)
    _, class_gain, chunk_gain = gains(lines)
    return (path.stem, separator, round(sum(len(c) * v for c, v in counts.items()) / sum(counts.values()), 2), round(sum(1 for v in counts.values() if v == 1) / len(counts), 3), round(class_gain, 4), round(chunk_gain, 4))


if __name__ == "__main__":
    main()
