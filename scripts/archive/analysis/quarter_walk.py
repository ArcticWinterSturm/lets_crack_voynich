"""
Is the quarter of the wheel a state that walks forward along the line? (RemoteFox, 12 Oct 2026: the device is
turned and "anything that sits in one of the four quadrants" is taken; the rings of the wheel have words with
`e` after the start line and words with `a` before it.)

Every word gets a class by what the quarters of the wheel hold: E = has the glyph `e` and no sign of the family
of `a` (`a`, `ai*n`, `ai*r`, `al`, `am`), EA = both, A = the family of `a` and no `e`, N = neither (N is left out
of the order). Order E < EA < A, as the rings go from the start line round to it. Measure: among the inner words
of a line (the first and the last word left out, their habits are known) the share of steps between consecutive
classified words that go forward or stay (class does not fall) and the share that go back. Null: the same lines
with their words in random order (200 shuffles per text), z-score of the forward share. Control: lines of the
same lengths whose classes come from a walk E -> EA -> A with a random number of words per state and a fifth of
the words replaced by a random class. Two readings of `e`: the glyph `e` only; `e` or a bench (`ch`, `sh`).
Three more views: a null that keeps the seam (inner words exchanged only between places of the same hand with
the same first and last glyph), the measure by halves of the line and without the last three words (lines of
seven words and more), and the direction without the stays (forward against back among the steps where the
class changes; the share of stays is reported beside it, it carries the echo of neighbouring words).
Texts: paragraph lines with at least five words, hands 1, 2, 3 and all together (label_pages, as written).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/quarter_walk.py > quarter_walk_run.txt
"""

from __future__ import annotations

import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402

A_FAMILY = re.compile(r"ai*[nrlm]|a")
ORDER = {"E": 0, "EA": 1, "A": 2}


def klass(word: str, bench_is_e: bool) -> str:
    glyphs = GLYPHS.findall(word)
    has_e = "e" in glyphs or (bench_is_e and any(g in ("ch", "sh") for g in glyphs))
    has_a = bool(A_FAMILY.search(word))
    return "EA" if has_e and has_a else "E" if has_e else "A" if has_a else "N"


def steps(lines: list, bench_is_e: bool) -> tuple[int, int]:
    forward = back = 0
    for words in lines:
        inner = [klass(w, bench_is_e) for w in words[1:-1]]
        inner = [c for c in inner if c != "N"]
        for a, b in zip(inner, inner[1:]):
            if ORDER[b] >= ORDER[a]:
                forward += 1
            else:
                back += 1
    return forward, back


def share(f: int, b: int) -> float:
    return f / (f + b) if f + b else 0.0


def fwd_back_stay(lines: list, bench_is_e: bool, lo: int = 1, hi_cut: int = 1) -> tuple[int, int, int]:
    f = b = s = 0
    for words in lines:
        cls = [klass(w, bench_is_e) for w in words[lo:len(words) - hi_cut]]
        cls = [c for c in cls if c != "N"]
        for a, c in zip(cls, cls[1:]):
            if ORDER[c] > ORDER[a]:
                f += 1
            elif ORDER[c] < ORDER[a]:
                b += 1
            else:
                s += 1
    return f, b, s


def stat(obs: float, null: list) -> str:
    mean = sum(null) / len(null)
    sd = (sum((x - mean) ** 2 for x in null) / len(null)) ** 0.5
    return f"{obs:.3f}  nula {mean:.3f} ± {sd:.3f}  z {(obs - mean) / sd if sd else 0:+.1f}"


def shuffled_lines(lines: list, rng: random.Random) -> list:
    out = []
    for words in lines:
        w = words[:]
        rng.shuffle(w)
        out.append(w)
    return out


def seam_shuffled(lines: list, rng: random.Random) -> list:
    groups: dict = defaultdict(list)
    for li, words in enumerate(lines):
        for wi in range(1, len(words) - 1):
            g = GLYPHS.findall(words[wi])
            groups[(g[0], g[-1])].append((li, wi))
    new = [w[:] for w in lines]
    for places in groups.values():
        ws = [lines[li][wi] for li, wi in places]
        rng.shuffle(ws)
        for (li, wi), w in zip(places, ws):
            new[li][wi] = w
    return new


