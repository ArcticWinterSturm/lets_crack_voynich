"""
One web address saved into a new, empty folder of its own, for reading a source whole. No measurement.

What is downloaded is untrusted data: nothing runs from that folder, the reading scripts live beside this
one and get the path as an argument.

Run: python3 -I fetch.py <folder for downloads> <name of the new folder> <address> [file name]
"""

from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

AGENT = "Mozilla/5.0 (X11; Linux aarch64) reading-one-page-for-research"
PATIENCE = 120


def main() -> None:
    downloads = Path(sys.argv[1])
    folder = downloads / sys.argv[2]
    address = sys.argv[3]
    name = sys.argv[4] if len(sys.argv) > 4 else "page.html"

    folder.mkdir(parents=True, exist_ok=False)
    saved = folder / name
    saved.write_bytes(fetched(address))
    print(f"{address}\n  -> {saved}  {saved.stat().st_size} bytes")


def fetched(address: str) -> bytes:
    request = urllib.request.Request(address, headers={"User-Agent": AGENT})

    with urllib.request.urlopen(request, timeout=PATIENCE) as answer:
        return answer.read()


if __name__ == "__main__":
    main()
