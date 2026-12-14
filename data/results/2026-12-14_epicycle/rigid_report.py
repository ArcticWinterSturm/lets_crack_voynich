"""Refit the whole uniform grid after independently rotating both inner rims."""

import sys
from collections import Counter, defaultdict
from pathlib import Path

from band_report import read


def tables(paths):
    rows = defaultdict(dict)
    for path in paths:
        for line in path.read_text().splitlines():
            i, h, a, *scores = map(int, line.split())
            assert (h, a) not in rows[i]
            rows[i][h, a] = scores
    return rows


def report(work):
    counts, _words, bands = read(work)
    data = tables([work / f"rotations{i}" for i in range(3)])
    assert len(data) == 40 and all(len(v) == 4624 for v in data.values())
    for key, s in data[0].items():
        m = bands[key][0][1]
        assert s[0] == bands[key][-1][1].bit_count()
        assert s[1] == m.bit_count() and s[2] == sum(n for i, n in enumerate(counts) if m >> i & 1)
    print("agreement with bandwidth search", len(data[0]))
    best = {}
    optima = []
    with (work / "winners").open("w") as stream:
        for i in range(40):
            # Break ties in coverage by total starting positions over types,
            # then by smaller h and a, without looking at rarer types.
            v = data[i]
            best[i] = max(v, key=lambda key: (v[key][1], v[key][3]))
            opt = max(s[1] for s in v.values())
            ties = [key for key, s in v.items() if s[1] == opt]
            if i == 0:
                optima = ties
                print("drawn", opt, "ties", ties, "picked", best[0])
            print(i, best[i][0], file=stream)
            if i == 0:
                for h in sorted({h for h, a in ties} - {best[i][0]}):
                    print(i, h, file=stream)

    def compare(label, values):
        other = sorted(values[1:])
        print(
            label,
            "drawn",
            values[0],
            "controls min median max",
            other[0],
            other[19],
            other[-1],
            "at least as high",
            sum(v >= values[0] for v in other),
            "of",
            len(other),
        )

    compare("max types", [v[best[i]][1] for i, v in sorted(data.items())])
    compare("max events", [max(s[2] for s in v.values()) for i, v in sorted(data.items())])
    if len(sys.argv) < 3:
        return
    test = tables([work / "transfer1", work / "transfer2"])
    assert len(test) == 40
    print("columns per stratum: free types, hit types, hit events, summed start positions")
    for key in optima:
        print("drawn", key, test[0][key])
    types = Counter()
    events = Counter()
    for line in (work / "strata0").read_text().splitlines():
        k, n, _x = line.split()
        types[int(k)] += 1
        events[int(k)] += int(n)
    for k in range(3):
        print("stratum", k, "types", types[k], "events", events[k])
        for j, name in enumerate(["free", "types", "events", "starts"]):
            compare(name, [test[i][best[i]][k * 4 + j] for i in range(40)])
    for i in range(40):
        key = best[i]
        assert test[i][key][:4] == data[i][key][:4]
        print("turn", i, "pick", key, *test[i][key])


if __name__ == "__main__":
    report(Path(sys.argv[1]))
