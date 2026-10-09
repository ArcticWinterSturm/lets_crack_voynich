"""
Opponent O5: the radius of every drawn circle of the wheel, followed round the scan.

Reads the unrolled scan of O4 (row = half a degree, column = radius - 420). For a circle near a given
radius: at every angle the mean darkness over a window of +-2 degrees, the darkest point within 14 points
of the radius found at the angle before (started at the top). Printed every 15 degrees, and the fit
r(a) = r0 + ex*sin(a) - ey*cos(a) + s*cos(2a) (a shift of the centre and a squeeze along the leaf) over the
angles away from the gutter (outside 50..130 degrees), with what the circle does at the gutter against it.
"""
import numpy as np
from PIL import Image
from pathlib import Path

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
unrolled = np.asarray(Image.open(OUT / "p04_unrolled.png")).astype(float)
angles = np.arange(0, 360, 0.5)
WINDOW = 4
padded = np.concatenate([unrolled[-WINDOW:], unrolled, unrolled[:WINDOW]])
smooth = np.stack([padded[k : k + 2 * WINDOW + 1].mean(axis=0) for k in range(len(angles))])
# along the radius: darkness against the surroundings
kernel = 25
local = np.stack([np.convolve(row, np.ones(kernel) / kernel, mode="same") for row in smooth])
dark = local - smooth

for start in (510, 600, 675, 784, 870, 974, 1068, 1180):
    found = []
    at = start - 420
    for index in range(len(angles)):
        low, high = max(0, at - 6), min(dark.shape[1], at + 7)
        best = low + int(np.argmax(dark[index, low:high]))
        strength = dark[index, best]
        if strength > 6:
            at = best
        found.append((at + 420, strength))
    radius = np.array([value for value, _ in found], dtype=float)
    strength = np.array([value for _, value in found])
    sure = strength > 8
    away = sure & ((angles < 50) | (angles > 130))
    a = np.radians(angles)
    design = np.stack([np.ones_like(a), np.sin(a), -np.cos(a), np.cos(2 * a)], axis=1)
    coef, *_ = np.linalg.lstsq(design[away], radius[away], rcond=None)
    fitted = design @ coef
    line = " ".join(f"{int(angles[i]):3}:{radius[i]:6.0f}{'' if sure[i] else '?'}" for i in range(0, len(angles), 30))
    print(f"circle near {start}: r0 {coef[0]:.1f}, centre shift x {coef[1]:+.1f} y {coef[2]:+.1f}, squeeze {coef[3]:+.1f}")
    print("   " + line)
    near = [(int(angles[i]), radius[i] - fitted[i]) for i in range(len(angles)) if 60 <= angles[i] <= 120 and i % 10 == 0 and sure[i]]
    print("   at the gutter, found minus fitted: " + " ".join(f"{angle}:{off:+.0f}" for angle, off in near))
    rest = radius[away] - fitted[away]
    print(f"   away from the gutter the fit is off by {np.abs(rest).mean():.1f} points on average, at most {np.abs(rest).max():.0f}")
