"""Absolute-spoke recovery, aligning maps only up to the unobservable rotation."""

import sys
from pathlib import Path

from box.plaintext.latin17 import letters_back


def overlap(a, b):
    return max(sum(c == b[(i + j) % 17] for i, c in enumerate(a)) for j in range(17))


def summarize(directory, src, truth):
    keys = []
    eps = []
    score = []
    reads = {}
    size = 0
    bits = 0
    baseline = 0
    for fold in [0, 1]:
        name = f"{src}-{fold}"
        key, weight = (directory / f"circle-{name}").read_text().split()
        keys.append(key)
        score.append(float(weight))
        eps.append(float((directory / f"{name}.err").read_text().splitlines()[-1].split()[2]))
        baseline -= sum(float(line.split()[3]) for line in (directory / f"uniform-{name}").read_text().splitlines())
        for line in (directory / f"reading-{name}").read_text().splitlines():
            j, _, length, p, y = line.split()
            assert int(j) not in reads
            reads[int(j)] = y.replace(".", "")
            size += int(length)
            bits -= float(p)
    assert size == 158812 and len(reads) == 4989
    print(
        src,
        *keys,
        "agreement",
        overlap(*keys),
        "pair score",
        *score,
        "escape",
        *eps,
        "bits",
        round(bits / size, 6),
        "uniform",
        round(baseline / size, 6),
    )
    if truth:
        reference = (directory / f"answer-{src.split('-')[1]}").read_text().splitlines()
        result = [reads[i] for i in range(len(reference))]
        print(
            "answer",
            truth,
            "matches",
            *[overlap(k, truth) for k in keys],
            "recovery",
            round(letters_back(result, reference), 6),
            "exact",
            sum(x == y for x, y in zip(reference, result)),
        )
        print("first fragment", reference[0], result[0])


def main():
    directory = Path(sys.argv[1])
    for row in (directory / "fixed_info").read_text().splitlines():
        shift, _, _, key, _ = row.split()
        print("plain pair search", shift, (directory / f"circle-plain-{shift}").read_text().strip())
        summarize(directory, f"sim-{shift}", key)
        summarize(directory, f"free-{shift}", None)
    for label in ["pairs", "shuffle"]:
        for src in ["free", "sim"]:
            summarize(directory, f"{label}-{src}", None)


if __name__ == "__main__":
    main()
