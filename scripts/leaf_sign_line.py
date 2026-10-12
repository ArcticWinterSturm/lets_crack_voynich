"""
Does the sign written before a line on f49v, f76r and f66r say something about the whole line, not only its
first word? (RemoteFox, 12 Oct 2026, after the pair solver read nothing from the first word.)

On every leaf the lines that carry the same sign are compared with the lines that carry different signs: the
mean distance between two lines, within a sign against between signs, for four profiles of a line: the
distribution of the first glyphs of its words, of the endings (word_parts), the share of words with `e`, the
share of `t` among gallows `k`/`t`. Distance: total variation between the two distributions (profiles 1, 2),
absolute difference (3, 4). Score: between minus within (positive = lines of the same sign are more alike).
Null: the signs permuted among the lines of the leaf, DRAWS draws, z. Signs that occur once on a leaf take part
only as "different". f66r: the sign of the column of signs and the line beside it (F66R of
scripts/f57v_mark_readings.py); f49v, f76r: loci of kind L before a line of kind P (label_pages).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/leaf_sign_line.py > leaf_sign_line_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f57v_mark_readings import F66R  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402

DRAWS = 1000


def leaf_lines(pages, name: str) -> list[tuple[str, list[str]]]:
    out = []
    lines = pages[name].lines
    for prev, line in zip(lines, lines[1:]):
        if prev.kind.startswith("L") and line.kind.startswith("P") and len(prev.words) == 1 and len(prev.words[0]) == 1:
            words = ["".join(w) for w in line.words if "?" not in "".join(w)]
            sign = prev.words[0][0].replace("@", "").replace(";", "")
            if words and "?" not in sign:
                out.append((sign, words))
    return out


def f66r_lines(pages) -> list[tuple[str, list[str]]]:
    signs = [p.split()[0] for p in F66R.split("|") if len(p.split()) == 2]
    plines = [["".join(w) for w in l.words if "?" not in "".join(w)] for l in pages["f66r"].lines if l.kind.startswith("P")]
    return [(s, w) for s, w in zip(signs, plines) if w]


def profiles(words: list[str]) -> dict:
    firsts = Counter(GLYPHS.findall(w)[0] for w in words if GLYPHS.findall(w))
    ends = Counter(parts(tuple(GLYPHS.findall(w)))[2] for w in words)
    n = len(words)
    gall = [g for w in words for g in GLYPHS.findall(w) if g in ("k", "t")]
    return {
        "první glyfy": {k: v / n for k, v in firsts.items()},
        "koncovky": {k: v / n for k, v in ends.items()},
        "podíl slov s e": sum("e" in GLYPHS.findall(w) for w in words) / n,
        "podíl t mezi k/t": (gall.count("t") / len(gall)) if gall else None,
    }


def distance(a, b) -> float | None:
    if isinstance(a, dict):
        keys = set(a) | set(b)
        return sum(abs(a.get(k, 0) - b.get(k, 0)) for k in keys) / 2
    if a is None or b is None:
        return None
    return abs(a - b)


def score(signs: list[str], profs: list[dict], which: str) -> float | None:
    within, between = [], []
    for i, j in combinations(range(len(signs)), 2):
        d = distance(profs[i][which], profs[j][which])
        if d is None:
            continue
        (within if signs[i] == signs[j] else between).append(d)
    if not within or not between:
        return None
    return sum(between) / len(between) - sum(within) / len(within)


def main() -> None:
    rng = random.Random(21)
    pages = read_pages()
    leaves = {"f49v": leaf_lines(pages, "f49v"), "f76r": leaf_lines(pages, "f76r"), "f66r": f66r_lines(pages)}
    for name, rows in leaves.items():
        signs = [s for s, _ in rows]
        profs = [profiles(w) for _, w in rows]
        counts = Counter(signs)
        print(f"== {name}: {len(rows)} řádků se znakem; znaky {dict(counts)}; dvojic se stejným znakem {sum(c * (c - 1) // 2 for c in counts.values())}")
        for which in ("první glyfy", "koncovky", "podíl slov s e", "podíl t mezi k/t"):
            obs = score(signs, profs, which)
            if obs is None:
                print(f"   {which:<18} nelze (žádná dvojice)")
                continue
            nulls = []
            for _ in range(DRAWS):
                s = signs[:]
                rng.shuffle(s)
                v = score(s, profs, which)
                if v is not None:
                    nulls.append(v)
            m = sum(nulls) / len(nulls)
            sd = (sum((v - m) ** 2 for v in nulls) / len(nulls)) ** 0.5
            above = sum(v >= obs for v in nulls) / len(nulls)
            print(f"   {which:<18} mezi − uvnitř {obs:+.3f}  nula {m:+.3f} ± {sd:.3f}  z {(obs - m) / sd if sd else 0:+.1f}  p {above:.3f}")
        print()


if __name__ == "__main__":
    main()
