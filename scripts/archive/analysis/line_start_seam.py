"""
Is the extra letter in front of the first word of a line the same thing as the last glyph of the word before,
i.e. does it set the next word by the same table as the seam? (RemoteFox, 12 Oct 2026: on the leaves f49v and
f76r the sign before the line is written out; in the text it is glued to the first word, and it is there so
that there is something to set the wheel by.)

Pairs: SEAM = (last glyph of a word, first glyph of the next word) for consecutive words inside a line, both of
two glyphs and more; EXTRA = (extra letter, first glyph of the base) for first words of lines read as letter +
base by the criterion of scripts/extra_letter.py (the base is a word of the text, at least MIN_BASE times inside
lines, more often than the whole word); LEAVES = (sign before the line, first glyph of the first word of the
line) on f49v, f76r and f66r (loci of kind L of one sign followed by a line of kind P).
Measure: bits saved per pair by a table of first glyphs given the key (part_attention.gain, add-alpha), with
the table learned on SEAM and tested on EXTRA (and on LEAVES). Ceilings: the table learned on half of EXTRA
tested on the other half (what the extra letters themselves support), and SEAM learned on half of SEAM tested on
the other half. Null: the extra letters shuffled among the EXTRA pairs before testing, 200 draws (and the same
for LEAVES). Side by side, for the keys both have: the distribution of the first glyph after the key in SEAM
and in EXTRA. By language A and B (the seam differs by hand).
Prediction before measuring: if the extra letter plays the part of the last glyph of a previous word, the seam
table saves on EXTRA nearly as many bits as the EXTRA table itself, far above the null.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_start_seam.py > line_start_seam_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extra_letter import MIN_BASE, NONE, read  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402
from part_attention import gain  # noqa: E402

DRAWS = 200
SHOWN = ["o", "ch", "q", "a", "d", "l", "k", "y", "r", "s", "t"]
LEAVES = ("f49v", "f76r", "f66r")


def pairs_of(paragraphs, language: str):
    inside = Counter(w for lang, p in paragraphs if lang == language for line in p for w in line[1:])
    seam, extra = [], []
    for lang, p in paragraphs:
        if lang != language:
            continue
        for line in p:
            first = line[0]
            base = first[1:]
            if len(first) > 2 and inside[base] >= MIN_BASE and inside[base] > inside[first]:
                extra.append((first[0], base[0]))
            for a, b in zip(line, line[1:]):
                if len(a) >= 2 and len(b) >= 2:
                    seam.append((a[-1], b[0]))
    return seam, extra


def leaf_pairs():
    out = defaultdict(list)
    pages = read_pages()
    for name in LEAVES:
        lines = pages[name].lines
        for prev, line in zip(lines, lines[1:]):
            if prev.kind.startswith("L") and line.kind.startswith("P") and len(prev.words) == 1 and len(prev.words[0]) == 1:
                sign = prev.words[0][0]
                words = [w for w in line.words if "?" not in "".join(w)]
                if words and "?" not in sign:
                    out[name].append((sign, words[0][0]))
    return out


def shuffled_keys(pairs, rng):
    keys = [a for a, _ in pairs]
    rng.shuffle(keys)
    return list(zip(keys, (b for _, b in pairs)))


def halves(pairs, rng):
    p = pairs[:]
    rng.shuffle(p)
    h = len(p) // 2
    return p[:h], p[h:]


def null_gain(train, test, rng):
    values = sorted(gain(train, shuffled_keys(test, rng)) for _ in range(DRAWS))
    return sum(values) / len(values), values[int(0.95 * len(values))]


def show_rows(seam, extra, keys):
    cols = SHOWN
    print("      klíč |  n_šev  n_extra | " + " ".join(f"{c:>9}" for c in cols) + "   (šev / extra, podíl prvního znaku po klíči)")
    for k in keys:
        s = Counter(b for a, b in seam if a == k)
        x = Counter(b for a, b in extra if a == k)
        ns, nx = sum(s.values()), sum(x.values())
        cells = [f"{s[c]/ns:.2f}/{x[c]/nx:.2f}" for c in cols]
        print(f"      {k:>4} | {ns:6d} {nx:7d} | " + " ".join(f"{c:>9}" for c in cells))


def main() -> None:
    rng = random.Random(5)
    paragraphs = read()
    leaves = leaf_pairs()
    for language in ("A", "B"):
        seam, extra = pairs_of(paragraphs, language)
        print(f"== jazyk {language}: {len(seam)} dvojic švu, {len(extra)} prvních slov čtených jako písmeno + základ")
        s1, s2 = halves(seam, rng)
        x1, x2 = halves(extra, rng)
        g_ss = (gain(s1, s2) + gain(s2, s1)) / 2
        g_xx = (gain(x1, x2) + gain(x2, x1)) / 2
        g_sx = gain(seam, extra)
        g_xs = gain(extra, seam)
        n_sx, n95 = null_gain(seam, extra, rng)
        print(f"   bity na dvojici: šev→šev (půlky) {g_ss:.3f}; extra→extra (půlky) {g_xx:.3f}; šev→extra {g_sx:.3f} (nula přeházená písmena {n_sx:+.3f}, 95 % {n95:+.3f}); extra→šev {g_xs:.3f}")
        keys = [k for k, _ in Counter(a for a, _ in extra).most_common() if sum(1 for a, _ in extra if a == k) >= 20 and sum(1 for a, _ in seam if a == k) >= 20]
        show_rows(seam, extra, keys)
        for name, lp in leaves.items():
            hand_lang = "A" if name in ("f49v", "f66r") else "B"
            if hand_lang != language:
                continue
            n_l, n_l95 = null_gain(seam, lp, rng)
            print(f"   list {name}: {len(lp)} dvojic (znak před řádkem, první znak řádku); šev→list {gain(seam, lp):.3f} bitu (nula {n_l:+.3f}, 95 % {n_l95:+.3f}); extra→list {gain(extra, lp):.3f}")
            print("      " + " ".join(f"{a}→{b}" for a, b in lp))
        print()


if __name__ == "__main__":
    main()
