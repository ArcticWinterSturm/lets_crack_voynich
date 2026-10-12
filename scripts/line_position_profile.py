"""
If the wheel is clicked once per word (the class of the word goes with its place in the line, I95), does the
place in the line also carry what the third ring shows as a sequence: the number of `e` (3 3 2 2 1 0) and the
loop of the gallows (`k`, `f` one loop; `t`, `p` two)? (RemoteFox, 12 Oct 2026.)

For every place in the line counted from the start (1..8; the first word is place 0 and is left out) and from
the end (-2..-9; the last word is -1 and is left out): the mean number of `e` among the words that have an `e`,
the share of two-loop gallows among the words with a gallows (gallows in a bench count by their letter), and the
share of the classes E / EA / A (as in scripts/quarter_walk.py). Null: the words of every line in random order,
100 draws; z-score per place. Slope: the difference between places 1..3 and 6..8 (and -2..-4 against -7..-9).
Two readings of `e`: the glyph `e` only; a bench counts as two `e`. Lines of nine words and more, hands 1, 2, 3
and all, label_pages as written. Check at the end: `k` against `t` only (no `p`, `f`), lines that do not open a
paragraph left out, the share of `t` at places 1..3 against 6..8, over all words and within the classes E and A.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_position_profile.py > line_position_profile_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402
from quarter_walk import klass  # noqa: E402

PLACES_START = [1, 2, 3, 4, 5, 6, 7, 8]
PLACES_END = [-2, -3, -4, -5, -6, -7, -8, -9]


def e_count(word: str, bench_two: bool) -> int:
    n = 0
    for g in GLYPHS.findall(word):
        if g == "e":
            n += 1
        elif bench_two and g in ("ch", "sh"):
            n += 2
    return n


def loops(word: str) -> int | None:
    for g in GLYPHS.findall(word):
        letter = g[1] if len(g) == 3 and g[0] == "c" else g
        if letter in ("k", "f"):
            return 1
        if letter in ("t", "p"):
            return 2
    return None


def profile(lines: list, places: list, bench_two: bool) -> dict:
    out = {}
    for p in places:
        es, lp, cls = [], [], {"E": 0, "EA": 0, "A": 0}
        for words in lines:
            w = words[p]
            n = e_count(w, bench_two)
            if n:
                es.append(n)
            lo = loops(w)
            if lo:
                lp.append(lo == 2)
            k = klass(w, bench_two)
            if k in cls:
                cls[k] += 1
        tot = sum(cls.values()) or 1
        out[p] = (sum(es) / len(es) if es else 0.0, sum(lp) / len(lp) if lp else 0.0, cls["E"] / tot, cls["A"] / tot)
    return out


def main() -> None:
    pages = read_pages()
    by_hand: dict = defaultdict(list)
    for page in pages.values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w)]
                if len(words) >= 9:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    rng = random.Random(1)
    for bench_two in (False, True):
        print(f"##### e = {'glyf e, lavice za dvě' if bench_two else 'jen glyf e'}")
        for hand in ("1", "2", "3", "all"):
            lines = by_hand[hand]
            print(f"== ruka {hand}: {len(lines)} řádků s 9 a více slovy")
            for label, places in (("od začátku", PLACES_START), ("od konce", PLACES_END)):
                obs = profile(lines, places, bench_two)
                nulls = []
                for _ in range(100):
                    sh = []
                    for w in lines:
                        x = w[:]
                        rng.shuffle(x)
                        sh.append(x)
                    nulls.append(profile(sh, places, bench_two))
                print(f"   {label}: místo | průměr e (slova s e) z | podíl dvou smyček (slova s vysokým) z | podíl E | podíl A")
                for p in places:
                    cells = []
                    for i in range(2):
                        vals = [n[p][i] for n in nulls]
                        m = sum(vals) / len(vals)
                        sd = (sum((v - m) ** 2 for v in vals) / len(vals)) ** 0.5
                        cells.append(f"{obs[p][i]:.3f} ({(obs[p][i] - m) / sd if sd else 0:+.1f})")
                    print(f"      {p:>3} | {cells[0]:>15} | {cells[1]:>15} | {obs[p][2]:.2f} | {obs[p][3]:.2f}")
                first, last = places[:3], places[-3:]
                for i, name in ((0, "počet e"), (1, "dvě smyčky")):
                    d_obs = sum(obs[p][i] for p in first) / 3 - sum(obs[p][i] for p in last) / 3
                    d_null = [sum(n[p][i] for p in first) / 3 - sum(n[p][i] for p in last) / 3 for n in nulls]
                    m = sum(d_null) / len(d_null)
                    sd = (sum((v - m) ** 2 for v in d_null) / len(d_null)) ** 0.5
                    print(f"      spád {name}: první tři místa minus poslední tři {d_obs:+.3f}  nula {m:+.3f} ± {sd:.3f}  z {(d_obs - m) / sd if sd else 0:+.1f}")
            print()


def gallows_kt(word: str) -> str | None:
    for g in GLYPHS.findall(word):
        letter = g[1] if len(g) == 3 and g[0] == "c" else g
        if letter in "kt":
            return letter
    return None


def check_kt() -> None:
    pages = read_pages()
    by_hand: dict = defaultdict(list)
    for page in pages.values():
        if page.name == "f57v":
            continue
        prev = None
        for line in page.lines:
            if not line.kind.startswith("P"):
                continue
            words = ["".join(w) for w in line.words if "?" not in "".join(w)]
            first_of_par = line.kind != prev
            prev = line.kind
            if len(words) >= 9 and not first_of_par:
                by_hand[page.hand].append(words)
                by_hand["all"].append(words)

    def share_t(lines, places, cls=None):
        out = {}
        for p in places:
            ks = ts = 0
            for words in lines:
                w = words[p]
                if cls and klass(w, False) != cls:
                    continue
                g = gallows_kt(w)
                if g == "k":
                    ks += 1
                elif g == "t":
                    ts += 1
            out[p] = (ts / (ks + ts) if ks + ts else 0.0, ks + ts)
        return out

    rng = random.Random(9)
    places = [1, 2, 3, 6, 7, 8]
    print("== kontrola: jen k proti t (bez p, f), bez prvních řádků odstavců, řádky 9+ slov; podíl t; nula = přeházené řádky (100)")
    for cls in (None, "E", "A"):
        print(f"   třída slov: {cls or 'všechny'}")
        for hand in ("1", "2", "3", "all"):
            lines = by_hand[hand]
            obs = share_t(lines, places, cls)
            d_obs = sum(obs[p][0] for p in places[:3]) / 3 - sum(obs[p][0] for p in places[3:]) / 3
            d_null = []
            for _ in range(100):
                sh = []
                for w in lines:
                    x = w[:]
                    rng.shuffle(x)
                    sh.append(x)
                n = share_t(sh, places, cls)
                d_null.append(sum(n[p][0] for p in places[:3]) / 3 - sum(n[p][0] for p in places[3:]) / 3)
            m = sum(d_null) / len(d_null)
            sd = (sum((v - m) ** 2 for v in d_null) / len(d_null)) ** 0.5
            print(f"      ruka {hand:<3} t na místech 1..3 {sum(obs[p][0] for p in places[:3])/3:.3f} (n {sum(obs[p][1] for p in places[:3])}), 6..8 {sum(obs[p][0] for p in places[3:])/3:.3f} (n {sum(obs[p][1] for p in places[3:])}); spád {d_obs:+.3f} nula {m:+.3f} ± {sd:.3f} z {(d_obs-m)/sd if sd else 0:+.1f}")


if __name__ == "__main__":
    main()
    check_kt()
