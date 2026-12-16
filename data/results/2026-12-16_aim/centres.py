"""Reproject fixed ink coordinates around the eight existing fits to the f57v circles."""

import math
import argparse
from pathlib import Path

import numpy as np
from PIL import Image
from diameter import ROW
from diameter import hit
from diameter import save
from box.sources import paths
from box.sources import wheel
from f57v_glyph_angles import CIRCLES
from f57v_glyph_angles import fitted_circle


def projection(theta: float, shift: float, dx: float, dy: float, r: float, target: float) -> float:
    """Rotate a ray about the fitted centre and intersect the nominal target circle in scan coordinates."""
    a = math.radians(theta)
    x, y = r * math.sin(a) - dx, -r * math.cos(a) - dy
    b = math.atan2(x, -y) + math.radians(shift)
    ux, uy = math.sin(b), -math.cos(b)
    v = dx * ux + dy * uy
    t = math.sqrt(v * v + target * target - dx * dx - dy * dy) - v
    return math.degrees(math.atan2(dx + t * ux, -dy - t * uy)) % 360


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    root.mkdir(exist_ok=True, parents=True)
    scan = np.asarray(Image.open(paths.F57V_SCAN).convert("L")).astype(float)
    refx, refy = wheel.SCAN_CENTRE
    data = []
    for radius in (0, *CIRCLES):
        x, y, n = fitted_circle(scan, radius) if radius else (refx, refy, 0)
        record = dict(fit=radius, points=n, x=round(x, 4), y=round(y, 4))
        for place, shift in [(20, 180), (28, 180), (29, 180), (32, 180), (66, 0)]:
            p = ROW[place - 1]
            inner, outer = wheel.INK_BANDS[2]
            lo, hi = wheel.INK_BANDS[4]
            centres = []
            edges = []
            for r in (inner, (inner + outer) / 2, outer):
                for target in (lo, (lo + hi) / 2, hi):
                    centres.append(projection(p.middle, shift, x - refx, y - refy, r, target))
                    edges.extend(projection(a, shift, x - refx, y - refy, r, target) for a in (p.start, p.end))

            name = f"{p.text}{place}"
            record[name] = "/".join(sorted({hit(a)[0] for a in centres}))
            if place == 32:
                record.update(
                    centre_min=round(min(centres), 5),
                    centre_max=round(max(centres), 5),
                    edge_min=round(min(edges), 5),
                    edge_max=round(max(edges), 5),
                    full=int(all(hit(a)[1] == "o" for a in edges + centres)),
                )
        data.append(record)
    save(root / "centres.tsv", data)
    print("Fits with all y32 centre rays on o", sum(r["y32"] == "o" for r in data[1:]), "of", len(CIRCLES))
    print("Fits with both y32 edges inside o", sum(r["full"] for r in data[1:]), "of", len(CIRCLES))


if __name__ == "__main__":
    main()
