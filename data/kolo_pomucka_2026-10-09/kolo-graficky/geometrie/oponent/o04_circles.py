"""
Opponent O4: are the drawn circles of the wheel circles on the scan, or is the side at the gutter shortened?

The scan is unrolled about the centre of the turntable (1728, 1459): a row is an angle (half a degree), a
column a radius (one point). A drawn circle is a dark line that runs through many angles at nearly the
same radius; the ink of the words does not. For every circle the radius is followed angle by angle (the
darkest point of the mean over a window of 3 degrees within 14 points of the radius found before) and
printed every 15 degrees, with the picture of the unrolled scan saved for the eye.
"""
import numpy as np
from PIL import Image
from pathlib import Path

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
CX, CY = 1728, 1459
scan = np.asarray(Image.open("scans/f57v.jpg").convert("L")).astype(float)
angles = np.arange(0, 360, 0.5)
radii = np.arange(420, 1300)
theta = np.radians(angles)[:, None]
xs = CX + radii[None, :] * np.sin(theta)
ys = CY - radii[None, :] * np.cos(theta)
inside = (xs >= 0) & (xs < scan.shape[1] - 1) & (ys >= 0) & (ys < scan.shape[0] - 1)
xi, yi = np.clip(xs, 0, scan.shape[1] - 2).astype(int), np.clip(ys, 0, scan.shape[0] - 2).astype(int)
unrolled = np.where(inside, scan[yi, xi], 255.0)
Image.fromarray(unrolled.astype(np.uint8)).save(OUT / "p04_unrolled.png")

# mean over a window of angles: a circle stays, letters wash out
WINDOW = 6
padded = np.concatenate([unrolled[-WINDOW:], unrolled, unrolled[:WINDOW]])
smooth = np.stack([padded[k : k + 2 * WINDOW + 1].mean(axis=0) for k in range(len(angles))])
profile = np.median(smooth, axis=0)
order = np.argsort(profile)
print("darkest radii of the median profile:")
seen = []
for index in order:
    if all(abs(radii[index] - other) > 25 for other in seen):
        seen.append(int(radii[index]))
    if len(seen) == 10:
        break
print(sorted(seen))
