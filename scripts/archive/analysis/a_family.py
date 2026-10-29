"""
Is `a` with its strokes and its closing sign one sign? (RemoteFox, 9 Oct 2026: "aiin and ain are most likely
signs of their own, and so are air and aiir"; on ring 4 of the wheel of f57v `ar` and `aiin` stand among the
single signs.)

Counted   For every `a` of the text, what stands after it in its word: how many strokes `i` (none to three and
          more) and which sign closes them. The table of the four closing signs CLOSING by the number of
          strokes, the share of all `a` it holds, and what the rest is. For every cell of the table how often
          it ends its word and how often it is a word alone.
Letters   If the cells are signs, their parts are strokes and not letters. So: the share of the runs of `i`
          that stand after `a`, the share of `n` that closes a run of `i`, and for each closing sign the share
          that stands in the table, against what else it stands after.
Compared  The same question of `o`: the signs after `a` and after `o`, the share the four commonest hold and
          how often each ends its word. An `a` that is the head of a few signs should be more bound than `o`.
Forms     All six forms of the text (metrics.STACKS), every kind of locus; the form as written again by hand.
          Nothing is merged: `ii` and `i` stay apart, that is the point.

A count, no null and no planted control: it says how much of the text the table holds, not whether a scribe
thought of its cells as signs.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/a_family.py > a_family_run.txt
"""

from __future__ import annotations

import corpus
import metrics
from collections import Counter
from dataclasses import dataclass

CLOSING = ("n", "r", "l", "m")
STROKES = (0, 1, 2, 3)
HANDS = ("1", "2", "3", "4", "5")
SHOWN = 8


def main() -> None:
    tokens = corpus.tokens()
    for stack, layers in metrics.STACKS.items():
        words = [word for token in tokens for word in corpus.words_of(token, layers)]
        print(f"## {stack}: {len(words)} words\n")
        report(words, stack == "written")

    print("## written, by hand\n")
    print("| ruka | `a` | v tabulce | `ain` | `aiin` | `ar` | `al` | `am` | `air` | `aiir` |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for hand in HANDS:
        found = tails_of([word for token in tokens if token.hand == hand for word in corpus.words_of(token, metrics.STACKS["written"])], "a")
        cells = Counter((tail.strokes, tail.closing) for tail in found)
        held = sum(count for (strokes, closing), count in cells.items() if closing in CLOSING and strokes in STROKES)
        print(f"| {hand} | {len(found)} | {held / len(found):.1%} | " + " | ".join(str(cells[cell]) for cell in ((1, "n"), (2, "n"), (0, "r"), (0, "l"), (0, "m"), (1, "r"), (2, "r"))) + " |")


def report(words: list[tuple[str, ...]], whole: bool) -> None:
    found = tails_of(words, "a")
    cells = Counter((tail.strokes, tail.closing) for tail in found)
    held = sum(count for (strokes, closing), count in cells.items() if closing in CLOSING and strokes in STROKES)
    print(f"`a`: {len(found)}; in the table: {held} ({held / len(found):.1%})\n")
    print("| konec | bez `i` | `i` | `ii` | `iii` |")
    print("|---|---|---|---|---|")
    for closing in CLOSING:
        print(f"| `{closing}` | " + " | ".join(f"`a{'i' * strokes}{closing}` {cells[(strokes, closing)]}" for strokes in STROKES) + " |")

    rest = Counter(shape(tail) for tail in found if tail.closing not in CLOSING or tail.strokes not in STROKES)
    print(f"\noutside the table: {sum(rest.values())}: " + ", ".join(f"{name} {count}" for name, count in rest.most_common(SHOWN)))
    if not whole:
        print()
        return

    print("\n| znak | celkem | končí slovo | slovo samo |")
    print("|---|---|---|---|")
    for (strokes, closing), count in cells.most_common():
        if closing in CLOSING and strokes in STROKES:
            ending = sum(tail.strokes == strokes and tail.closing == closing and tail.ends for tail in found)
            alone = sum(tail.strokes == strokes and tail.closing == closing and tail.ends and tail.opens for tail in found)
            print(f"| `a{'i' * strokes}{closing}` | {count} | {ending} | {alone} |")

    runs = [(word, at) for word in words for at, sign in enumerate(word) if sign[0] == "i"]
    after_a = sum(at > 0 and word[at - 1] == "a" for word, at in runs)
    print(f"\nruns of `i`: {len(runs)}; after `a`: {after_a} ({after_a / len(runs):.1%})")
    for closing in CLOSING:
        places = [(word, at) for word in words for at, sign in enumerate(word) if sign == closing]
        inside = sum(count for (strokes, sign), count in cells.items() if sign == closing and strokes in STROKES)
        before = Counter(word[at - 1] if at else "start" for word, at in places)
        print(f"`{closing}`: {len(places)}; in the table: {inside} ({inside / len(places):.1%}); stands after: " + ", ".join(f"{name} {count}" for name, count in before.most_common(6)))

    for head in ("a", "o"):
        after = Counter(shape(tail) for tail in tails_of(words, head))
        total = sum(after.values())
        print(f"\n`{head}`: {total}; after it: " + ", ".join(f"{name} {count}" for name, count in after.most_common(SHOWN)) + f"; the four commonest hold {sum(count for _, count in after.most_common(4)) / total:.1%}; ends its word {after['end']} times ({after['end'] / total:.1%})")

    print()


def tails_of(words: list[tuple[str, ...]], head: str) -> list[Tail]:
    """
    What stands after every `head` of the words: the strokes `i` right after it and the sign that closes them
    (`end` when the word ends there).
    """
    found = []
    for word in words:
        for at, sign in enumerate(word):
            if sign != head:
                continue

            strokes = len(word[at + 1]) if at + 1 < len(word) and word[at + 1][0] == "i" else 0
            last = at + 1 + (strokes > 0)
            found.append(Tail(strokes, word[last] if last < len(word) else "end", last == len(word) - 1, at == 0))

    return found


def shape(tail: Tail) -> str:
    return "i" * tail.strokes + tail.closing


@dataclass
class Tail:
    strokes: int
    closing: str
    ends: bool
    opens: bool


if __name__ == "__main__":
    main()
