"""One clock over several consecutive q intervals. Do not fit on these results."""

import subprocess
import sys
from collections import Counter
from pathlib import Path

from orbit_data import Mirror, clock, corpora, latin17, qwindows, rows, states, synth
from orbit_select import selected, shuffles, write


def windows(x):
    obs = list(qwindows(x))
    if len(obs) < 2:
        return []
    return [*obs, "".join(obs)]


def material(label):
    if label == 0:
        return [windows(x) for f, k, x in rows() if k == 1 and x.count("q") >= 3]
    text = [
        c
        for row in corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
        for word in row
        for c in latin17.fold(word)
    ]
    graph = states(Mirror(False).rings, 52)
    phase = clock(34) if label == 2 else clock(31, 13, 0.75)
    # Fresh simulated writes from the second half of the source.
    tape = synth(graph, text[len(text) // 2 :], phase, 68300 + label)
    out = []
    for x in tape:
        if 3 <= x.count("q") <= 6:
            out.append(windows(x))
        if len(out) == 150:
            break
    return out


def measure(directory, h, label, episodes):
    candidates, _ = selected(directory, h, label)
    clocks = list(shuffles(candidates))
    schedules = directory / f"span-clocks{h}-{label}"
    write(schedules, clocks)
    sample = directory / f"span-sample{label}"
    with sample.open("w") as stream:
        for i, parts in enumerate(episodes):
            for j, text in enumerate(parts):
                print(i, j, text, file=stream)
    result = directory / f"span-result{h}-{label}"
    with result.open("w") as stream:
        subprocess.run(
            [str(directory / "orbit"), str(directory / f"graph{h}"), str(sample), str(schedules)],
            stdout=stream,
            check=True,
        )
    records = {}
    for line in result.read_text().splitlines():
        name, i, j, n, free, hit, mass = line.split()
        assert int(n) == 1
        records[name, int(i), int(j)] = int(free), int(hit), int(mass)
    scores = {}
    for name, _ in clocks:
        counts = Counter()
        for i, parts in enumerate(episodes):
            values = [records[name, i, j] for j in range(len(parts))]
            counts["every"] += int(all(v[1] for v in values[:-1]))
            free, hit, mass = values[-1]
            assert not hit or all(v[1] for v in values[:-1])
            counts["free"] += free
            counts["joint"] += hit
            counts["mass"] += mass
        scores[name] = counts
    u, e = [key for key, steps in candidates]
    print("set", label, "offset", h, "episodes", len(episodes), "free", scores[u]["free"])
    for metric in ("every", "joint", "mass"):
        null = sorted(v[metric] for k, v in scores.items() if "-" in k)
        print(
            metric,
            u,
            scores[u][metric],
            e,
            scores[e][metric],
            "null min median max",
            null[0],
            null[9],
            null[-1],
            "at least as high",
            sum(n >= scores[e][metric] for n in null),
            flush=True,
        )


def main():
    directory = Path(sys.argv[1])
    for label in (2, 4, 0):
        episodes = material(label)
        for h in ([52] if label else [52, 15, 32, 8]):
            measure(directory, h, label, episodes)


if __name__ == "__main__":
    main()
