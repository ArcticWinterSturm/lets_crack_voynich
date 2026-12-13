from spaces import ROOT
from collections import defaultdict, Counter
import pickle

records = pickle.load(open(ROOT / "lines.pkl", "rb"))


def find(seq, strict=True):
    result = defaultdict(lambda: defaultdict(list))
    for page, hand, loc, line in seq:
        for i in range(len(line) - 1):
            x, left, xx = line[i]
            y, mid, yy = line[i + 1]
            if strict and (left == "," or mid == "," or i + 2 < len(line) and line[i + 2][1] == ","):
                continue
            if i + 2 < len(line) and len(y) <= 3 and (not strict or i + 3 == len(line) or line[i + 3][1] != ","):
                z, _, zz = line[i + 2]
                result[x, y, z]["M"].append((loc, xx + " " + yy + " " + zz))
            for k in range(1, 4):
                if len(x) > k:
                    result[x[:-k], x[-k:], y]["L"].append((loc, xx + " " + yy))
                if len(y) > k:
                    result[x, y[:k], y[k:]]["R"].append((loc, xx + " " + yy))
    return result


for mode in [True, False]:
    data = find(records, mode)
    for count in ["LMR", "LR", "LM", "MR"]:
        selected = [(k, v) for k, v in data.items() if set(count) <= set(v)]
        print(mode, count, len(selected), Counter("".join(k[1]) for k, v in selected).most_common(10))
        if mode and count in ("LMR", "LR"):
            for k, v in sorted(selected, key=lambda p: -sum(len(s) for s in p[0]))[:7]:
                print("|".join(map("".join, k)), {name: items[0] for name, items in v.items()})
    print("ol")
    for k, v in data.items():
        if k[1] == ("o", "l") and "L" in v and "R" in v:
            print({name: items[0] for name, items in v.items()})
