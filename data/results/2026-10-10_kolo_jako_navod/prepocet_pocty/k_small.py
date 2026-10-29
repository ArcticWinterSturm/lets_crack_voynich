"""
Second count, three small numbers for the ledgers.

  after none   after a word with no curve a word with three and more, by hand, against a deal that keeps the
               seam and the place in the line (a word changes place only with a word of the same page with the
               same first and last glyph at the same place of its line)
  leaf         words of the lines of f66r with four curves and more
  hand 4       joined against loose after k and t in the loci of hand 4 that are not paragraphs

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import random
import label_pages
import wheel_common as common
from collections import Counter
from collections import defaultdict

DEALS = 100
FAR = 6


def main() -> None:
    pages = label_pages.read()
    rng = random.Random(0)

    print("## after none: pairs (word with no curve, word with three and more)")
    for hand in ("1", "2", "3", "5"):
        text = {page.name: [list(line.words) for line in page.lines if line.kind.startswith("P") and line.words] for page in pages.values() if page.hand == hand}
        found, ratio = after_none(text)
        dealt = [after_none(deal(text, rng)) for _ in range(DEALS)]
        print(f"  hand {hand}: {found} pairs, {ratio:.2f} times the share after any word; seam and place kept: mean {sum(d[0] for d in dealt) / DEALS:.1f} pairs ({sum(d[1] for d in dealt) / DEALS:.2f} times), as many or more in {sum(d[0] >= found for d in dealt)} of {DEALS} deals")
    print()

    leaf = [word for line in pages["f66r"].lines if line.kind.startswith("P") for word in line.words]
    spread = Counter(min(common.curves(word, 2, 2), 6) for word in leaf)
    print(f"## leaf f66r: words by count of curves {dict(sorted(spread.items()))}; four and more: {sum(n for count, n in spread.items() if count >= 4)} of {len(leaf)}")
    print()

    counts = Counter()
    for page in pages.values():
        if page.hand != "4":
            continue

        for line in page.lines:
            if line.kind.startswith("P"):
                continue

            for word in line.words:
                joined = "".join(word)
                for tall in "kt":
                    counts[tall, "ee"] += len(re.findall(tall + r"ee(?!e)", joined))
                    counts[tall, "bench"] += len(re.findall(tall + r"(?:ch|sh)", joined))
    print(f"## hand 4 outside paragraphs: after t joined {counts['t', 'bench']} of {counts['t', 'bench'] + counts['t', 'ee']}; after k joined {counts['k', 'bench']} of {counts['k', 'bench'] + counts['k', 'ee']}")


def after_none(text: dict[str, list[list[tuple[str, ...]]]]) -> tuple[int, float]:
    pairs = [(common.curves(a, 2, 2), common.curves(b, 2, 2)) for lines in text.values() for line in lines for a, b in zip(line, line[1:])]
    found = sum(a == 0 and b >= 3 for a, b in pairs)
    after_zero = sum(a == 0 for a, _ in pairs)
    return found, (found / after_zero) / (sum(b >= 3 for _, b in pairs) / len(pairs))


def deal(text: dict[str, list[list[tuple[str, ...]]]], rng: random.Random) -> dict[str, list[list[tuple[str, ...]]]]:
    out = {}
    for name, lines in text.items():
        pools = defaultdict(list)
        for line in lines:
            for place, word in enumerate(line):
                pools[key(word, place, len(line))].append(word)
        for pool in pools.values():
            rng.shuffle(pool)
        out[name] = [[pools[key(word, place, len(line))].pop() for place, word in enumerate(line)] for line in lines]
    return out


def key(word: tuple[str, ...], place: int, length: int) -> tuple[str, str, str]:
    return word[0], word[-1], "last" if place == length - 1 and length > 1 else str(min(place, FAR))


if __name__ == "__main__":
    main()
