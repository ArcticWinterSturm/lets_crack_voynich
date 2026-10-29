"""
Alberti's index on the wheel: after every word the pointer `v` of the fourth ring is set under the last sign of
the word just written (in the row of seventeen), and the next word is read as the row places above its signs
on the fourth ring. Is the text then in one alphabet? (RemoteFox, 12 Oct 2026: "možná stačí jedno písmeno ...
to, co by se pak nastavovalo, je v, zobáček na kruhu 4".)

Reading of signs: the family of `a` is one sign (`aiin`, `ain` stand in the row as 169; `ar` as `r`); `p` as `f`;
benches `ch`, `sh` and the gallows in a bench are signs of their own without a place. The last sign of a word sets
the wheel when it has a place in the row (y, aiin/ain, l, r/ar, o, d, e, k, t, m, f, x); after a word ending in a
sign without a place (al, s, ch, sh, ...) the wheel stays as it was. The row has four copies; variants: always
the copy of quarter 1..4, or the copy nearest to the current turn. The first word of a line is read at the turn
left by the previous line (on f66r: set by the sign on the margin, variant "okraj").

Measure: index of coincidence of the output (row places 1..17 of all readable signs), and the share of signs that
can be read. Null: the same text with the setting taken from a random other word of the same page (300 draws).
Control: a text of the same shape enciphered by this very device from random plaintext places with a skewed
distribution (Zipf over 17 places), so that a right setting shows up as a high index.

Texts: the paragraph lines of f66r (ZL transcription) and the paragraph text of hand 1 (the hand of the wheel).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_index_setting.py > f57v_index_setting_run.txt
"""

from __future__ import annotations

import csv
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f57v_reading import joined  # noqa: E402
from label_pages import read as read_pages  # noqa: E402

