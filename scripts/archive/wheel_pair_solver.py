"""
Which setting of the wheel, if any, turns a sign into the word written beside it? A constraint search over
theories of "set the wheel by sign A, read, compare with the word" on every pair (sign, word) the manuscript gives
(RemoteFox, 12 Oct 2026: "projet constraint solver na nastavení kola, co by vyřazoval teorie").

Pairs (source: A, word):
  f49v   the sign before a line and the first word of that line (hand 1)
  f76r   the same (hand 2, nine signs beside the first paragraph)
  f66r   the sign of the column of signs and the first word of the line beside it (reading of RemoteFox,
         scripts/f57v_mark_readings.F66R)
  kolo   the last mark of a group of marks on rings 1 and 3 and the word after the group (I90)
  navic  the extra letter glued to the first word of a line and the base under it (scripts/line_start_seam.py),
         languages A and B
  sev    the last glyph of a word and the next word inside the line (a sample of SAMPLE pairs per language)
Theories, one of each:
  where A stands     the row of seventeen (ring 2), copy 1..4; or ring 4 (single signs)
  against what B     the pointer `v` of ring 4; `vo` of ring 3; the drawn start line (309 deg); or no turn
  what turns         rings 3 and 4 together (the axiom of the wheel page); the turn brings B onto A
  where to read      ring 1 (fixed) under a pointer of the turned rings (`v` of ring 4, `vo`, the end `v` of
                     ring 3); or ring 3 (turned) under a fixed mark (the start line, or A itself)
  geometry           the nearest item to the point; every item within WINDOW degrees; every item of the quarter
                     the point falls in (quarters as on the wheel page: one copy of the row each, boundaries
                     measured, not 90 degrees)
  feature of word    first glyph; last glyph; start part; ending; first glyph of the core (word_parts)
A theory scores a pair as a hit when the feature of the word equals the same feature of a read item. Score of a
theory on a source: hits / readable pairs. Null: the words of the source permuted among its signs, DRAWS draws;
z = (hits - null mean) / null sd, and the excess hits over the null mean. Theories are ranked by the sum of
excess hits over the leaves and the wheel (the small sources, where A is written out) with the book sources
reported beside. Control: pairs made by one theory (CONTROL): a random row sign A, the word = an item the
theory reads; that theory must come out first with z far above the rest.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_pair_solver.py > wheel_pair_solver_run.txt
"""

from __future__ import annotations

import random
import re
import sys
from functools import lru_cache
from collections import defaultdict
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter  # noqa: E402
from extra_letter import MIN_BASE, read as read_paragraphs  # noqa: E402
from f57v_index_setting import ring_items, norm  # noqa: E402
from f57v_mark_readings import F66R, RING1, RING3  # noqa: E402
from f57v_reading import joined  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402

