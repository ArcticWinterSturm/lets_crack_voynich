"""Find indefinite strategies and shortest counterexamples for the two-arrow writer."""

import argparse
from collections import Counter
from pathlib import Path
from switch import ACTIVE, HOME, LETTERS, N, row, safe, save

STATES = {(h, s) for h in range(N) for s in ACTIVE}


def solve(choice, decode):
    live = set(STATES)
    lost = {}
    while True:
        bad = {}
        for h, s in sorted(live):
            opts = row(h, s)
            if len(opts) < 17:
                bad[h, s] = next(c for k, c in enumerate(LETTERS) if k not in opts)
                continue
            if decode and len({w for p, j, w in opts.values()}) < 17:
                bad[h, s] = "?"
                continue
            for k, (p, j, w) in opts.items():
                if (h, j) not in live and (not choice or (p, s) not in live):
                    bad[h, s] = LETTERS[k] + lost[h, j]
                    break
        if not bad:
            return live, lost
        lost.update(bad)
        live.difference_update(bad)


def main(root):
    single, lost = solve(False, False)
    flex, _ = solve(True, False)
    instant, _ = solve(True, True)
    assert instant <= flex and single <= flex
    assert single == {(h, s) for h in range(N) for s in safe(h, False)}
    table = []
    for s in sorted(ACTIVE):
        for k, (p, j, w) in row(HOME, s).items():
            if p == HOME:
                continue
            block = lost[p, s]
            t = s
            for c in block[:-1]:
                t = row(p, t)[LETTERS.index(c)][1]
            assert LETTERS.index(block[-1]) not in row(p, t)
            table.append(
                dict(
                    outer=s + 1,
                    letter=LETTERS[k],
                    inner_after=p + 1,
                    word=w,
                    blocked_by=block,
                    failed_at=t + 1,
                    depth=len(block),
                    flexible=int((p, s) in flex),
                    immediate_inverse=int((p, s) in instant),
                )
            )
    assert len(table) == 800
    save(root / "recovery.tsv", table)
    print("shortest failing inputs", sorted(Counter(t["depth"] for t in table).items()))
    print(
        "flexible", sum(t["flexible"] for t in table), "immediate inverse", sum(t["immediate_inverse"] for t in table)
    )
    choices = []
    for h, s in sorted(instant):
        for k, (p, j, w) in row(h, s).items():
            assert (h, j) in instant or (p, s) in instant
            choices.append(
                dict(
                    inner=h + 1,
                    outer=s + 1,
                    letter=LETTERS[k],
                    word=w,
                    normal=int((h, j) in instant),
                    other=int((p, s) in instant),
                )
            )
    save(root / "strategy.tsv", choices)
    print("safe states", len(single), len(flex), len(instant), "forced changes", sum(1 - t["normal"] for t in choices))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
