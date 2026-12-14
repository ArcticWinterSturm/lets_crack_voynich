"""Refit every coverage tie on discounted scores and transfer one speed per wheel."""

import random
import subprocess
import sys
from pathlib import Path

from flow_data import compact
from orientation import corpus
from rigid_report import tables
from swap import swap


def rules(work):
    data = tables([work / f"rotations{i}" for i in range(3)])
    for line in (work / "turns").read_text().splitlines():
        i, r, s = map(int, line.split())
        v = data[i]
        opt = max(x[1] for x in v.values())
        for (h, a), stats in v.items():
            if stats[1] == opt:
                yield i, h, a, r, s


def secondary():
    rng = random.Random(57141)
    for _, _, z in corpus():
        x = compact("".join(z))
        if x.count("q") != 1:
            continue
        options = [w for w in x.split("q") if len(w) >= 20]
        if options:
            w = rng.choice(options)
            j = rng.randrange(len(w) - 19)
            yield w[j : j + 20]


def evaluate(directory, spec, words, key):
    path = directory / f"tie-words{key}"
    path.write_text("".join("!" + w + "\n!" + swap(w) + "\n" for w in words))
    with (directory / f"tie-results{key}").open("w") as stream:
        subprocess.run(
            [directory / "gap", directory / "slots", path, directory / "tie-rules"], stdout=stream, check=True
        )
    stats = {}
    for line in (directory / f"tie-results{key}").read_text().splitlines():
        j, *x = map(int, line.split())
        assert len(x) == len(words) * 2
        a, b = x[::2], x[1::2]
        stats[j] = sum(a) - sum(b), sum(a), sum(b)
    assert len(stats) == len(spec)
    return stats


def main():
    directory = Path(sys.argv[1])
    spec = list(rules(directory))
    with (directory / "tie-rules").open("w") as stream:
        for j, (i, h, a, r, s) in enumerate(spec):
            print(j, h, a, r, s, file=stream)
    base = [w[1:] for w in (directory / "other-words").read_text().splitlines()]
    test = list(secondary())
    print("ties", len(spec), "zero q", len(base), "one q", len(test), flush=True)
    fit = evaluate(directory, spec, base, 0)
    check = evaluate(directory, spec, test, 1)
    picks = []
    for i in range(40):
        ids = [j for j, z in enumerate(spec) if z[0] == i]
        best = max(ids, key=lambda j: fit[j][0])
        picks.append(best)
        for j in ids:
            print("params", *spec[j], "fit", *fit[j], "check", *check[j], "picked", int(j == best))
    for label, table in [("fit", fit), ("check", check)]:
        drawn = table[picks[0]][0]
        other = sorted(table[j][0] for j in picks[1:])
        print(
            label,
            "drawn",
            drawn,
            "controls min median max",
            other[0],
            other[19],
            other[-1],
            "at least as high",
            sum(v >= drawn for v in other),
            "of",
            len(other),
        )


if __name__ == "__main__":
    main()