def main() -> None:
    pages = read_pages()
    by_hand: dict = defaultdict(list)
    for page in pages.values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w)]
                if len(words) >= 5:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    rng = random.Random(1)
    for bench_is_e in (False, True):
        print(f"== e = {'glyf e nebo lavice' if bench_is_e else 'jen glyf e'}")
        for hand in ("1", "2", "3", "all"):
            lines = by_hand[hand]
            f, b = steps(lines, bench_is_e)
            obs = share(f, b)
            null = []
            for _ in range(200):
                shuffled = []
                for words in lines:
                    w = words[:]
                    rng.shuffle(w)
                    shuffled.append(w)
                nf, nb = steps(shuffled, bench_is_e)
                null.append(share(nf, nb))
            mean = sum(null) / len(null)
            sd = (sum((x - mean) ** 2 for x in null) / len(null)) ** 0.5
            classes = Counter(klass(w, bench_is_e) for words in lines for w in words[1:-1])
            # control: synthetic walk
            cf = cb = 0
            for words in lines:
                n = len(words) - 2
                state, run, made = 0, rng.randint(1, 4), []
                for _ in range(n):
                    if run == 0 and state < 2:
                        state += 1
                        run = rng.randint(1, 4)
                    run -= 1
                    c = ["E", "EA", "A"][state] if rng.random() > 0.2 else rng.choice(["E", "EA", "A", "N"])
                    made.append(c)
                made = [c for c in made if c != "N"]
                for a_, b_ in zip(made, made[1:]):
                    if ORDER[b_] >= ORDER[a_]:
                        cf += 1
                    else:
                        cb += 1
            print(f"   ruka {hand:<3} řádků {len(lines):5d}  kroky dopředu/na místě {obs:.3f} ({f} : {b})  nula {mean:.3f} ± {sd:.3f}  z {(obs-mean)/sd if sd else 0:+.1f}   kontrola {share(cf, cb):.3f}   třídy uvnitř řádků {dict(classes)}")
        print()
        print("   nula držící šev (100 prohození):")
        for hand in ("1", "2", "3", "all"):
            lines = by_hand[hand]
            f, b = steps(lines, bench_is_e)
            null = [share(*steps(seam_shuffled(lines, rng), bench_is_e)) for _ in range(100)]
            print(f"      ruka {hand:<3} dopředu/na místě {stat(share(f, b), null)}")
        print("   směr bez stání (čistě dopředu proti čistě zpět) a podíl stání, nula = přeházené řádky (100):")
        for hand in ("1", "2", "3", "all"):
            lines = by_hand[hand]
            f, b, s = fwd_back_stay(lines, bench_is_e)
            null_d, null_s = [], []
            for _ in range(100):
                nf, nb, ns = fwd_back_stay(shuffled_lines(lines, rng), bench_is_e)
                null_d.append(nf / (nf + nb))
                null_s.append(ns / (nf + nb + ns))
            print(f"      ruka {hand:<3} dopředu {stat(f / (f + b), null_d)} ({f}:{b})   stání {stat(s / (f + b + s), null_s)}")
        print("   po částech řádku (řádky s aspoň 7 slovy), dopředu/na místě, nula = přeházené řádky (100):")
        long = {h: [w for w in by_hand[h] if len(w) >= 7] for h in ("1", "2", "3", "all")}
        for part, lo, hi in (("první půlka", 1, None), ("druhá půlka", None, 1), ("bez posledních tří", 1, 3)):
            for hand in ("1", "2", "3", "all"):
                lines = long[hand]

                def part_steps(ls):
                    f = b = 0
                    for words in ls:
                        n = len(words)
                        rng_ = range(1, n // 2) if part == "první půlka" else range(n // 2, n - 1) if part == "druhá půlka" else range(1, n - 3)
                        cls = [klass(words[i], bench_is_e) for i in rng_]
                        cls = [c for c in cls if c != "N"]
                        for a, c in zip(cls, cls[1:]):
                            if ORDER[c] >= ORDER[a]:
                                f += 1
                            else:
                                b += 1
                    return f, b

                f, b = part_steps(lines)
                null = [share(*part_steps(shuffled_lines(lines, rng))) for _ in range(100)]
                print(f"      {part:<20} ruka {hand:<3} {stat(share(f, b), null)} ({f}:{b})")
        print()


if __name__ == "__main__":
    main()
