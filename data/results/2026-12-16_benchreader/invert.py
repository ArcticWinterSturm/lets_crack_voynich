"""Full domain check before any fit."""
from itertools import product

from box.wheel import bench_reader as b

for row in b.bands():
    print(*row, flush=True)
print("distinct unmarked words", len(b.vocabulary()), flush=True)
for mode in b.MODES:
    count = 0
    for n in b.ROLES:
        for msg in product(range(b.N), repeat=n):
            for start in range(b.N):
                word, end = b.encode(msg, start, mode)
                assert b.decode(word, start, mode) == (msg, end)
                count += 1
    print(mode, count, flush=True)
