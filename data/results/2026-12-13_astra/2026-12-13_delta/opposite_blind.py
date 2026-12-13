"""Can the absolute-position search still find a key when the plant switches rings?"""

import sys
from pathlib import Path

from fixed_data import Mirror, edges, save
from fixed_report import overlap
from flow_report import split


def main():
    directory = Path(sys.argv[1])
    rings = Mirror(False).rings
    for line in (directory / "fixed_info").read_text().splitlines():
        h, _, _, key, _ = line.split()
        if sys.argv[2] == "make":
            samples = split(directory / f"opp-switch-{h}")
            save(directory / f"blind-{h}", edges(int(h), rings), samples)
        else:
            found = [(directory / f"guess-blind-{h}-{fold}").read_text().split()[0] for fold in [0, 1]]
            print(h, "answer", key, "estimated", *found, "matches", *[overlap(x, key) for x in found])


if __name__ == "__main__":
    main()
