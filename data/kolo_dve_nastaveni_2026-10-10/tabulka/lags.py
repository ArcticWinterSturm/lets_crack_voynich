"""
Is the bucket size of a ring a special distance? For every distance L counts the items that stand, glyph after glyph,
inside the item L places further on (around the ring, the start bar not counted), and the same with likeness.
"""

from __future__ import annotations

import random
import tab_common as tc

DRAWS = 3000
RNG = random.Random(4)


def held_at(items: list[dict], lag: int, wrap: bool) -> int:
    count = len(items)
    total = 0
    for at, item in enumerate(items):
        other = at + lag
        if other >= count:
            if not wrap:
                continue
            other -= count
        total += tc.held(item["text"], items[other]["text"])
    return total


def main() -> None:
    for name in tc.RING_NAMES:
        items = tc.ring(name)
        count = len(items)
        size = tc.CELLS[name]
        print(f"{name}: {count} items, bucket of {size}")
        for wrap in (False, True):
            lags = list(range(1, count if wrap else count - 3))
            real = {lag: held_at(items, lag, wrap) for lag in lags}
            null = {lag: [] for lag in lags}
            null_best = []
            for _ in range(DRAWS):
                moved = tc.dealt(name, RNG)
                values = {lag: held_at(moved, lag, wrap) for lag in lags}
                for lag, value in values.items():
                    null[lag].append(value)
                null_best.append(max(values.values()))
            top = max(real.values())
            print(f"  {'around the ring' if wrap else 'not past the start bar'}: " + " ".join(f"{lag}:{value}" for lag, value in real.items()))
            print(f"    at the bucket distance {size}: {real[size]} (dealt mean {sum(null[size]) / DRAWS:.2f}, share {tc.share(null[size], real[size]):.4f}); the best distance of a dealt ring reaches {real[size]} in {tc.share(null_best, real[size]):.4f}; best real distance {max(real, key=real.get)} with {top} (best-of-distances share {tc.share(null_best, top):.4f})")
        print()
    items = tc.ring("ring4")
    print("ring4, item and the item nine further on:")
    for at, item in enumerate(items):
        other = items[(at + 9) % len(items)]
        print(f"  {at:2} {item['text']:8} {item['middle']:6.1f}  ->  {(at + 9) % len(items):2} {other['text']:8} {other['middle']:6.1f}  turn {(other['middle'] - item['middle']) % 360:6.1f}  {'HELD' if tc.held(item['text'], other['text']) else ''}")


if __name__ == "__main__":
    main()
