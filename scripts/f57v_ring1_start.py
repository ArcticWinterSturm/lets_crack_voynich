"""
Is sa l y at the start of ring 1 of the wheel of f57v one word written wide, or three marks? (FAKTA I85: of
the fit of the column of words of f66r with the wheel this one place is what holds)

Gaps      The gap between every two items of ring 1 standing side by side, along the ring in points of the
          scan (the end of one item to the start of the next, at RADIUS): where the gaps sa to l and l to y
          stand among them, and the gaps before and after the three items.
Picture   The join of ring 1 cut upright from the scan: the end of the ring (saiin), the drawn line, the
          mark v, sa l y and the word after it.

Nothing is tested; this is a measure of the scan to look at. The gaps inside a word are not measured (the
reading has no places of single glyphs inside words).

Run from data/ (the picture is written to images/teorie/f57v_zacatek_prvniho_prstence.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_ring1_start.py > f57v_ring1_start_run.txt
"""

from __future__ import annotations

import math
import statistics
import f57v_turntable as wheel
import theory_page_figures as figures
from PIL import Image
from f57v_reading import joined
from f57v_reading import in_pieces
from theory_page_figures import code

RING = "prstenec1"
RADIUS = 1125
WANTED = (("saiin", "v"), ("v", "sa"), ("sa", "l"), ("l", "y"), ("y", "soeos"))
TURN = 314
BAND = (1200, 1040)
HALF = 400


def main() -> None:
    ring = in_pieces(joined(wheel.ring_items()))[RING]
    gaps = [((second[1] - first[2]) % 360 * math.pi / 180 * RADIUS, first[0], second[0]) for first, second in zip(ring, ring[1:] + ring[:1])]
    ordered = sorted(gaps)
    print("### Mezery mezi položkami prvního prstence\n")
    print(f"Mezer je {len(gaps)}; medián {czech(statistics.median(gap for gap, _, _ in gaps))} bodu skenu, nejmenší {czech(ordered[0][0])} ({code(ordered[0][1])} a {code(ordered[0][2])}), největší {czech(ordered[-1][0])}.\n")
    print("| mezi | mezera v bodech | kolikátá nejmenší |")
    print("|---|---|---|")
    for one, other in WANTED:
        gap = next(found for found in gaps if found[1:] == (one, other))
        print(f"| {code(one)} a {code(other)} | {czech(gap[0])} | {ordered.index(gap) + 1}. z {len(gaps)} |")
    print()
    print("Deset nejmenších: " + ", ".join(f"{code(one)} a {code(other)} {czech(gap)}" for gap, one, other in ordered[:10]) + ".")

    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    turned = scan.rotate(TURN, center=(cx, cy), resample=Image.BICUBIC)
    turned.crop((cx - HALF, cy - BAND[0], cx + HALF, cy - BAND[1])).resize((HALF * 4, (BAND[0] - BAND[1]) * 2), Image.LANCZOS).save(figures.FOLDER / "f57v_zacatek_prvniho_prstence.jpg", quality=90)


def czech(number: float) -> str:
    return f"{number:.1f}".replace(".", ",")


if __name__ == "__main__":
    main()
