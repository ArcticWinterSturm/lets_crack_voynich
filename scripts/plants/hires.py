"""
Fetch the pharma canvases at higher resolution for reading labels next to the plant drawings.

Saved to scans/hires/<slug>.jpg at the largest size the server allows (15 megapixels).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/hires.py
"""

import json
import math
import time
from pathlib import Path
from plants.fetch import canvas_filename
from glyphs.fetch_scans import http_get
from glyphs.fetch_scans import SCAN_DIR
from glyphs.fetch_scans import PAUSE_SECONDS
from glyphs.fetch_scans import read_image_services

MAX_AREA = 15_000_000
CANVASES = ("88r", "88v and 89r", "89v (part)", "89v (part) and 90r", "101v (part)", "101v (part) and 102r", "102v (part)", "99r", "99v", "100r", "100v and 101r")


def main() -> None:
    target_dir = SCAN_DIR / "hires"
    target_dir.mkdir(exist_ok=True)
    services = read_image_services()
    for label in CANVASES:
        target = target_dir / canvas_filename(label)
        if target.exists():
            continue
        info = json.loads(http_get(f"{services[label]}/info.json"))
        scale = min(1.0, math.sqrt(MAX_AREA / (info["width"] * info["height"])))
        url = f"{services[label]}/full/{int(info['width'] * scale)},/0/default.jpg"
        print(target.name, url, flush=True)
        target.write_bytes(http_get(url))
        time.sleep(PAUSE_SECONDS)


if __name__ == "__main__":
    main()
