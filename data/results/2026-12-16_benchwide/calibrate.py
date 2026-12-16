"""I546 calibration only. Observed outcomes supply cell sizes and quotas."""
import sys
from pathlib import Path

import numpy as np
from choice import draw, source, write
from wide import sample, sizes, test_ranks


def later(sites, y, panels, seed):
    rng = np.random.default_rng(seed)
    answer = np.zeros_like(y)
    for cells in panels:
        for g in cells:
            order = sorted(rng.permutation(g), key=lambda i: -sites[i]["pos"])
            answer[order[:sum(y[g])]] = 1
    return answer


def calibrate(root):
    sites, y, panels = sample(source())
    info = sizes(sites, panels)
    print(info)
    assert info["enough"] and info["slots0"] == info["slots1"] == 130
    assert (info["cells0"], info["cells1"], info["k0"], info["k1"]) == (40, 39, 108, 100)
    rows = []
    hits = {}
    for writer in ("ending", "position", "coin"):
        count = 0
        for seed in range(54600, 54632):
            if writer == "position":
                sim = later(sites, y, panels, seed)
            else:
                sim = draw(sites, y, panels, seed, writer == "ending")
            assert not np.shares_memory(sim, y)
            for cells in panels:
                for g in cells:
                    assert sum(sim[g]) == sum(y[g])
            results, _ = test_ranks(sites, sim, panels)
            for record in results:
                rows.append({"writer": writer, "seed": seed, **record})
            count += any(r["hit"] and (writer == "coin" or r["test"] == writer) for r in results)
        hits[writer] = count
        print(writer, count, "of 32", flush=True)
    write(root/"calibration.tsv", rows)
    print("gate", hits["ending"] >= 24 and hits["position"] >= 24 and hits["coin"] <= 3)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True, exist_ok=True)
    calibrate(target)
