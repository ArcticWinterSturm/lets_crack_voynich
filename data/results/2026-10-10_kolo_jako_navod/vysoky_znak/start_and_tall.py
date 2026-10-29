"""
The start of the word and its tall sign against the end of the word before.

1  Words that start ok, ot, qok, qot, k, t, yk, yt, chk, cht, lk, lt, olk, olt (and the same with the sign
   in a bench: ckh, cth): how many, and after which end of the word before (share of the pairs).
2  After every end: the share of t among the next words that START with k or t (bare tall sign), among
   those that start o + tall, qo + tall.

Lines of paragraphs that are not first lines; pairs inside a line, the first word of the line is never the
second word of a pair but may be the first; forms written and bucket; hands 1, 23.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import metrics
from collections import Counter

HEADS = ("ok", "ot", "qok", "qot", "k", "t", "yk", "yt", "chk", "cht", "lk", "lt", "olk", "olt", "ckh", "cth", "chckh", "chcth")
ENDS = ("y", "n", "r", "l", "o", "s", "d", "m")

Word = tuple[str, ...]


def main() -> None:
    for stack in ("written", "bucket"):
        for hands in ("1", "23"):
            pairs = []
            for paragraph in corpus.in_layers(corpus.paragraph_tokens(hands=hands), metrics.LAYERS[stack]):
                for line in paragraph[1:]:
                    pairs += [(one, other) for one, other in zip(line, line[1:]) if len(one) > 1 and len(other) > 1]
            print(f"\n########## {stack}, hands {hands}: {len(pairs)} pairs")
            ends = Counter(one[-1] for one, _ in pairs)
            print("  head     words  " + "".join(f"  after -{end:<3}" for end in ENDS))
            print("  any    " + f"{len(pairs):7}  " + "".join(f"{ends[end] / len(pairs):10.3f}" for end in ENDS))
            for head in HEADS:
                glyphs = corpus.glyphs_of(head, False)
                found = Counter(one[-1] for one, other in pairs if other[: len(glyphs)] == glyphs)
                total = sum(found.values())
                if total:
                    print(f"  {head:<6} {total:7}  " + "".join(f"{found[end] / total:10.3f}" for end in ENDS))

            print("  share of t among next words that start with the tall sign / with o and it / with qo and it, by the end before:")
            for end in ENDS:
                shares = []
                for before in ((), ("o",), ("q", "o")):
                    k = sum(1 for one, other in pairs if one[-1] == end and other[: len(before) + 1] == before + ("k",))
                    t = sum(1 for one, other in pairs if one[-1] == end and other[: len(before) + 1] == before + ("t",))
                    shares.append(f"{t}/{k + t} = {t / (k + t):.2f}" if k + t else "0/0")
                print(f"    -{end:<3} " + "   ".join(f"{name}: {share}" for name, share in zip(("bare", "o+", "qo+"), shares)))


if __name__ == "__main__":
    main()
