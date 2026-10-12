"""
Is there any order along the line in the content of the words, taken as a whole, without assuming a language?
(RemoteFox, 12 Oct 2026 evening: the wheel is not a generator; the content may be carried by the core as a whole,
a number or more than one letter; the line is long enough to make sense.)

For every way of taking the content of a word, the stream of one symbol per word along the line, and the mutual
information between a word and the word before it (and the word two before it), I(symbol_i; symbol_{i-1}) in
bits, plug-in, inner words of paragraph lines of 5+ words. Two nulls (DRAWS draws each): the words of every line
shuffled (keeps every line's set of words, loses the order); and the seam-keeping shuffle of quarter_walk
(inner words exchanged only between places of the hand with the same first and last glyph), which keeps the
seam and what follows from it (the end of the word before fixes the start of the word, the start goes with the
rest of the word), so that the excess over it is order beyond the seam; and a third that keeps the seam and the
place in the line (exchange only between the same place 1..8 from the start or -1..-3 from the end, the same first
and last glyph), which keeps the drift along the line too (I95, I96), so that the excess over it is a coupling
between neighbours beyond the seam and the drift. Ways:
  poslední glyf; koncovka; první glyf; začátek; první glyf jádra; jádro (the core as a type, the TOP commonest
  and "other"); smyčky (0, 1, 2 loops of the gallows); počet e (benches as two, a gallows in a bench as two);
  smyčky × počet e (the core as a number); délka; třída (E, EA, A, N of quarter_walk); celé slovo (TOP commonest
  types and "other").
The seam is known to carry order (last glyph -> first glyph); a content stream with order beyond the null is a
candidate for the unit of the plaintext; a stream at the null carries no order in the sequence of words.
Hands 1, 2, 3 and all (label_pages, as written; an optional argument is another transliteration).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/content_sequence_mi.py > content_sequence_mi_run.txt
"""

from __future__ import annotations

import math
import random
import sys
from functools import lru_cache
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402
from quarter_walk import klass, seam_shuffled  # noqa: E402
from word_parts import parts  # noqa: E402

SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("ZL3b-n.txt")
DRAWS = 40
TOP = 40
BENCH_GALLOWS = {"ckh", "cth", "cph", "cfh"}


def loops(g: list) -> str:
    for x in g:
        letter = x[1] if len(x) == 3 and x[0] == "c" else x
        if letter in ("k", "f"):
            return "1"
        if letter in ("t", "p"):
            return "2"
    return "0"


def e_count(g: list) -> str:
    n = sum(1 if x == "e" else 2 if x in ("ch", "sh") or x in BENCH_GALLOWS else 0 for x in g)
    return str(min(n, 5))


@lru_cache(maxsize=None)
def symbols(word: str) -> dict:
    g = GLYPHS.findall(word)
    start, core, ending = parts(tuple(g))
    cg = GLYPHS.findall(core) if core != "-" else []
    return {
        "poslední glyf": g[-1],
        "koncovka": ending,
        "první glyf": g[0],
        "začátek": start,
        "první glyf jádra": cg[0] if cg else "-",
        "jádro": core,
        "smyčky": loops(g),
        "počet e": e_count(g),
        "smyčky × počet e": loops(g) + "/" + e_count(g),
        "délka": str(min(len(g), 9)),
        "třída": klass(word, True),
        "celé slovo": word,
    }


def seam_place_shuffled(lines: list, rng: random.Random) -> list:
    """Inner words exchanged only between places with the same place in the line (1..8, counted from the start,
    and from the end for the last three), the same first glyph and the same last glyph: keeps the seam and the
    drift along the line, loses who stands next to whom."""
    groups: dict = defaultdict(list)
    for li, words in enumerate(lines):
        n = len(words)
        for wi in range(1, n - 1):
            g = GLYPHS.findall(words[wi])
            place = min(wi, 8) if wi < n - 3 else -(n - wi)
            groups[(place, g[0], g[-1])].append((li, wi))
    new = [w[:] for w in lines]
    for places in groups.values():
        ws = [lines[li][wi] for li, wi in places]
        rng.shuffle(ws)
        for (li, wi), w in zip(places, ws):
            new[li][wi] = w
    return new


def mutual_information(pairs: list) -> float:
    n = len(pairs)
    ca, cb, cab = Counter(), Counter(), Counter()
    for a, b in pairs:
        ca[a] += 1
        cb[b] += 1
        cab[(a, b)] += 1
    return sum(c / n * math.log2(c * n / (ca[a] * cb[b])) for (a, b), c in cab.items())


def pairs_of(lines: list, feat: str, gap: int, top: set | None) -> list:
    out = []
    for words in lines:
        syms = [symbols(w)[feat] for w in words]
        if top is not None:
            syms = [s if s in top else "other" for s in syms]
        for i in range(1 + gap, len(words) - 1):
            out.append((syms[i - gap], syms[i]))
    return out


def main() -> None:
    rng = random.Random(4)
    by_hand: dict = defaultdict(list)
    for page in read_pages(SOURCE).values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))]
                if len(words) >= 5:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    feats = list(symbols("daiin").keys())
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        tops = {}
        for feat in ("jádro", "celé slovo"):
            c = Counter(symbols(w)[feat] for words in lines for w in words)
            tops[feat] = {k for k, _ in c.most_common(TOP)}
        shuffles, seam_keeping, place_keeping = [], [], []
        for _ in range(DRAWS):
            sh = []
            for w in lines:
                x = w[:]
                rng.shuffle(x)
                sh.append(x)
            shuffles.append(sh)
            seam_keeping.append(seam_shuffled(lines, rng))
            place_keeping.append(seam_place_shuffled(lines, rng))
        print(f"== ruka {hand}: {len(lines)} řádků; bity mezi slovem a slovem před, minus nula ({DRAWS}×): přeházené řádky | držící šev | držící šev i místo v řádku; vzdálenost 1 a 2")
        print(f"   {'obsah slova':<20} {'1: přeházené':>20} {'1: šev':>20} {'1: šev+místo':>20} {'2: přeházené':>20} {'2: šev':>20} {'2: šev+místo':>20}")
        for feat in feats:
            top = tops.get(feat)
            cells = []
            obs = {gap: mutual_information(pairs_of(lines, feat, gap, top)) for gap in (1, 2)}
            for gap in (1, 2):
                for null_set in (shuffles, seam_keeping, place_keeping):
                    nulls = [mutual_information(pairs_of(sh, feat, gap, top)) for sh in null_set]
                    m = sum(nulls) / DRAWS
                    sd = (sum((v - m) ** 2 for v in nulls) / DRAWS) ** 0.5
                    cells.append(f"{obs[gap] - m:+.4f} (z {(obs[gap] - m) / sd if sd else 0:+.1f})")
            print(f"   {feat:<20} " + " ".join(f"{c:>20}" for c in cells))
        print()


if __name__ == "__main__":
    main()
