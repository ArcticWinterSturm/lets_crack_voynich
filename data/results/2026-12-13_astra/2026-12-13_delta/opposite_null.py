"""Re-use the inferred real keys when breaking the order of the transcription."""

import sys
from pathlib import Path

from flow_report import split
from opposite_data import Mirror, save, states


def main():
    directory = Path(sys.argv[1])
    rings = Mirror(False).rings
    for h in [15, 52]:
        opts = states(rings, h)
        for label in ["pairs", "shuffle"]:
            save(directory / f"opp-{label}-{h}", opts, split(directory / f"{label}-free"))


if __name__ == "__main__":
    main()
