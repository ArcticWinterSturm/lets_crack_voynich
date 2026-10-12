"""
Is the bare `c` of the transliteration an `e`? (RemoteFox, 12 Oct 2026: `c` does not exist as a letter, it is an `e`
whose head was drawn on; the wheel's `c` is read as `e` on the same estimate; "pusť na to ten script, co to
potvrdí / vyvrátí".)

For the bare `c` (a `c` that is not part of `ch`, `sh`, `ckh`, `cth`, `cph`, `cfh`) and for every other glyph with
at least MIN occurrences: the distribution of the glyph before it, of the glyph after it, and of its place in the
word (first, inside, last), over the paragraph text as written (ZL3b-n, not normalized). Distance between the
profile of `c` and the profile of every glyph (total variation, the three profiles averaged); the glyph whose
profile is nearest to `c` is what `c` behaves like. Null: 192 occurrences is few, so the distance of `e` to `c`
is compared with the distance of `e` to a random sample of its own occurrences of the same size (DRAWS draws):
if `c` is an `e`, it should not be farther from `e` than such a sample is.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/bare_c_as_e.py > bare_c_as_e_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402

MIN = 150
DRAWS = 200
SPACE = "_"


def contexts() -> dict:
    out: dict = defaultdict(list)
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if not line.kind.startswith("P"):
                continue
            for w in line.words:
                word = "".join(w)
                if "?" in word:
                    continue
                g = GLYPHS.findall(word)
                for i, x in enumerate(g):
                    before = g[i - 1] if i > 0 else SPACE
                    after = g[i + 1] if i < len(g) - 1 else SPACE
                    place = "first" if i == 0 else "last" if i == len(g) - 1 else "inside"
                    if len(g) == 1:
                        place = "alone"
                    out[x].append((before, after, place))
    return out


def profile(occ: list) -> tuple:
    n = len(occ)
    return (Counter(b for b, _, _ in occ), Counter(a for _, a, _ in occ), Counter(p for _, _, p in occ), n)


def tv(a: Counter, b: Counter) -> float:
    na, nb = sum(a.values()), sum(b.values())
    return sum(abs(a[k] / na - b[k] / nb) for k in set(a) | set(b)) / 2


def distance(p: tuple, q: tuple) -> float:
    return (tv(p[0], q[0]) + tv(p[1], q[1]) + tv(p[2], q[2])) / 3


def main() -> None:
    rng = random.Random(3)
    ctx = contexts()
    c = ctx.get("c", [])
    print(f"holé c: {len(c)} výskytů; před ním: {Counter(b for b, _, _ in c).most_common(6)}; za ním: {Counter(a for _, a, _ in c).most_common(6)}; místo ve slově: {Counter(p for _, _, p in c)}")
    pc = profile(c)
    rows = []
    for g, occ in ctx.items():
        if g == "c" or len(occ) < MIN:
            continue
        rows.append((distance(pc, profile(occ)), g, len(occ)))
    rows.sort()
    print("\nvzdálenost profilu (před, za, místo ve slově) každého glyfu od profilu holého c, nejbližší první:")
    for d, g, n in rows:
        print(f"   {g:>4} {d:.3f}  ({n} výskytů)")
    e = ctx["e"]
    d_ce = distance(pc, profile(e))
    nulls = [distance(profile(rng.sample(e, len(c))), profile(e)) for _ in range(DRAWS)]
    m = sum(nulls) / DRAWS
    sd = (sum((v - m) ** 2 for v in nulls) / DRAWS) ** 0.5
    above = sum(v >= d_ce for v in nulls) / DRAWS
    print(f"\nvzdálenost c od e {d_ce:.3f}; vzorek {len(c)} výskytů samotného e od e: {m:.3f} ± {sd:.3f} (z {(d_ce - m) / sd if sd else 0:+.1f}, podíl vzorků dál než c: {above:.2f})")
    for g in ("ch", "sh", "o", "a", "y"):
        if g in ctx:
            d = distance(pc, profile(ctx[g]))
            nulls_g = [distance(profile(rng.sample(ctx[g], len(c))), profile(ctx[g])) for _ in range(DRAWS)]
            mg = sum(nulls_g) / DRAWS
            print(f"   pro srovnání {g:>2}: c od {g} {d:.3f}, vzorek {g} od {g} {mg:.3f}")
    print("\nprofil c proti e a ch (před | za | místo):")
    for name, occ in (("c", c), ("e", e), ("ch", ctx["ch"])):
        p = profile(occ)
        print(f"   {name:>2}: před " + " ".join(f"{k}:{v / p[3]:.2f}" for k, v in p[0].most_common(5)) + " | za " + " ".join(f"{k}:{v / p[3]:.2f}" for k, v in p[1].most_common(5)) + " | " + " ".join(f"{k}:{v / p[3]:.2f}" for k, v in p[2].most_common(4)))


if __name__ == "__main__":
    main()
