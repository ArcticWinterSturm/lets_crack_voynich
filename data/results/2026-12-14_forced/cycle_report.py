"""Run finite assignment tests with the original cap and a doubled allowance."""

import subprocess
import sys
from pathlib import Path


def check(work, path, first, last, mode, scale=1):
    raw = (work / path).read_text().splitlines()
    n, limit = map(int, raw[0].split())
    raw[0] = f"{n} {limit*scale}"
    result = subprocess.check_output(
        [work / "cycle", str(first), str(last), str(mode)], input="\n".join(raw) + "\n", text=True
    )
    records = result.splitlines()
    assert len(records) == (last - first) * 2
    print("input", path, "phase specific", mode, "multiplier", scale, flush=True)
    print("text speed pairs integer-cap passing-origins example-cost example-key visited-prefixes")
    print(result, end="")
    cases = [x.split() for x in records if x.startswith("latin_")]
    if cases:
        for a in ("12", "13"):
            sample = [x for x in cases if x[1] == a]
            print("speed", a, "books", len(sample), "passing", sum(int(x[4]) > 0 for x in sample))
    print("cases", len(records), "passing", sum(int(x.split()[4]) > 0 for x in records), flush=True)


def main():
    directory = Path(sys.argv[1])
    check(directory, "phase_pairs", 0, 27, 0)
    check(directory, "phase_pairs", 0, 26, 1)
    check(directory, "phase_pairs", 25, 26, 1, 2)
    check(directory, "reset_pairs", 0, 26, 1)


if __name__ == "__main__":
    main()
