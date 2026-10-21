"""
Control of the cap: a plant WITH homophones (the commonest letters own two cells of the key, a quarter of the
cells so taken), searched by lamac_hruba with whatever --cap the arguments give. Question: does a cap 1 run find
a cap 2 cipher as well as a cap 2 run does? The plant is lamac_hruba's own (same seed, same shape, same nulls);
only its key changes: the cells ranked by use as in lamac_hruba.cell_key, the letters by frequency, the first
len(cells) // 4 letters take two consecutive cells each, the rest one, as long as cells last.

Output data/hruba_s3b_cap2_plant_run.txt: the same plant (k2 opposite prev proj_above + prev prev proj_below, msh, insert
F 0.8, latin, 18 pages, shard 1/75, turn per page) searched once with --cap 1 and once with --cap 2.

Run from data/ (on the pool through the queue's try, which runs it the same way):
PYTHONPATH=../scripts uv run --project .. python ../scripts/hruba_cap2_plant_try.py --plant "k2 opposite prev proj_above + prev prev proj_below" --shard 1 --shards 75 --programs wheel_programs_list.jsonl --lang latin --sh bench --bench-order open --moves 20000 --cap 1 --score s3 --null-text shuffled --sample 18 --plant-shape manuscript --plant-foreign 0.8 --plant-foreign-mode insert --tag shbench_open_s3b_cap1_nsh_s18_msh_ins80
"""

from __future__ import annotations

import sys
from collections import Counter

import lamac_hruba as h


def cap2_cell_key(wheel, prog, plain: list[str]) -> dict[str, tuple[int, ...]]:
    cells = h.item_cells(wheel, prog, "sign")
    items_of: dict[str, list[int]] = {}
    use: Counter[str] = Counter()
    for i, cell in enumerate(cells):
        writes = sum(1 for t in range(h.kolo.TURNS) if wheel.run(prog, i, t))
        if writes:
            items_of.setdefault(cell, []).append(i)
            use[cell] += writes
    ranked = sorted(items_of, key=lambda c: (-use[c], items_of[c][0]))
    letters = [c for c, _ in Counter(c for w in plain for c in w).most_common()]
    twice = len(ranked) // 4
    key: dict[str, tuple[int, ...]] = {}
    at = 0
    for n, letter in enumerate(letters):
        take = 2 if n < twice else 1
        if at + take > len(ranked):
            break
        key[letter] = tuple(i for c in ranked[at : at + take] for i in items_of[c])
        at += take
    doubled = [letter for n, letter in enumerate(letters[: len(key)]) if n < twice]
    print(f"cap 2 plant: {len(ranked)} cells, {len(key)} letters, two cells for {' '.join(doubled)}", flush=True)
    return key


h.cell_key = cap2_cell_key
sys.argv = ["lamac_hruba.py"] + sys.argv[1:]
h.main()
