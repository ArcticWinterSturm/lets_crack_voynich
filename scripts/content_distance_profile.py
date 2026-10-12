"""
The order found in the core of the word along the line (content_sequence_mi: the core as a number, loops x count
of e, keeps 0.04 bits between neighbours beyond the seam and the drift): is it a chain from word to word, or a
state that holds for several words, or the line as a whole? (RemoteFox, 12 Oct 2026 evening.)

1. Profile by distance: I(symbol_i; symbol_{i-d}) for d = 1..6 within the line, for the core as a number
   (loops x count of e), the count of e, the loops, the ending, the core and the whole word, minus two nulls
   (DRAWS draws): the words of every line shuffled (keeps the line's composition, so the excess is order within
   the line) and the seam-and-place-keeping shuffle of content_sequence_mi (mixes lines, keeps the seam and the
   drift, so the excess includes what the line as a whole carries). A chain falls with d; a state holds.
2. The line as a whole: the share of the variance of the symbol's value (count of e, loops) that lies between
   lines (variance of line means / total variance) against lines made by shuffling words across lines (DRAWS);
   what a line-level key leaves.
Hands 1, 2, 3 and all; inner words of lines of 7+ words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/content_distance_profile.py > content_distance_profile_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_sequence_mi import mutual_information, seam_place_shuffled, symbols  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402

DRAWS = 30
TOP = 40
FEATS = ["smyčky × počet e", "počet e", "smyčky", "koncovka", "jádro", "celé slovo"]
DISTANCES = (1, 2, 3, 4, 5, 6)


def pairs_at(lines: list, feat: str, d: int, top: set | None) -> list:
    out = []
    for words in lines:
        syms = [symbols(w)[feat] for w in words]
        if top is not None:
            syms = [s if s in top else "other" for s in syms]
        for i in range(1 + d, len(words) - 1):
            out.append((syms[i - d], syms[i]))
    return out


def between_share(lines: list, feat: str) -> float:
    vals = [[int(symbols(w)[feat].split("/")[0]) if feat == "smyčky" else int(symbols(w)[feat]) for w in words[1:-1]] for words in lines]
    allv = [v for vs in vals for v in vs]
    mean = sum(allv) / len(allv)
    total = sum((v - mean) ** 2 for v in allv)
    between = sum(len(vs) * (sum(vs) / len(vs) - mean) ** 2 for vs in vals)
    return between / total if total else 0.0


def main() -> None:
    rng = random.Random(9)
    by_hand: dict = defaultdict(list)
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))]
                if len(words) >= 7:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        tops = {}
        for feat in ("jádro", "celé slovo"):
            c = Counter(symbols(w)[feat] for words in lines for w in words)
            tops[feat] = {k for k, _ in c.most_common(TOP)}
        within, mixed = [], []
        for _ in range(DRAWS):
            sh = []
            for w in lines:
                x = w[:]
                rng.shuffle(x)
                sh.append(x)
            within.append(sh)
            mixed.append(seam_place_shuffled(lines, rng))
        print(f"== ruka {hand}: {len(lines)} řádků (7+ slov); bity navíc nad nulou po vzdálenosti 1..6: nula uvnitř řádku | nula držící šev a místo (míchá řádky)")
        for feat in FEATS:
            top = tops.get(feat)
            row = []
            for d in DISTANCES:
                obs = mutual_information(pairs_at(lines, feat, d, top))
                cells = []
                for null_set in (within, mixed):
                    nulls = [mutual_information(pairs_at(sh, feat, d, top)) for sh in null_set]
                    m = sum(nulls) / DRAWS
                    cells.append(obs - m)
                row.append(f"{cells[0]:+.3f}|{cells[1]:+.3f}")
            print(f"   {feat:<18} " + " ".join(f"{c:>14}" for c in row))
        print("   podíl rozptylu mezi řádky (hodnota slova: počet e, smyčky), proti slovům přeházeným napříč řádky:")
        for feat in ("počet e", "smyčky"):
            obs = between_share(lines, feat)
            pool = [w for words in lines for w in words[1:-1]]
            nulls = []
            for _ in range(DRAWS):
                rng.shuffle(pool)
                k, sh = 0, []
                for words in lines:
                    n = len(words) - 2
                    sh.append([words[0]] + pool[k:k + n] + [words[-1]])
                    k += n
                nulls.append(between_share(sh, feat))
            m = sum(nulls) / DRAWS
            sd = (sum((v - m) ** 2 for v in nulls) / DRAWS) ** 0.5
            print(f"      {feat:<10} {obs:.4f} (nula {m:.4f} ± {sd:.4f}, z {(obs - m) / sd if sd else 0:+.1f})")
        print()


if __name__ == "__main__":
    main()
