"""
POST HOC, after order_walk.py was read (the gate said no): where the short steps of f66r come from, and where on ring
1 the starts of the words stand. No registration, no planted text, no verdict: a look at the break for the next
hypothesis.

Shown     1  the pairs of f66r with a step of 1 or 2 (main variant of order_walk.py), by the two words written
          2  per page the items of ring 1 by the number of words that may start from them
          3  the window of WINDOW neighbouring items of ring 1 that the most words (with an item) touch, and the same
             on the null wheels N1 and N2 of order_common.py (the sets stay, only the places go)
Text      as order_walk.py.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_poradi/order_break.py > results/2026-11-25_ring1_word_order/break_run.txt
"""

from __future__ import annotations

import itertools
import collections

import numpy as np

import order_walk as walk
import order_common as order
from box import sources
from box.sources import f66r

WINDOW = 5
DRAWS = 500
TOP = 6


def main() -> None:
    paper = f66r.lines("paper")
    others = {name: sources.page(name) for name in walk.OTHER_PAGES}
    print(sources.banner(paper[0][0], *others.values(), list(sources.wheel.glyphs(walk.RING))))
    print("POST HOC (after the look at walk_run.txt): no registration, no planted text, no verdict")

    texts = [order.manuscript_text("f66r", paper)]
    for name, text in others.items():
        texts.append(
            order.manuscript_text(name, [[word for word in line if word.kind == "P"] for line in text.lines()])
        )

    show_near_pairs(texts[0])
    nulls = {
        "N1": order.dealt_places(walk.RING, DRAWS, 1125),
        "N2": order.shuffled_places(walk.RING, DRAWS, 1125),
    }
    for text in texts:
        show_places(text, nulls)


def show_near_pairs(text: order.Text) -> None:
    items = order.items_of(walk.RING)
    drawn = order.drawn_places(walk.RING)
    found: collections.Counter = collections.Counter()
    for written, line in zip(text.written, text.lines):
        known = [(name, order.item_set(word, items, walk.MAIN[0])) for name, word in zip(written, line)]
        known = [(name, held) for name, held in known if held]
        for (_, a), (_, b) in itertools.pairwise(known):
            step = int(order.steps_of(((a, b),), drawn)[0, 0])
            if 1 <= abs(step) <= order.NEAR:
                found[f"{named(a, items)} -> {named(b, items)}  step {step:+d}"] += 1
    print(f"\n1  {text.name}: the {sum(found.values())} pairs with a step of 1 or 2, by the items of the two sets")
    for pair, count in found.most_common():
        print(f"  {count:3d}  {pair}")


def show_places(text: order.Text, nulls: dict[str, np.ndarray]) -> None:
    items = order.items_of(walk.RING)
    sets = [held for line in text.lines for word in line if (held := order.item_set(word, items, walk.MAIN[0]))]
    words = sum(len(line) for line in text.lines)
    counts = collections.Counter(place for held in sets for place in held)
    print(
        f"\n2  {text.name}: {len(sets)} of {words} words have an item; the items by the words that may start from them"
    )
    print("   " + ", ".join(f"{place}:{''.join(items[place])} {count}" for place, count in counts.most_common(TOP)))
    if not sets:
        return

    best, start = touched(sets, order.drawn_places(walk.RING))
    row = f"3  the {WINDOW} neighbouring items touched by the most words: places {int(start[0])} to {int(start[0]) + WINDOW - 1}"
    row += f" ({' '.join(''.join(items[(int(start[0]) + k) % len(items)]) for k in range(WINDOW))}), {int(best[0])} of {len(sets)} words"
    print(row)
    for name, places in nulls.items():
        null = touched(sets, places)[0]
        tail = (1 + int((null >= best[0]).sum())) / (1 + len(null))
        print(f"     on {name}: {null.mean():.1f} +- {null.std(ddof=1):.1f} words, p {tail:.3f}")


def touched(sets: list[tuple[int, ...]], places: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Per wheel the most words whose set touches one window of WINDOW neighbouring places, and where it starts."""
    size = places.shape[1]
    hits = np.zeros((places.shape[0], size), dtype=np.int64)
    for held in sets:
        inside = np.zeros((places.shape[0], size), dtype=bool)
        for back in range(WINDOW):
            for place in held:
                inside[np.arange(places.shape[0]), (places[:, place] - back) % size] = True
        hits += inside
    return hits.max(axis=1), hits.argmax(axis=1)


def named(held: tuple[int, ...], items: tuple) -> str:
    return "{" + " ".join(f"{place}:{''.join(items[place])}" for place in held) + "}"


if __name__ == "__main__":
    main()
