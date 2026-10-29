"""
Two tests of the state of the device within the line, state = (quarter of the line, last glyph of the word before)
(RemoteFox, 12 Oct 2026: the place in the line is only the coarse part of the state, the sharp part is the seam).

1. Repeated words keep their state? For every word type with at least REPEAT occurrences inside lines (not the
   first or last word), the share of occurrences that sit in the modal state of that type, averaged over types
   and weighted by occurrences; the same for the two parts of the state alone (quarter of the line: place /
   length in four bins; last glyph of the word before). Null: the words of every line shuffled, DRAWS draws
   (keeps the lengths of lines and the sets of words, loses the places and the neighbours). If the cipher writes
   the same plaintext under the same state as the same word, repeated words cluster in a state.
2. Key or content: for every feature of a word (first glyph, start part, first glyph of the core, ending, last
   glyph, number of `e`, loops of the gallows, length in glyphs) the bits it shares with the place in the line
   (I(feature; place bin)) and with the last glyph of the word before (I(feature; last glyph)), plug-in mutual
   information minus the mean of the same on shuffled lines (DRAWS), with a z-score. A feature with no bits on
   either is a candidate for content: what the plaintext decides, not the device.
Texts: paragraph lines of 5+ words, hands 1, 2, 3 and all (label_pages, as written). Words with `?` dropped.

Run from data/ (an optional argument is another transliteration, e.g. ZL3b-n_normalized.txt with the signs that are no
signs replaced): PYTHONPATH=../scripts uv run --project .. python ../scripts/state_key_content.py > state_key_content_run.txt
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
from word_parts import parts  # noqa: E402

REPEAT = 8
DRAWS = 50
BINS = 4


def lines_by_hand() -> dict:
    by_hand: dict = defaultdict(list)
    for page in read_pages(SOURCE).values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w)]
                if len(words) >= 5:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    return by_hand


def place_bin(i: int, n: int) -> int:
    return min(BINS - 1, int(i * BINS / n))


def occurrences(lines: list):
    """(word, quarter, last glyph of the word before) for inner words."""
    out = []
    for words in lines:
        n = len(words)
        for i in range(1, n - 1):
            pg = GLYPHS.findall(words[i - 1])
            if pg:
                out.append((words[i], place_bin(i, n), pg[-1]))
    return out


def shuffled(lines: list, rng: random.Random) -> list:
    out = []
    for w in lines:
        x = w[:]
        rng.shuffle(x)
        out.append(x)
    return out


def modal_share(occ, key) -> tuple[float, int]:
    by_word: dict = defaultdict(list)
    for w, q, g in occ:
        by_word[w].append(key(q, g))
    total = hits = 0
    for w, states in by_word.items():
        if len(states) >= REPEAT:
            hits += Counter(states).most_common(1)[0][1]
            total += len(states)
    return (hits / total if total else 0.0), total


def features(word: str) -> dict:
    g = GLYPHS.findall(word)
    start, core, ending = parts(tuple(g))
    cg = GLYPHS.findall(core) if core != "-" else []
    loops = None
    for x in g:
        letter = x[1] if len(x) == 3 and x[0] == "c" else x
        if letter in ("k", "f"):
            loops = 1
            break
        if letter in ("t", "p"):
            loops = 2
            break
    return {
        "první glyf": g[0],
        "začátek": start,
        "první glyf jádra": cg[0] if cg else "-",
        "koncovka": ending,
        "poslední glyf": g[-1],
        "počet e": min(g.count("e"), 3),
        "smyčka": loops if loops else 0,
        "délka": min(len(g), 8),
    }


def mutual_information(pairs) -> float:
    n = len(pairs)
    ca, cb, cab = Counter(), Counter(), Counter()
    for a, b in pairs:
        ca[a] += 1
        cb[b] += 1
        cab[(a, b)] += 1
    return sum(c / n * math.log2(c * n / (ca[a] * cb[b])) for (a, b), c in cab.items())


def main() -> None:
    rng = random.Random(8)
    by_hand = lines_by_hand()
    keys = {"stav (čtvrtina × konec před)": lambda q, g: (q, g), "jen čtvrtina řádku": lambda q, g: q, "jen konec slova před": lambda q, g: g}
    print(f"== 1. opakovaná slova (typy s {REPEAT}+ výskyty uvnitř řádků): podíl výskytů v nejčastějším stavu typu; nula = přeházené řádky ({DRAWS})")
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        occ = occurrences(lines)
        cells = []
        for name, key in keys.items():
            obs, total = modal_share(occ, key)
            nulls = [modal_share(occurrences(shuffled(lines, rng)), key)[0] for _ in range(DRAWS)]
            m = sum(nulls) / DRAWS
            sd = (sum((v - m) ** 2 for v in nulls) / DRAWS) ** 0.5
            cells.append(f"{name} {obs:.3f} (nula {m:.3f} ± {sd:.3f}, z {(obs - m) / sd if sd else 0:+.1f}; {total} výskytů)")
        print(f"   ruka {hand:<3} " + "; ".join(cells))
    print()
    print(f"== 2. klíč, nebo obsah: bity rysu slova s místem v řádku a s posledním glyfem slova před, minus totéž na přeházených řádcích ({DRAWS})")
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        occ = occurrences(lines)
        feats = [(features(w), q, g) for w, q, g in occ]
        null_occ = [[(features(w), q, g) for w, q, g in occurrences(shuffled(lines, rng))] for _ in range(DRAWS)]
        print(f"   ruka {hand} ({len(occ)} vnitřních slov):")
        print(f"      {'rys':<18} {'místo v řádku':>26} {'konec slova před':>26}")
        for name in features("daiin"):
            cells = []
            for which in (0, 1):
                obs = mutual_information([(f[name], o[which]) for f, *o in feats])
                nulls = [mutual_information([(f[name], o[which]) for f, *o in no]) for no in null_occ]
                m = sum(nulls) / DRAWS
                sd = (sum((v - m) ** 2 for v in nulls) / DRAWS) ** 0.5
                cells.append(f"{obs - m:+.4f} (z {(obs - m) / sd if sd else 0:+.1f})")
            print(f"      {name:<18} {cells[0]:>26} {cells[1]:>26}")
        print()


if __name__ == "__main__":
    main()
