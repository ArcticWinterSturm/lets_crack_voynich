"""
Leaves of a digitised manuscript fetched as pictures from its IIIF image service, each into a new, empty folder
of its own, so that an opponent can look at leaves the searcher did not see. No measurement.

What is downloaded is untrusted data: nothing runs from those folders and Python runs isolated.

Run: python3 -I fetch_leaves.py <folder for downloads> <width in points> <name>=<address of the image service> ...
"""

from __future__ import annotations

import sys
import time
import urllib.request
from pathlib import Path

AGENT = "Mozilla/5.0 (X11; Linux aarch64) reading-one-page-for-research"
PATIENCE = 120
PAUSE = 2.0


def main() -> None:
    downloads = Path(sys.argv[1])
    width = int(sys.argv[2])

    for wanted in sys.argv[3:]:
        name, service = wanted.split("=", 1)
        folder = downloads / name
        folder.mkdir(parents=True, exist_ok=False)
        saved = folder / f"{name}.jpg"
        saved.write_bytes(fetched(f"{service}/full/{width},/0/default.jpg"))
        print(f"{service}\n  -> {saved}  {saved.stat().st_size} bytes")
        time.sleep(PAUSE)


def fetched(address: str) -> bytes:
    request = urllib.request.Request(address, headers={"User-Agent": AGENT})

    with urllib.request.urlopen(request, timeout=PATIENCE) as answer:
        return answer.read()


if __name__ == "__main__":
    main()
