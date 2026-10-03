"""
Fetch the full-resolution scan of every canvas of the Yale manifest that is not in data/scans yet.

A single page is saved as f<label>.jpg (f71r.jpg), a foldout or a composite canvas as c_<label>.jpg
(c_71v_and_72r.jpg), the binding as c_front_cover.jpg and so on. Canvases fetched earlier under another name
(PILOT_CANVASES of fetch_scans.py) are skipped.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/fetch_all.py
"""

from __future__ import annotations

import re
import json
import time
from glyphs.fetch_scans import SCAN_DIR
from glyphs.fetch_scans import http_get
from glyphs.fetch_scans import PAUSE_SECONDS
from glyphs.fetch_scans import PILOT_CANVASES
from glyphs.fetch_scans import MANIFEST_URL


def main() -> None:
    pilot = {label: folio for folio, label in PILOT_CANVASES.items()}
    canvases = read_canvases()
    last = {label: number for number, (label, _) in enumerate(canvases)}
    earlier = {}
    for number, (label, service) in enumerate(canvases):
        name = pilot.get(label) or file_name(label)
        if last[label] != number:
            earlier[label] = earlier.get(label, 1) + 1
            name = f"{name}_{earlier[label]}"
        target = SCAN_DIR / f"{name}.jpg"
        if target.exists():
            continue

        print(label, "->", target.name, flush=True)
        target.write_bytes(http_get(f"{service}/full/full/0/default.jpg"))
        time.sleep(PAUSE_SECONDS)


def read_canvases() -> list[tuple[str, str]]:
    """
    Every canvas of the manifest in order; three labels stand twice ("70v (part)", "72v (part)", "102v (part)").
    The last canvas of a label keeps the plain file name, an earlier one gets the suffix _2.
    """
    manifest = json.loads(http_get(MANIFEST_URL))
    canvases = []
    for canvas in manifest["items"]:
        label = next(iter(canvas["label"].values()))[0]
        body = canvas["items"][0]["items"][0]["body"]
        canvases.append((label, re.sub(r"/full/.*", "", body["id"])))
    return canvases


def file_name(label: str) -> str:
    if re.fullmatch(r"\d+[rv]\d?", label):
        return f"f{label}"

    return "c_" + re.sub(r"\W+", "_", label).strip("_").lower()


if __name__ == "__main__":
    main()
