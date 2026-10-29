"""
Is a glyph added or swapped at the end of a line, or do other words stand there? (RemoteFox, 5 Oct 2026)

At the end of a line there are three to four times as many words ending in y after l or r, and in m, as
elsewhere (FAKTA A28). The reading "y is added (oly for ol), m is written for r or l (okam for okar)" was not
shown: a word with such an end can be turned into a common word just as often anywhere in the line (review
docs/pozorovani/recenze_2026-10-05_a.md, finding 2.1). The test that was missing: if the glyph is added or
swapped, the plain word must be missing at the end of the line by as much as the changed one is extra there.

families  A family is a stem with its forms: for y the words X (ending in l or r) and Xy; for m the words Xr,
          Xl and Xm. Only families whose plain forms stand inside lines at least FLOOR times.
share     Of the words of the families at one place of the line, how many are the changed form.
weight    How many words of the families (plain and changed together) stand at the place, per 1000 words.
          If the glyph is added or swapped, the share rises at the end of the line and the weight stays.
          If other words stand there, the weight rises and the plain forms do not go missing.

The third row takes both changes together: a plain word in l or r may have gone to either form.

Places: last word, the word before it, inside the line. Lines of at least LEAST words that do not open a
paragraph; the cleaned corpus, by hand. In brackets the distance from the same words shuffled inside the line.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_end_shift.py > line_end_shift_run.txt
"""

from __future__ import annotations

import random
import corpus
import statistics
from collections import Counter

LAYERS = ("noise", "letters", "merged")
HANDS = ("123", "1", "2", "3")
LEAST = 6
FLOOR = 5
SHUFFLES = 100
PLACES = ("last", "before the last", "inside")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(5)
    for hands in HANDS:
        lines = text_lines(hands)
        inside = Counter(w for line in lines for w in line[:-1])
        kinds = {
            "y after l or r": {w + ("y",): (w,) for w, n in inside.items() if n >= FLOOR and w[-1] in ("l", "r")},
            "m for r or l": {stem + ("m",): (stem + ("r",), stem + ("l",)) for stem in {w[:-1] for w, n in inside.items() if n >= FLOOR and w[-1] in ("r", "l") and len(w) > 1}},
        }
        kinds["both"] = {**kinds["y after l or r"], **kinds["m for r or l"]}
        print(f"\nhands {hands}: {len(lines)} lines, {sum(map(len, lines))} words")
        for label, changed in kinds.items():
            plain = {w for forms in changed.values() for w in forms}
            real = counted(lines, changed, plain)
            mixed = [counted([rng.sample(line, len(line)) for line in lines], changed, plain) for _ in range(SHUFFLES)]
            print(f"  {label}: {len(changed)} families")
            for name in ("share of the changed form", "changed per 1000 words", "plain per 1000 words", "family per 1000 words"):
                print(f"    {name:<28}" + "".join(f"{place}: {real[name][place]:>7.3f} ({distance(real[name][place], [m[name][place] for m in mixed]):>+5.1f})   " for place in PLACES))


def text_lines(hands: str) -> list[list[Word]]:
    found: dict[tuple[str, str], list[Word]] = {}
    opening = set()
    for token in corpus.tokens():
        if token.kind != "P" or token.hand not in hands:
            continue

        if token.opens:
            opening.add((token.page, token.locus))
        found.setdefault((token.page, token.locus), []).extend(corpus.words_of(token, LAYERS))
    return [line for key, line in found.items() if key not in opening and len(line) >= LEAST]


def counted(lines: list[list[Word]], changed: dict[Word, tuple[Word, ...]], plain: set[Word]) -> dict[str, dict[str, float]]:
    words = {place: 0 for place in PLACES}
    extra = {place: 0 for place in PLACES}
    base = {place: 0 for place in PLACES}
    for line in lines:
        for k, word in enumerate(line):
            place = "last" if k == len(line) - 1 else "before the last" if k == len(line) - 2 else "inside"
            words[place] += 1
            extra[place] += word in changed
            base[place] += word in plain
    return {
        "share of the changed form": {p: extra[p] / max(extra[p] + base[p], 1) for p in PLACES},
        "changed per 1000 words": {p: 1000 * extra[p] / words[p] for p in PLACES},
        "plain per 1000 words": {p: 1000 * base[p] / words[p] for p in PLACES},
        "family per 1000 words": {p: 1000 * (extra[p] + base[p]) / words[p] for p in PLACES},
    }


def distance(value: float, mixed: list[float]) -> float:
    return (value - statistics.fmean(mixed)) / (statistics.pstdev(mixed) or 1e-9)


if __name__ == "__main__":
    main()
