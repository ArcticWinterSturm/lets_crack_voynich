from near_lib import *
import math

rng = Random(87)


def features(p):
    rows = raw(p)
    words = Counter(w for row in rows for w in row)
    spans = set(x for x, *_ in postings(ps[p]))
    return [set(words), spans, {s for s in spans if "qok" not in "".join(s)}, {s for s in spans if "qok" in "".join(s)}]


def sim(a, b):
    if not a or not b:
        return 0
    return len(a & b) / math.sqrt(len(a) * len(b))


for g, names in groups.items():
    if g not in [("2", "B", 1), ("3", "B", 3)]:
        continue
    nums = sorted(int(n[1:]) for n in names if n != "f83")
    pages = ["f" + str(n) + side for n in nums for side in "rv"]
    data = list(map(features, pages))
    print(g, nums)
    for k in range(4):
        x = np.array([[sim(a[k], b[k]) for b in data[1::2]] for a in data[::2]])
        flips = []
        for i, num in enumerate(nums[:-1]):
            if num + 1 != nums[i + 1]:
                continue
            val = x[i, i] + x[i + 1, i + 1] - x[i, i + 1] - x[i + 1, i]
            flips.append("+" if val > 0 else "-" if val < 0 else "=")
        print(
            k,
            "matches",
            sum(len(a[k] & b[k]) for a, b in zip(data[::2], data[1::2])),
            "swaps",
            "".join(flips),
            "best",
            sum(x[i, i] > max(np.delete(x[i], i)) for i in range(len(x))),
        )
