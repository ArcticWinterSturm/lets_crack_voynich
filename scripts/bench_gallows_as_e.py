"""
Is a gallows in a bench (`ckh`, `cth`, `cph`, `cfh`) an `e`, a gallows and an `e` (RemoteFox, 12 Oct 2026: the
bare `c` does not exist, it is an `e` whose head was drawn on into the gallows beside it; the reading of the
wheel's `c` as `e` rests on the same estimate, so the text has to decide)?

Three groups of words of the paragraph text: E = words with the glyph `e` and no gallows at all; G = words with
a bare gallows (`k`, `t`, `p`, `f`) and no `e` and no bench gallows; B = words with a bench gallows. If the bench
gallows is `e` + gallows + `e`, B behaves like E where E and G differ; if it is a gallows, like G.
1. Place in the line: the mean place of the word as a share of the line (inner words of lines of 5+ words) and
   the share in the first and the last quarter of the line, for E, G, B; the gap E - G against where B lies.
2. The seam after the word: the distribution of the first glyph of the next word after E, G, B (total variation
   distance B to E against B to G).
3. The drift of I96: the share of two loops (`t`, `p`) among the gallows by the place in the line, for bare
   gallows (`k`,`f` against `t`,`p`) and for bench gallows (`ckh`,`cfh` against `cth`,`cph`): first three places
   against places 6..8, lines of 9+ words. A gallows drifts; an `e` does not.
4. The order (see expansions): `ckh` spelled out as `eke`, `eek`, `kee`, `ke`, `ek`, `k` and whether the
   spelled-out word is a written word of the book.
Null for 1 and 2: the words of every line shuffled, DRAWS draws (place) / the groups' labels permuted (seam).
Hands 1, 2, 3 and all; label_pages, as written.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/bench_gallows_as_e.py > bench_gallows_as_e_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402

DRAWS = 100
BENCH = {"ckh", "cth", "cph", "cfh"}
BARE = {"k", "t", "p", "f"}


def group(word: str) -> str | None:
    g = GLYPHS.findall(word)
    bench = any(x in BENCH for x in g)
    bare = any(x in BARE for x in g)
    has_e = "e" in g
    if bench:
        return "B"
    if has_e and not bare:
        return "E"
    if bare and not has_e:
        return "G"
    return None


def lines_by_hand() -> dict:
    by_hand: dict = defaultdict(list)
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w)]
                if len(words) >= 5:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    return by_hand


def places(lines: list) -> dict:
    out = {k: [] for k in ("E", "G", "B")}
    for words in lines:
        n = len(words)
        for i in range(1, n - 1):
            k = group(words[i])
            if k:
                out[k].append(i / (n - 1))
    return out


def mean(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def seam_after(lines: list) -> dict:
    out = {k: Counter() for k in ("E", "G", "B")}
    for words in lines:
        for a, b in zip(words, words[1:]):
            k = group(a)
            g = GLYPHS.findall(b)
            if k and g:
                out[k][g[0]] += 1
    return out


def tv(a: Counter, b: Counter) -> float:
    na, nb = sum(a.values()), sum(b.values())
    return sum(abs(a[k] / na - b[k] / nb) for k in set(a) | set(b)) / 2


def shuffled(lines, rng):
    out = []
    for w in lines:
        x = w[:]
        rng.shuffle(x)
        out.append(x)
    return out


def main() -> None:
    rng = random.Random(6)
    by_hand = lines_by_hand()
    print("== 1. místo v řádku (podíl délky řádku, vnitřní slova): E = slovo s e bez vysokého, G = holý vysoký bez e, B = vysoký v lavici")
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        p = places(lines)
        nulls = [places(shuffled(lines, rng)) for _ in range(DRAWS)]
        cells = []
        for k in ("E", "G", "B"):
            m = mean(p[k])
            nm = [mean(n[k]) for n in nulls]
            mu = sum(nm) / len(nm)
            sd = (sum((v - mu) ** 2 for v in nm) / len(nm)) ** 0.5
            first = sum(x < 0.25 for x in p[k]) / len(p[k])
            last = sum(x >= 0.75 for x in p[k]) / len(p[k])
            cells.append(f"{k} {m:.3f} (nula {mu:.3f}, z {(m - mu) / sd if sd else 0:+.1f}; první čtvrt {first:.2f}, poslední {last:.2f}; n {len(p[k])})")
        print(f"   ruka {hand:<3} " + " | ".join(cells))
    print()
    print("== 2. první glyf slova za slovem: vzdálenost rozdělení B k E a B ke G (total variation); nula = štítky E/G/B přeházené")
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        s = seam_after(lines)
        d_be, d_bg, d_eg = tv(s["B"], s["E"]), tv(s["B"], s["G"]), tv(s["E"], s["G"])
        pairs = [(group(a), GLYPHS.findall(b)[0]) for words in lines for a, b in zip(words, words[1:]) if group(a) and GLYPHS.findall(b)]
        labels = [k for k, _ in pairs]
        nb = []
        for _ in range(DRAWS):
            rng.shuffle(labels)
            c = {k: Counter() for k in ("E", "G", "B")}
            for k, g in zip(labels, (g for _, g in pairs)):
                c[k][g] += 1
            nb.append(tv(c["B"], c["E"]))
        mu = sum(nb) / len(nb)
        top = {k: " ".join(f"{g}:{v / sum(s[k].values()):.2f}" for g, v in s[k].most_common(5)) for k in ("E", "G", "B")}
        print(f"   ruka {hand:<3} B–E {d_be:.3f}, B–G {d_bg:.3f}, E–G {d_eg:.3f} (nula B–E {mu:.3f}); za E: {top['E']} | za G: {top['G']} | za B: {top['B']}")
    print()
    print("== 3. drift dvou smyček po řádku (místa 1..3 proti 6..8, řádky 9+ slov): holý vysoký (t,p proti k,f) a vysoký v lavici (cth,cph proti ckh,cfh)")
    for hand in ("1", "2", "3", "all"):
        lines = [w for w in by_hand[hand] if len(w) >= 9]
        for name, two, one in (("holý", {"t", "p"}, {"k", "f"}), ("v lavici", {"cth", "cph"}, {"ckh", "cfh"})):
            early = late = [0, 0]
            early, late = [0, 0], [0, 0]
            for words in lines:
                for i in (1, 2, 3, 6, 7, 8):
                    g = GLYPHS.findall(words[i])
                    hit = next((x for x in g if x in two or x in one), None)
                    if hit is None:
                        continue
                    tgt = early if i <= 3 else late
                    tgt[1] += 1
                    tgt[0] += hit in two
            print(f"   ruka {hand:<3} {name:<9} dvě smyčky: místa 1..3 {early[0] / early[1] if early[1] else 0:.2f} (n {early[1]}), místa 6..8 {late[0] / late[1] if late[1] else 0:.2f} (n {late[1]})")
    print()


if __name__ == "__main__":
    main()


def expansions() -> None:
    """
    4. The order: `ckh` spelled out as `eke`, `eek`, `kee`, `ke`, `ek` or bare `k` in every word that has a bench
    gallows; how many of the spelled-out words are written words of the book (types and tokens), with and
    without the bench `ch` spelled out as `ee`. The writing seldom puts `e` before a gallows, so `eke` cannot
    be found this way; what the count says is how the bench gallows relates to the bare gallows.
    """
    words: Counter = Counter()
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                for w in line.words:
                    s = "".join(w)
                    if "?" not in s:
                        words[s] += 1
    letter = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
    bwords = {w: c for w, c in words.items() if any(b in GLYPHS.findall(w) for b in letter)}

    def expand(w: str, order: str, ch_as_ee: bool) -> str:
        out = []
        for g in GLYPHS.findall(w):
            if g in letter:
                k = letter[g]
                out.append({"eke": "e" + k + "e", "eek": "ee" + k, "kee": k + "ee", "ek": "e" + k, "ke": k + "e", "k": k}[order])
            elif ch_as_ee and g == "ch":
                out.append("ee")
            else:
                out.append(g)
        return "".join(out)

    print(f"== 4. rozepsání vysokého v lavici: {len(bwords)} typů slov, {sum(bwords.values())} výskytů; kolik rozepsaných slov je psané slovo knihy")
    for ch_as_ee in (False, True):
        lex = Counter()
        for w, c in words.items():
            lex["".join("ee" if g == "ch" else g for g in GLYPHS.findall(w)) if ch_as_ee else w] += c
        print(f"   ch rozepsané jako ee: {ch_as_ee}")
        for order in ("eke", "eek", "kee", "ek", "ke", "k"):
            types = sum(1 for w in bwords if expand(w, order, ch_as_ee) in lex)
            tokens = sum(c for w, c in bwords.items() if expand(w, order, ch_as_ee) in lex)
            print(f"      {order:<4} typů {types:3d}/{len(bwords)}, výskytů {tokens:4d}/{sum(bwords.values())}")


if __name__ == "__main__":
    expansions()
