"""
Is there a glyph that behaves like a space, so that the visible spaces could be steps of the device and the
boundaries of the plaintext words lie inside the written words? (RemoteFox, 12 Oct 2026: a sign on the wheel
that is never written could be the space; then the visible spaces are not the spaces of the plaintext.)

Memory across a glyph: for a glyph g, take every place in the text where g stands (inside a line, the stream of
glyphs with the visible space as a glyph of its own), and measure how many bits the glyph AFTER g gets from the
glyph BEFORE g: I(next; previous | g) from the plug-in table, minus the same on the stream with the glyphs after
every g permuted among the places of g (the null; DRAWS draws). Across a true boundary the memory is short, so
the bits are low: the visible space gives the reference value. A glyph with bits as low as the space and
frequent enough to stand once in every few words is a candidate for a hidden boundary. Beside the bits: the
entropy of the glyph after g (a glyph followed nearly always by the same thing has nothing to predict, so `n`,
`q`, `ii` come out low for the wrong reason) and the share of that entropy the glyph before g explains; glyphs
with entropy under half a bit are listed last without a share. Also how often g stands and the share of words
that contain it. Hands 1, 2, 3 and all, paragraph lines, glyphs of
lines.GLYPHS, words with `?` dropped.
Prediction before measuring: the space has the lowest bits; of the glyphs, `y` and `n` at word ends might come
near it (they end words anyway), a glyph inside words with bits near the space would be new.

Run from data/ (an optional argument is another transliteration, e.g. ZL3b-n_normalized.txt with the signs that are no
signs replaced): PYTHONPATH=../scripts uv run --project .. python ../scripts/hidden_space.py > hidden_space_run.txt
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402

SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("ZL3b-n.txt")
from lines import GLYPHS  # noqa: E402

DRAWS = 30
MIN_COUNT = 300
SPACE = "_"


def streams_by_hand() -> dict:
    by_hand: dict = defaultdict(list)
    for page in read_pages(SOURCE).values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = [GLYPHS.findall("".join(w)) for w in line.words if "?" not in "".join(w)]
                words = [w for w in words if w]
                if len(words) >= 3:
                    stream = []
                    for w in words:
                        stream += w + [SPACE]
                    by_hand[page.hand].append(stream[:-1])
                    by_hand["all"].append(stream[:-1])
    return by_hand


def contexts(lines: list) -> dict:
    """g -> list of (previous, next) around every inner occurrence of g."""
    out: dict = defaultdict(list)
    for s in lines:
        for i in range(1, len(s) - 1):
            out[s[i]].append((s[i - 1], s[i + 1]))
    return out


def cond_mi(pairs: list) -> float:
    n = len(pairs)
    ca, cb, cab = Counter(), Counter(), Counter()
    for a, b in pairs:
        ca[a] += 1
        cb[b] += 1
        cab[(a, b)] += 1
    return sum(c / n * math.log2(c * n / (ca[a] * cb[b])) for (a, b), c in cab.items())


def entropy(values: list) -> float:
    n = len(values)
    return -sum(c / n * math.log2(c / n) for c in Counter(values).values())


def main() -> None:
    rng = random.Random(12)
    by_hand = streams_by_hand()
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        ctx = contexts(lines)
        n_words = sum(s.count(SPACE) + 1 for s in lines)
        in_words = Counter()
        for s in lines:
            word = set()
            for g in s + [SPACE]:
                if g == SPACE:
                    in_words.update(word)
                    word = set()
                else:
                    word.add(g)
        print(f"== ruka {hand}: {len(lines)} řádků, {n_words} slov; bity, které glyf za g dostane od glyfu před g, minus nula (glyfy za g přeházené, {DRAWS}×)")
        print(f"   {'g':>5} {'výskytů':>8} {'ve slovech':>11} {'H(za g)':>8} {'bity':>8} {'nula':>8} {'nad nulou':>10} {'podíl H':>8}")
        rows = []
        for g, pairs in ctx.items():
            if len(pairs) < MIN_COUNT:
                continue
            obs = cond_mi(pairs)
            nulls = []
            nexts = [b for _, b in pairs]
            for _ in range(DRAWS):
                rng.shuffle(nexts)
                nulls.append(cond_mi([(a, b) for (a, _), b in zip(pairs, nexts)]))
            m = sum(nulls) / DRAWS
            h = entropy(nexts)
            rows.append(((obs - m) / h if h > 0.5 else float("nan"), g, len(pairs), in_words[g] / n_words if g != SPACE else 0.0, obs, m, h, obs - m))
        for ratio, g, k, share, obs, m, h, excess in sorted(rows, key=lambda r: (math.isnan(r[0]), r[0])):
            print(f"   {('mezera' if g == SPACE else g):>5} {k:8d} {share:11.2f} {h:8.2f} {obs:8.3f} {m:8.3f} {excess:10.3f} {ratio:8.3f}")
        print()


if __name__ == "__main__":
    main()
