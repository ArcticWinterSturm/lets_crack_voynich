"""
Cut a region out of a scan for looking at it: coordinates are fractions of the image width and height.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/view.py <scan> <x0> <y0> <x1> <y1> <output.png> [zoom]
"""

import sys
from PIL import Image

Image.MAX_IMAGE_PIXELS = None


def main() -> None:
    scan, x0, y0, x1, y1, output = sys.argv[1:7]
    zoom = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
    image = Image.open(scan)
    width, height = image.size
    box = (int(float(x0) * width), int(float(y0) * height), int(float(x1) * width), int(float(y1) * height))
    region = image.crop(box)
    if zoom != 1.0:
        region = region.resize((int(region.width * zoom), int(region.height * zoom)), Image.LANCZOS)
    region.save(output)
    print(output, region.size, box)


if __name__ == "__main__":
    main()
