"""
Cut the centre of the wheel of f57v from the full scan: the whole disc, and the rosette enlarged.
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
CENTRE = (1728, 1459)

scan = Image.open("scans/f57v.jpg").convert("RGB")
print(scan.size)
x, y = CENTRE
disc = scan.crop((x - 560, y - 560, x + 560, y + 560))
disc.save(HERE / "centre_disc.jpg", quality=92)
rosette = scan.crop((x - 190, y - 190, x + 190, y + 190)).resize((1140, 1140), Image.LANCZOS)
rosette.save(HERE / "centre_rosette.jpg", quality=92)
