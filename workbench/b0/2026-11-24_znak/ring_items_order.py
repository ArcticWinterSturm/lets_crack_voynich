"""
Beside S9: do the items of rings 1, 3 and 4 themselves go up the row read from e, as the words of the book do? The
same measure as write_order.py (pairs of different row signs going up, best start) on the items, against random
orders of the 17 signs at their best start. No plant: a description of the wheel's own words.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/ring_items_order.py
"""

from __future__ import annotations

import sys
import random
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

import write_order as wo
from box import sources

DRAWS = 4000


def main() -> None:
    items = [i for k in (1, 3, 4) for i in sources.wheel.items(k)]
    print(items[0].source)
    words = [tuple(u[0][0] for u in i.units) for i in items]
    counts = wo.pair_counts(words, "e")
    own = wo.ascending(counts, np.arange(wo.SIZE)[None, :])[0]
    rng = random.Random(1)
    null = np.array([wo.ascending(counts, wo.position_of(np.array(rng.sample(range(wo.SIZE), wo.SIZE)))[None, :])[0].max() for _ in range(DRAWS)])
    print(f"items {len(items)}, pairs of different row signs inside items {int(counts.sum())}")
    print(f"row from e {own[wo.START_E]:.3f}, row best start {own.max():.3f} at {wo.common.ROW[int(own.argmax())]}; random orders at their best start {null.mean():.3f} sd {null.std():.3f}; as high {(null >= own.max()).sum()}/{DRAWS}")


if __name__ == "__main__":
    main()
