"""
Opponent: a look at the ink mask of the unrolled row and ring 3 between 60 and 135 degrees, with the row sums.
"""

from __future__ import annotations

import numpy
import opp
from PIL import Image


def main() -> None:
    for name, (inner, outer) in (("prstenec2", (827, 1020)), ("prstenec3", (639, 827))):
        band = opp.strip(60, 75, inner, outer, per_degree=16)
        grey = band.mean(axis=-1)
        for darker in (22, 35, 50):
            opp.DARKER = darker
            mask = opp.ink(band)
            print(name, "darker", darker, "ink share", round(float(mask.mean()), 4))
            rows = mask.mean(axis=1)
            print("   rows with most ink (radius: share):", ", ".join(f"{outer - index:.0f}:{share:.2f}" for index, share in sorted(enumerate(rows), key=lambda found: -found[1])[:12]))
        opp.DARKER = 35
        mask = opp.ink(band)
        shown = band.copy()
        shown[mask] = (255, 0, 0)
        both = numpy.concatenate([band, shown], axis=0)
        opp.save(both, opp.HERE / f"o01b_mask_{name}.jpg")
        print("   grey: median", float(numpy.median(grey)), "5th percentile", float(numpy.percentile(grey, 5)))


if __name__ == "__main__":
    main()