TOKEN = re.compile(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.")
A_N = re.compile(r"ai*n")
A_R = re.compile(r"ai*r")
CELLS = sys.argv[1] if len(sys.argv) > 1 else "4"  # "4": cells of ring 4 only; "3+4": the single marks of ring 3 as cells too


def ring_items() -> dict:
    with Path("f57v_prstence.tsv").open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    return {f"prstenec{ring}": [(r["text"], float(r["uhel_zacatku"]), float(r["uhel_konce"])) for r in rows if r["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}


def norm(sign: str) -> str:
    if A_N.fullmatch(sign):
        return "aiin"
    if A_R.fullmatch(sign):
        return "ar"
    return "f" if sign == "p" else sign


def signs_of(word) -> list:
    if isinstance(word, tuple):
        return list(word)
    return [norm(g) for g in TOKEN.findall(word)]


class Wheel:
    def __init__(self):
        items = joined(ring_items())
        def mid(s, e):
            return ((s + e + (360 if e < s else 0)) / 2) % 360

        self.row = [(mid(s, e), norm(t)) for t, s, e in items["prstenec2"]]
        assert len(self.row) == 68 and self.row[0][1] == "o"
        self.inner = [(mid(s, e), norm(t)) for t, s, e in items["prstenec4"] if len(TOKEN.findall(t)) == 1]
        if CELLS == "3+4":
            self.inner += [(mid(s, e), norm(t)) for t, s, e in items["prstenec3"] if len(TOKEN.findall(t)) == 1]
            self.inner.sort()
        self.pointer = next(a for a, t in self.inner if t == "v")
        # row sign -> places (index 0..67) ; `aiin` stands as 169, `ar` as r
        self.places: dict = defaultdict(list)
        for i, (_, t) in enumerate(self.row):
            key = {"169v": "aiin"}.get(t.replace("@", "").replace(";", ""), t.replace("@", "").replace(";", ""))
            self.places[key].append(i)
        self.places["r"] = self.places["r"]  # both hooks read r
        self.places["ar"] = self.places["r"]

    def turn_for(self, sign: str, current: float, variant) -> float | None:
        """Turn of the inner wheel that puts the pointer under the row place of `sign`."""
        idx = self.places.get(sign)
        if not idx:
            return None
        if variant == "nejbližší":
            best = min(idx, key=lambda i: abs((self.row[i][0] - self.pointer - current + 180) % 360 - 180))
        else:
            quarter = int(variant) - 1
            cands = [i for i in idx if i // 17 == quarter]
            if not cands:
                return None
            best = cands[0]
        return (self.row[best][0] - self.pointer) % 360

    def place_above(self, angle: float) -> int:
        best = min(range(68), key=lambda i: abs((self.row[i][0] - angle + 180) % 360 - 180))
        return best % 17 + 1

    def read(self, signs: list, turn: float) -> list:
        out = []
        for s in signs:
            pos = [a for a, t in self.inner if t == s]
            if not pos:
                continue
            out.append(min(self.place_above((a + turn) % 360) for a in pos))  # several places: the lowest, fixed choice
        return out


class IndexWheel(Wheel):
    """The same, but cell against cell: inner item k stands against row item k + shift, no angles."""

    def __init__(self):
        super().__init__()
        self.pointer_i = next(i for i, (_, t) in enumerate(self.inner) if t == "v")

    def turn_for(self, sign: str, current: float, variant) -> float | None:
        idx = self.places.get(sign)
        if not idx:
            return None
        if variant == "nejbližší":
            best = min(idx, key=lambda i: abs(((i - self.pointer_i) - current + 34) % 68 - 34))
        else:
            quarter = int(variant) - 1
            cands = [i for i in idx if i // 17 == quarter]
            if not cands:
                return None
            best = cands[0]
        return (best - self.pointer_i) % 68

    def read(self, signs: list, turn: float) -> list:
        out = []
        for s in signs:
            pos = [j for j, (_, t) in enumerate(self.inner) if t == s]
            if not pos:
                continue
            out.append(min(int(j + turn) % 68 % 17 + 1 for j in pos))
        return out

    def place_above_index(self, j: int, turn: float) -> int:
        return int(j + turn) % 68 % 17 + 1


def ioc(values: list) -> float:
    n = len(values)
    if n < 2:
        return 0.0
    c = Counter(values)
    return sum(k * (k - 1) for k in c.values()) / (n * (n - 1))


def run_text(wheel: Wheel, lines: list, variant, setting_of_line=None, scramble: random.Random | None = None):
    """lines: list of (margin_sign or None, [words]). Returns (output places, readable share)."""
    out, total, readable = [], 0, 0
    turn = 0.0
    all_words = [w for _, ws in lines for w in ws]
    for margin, words in lines:
        if margin:
            t = wheel.turn_for(norm(margin), turn, variant)
            if t is not None:
                turn = t
        for w in words:
            signs = signs_of(w)
            got = wheel.read(signs, turn)
            out += got
            total += len(signs)
            readable += len(got)
            setter = signs[-1] if not scramble else signs_of(scramble.choice(all_words))[-1]
            t = wheel.turn_for(setter, turn, variant)
            if t is not None:
                turn = t
    return out, readable / max(total, 1)


def control_text(wheel: Wheel, shape: list, variant, rng: random.Random) -> list:
    """Encipher random plaintext places (Zipf over 17) through the device; returns lines of sign tuples."""
    weights = [1 / (i + 1) for i in range(17)]
    lines = []
    turn = 0.0
    for margin, words in shape:
        made = []
        for w in words:
            n = len(signs_of(w))
            signs = []
            for _ in range(n):
                for _try in range(20):
                    p = rng.choices(range(17), weights)[0]
                    if isinstance(wheel, IndexWheel):
                        cands = [t for j, (a, t) in enumerate(wheel.inner) if wheel.place_above_index(j, turn) == p + 1]
                    else:
                        cands = [t for a, t in wheel.inner if wheel.place_above((a + turn) % 360) == p + 1]
                    if cands:
                        signs.append(rng.choice(cands))
                        break
            if not signs:
                continue
            made.append(tuple(signs))
            t = wheel.turn_for(signs[-1], turn, variant)
            if t is not None:
                turn = t
        lines.append((None, made))
    return lines


def main() -> None:
    pages = read_pages()
    def words_of(line):
        return ["".join(w) for w in line.words if "?" not in "".join(w)]

    f66r = [(None, words_of(l)) for l in pages["f66r"].lines if l.kind.startswith("P")]
    margins = "y o s sh y d o f 169 x air d sh y f f y o d s f e 172 x t o 195 l r t o x p d".split()
    hand1 = []
    for name, page in pages.items():
        if page.hand == "1":
            for l in page.lines:
                if l.kind.startswith("P"):
                    hand1.append((None, words_of(l)))
    rng = random.Random(1)
    print(f"cells: {CELLS}\n")
    for mode, wheel in (("po úhlech", Wheel()), ("po položkách", IndexWheel())):
      print(f"##### {mode}: pointer v of ring 4; inner single signs {sorted({t for _, t in wheel.inner})}")
      print(f"row places by sign: { {k: [i % 17 + 1 for i in v][:1] for k, v in wheel.places.items()} }\n")
      for label, lines in (("f66r, 32 řádků", f66r), ("ruka 1, odstavce", hand1)):
        print(f"== {label}: {sum(len(ws) for _, ws in lines)} words")
        for variant in ("1", "2", "3", "4", "nejbližší"):
            out, share = run_text(wheel, lines, variant)
            null = []
            for _ in range(200 if label.startswith("f66r") else 10):
                o, _ = run_text(wheel, lines, variant, scramble=random.Random(rng.random()))
                null.append(ioc(o))
            ctl = []
            for _ in range(10 if label.startswith("f66r") else 3):
                enc = control_text(wheel, lines, variant, rng)
                enc_words = [(None, [w for w in ws]) for _, ws in enc]
                o, _ = run_text(wheel, [(m, [signs for signs in ws]) for m, ws in enc_words], variant)
                ctl.append(ioc(o))
            null.sort()
            print(f"   copy {variant:<9} ioc {ioc(out):.4f}  readable {share:.0%}  null median {null[len(null)//2]:.4f}  null 95% {null[int(0.95*len(null))]:.4f}  control {min(ctl):.4f}..{max(ctl):.4f}")
        print()


if __name__ == "__main__":
    main()