DRAWS = 100
WINDOW = 12.0
START_LINE = 309.0
SAMPLE = 800
TOKEN = re.compile(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.")
SMALL = ("f49v", "f76r", "f66r", "kolo")
CONTROL = ("řada 1", "v4", "prstenec 1 pod v4", "nejbližší", "první glyf")


def clean(text: str) -> str:
    return text.replace("@", "").replace(";", "").replace("?", "")


def mid(s: float, e: float) -> float:
    return ((s + e + (360 if e < s else 0)) / 2) % 360


class Geometry:
    def __init__(self):
        items = joined(ring_items())
        self.ring = {}
        for r in (1, 2, 3, 4):
            self.ring[r] = [(mid(s, e), clean(t)) for t, s, e in items[f"prstenec{r}"]]
        self.row = self.ring[2]
        assert len(self.row) == 68
        self.row_places: dict = defaultdict(list)
        for i, (a, t) in enumerate(self.row):
            self.row_places[{"169v": "aiin"}.get(t, norm(t))].append(i)
        self.row_places["ar"] = self.row_places["r"]
        self.ring4_angle: dict = defaultdict(list)
        for a, t in self.ring[4]:
            if len(TOKEN.findall(t)) == 1:
                self.ring4_angle[norm(t)].append(a)
        self.v4 = self.ring4_angle["v"][0]
        self.vo = next(a for a, t in self.ring[3] if t == "vo")
        self.v3_end = max(a for a, t in self.ring[3] if t == "v")
        # the quarters of the wheel page: one copy of the row each, the boundary in the middle of the gap between
        # the last sign of one copy and the first of the next (measured angles, not 90 degrees)
        self.quarter_bounds = [START_LINE] + [((self.row[17 * k - 1][0] + self.row[17 * k][0]) / 2) % 360 for k in (1, 2, 3)]

    def angle_of_A(self, sign: str, where: str) -> float | None:
        sign = norm(sign)
        if where.startswith("řada"):
            copy = int(where.split()[1]) - 1
            places = [i for i in self.row_places.get(sign, []) if i // 17 == copy]
            return self.row[places[0]][0] if places else None
        angles = self.ring4_angle.get(sign)
        return angles[0] if angles else None

    def read(self, ring: int, angle: float, turn: float, geometry: str) -> list[str]:
        """Items of `ring` at `angle` (angles of the ring shifted by `turn` when it is a turned ring)."""
        shift = turn if ring in (3, 4) else 0.0
        items = [(((a + shift) % 360), t) for a, t in self.ring[ring]]
        if geometry == "nejbližší":
            return [min(items, key=lambda it: abs((it[0] - angle + 180) % 360 - 180))[1]]
        if geometry == "okno":
            return [t for a, t in items if abs((a - angle + 180) % 360 - 180) <= WINDOW]
        q = self.quarter_of(angle)
        return [t for a, t in items if self.quarter_of(a) == q]

    def quarter_of(self, angle: float) -> int:
        rel = (angle - START_LINE) % 360
        return sum(1 for b in self.quarter_bounds[1:] if (b - START_LINE) % 360 <= rel)


WHERE = ["řada 1", "řada 2", "řada 3", "řada 4", "prstenec 4"]
AGAINST = ["v4", "vo", "čára", "bez otočení"]
READ = ["prstenec 1 pod v4", "prstenec 1 pod vo", "prstenec 1 pod v3", "prstenec 3 pod čárou", "prstenec 3 pod A", "prstenec 1 proti A", "prstenec 3 proti A"]
GEOMETRY = ["nejbližší", "okno", "čtvrtina"]
FEATURE = ["první glyf", "poslední glyf", "začátek", "koncovka", "první glyf jádra"]


@lru_cache(maxsize=None)
def feature(word: str, which: str) -> str | None:
    g = GLYPHS.findall(word)
    if not g:
        return None
    if which == "první glyf":
        return g[0]
    if which == "poslední glyf":
        return g[-1]
    start, core, ending = parts(tuple(g))
    if which == "začátek":
        return start if start != "-" else None
    if which == "koncovka":
        return ending if ending != "-" else None
    cg = GLYPHS.findall(core) if core != "-" else []
    return cg[0] if cg else None


def predict(geo: Geometry, sign: str, theory: tuple) -> list[str] | None:
    where, against, read, geometry, _f = theory
    a = geo.angle_of_A(sign, where)
    if a is None:
        return None
    a_turns = where == "prstenec 4"
    if against == "bez otočení":
        turn = 0.0
        if read not in ("prstenec 1 proti A", "prstenec 3 proti A"):
            return None
    else:
        if read in ("prstenec 1 proti A", "prstenec 3 proti A"):
            return None
        b = {"v4": geo.v4, "vo": geo.vo, "čára": START_LINE}[against]
        if against == "čára":
            if not a_turns:
                return None
            turn = (b - a) % 360
        else:
            if a_turns:
                return None
            turn = (a - b) % 360
    if read == "prstenec 1 pod v4":
        return geo.read(1, (geo.v4 + turn) % 360, turn, geometry)
    if read == "prstenec 1 pod vo":
        return geo.read(1, (geo.vo + turn) % 360, turn, geometry)
    if read == "prstenec 1 pod v3":
        return geo.read(1, (geo.v3_end + turn) % 360, turn, geometry)
    if read == "prstenec 3 pod čárou":
        return geo.read(3, START_LINE, turn, geometry)
    if read == "prstenec 3 pod A":
        return geo.read(3, a if not a_turns else (a + turn) % 360, turn, geometry)
    if read == "prstenec 1 proti A":
        return geo.read(1, a, 0.0, geometry)
    return geo.read(3, a, 0.0, geometry)


def feature_set(items: list[str], which: str) -> frozenset:
    return frozenset(f for it in items if (f := feature(it, which)) is not None)


def leaf_pairs(pages, name: str) -> list[tuple[str, str]]:
    out = []
    lines = pages[name].lines
    for prev, line in zip(lines, lines[1:]):
        if prev.kind.startswith("L") and line.kind.startswith("P") and len(prev.words) == 1 and len(prev.words[0]) == 1:
            words = [w for w in line.words if "?" not in "".join(w)]
            sign = prev.words[0][0]
            if words and "?" not in sign:
                out.append((clean(sign), "".join(words[0])))
    return out


def wheel_pairs() -> list[tuple[str, str]]:
    out = []
    for written in (RING1, RING3):
        tokens = re.findall(r"\[[^\]]*\]|\S+", written)
        for a, b in zip(tokens, tokens[1:]):
            if a.startswith("[") and not b.startswith("["):
                marks = a.strip("[]").split()
                out.append((marks[-1], b))
    return out


def book_pairs(rng: random.Random) -> dict:
    paragraphs = read_paragraphs()
    out = {}
    for language in ("A", "B"):
        inside = Counter(w for lang, p in paragraphs if lang == language for line in p for w in line[1:])
        extra, seam = [], []
        for lang, p in paragraphs:
            if lang != language:
                continue
            for line in p:
                first = line[0]
                base = first[1:]
                if len(first) > 2 and inside[base] >= MIN_BASE and inside[base] > inside[first]:
                    extra.append((first[0], "".join(base)))
                for a, b in zip(line, line[1:]):
                    if len(a) >= 2 and len(b) >= 2:
                        seam.append((a[-1], "".join(b)))
        rng.shuffle(seam)
        out[f"navíc {language}"] = extra
        out[f"šev {language}"] = seam[:SAMPLE]
    return out


def score(geo: Geometry, pairs: list[tuple[str, str]], theory: tuple, rng: random.Random):
    which = theory[4]
    sets, feats = [], []
    for a, w in pairs:
        p = predict(geo, a, theory)
        if p:
            sets.append(feature_set(p, which))
            feats.append(feature(w, which))
    if len(sets) < 5:
        return None
    hits = sum(f in st for st, f in zip(sets, feats))
    null = []
    for _ in range(DRAWS):
        rng.shuffle(feats)
        null.append(sum(f in st for st, f in zip(sets, feats)))
    preds = sets
    m = sum(null) / DRAWS
    sd = (sum((v - m) ** 2 for v in null) / DRAWS) ** 0.5
    return hits, len(preds), m, sd, (hits - m) / sd if sd else 0.0


def control_pairs(geo: Geometry, theory: tuple, rng: random.Random, n: int = 60) -> list[tuple[str, str]]:
    signs = [t for _, t in geo.row[:17]]
    out = []
    while len(out) < n:
        s = rng.choice(signs)
        items = predict(geo, s, theory)
        if items:
            out.append((s, rng.choice(items)))
    return out


def main() -> None:
    rng = random.Random(3)
    geo = Geometry()
    pages = read_pages()
    sources = {
        "f49v": leaf_pairs(pages, "f49v"),
        "f76r": leaf_pairs(pages, "f76r"),
        "f66r": [tuple(p.split()) for p in F66R.split("|") if len(p.split()) == 2],
        "kolo": wheel_pairs(),
    }
    sources.update(book_pairs(rng))
    sources["kontrola"] = control_pairs(geo, CONTROL, rng)
    print("pairs per source: " + ", ".join(f"{k} {len(v)}" for k, v in sources.items()))
    theories = [t for t in product(WHERE, AGAINST, READ, GEOMETRY, FEATURE)]
    valid = []
    for t in theories:
        if predict(geo, "o", t) is None and predict(geo, "y", t) is None:
            continue
        valid.append(t)
    print(f"theories: {len(theories)} combinations, {len(valid)} consistent (where A stands, against what, what is read, geometry, feature)\n")
    results = {}
    for t in valid:
        results[t] = {name: score(geo, pairs, t, rng) for name, pairs in sources.items()}
    def excess(t, names):
        return sum(r[0] - r[2] for name in names if (r := results[t].get(name)))
    def line(t):
        cells = []
        for name in sources:
            r = results[t].get(name)
            cells.append(f"{name} {r[0]}/{r[1]} (nula {r[2]:.1f}, z {r[4]:+.1f})" if r else f"{name} –")
        return "   " + " | ".join(t) + "\n      " + "; ".join(cells)
    print("== control: theories by z on the control pairs (the control was made by: " + " | ".join(CONTROL) + ")")
    for t in sorted(valid, key=lambda t: -(results[t]["kontrola"][4] if results[t]["kontrola"] else -99))[:5]:
        print(line(t))
    print("\n== leaves and wheel: theories by excess hits over the null on f49v + f76r + f66r + kolo")
    for t in sorted(valid, key=lambda t: -excess(t, SMALL))[:12]:
        print(line(t))
    print("\n== book: theories by z on the extra letters (navíc A + B)")
    for t in sorted(valid, key=lambda t: -sum(results[t][n][4] for n in ("navíc A", "navíc B") if results[t].get(n)))[:8]:
        print(line(t))
    print("\n== book: theories by z on the seam sample (šev A + B)")
    for t in sorted(valid, key=lambda t: -sum(results[t][n][4] for n in ("šev A", "šev B") if results[t].get(n)))[:8]:
        print(line(t))
    print("\n== how many theories reach z >= 3 on each source, of those readable there")
    for name in sources:
        zs = [results[t][name][4] for t in valid if results[t].get(name)]
        print(f"   {name:<10} readable {len(zs):4d}  z>=3: {sum(z >= 3 for z in zs):3d}  z>=5: {sum(z >= 5 for z in zs):3d}  best z {max(zs):+.1f}")


if __name__ == "__main__":
    main()
