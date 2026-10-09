"""
Pages of a digitised manuscript as its IIIF manifest lists them: number in the sequence, label of the page
and the address of its picture, so that one named leaf can be fetched and looked at. No measurement.

The manifest is untrusted data: it comes here as an argument and Python runs isolated.

Run: python3 -I iiif_pages.py <manifest.json> [part of a label]
"""

from __future__ import annotations

import sys
import json
from pathlib import Path


def main() -> None:
    manifest = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    wanted = sys.argv[2] if len(sys.argv) > 2 else ""

    print(manifest.get("label", ""))

    for number, label, address in pages_of(manifest):
        if wanted in label:
            print(f"{number:4d}  {label}  {address}")


def pages_of(manifest: dict) -> list[tuple[int, str, str]]:
    found = []

    for number, canvas in enumerate(manifest["sequences"][0]["canvases"], start=1):
        service = canvas["images"][0]["resource"]["service"]["@id"]
        found.append((number, str(canvas.get("label", "")), service))

    return found


if __name__ == "__main__":
    main()
