"""
What sets the length of the step of the sign column of f66r along the row? For every two neighbouring signs that
both stand on the row: the step forward (1 to 17 places) and counts read off the line between them (the line of
the first sign) and off the line of the second sign. A count fits when it equals the step, or the step modulo 17.
A look over many counts: the best of them is compared with the same search on the signs in shuffled order.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import random
import label_pages
from collections import Counter

ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172"]
PLACE = {sign: i + 1 for i, sign in enumerate(ROW)} | {"p": 9, "195": 17}
SIGNS = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()
NO_LINE = (17, 24)
GALLOWS = {"k", "t", "p", "f", "ckh", "cth", "cph", "cfh"}


def features(words: list[tuple[str, ...]]) -> dict[str, int]:
    flat = [g for w in words for g in w]
    out = {"words": len(words), "glyphs": len(flat)}
    for g in ("o", "y", "e", "d", "l", "r", "a", "ch", "sh", "q", "k", "t", "s", "ii", "n"):
        out[f"glyph {g}"] = flat.count(g)
        out[f"words beginning {g}"] = sum(w[0] == g for w in words)
        out[f"words ending {g}"] = sum(w[-1] == g for w in words)
    out["gallows"] = sum(g in GALLOWS for g in flat)
    out["benches"] = sum(g in ("ch", "sh") for g in flat)
    out["words with a gallows"] = sum(any(g in GALLOWS for g in w) for w in words)
    out["words without a beginning"] = sum(w[0] in ("ch", "sh", "a", "k", "t", "l", "r") for w in words)
    out["words on qo or o"] = sum(w[0] in ("q", "o") for w in words)
    out["words on d y s"] = sum(w[0] in ("d", "y", "s") for w in words)
    out["words of 5 glyphs and more"] = sum(len(w) >= 5 for w in words)
    out["words of 4 glyphs and fewer"] = sum(len(w) <= 4 for w in words)
    return out


def best(signs: list[str], lines: list[dict[str, int]]) -> tuple[int, int, str]:
    """
    The count that equals the step most often; signs and lines run in parallel, None where a sign has no line.
    """
    steps = []
    for i, (a, b) in enumerate(zip(signs, signs[1:])):
        if a in PLACE and b in PLACE and lines[i] is not None and lines[i + 1] is not None:
            steps.append((i, (PLACE[b] - PLACE[a]) % 17 or 17))
    scores = Counter()
    for i, step in steps:
        for which, line in (("line before", lines[i]), ("line after", lines[i + 1])):
            for name, value in line.items():
                if value % 17 == step % 17:
                    scores[which, name] += 1
    (which, name), hits = scores.most_common(1)[0]
    return hits, len(steps), f"{name}, {which}"


def main() -> None:
    text = [line.words for line in label_pages.read()["f66r"].lines if line.kind.startswith("P")]
    counted = iter(features(words) for words in text)
    lines = [None if i in NO_LINE else next(counted) for i in range(len(SIGNS))]
    hits, n, name = best(SIGNS, lines)
    print(f"the best of the counts equals the step at {hits} of {n} pairs: {name}")
    steps = [(SIGNS[i], SIGNS[i + 1], (PLACE[SIGNS[i + 1]] - PLACE[SIGNS[i]]) % 17 or 17) for i in range(len(SIGNS) - 1) if SIGNS[i] in PLACE and SIGNS[i + 1] in PLACE]
    print("steps: " + "  ".join(f"{a}>{b} +{s}" for a, b, s in steps))
    print("words in the line of the first sign: " + " ".join(str(lines[i]["words"]) if lines[i] else "-" for i in range(len(SIGNS))))
    rng = random.Random(11)
    as_good, tops = 0, []
    order = list(range(len(SIGNS)))
    for _ in range(400):
        rng.shuffle(order)
        dealt = [SIGNS[i] for i in order]
        top = best(dealt, lines)
        tops.append(top[0] / top[1])
        as_good += top[0] / top[1] >= hits / n
    tops.sort()
    print(f"signs in shuffled order, the best count of each: median share {tops[200]:.0%}; as good as the real column or better in {as_good} of 400")


main()
