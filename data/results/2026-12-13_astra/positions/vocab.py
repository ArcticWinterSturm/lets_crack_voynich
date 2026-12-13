from near_lib import *
from box.battery import edit_digits as ed
from itertools import permutations


def words(p):
    seq = [w for row in raw(p) for w in row]
    fs = [
        set(seq),
        set(ed.stem(w) for w in seq),
        set(str(ed.edit(w)) for w in seq),
        set(w for w in seq if "qok" not in "".join(w)),
        set(w for w in seq if "qok" in "".join(w)),
        set(w for w in seq if len(w) <= 3),
        set(w for w in seq if len(w) >= 4),
    ]
    return fs


def sim(a, b):
    if not a or not b:
        return 0
    return len(a & b) / np.sqrt(len(a) * len(b))


rng = np.random.default_rng(854)
for group, names in groups.items():
    if len(names) < 7:
        continue
    nums = sorted(int(n[1:]) for n in names if n != "f83")
    pages = ["f" + str(n) + side for n in nums for side in "rv"]
    data = list(map(words, pages))
    print(group, len(nums))
    n = len(nums)
    diag = np.arange(n)
    perm = rng.permuted(np.tile(diag, (10000, 1)), axis=1)
    for k in range(7):
        x = np.array([[sim(a[k], b[k]) for b in data[1::2]] for a in data[::2]])
        flips = []
        for i, num in enumerate(nums[:-1]):
            if num + 1 != nums[i + 1]:
                continue
            val = x[i, i] + x[i + 1, i + 1] - x[i, i + 1] - x[i + 1, i]
            flips.append("+" if val > 0 else "-" if val < 0 else "=")
        dist = x[diag, perm].mean(1)
        print(
            ["raw", "stem", "edit", "notq", "qok", "short", "long"][k],
            "".join(flips),
            round(x.diagonal().mean(), 4),
            round(dist.mean(), 4),
            round((1 + (dist >= x.diagonal().mean()).sum()) / 10001, 4),
        )
