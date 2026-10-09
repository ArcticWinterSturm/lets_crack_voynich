"""
Play 4, nothing measured against chance: the gallows of every line of f66r and f49v beside the sign that
stands before the line.

For every line the count of k, t, p, f and of the bench gallows ckh, cth, cph, cfh, the share of t among
k and t (bench gallows counted with their letter), and the words with a bench gallows. For f66r the two
signs that the page reads as standing alone are put where their foot stands on the scan (the o above the
first line of the fourth paragraph and the t on the baseline of line 24; pravitko_3.jpg, pravitko_4.jpg).

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
from pathlib import Path
from q_marker import read_lines

F49V = "f o r y e ɔ k s p o 2 y e ɔ 164 p o 2 y e ɔ d y e k y".split()
F66R = {18: "o+d", 24: "t+o"}
PLAIN = ("k", "t", "p", "f")
BENCH = ("ckh", "cth", "cph", "cfh")


def counted(words: tuple[str, ...]) -> tuple[dict[str, int], list[str]]:
    tally = {name: 0 for name in PLAIN + BENCH}
    odd = []
    for word in words:
        for glyph in listlib.glyphs(word):
            if glyph in tally:
                tally[glyph] += 1
                if glyph in BENCH:
                    odd.append(word)
    return tally, odd


def told(number: int, sign: str, words: tuple[str, ...]) -> str:
    tally, odd = counted(words)
    k, t = tally["k"] + tally["ckh"], tally["t"] + tally["cth"]
    share = f"{t}/{k + t}" if k + t else "-"
    plain = " ".join(f"{name}{tally[name]}" for name in PLAIN + BENCH if tally[name])
    return f"  {number:>2} {sign:<5} t among k,t {share:<5} {plain:<28} {' '.join(odd):<28} | {' '.join(words)}"


def main() -> None:
    print("f66r")
    for line in listlib.leaf():
        print(told(line.number, F66R.get(line.number, line.sign), line.words))
    print("\nf49v")
    text = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f49v" and line.locus_type.startswith("P")]
    for number, (sign, line) in enumerate(zip(F49V, text), 1):
        print(told(number, sign, tuple(line.words)))


if __name__ == "__main__":
    main()
