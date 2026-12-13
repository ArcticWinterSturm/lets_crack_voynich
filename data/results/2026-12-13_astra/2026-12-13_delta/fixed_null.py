"""Preserve the ring graph and disturb order inside the original fragments."""

import random
import sys
from pathlib import Path

from fixed_data import edges, save
from flow_report import split
from letter_nulls import deal
from mirror import Mirror


def main():
    directory = Path(sys.argv[1])
    opts = edges(32, Mirror(False).rings)
    for src in ["free", "sim"]:
        for name in ["shuffle", "pairs"]:
            rng = random.Random(571227)
            samples = [(f, i, deal(x, rng, name == "pairs")) for f, i, x in split(directory / f"{src}-32")]
            save(directory / f"{name}-{src}", opts, samples)


if __name__ == "__main__":
    main()
