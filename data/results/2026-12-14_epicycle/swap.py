"""Preserve local strings and both outside edges while changing three seams."""

import re
import subprocess
import sys
from pathlib import Path

from gap_report import compare, outputs


def swap(w):
    atoms = re.findall("c[ktfp]h|ch|sh|.", w)
    n = len(atoms)
    assert n >= 4
    a, b, c = (n * j // 4 for j in (1, 2, 3))
    return "".join(atoms[:a] + atoms[b:c] + atoms[a:b] + atoms[c:])


def main():
    directory = Path(sys.argv[1])
    words, original = outputs(directory, "other")
    path = directory / "swap-words"
    path.write_text("".join("!" + swap(w[1:]) + "\n" for w in words))
    with (directory / "swap-results").open("w") as stream:
        subprocess.run(
            [directory / "gap", directory / "slots", path, directory / "gap-rules"], stdout=stream, check=True
        )
    shuffled, control = outputs(directory, "swap")
    print("fragments", len(words), "changed", sum(x != y for x, y in zip(words, shuffled)))
    delta = {}
    proportion = {}
    for i, base in original.items():
        new = control[i]
        wins = sum(a > b for a, b in zip(base, new))
        losses = sum(a < b for a, b in zip(base, new))
        delta[i] = wins - losses
        proportion[i] = round(wins / max(1, wins + losses), 6)
        print("rule", i, "original", sum(base), "swapped", sum(new), "original only", wins, "swap only", losses)
    for label, metric in [
        ("original", {i: sum(v) for i, v in original.items()}),
        ("swapped", {i: sum(v) for i, v in control.items()}),
        ("excess", delta),
        ("win share when different", proportion),
    ]:
        print(label, end=" ")
        compare(metric)


if __name__ == "__main__":
    main()
