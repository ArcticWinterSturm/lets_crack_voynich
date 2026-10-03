"""
Fetch herbal and pharma canvases (~1500 px wide) from the Yale IIIF manifest.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/fetch.py
Single-page canvases are saved as scans/f<label>.jpg; other canvases as
scans/c_<slug>.jpg (the slug is derived from the canvas label). Multi-panel
spreads (label contains "and") are fetched SPREAD_HEIGHT px tall instead.
"""

import re
import time
from pathlib import Path
from glyphs.fetch_scans import SCAN_DIR
from glyphs.fetch_scans import http_get
from glyphs.fetch_scans import PAUSE_SECONDS
from glyphs.fetch_scans import read_image_services

WIDTH = 1500
SPREAD_HEIGHT = 2100
ZL_PATH = Path("ZL3b-n.txt")
PHARMA_CANVASES = (
    "88r",
    "88v and 89r",
    "89v (part)",
    "89v (part) and 90r",
    "99r",
    "99v",
    "100r",
    "100v and 101r",
    "101v (part)",
    "101v (part) and 102r",
    "102v (part)",
)
HERBAL_FOLDOUT_CANVASES = (
    "89v (part) and 90r",
    "90r",
    "90v (part)",
    "94v and 95r",
    "95v (part)",
    "95v",
)


def main() -> None:
    services = read_image_services()
    for label in wanted_canvases(set(services)):
        target = SCAN_DIR / canvas_filename(label)
        if target.exists():
            continue
        size = f",{SPREAD_HEIGHT}" if " and " in label else f"{WIDTH},"
        url = f"{services[label]}/full/{size}/0/default.jpg"
        print(target.name, url, flush=True)
        target.write_bytes(http_get(url))
        time.sleep(PAUSE_SECONDS)


def canvas_filename(label: str) -> str:
    if re.fullmatch(r"\d+[rv]", label):
        return f"f{label}.jpg"
    slug = re.sub(r"[^0-9a-z]+", "_", label.lower()).strip("_")
    return f"c_{slug}.jpg"


def herbal_pages() -> list[str]:
    pages = []
    for line in ZL_PATH.read_text(encoding="utf-8").splitlines():
        match = re.match(r"<(f\d+[rv]\d?)>\s+<!.*\$I=H", line)
        if match:
            pages.append(match.group(1))
    return pages


def wanted_canvases(available: set[str]) -> list[str]:
    labels = [page[1:] for page in herbal_pages() if page[1:] in available]
    labels += [label for label in HERBAL_FOLDOUT_CANVASES + PHARMA_CANVASES if label not in labels]
    return labels


if __name__ == "__main__":
    main()
