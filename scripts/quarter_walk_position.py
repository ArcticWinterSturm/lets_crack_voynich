"""
Place or state: does the forward drift of the classes E -> EA -> A along the line (scripts/quarter_walk.py) survive
a null that keeps the place of every word in its line? Words are exchanged between lines of the same hand only at
the same position (counted from the start, positions 1..5, the first word left out; separately from the end,
positions -6..-2), 100 draws; the measure is the share of forward steps among the steps where the class changes.
If the drift vanishes, the class depends on the place in the line and not on the words written before.
Lines of seven words and more, hands 1, 2, 3 and all, label_pages as written, e = the glyph `e` only.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/quarter_walk_position.py > quarter_walk_position_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from quarter_walk import ORDER, klass, read_pages  # noqa: E402


def main() -> None:
    pages = read_pages()
    by_hand: dict = defaultdict(list)
    for page in pages.values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w)]
                if len(words) >= 7:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    rng = random.Random(5)

    def direction(lines, positions):
        f = b = 0
        for words in lines:
            cls = [klass(words[p], False) for p in positions]
            for a, c in zip(cls, cls[1:]):
                if "N" in (a, c):
                    continue
                if ORDER[c] > ORDER[a]:
                    f += 1
                elif ORDER[c] < ORDER[a]:
                    b += 1
        return f, b

    def position_null(lines, positions):
        new = [w[:] for w in lines]
        for p in positions:
            col = [words[p] for words in lines]
            rng.shuffle(col)
            for words, w in zip(new, col):
                words[p] = w
        return new

    print("třídy podle místa v řádku (ruka all, řádky 7+ slov): podíl E / EA / A mezi klasifikovanými")
    for p in (1, 2, 3, 4, 5, -6, -5, -4, -3, -2):
        c = Counter(klass(words[p], False) for words in by_hand["all"])
        n = c["E"] + c["EA"] + c["A"]
        print(f"   místo {p:>2}: E {c['E']/n:.2f}  EA {c['EA']/n:.2f}  A {c['A']/n:.2f}  (N {c['N']})")
    print("\nsměr mezi sousedy, nula drží místo v řádku (prohození mezi řádky na stejné pozici, 100×):")
    for label, positions in (("od začátku, místa 1 až 5", [1, 2, 3, 4, 5]), ("od konce, místa -6 až -2", [-6, -5, -4, -3, -2])):
        for hand in ("1", "2", "3", "all"):
            lines = by_hand[hand]
            f, b = direction(lines, positions)
            obs = f / (f + b)
            null = []
            for _ in range(100):
                nf, nb = direction(position_null(lines, positions), positions)
                null.append(nf / (nf + nb))
            m = sum(null) / len(null)
            sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
            print(f"   {label:<26} ruka {hand:<3} rukopis {obs:.3f} ({f}:{b})  nula s místem {m:.3f} ± {sd:.3f}  z {(obs-m)/sd:+.1f}")


if __name__ == "__main__":
    main()
