"""
The eight inscriptions of the centre of the wheel of f57v, each cut from the scan, turned upright and enlarged.

Run from data/.
"""

from __future__ import annotations

import math
import cuts
from PIL import Image

INK = (
    ("otodaram (arc)", ((43, 447), (57, 455), (70.6, 466)), "arc"),
    ("oparairdly (arc)", ((126, 472), (141, 468), (155, 463)), "arc"),
    ("olkeedal (arc)", ((197.5, 398), (212, 392), (225.5, 385)), "arc"),
    ("otardaly (arc)", ((252, 273), (280, 242), (307, 214)), "arc"),
    ("aralarar (spoke)", ((57, 122), (58, 230), (58.6, 336)), "spoke"),
    ("okeely (spoke)", ((133, 117), (135.5, 175), (137.6, 230)), "spoke"),
    ("ocfhor okear (spoke)", ((219, 84), (223.5, 211), (227, 338)), "spoke"),
    ("arkaldy (spoke)", ((332, 118), (329, 190), (325.7, 266)), "spoke"),
)
HALF = 150
ZOOM = 3.0


def main() -> None:
    scan = Image.open(cuts.SCAN).convert("RGB")
    pictures = []
    for name, ink, kind in INK:
        angle, radius = ink[1]
        across = cuts.CENTRE[0] + radius * math.sin(math.radians(angle))
        down = cuts.CENTRE[1] - radius * math.cos(math.radians(angle))
        box = scan.crop((round(across - HALF * 1.6), round(down - HALF * 1.6), round(across + HALF * 1.6), round(down + HALF * 1.6)))
        turn = angle if kind == "arc" else angle - 90
        if kind == "arc" and 90 < angle < 270:
            turn = angle + 180
        turned = box.rotate(turn, resample=Image.BICUBIC, expand=False)
        middle = turned.width // 2
        cut = turned.crop((middle - round(HALF * 1.25), middle - 70, middle + round(HALF * 1.25), middle + 70))
        cut = cut.resize((round(cut.width * ZOOM), round(cut.height * ZOOM)), Image.LANCZOS)
        pictures.append(cuts.labelled(cut, f"{name} at {angle} deg, r {radius}"))
    cuts.sheet(pictures, width=1180).save(cuts.HERE / "centre_inscriptions.jpg", quality=92)


if __name__ == "__main__":
    main()
