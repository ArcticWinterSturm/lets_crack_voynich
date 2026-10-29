"""
Is the drawn position the turn of the inner disc at which words of the same kind (with e only, with a only) of
ring 1 and ring 3 stand on one ray most? Arc of 'e over e' plus 'a over a' for every half degree of turn; the
rank of the drawn position; the same rank with the words of each ring dealt anew over its word places.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/in_phase.py
"""

from __future__ import annotations

import random

from turn import arcs, kind_of, shared
from wheel import pack

DEALS = 400


def same(outer, outer_kinds, inner, inner_kinds, turn: float) -> float:
    return sum(shared(arcs(outer, outer_kinds, kind), arcs(inner, inner_kinds, kind), turn) for kind in ("e", "a"))


def main() -> None:
    rng = random.Random(1757)
    wheel = pack()
    outer = [item for item in wheel["ring1"] if item["kind"] == "word"]
    inner = [item for item in wheel["ring3"] if item["kind"] == "word"]
    outer_kinds, inner_kinds = [kind_of(item["text"]) for item in outer], [kind_of(item["text"]) for item in inner]
    turns = [step * 0.5 for step in range(720)]
    found = [same(outer, outer_kinds, inner, inner_kinds, turn) for turn in turns]
    drawn = found[0]
    better = sum(value > drawn for value in found)
    top = sorted(zip(found, turns), reverse=True)[:5]
    print(f"same kind over same kind, drawn position: {drawn:.1f} degrees of arc; mean over all turns {sum(found) / len(found):.1f}; turns with more: {better} of {len(turns)}")
    print("best turns: " + ", ".join(f"{turn:.1f} ({value:.1f})" for value, turn in top))
    as_good = 0
    for _ in range(DEALS):
        a, b = outer_kinds[:], inner_kinds[:]
        rng.shuffle(a)
        rng.shuffle(b)
        as_good += same(outer, a, inner, b, 0.0) >= drawn
    print(f"words of each ring dealt anew, drawn position as good in {as_good} of {DEALS}")
    print("pairs as drawn (word of ring 1 over word of ring 3, overlap of at least 2 degrees):")
    for item, kind in zip(outer, outer_kinds):
        for other, other_kind in zip(inner, inner_kinds):
            lap = shared([(item["start"], (item["end"] - item["start"]) % 360)], [(other["start"], (other["end"] - other["start"]) % 360)], 0.0)
            if lap >= 2.0:
                print(f"  {item['middle']:6.1f}  {item['text']:10s} ({kind:7s}) over {other['text']:10s} ({other_kind:7s})  {lap:4.1f}")


if __name__ == "__main__":
    main()
