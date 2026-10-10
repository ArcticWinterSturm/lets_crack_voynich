"""
The tall sign and the bench in the text of each hand: side by side (tall then bench, bench then tall) against
the tall sign set in the bench; and the words with a lone c right before a tall sign.

Form written, all lines of paragraphs; hands 1, 2, 3, 4, 5. And the same for the items of the wheel of f57v.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import metrics
from collections import Counter

TALL = ("k", "t", "p", "f")
BENCH = ("ch", "sh")
WHEEL = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor tedar dal daiin aiin otal daro aiin ar dar teodar otodal sheky oteeody".split()


def main() -> None:
    for hand in ("1", "2", "3", "4", "5"):
        words = [word for token in corpus.tokens() if token.kind == "P" and token.hand == hand for word in corpus.words_of(token, metrics.LAYERS["written"])]
        report(f"hand {hand}", words)
    report("wheel, rings 1, 3, 4", [tuple(corpus.glyphs_of(word, False)) for word in WHEEL])


def report(name: str, words: list[tuple[str, ...]]) -> None:
    found = Counter()
    lone = Counter()
    for word in words:
        for place, glyph in enumerate(word):
            if glyph in ("ckh", "cth", "cph", "cfh"):
                found["in bench", glyph[1]] += 1
            if glyph in TALL and place + 1 < len(word) and word[place + 1] in BENCH:
                found["tall then bench", glyph] += 1
            if glyph in TALL and place and word[place - 1] in BENCH:
                found["bench then tall", glyph] += 1
            if glyph in TALL and place and word[place - 1] == "c":
                lone["".join(word)] += 1
    with_tall = sum(1 for word in words if any(glyph in TALL or glyph in ("ckh", "cth", "cph", "cfh") for glyph in word))
    print(f"\n{name}: {len(words)} words, {with_tall} with a tall sign")
    for kind in ("in bench", "tall then bench", "bench then tall"):
        print(f"  {kind:<16} " + "  ".join(f"{sign} {found[kind, sign]}" for sign in TALL) + f"   all {sum(found[kind, sign] for sign in TALL)}")
    if lone:
        print("  lone c before a tall sign: " + ", ".join(f"{word} {times}" for word, times in lone.most_common(14)))


if __name__ == "__main__":
    main()
