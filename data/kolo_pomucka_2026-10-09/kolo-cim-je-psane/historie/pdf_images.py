"""
Pictures embedded in a downloaded PDF, saved one file each, so that a figure of a source can be looked at
(what script stands on a drawn wheel) instead of trusting its caption. No measurement.

The PDF is untrusted data: it lives in a folder of its own, this script lives elsewhere and gets both paths
as arguments, and Python runs isolated.

Run: uv run --with pypdf --with pillow python -I pdf_images.py <file.pdf> <folder for the pictures>
"""

from __future__ import annotations

import sys
from pathlib import Path

from pypdf import PdfReader


def main() -> None:
    source = Path(sys.argv[1])
    target = Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)

    for number, name, data in pictures_of(source):
        saved = target / f"page{number:02d}_{name}"
        saved.write_bytes(data)
        print(f"page {number}  {saved.name}  {len(data)} bytes")


def pictures_of(source: Path) -> list[tuple[int, str, bytes]]:
    reader = PdfReader(str(source))
    found = []

    for number, page in enumerate(reader.pages, start=1):
        for picture in page.images:
            found.append((number, Path(picture.name).name, picture.data))

    return found


if __name__ == "__main__":
    main()
