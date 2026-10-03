"""
Fetch the additional full-resolution scans for milestone 2 (scribes 1, 2, 4, 5).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/fetch_more.py
"""

from __future__ import annotations

import time
from glyphs.fetch_scans import SCAN_DIR
from glyphs.fetch_scans import http_get
from glyphs.fetch_scans import PAUSE_SECONDS
from glyphs.fetch_scans import read_image_services

MORE_FOLIOS = (
    "f3v f4r f4v f5r f5v f6r f6v f16r f16v f17r f18r f18v f19r f19v f20r f20v f21r f21v f22v f24r f24v f35v f37v f93r f100r "
    "f75v f76v f77v f78r f78v f79r f79v f80r f80v f81r f81v f82r f82v f83r f83v f84r f84v "
    "f41v f48v f57r f66v f68v f69r f67v"
).split()


def main() -> None:
    services = read_image_services()
    for folio in MORE_FOLIOS:
        target = SCAN_DIR / f"{folio}.jpg"
        if target.exists():
            continue

        url = f"{services[folio[1:]]}/full/full/0/default.jpg"
        print(folio, url, flush=True)
        target.write_bytes(http_get(url))
        time.sleep(PAUSE_SECONDS)


if __name__ == "__main__":
    main()
