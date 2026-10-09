"""
Opponent's trial of candidate K2 on a leaf the seeker did not have: f76r, where the transcript carries nine
signs in the left margin of the first paragraph (s d q s o l k r s), each put before the line it stands at.

For every line of the first paragraph: the sign before it, if any, and its gallows. Then the rule of K2 read
off: the line with the sign r, the lines with a hook (r or s; on the scan they are hooks alike), the line
with o, against the whole paragraph.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import oplib
from q_marker import read_lines

PAGE = "f76r"
SIGNED_LINES = 29


def main() -> None:
    lines, waiting = [], ""
    for line in read_lines(oplib.TRANSCRIPT):
        if line.page != PAGE:
            continue

        if line.locus_type.startswith("L"):
            waiting = line.words[0]
            continue

        if line.locus_type.startswith("P") and len(lines) < SIGNED_LINES:
            lines.append((waiting, tuple(line.words)))
            waiting = ""

    with_cth = with_ckh = k_all = t_all = 0
    for number, (sign, words) in enumerate(lines, 1):
        tally = oplib.gallows_of(words)
        k, t = oplib.k_and_t(words)
        with_cth += bool(tally["cth"])
        with_ckh += bool(tally["ckh"])
        k_all += k
        t_all += t
        said = " ".join(f"{name}{count}" for name, count in tally.items() if count)
        print(f"  {number:>2} {sign:<2} t {t}/{k + t:<2} {said:<22} | {' '.join(words)}")

    print(f"\nfirst paragraph of {PAGE}: {len(lines)} lines; cth in {with_cth} lines, ckh in {with_ckh} lines; t {t_all} of {k_all + t_all} gallows")
    for name, signs in (("r", {"r"}), ("hooks r and s", {"r", "s"}), ("o", {"o"}), ("k", {"k"})):
        chosen = [words for sign, words in lines if sign in signs]
        k = sum(oplib.k_and_t(words)[0] for words in chosen)
        t = sum(oplib.k_and_t(words)[1] for words in chosen)
        cth = sum(bool(oplib.gallows_of(words)["cth"]) for words in chosen)
        ckh = sum(bool(oplib.gallows_of(words)["ckh"]) for words in chosen)
        print(f"  sign {name:<14} {len(chosen)} lines: cth in {cth}, ckh in {ckh}, t {t} of {k + t} gallows")


if __name__ == "__main__":
    main()
