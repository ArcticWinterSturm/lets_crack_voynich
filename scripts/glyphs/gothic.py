"""
Real-manuscript calibration data: a 14th-century Gothic Latin manuscript (Leipzig UB, Ms 758, textualis
libraria) from CREMMA-Medieval-LAT (HTR-United). The published line transcription is used only for scoring:
the pipeline places words and glyphs and clusters shapes as blind as it does for the Voynich manuscript.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/gothic.py
"""

from __future__ import annotations

import re
import cv2
import time
import pickle
import numpy as np
import unicodedata
import urllib.request
from pathlib import Path
from glyphs.lines import LineData
from glyphs.lines import WILDCARD
from xml.etree import ElementTree
from glyphs.segment import binarize
from glyphs.align import remove_small_components

BASE = "https://raw.githubusercontent.com/HTR-United/CREMMA-Medieval-LAT/main/data/UBL758"
PAGES = "024r 024v 025r 025v 154r 221v 222r 227v 228r 228v 229r 229v 230r 230v 231r".split()
DIRECTORY = Path("scans/gothic")
CACHE = Path("scans/gothic_lines.pkl")
NAMESPACE = {"alto": "http://www.loc.gov/standards/alto/ns-v4#"}
USER_AGENT = "voynich-glyph-study/0.1 (hobby research; contact vcp97w6p7f@privaterelay.appleid.com)"
PAUSE_SECONDS = 1.0
IMAGE_SCALE = 0.5
STRIP_HEIGHT = 80
MIN_LINE_LETTERS = 12


def main() -> None:
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    lines = []
    for page in PAGES:
        name = f"UBL_Ms758_{page}"
        for suffix in (".jpg", ".xml"):
            target = DIRECTORY / f"{name}{suffix}"
            if not target.exists():
                request = urllib.request.Request(f"{BASE}/{name}{suffix}", headers={"User-Agent": USER_AGENT})
                target.write_bytes(urllib.request.urlopen(request, timeout=120).read())
                time.sleep(PAUSE_SECONDS)

        lines += page_lines(page, DIRECTORY / f"{name}.jpg", DIRECTORY / f"{name}.xml")
        print(page, len(lines), "lines so far", flush=True)

    CACHE.write_bytes(pickle.dumps(lines))


def load_gothic_lines() -> list[LineData]:
    return pickle.loads(CACHE.read_bytes())


def transcription_tokens(text: str) -> list[str]:
    """
    Base letters of the graphemic transcription: combining marks dropped, other signs become wildcards.
    """
    decomposed = unicodedata.normalize("NFD", text)
    kept = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    tokens = []
    for word in kept.split():
        letters = "".join(ch.lower() if ch.isalpha() else WILDCARD for ch in word)
        tokens.append(re.sub(r"\*+", WILDCARD, letters))

    return [token for token in tokens if token.strip(WILDCARD)]


def line_strip(ink: np.ndarray, baseline: np.ndarray, polygon: np.ndarray) -> np.ndarray:
    mask = np.zeros_like(ink)
    cv2.fillPoly(mask, [polygon.astype(np.int32)], 1)
    inside = ink * mask
    xs = np.arange(int(baseline[:, 0].min()), int(baseline[:, 0].max()))
    base_y = np.interp(xs, baseline[:, 0], baseline[:, 1])
    rows, columns = np.nonzero(inside[:, xs[0] : xs[-1] + 1])
    offset = float(np.median(np.interp(columns + xs[0], xs, base_y) - rows))
    centre = base_y - offset
    ys = centre[None, :] + np.arange(-STRIP_HEIGHT // 2, STRIP_HEIGHT // 2)[:, None]
    map_x = np.broadcast_to(xs[None, :].astype(np.float32), ys.shape)
    return cv2.remap(inside, map_x, ys.astype(np.float32), cv2.INTER_NEAREST)


def page_lines(page: str, image_path: Path, xml_path: Path) -> list[LineData]:
    image = cv2.resize(cv2.imread(str(image_path)), None, fx=IMAGE_SCALE, fy=IMAGE_SCALE, interpolation=cv2.INTER_AREA)
    ink = binarize(image)
    root = ElementTree.parse(xml_path).getroot()
    lines = []
    for number, element in enumerate(root.iter("{http://www.loc.gov/standards/alto/ns-v4#}TextLine")):
        if element.get("TAGREFS") != "LT1415":
            continue

        content = element.find("alto:String", NAMESPACE).get("CONTENT")
        words = transcription_tokens(content)
        if sum(len(w) for w in words) < MIN_LINE_LETTERS:
            continue

        baseline = np.array(element.get("BASELINE").split(), dtype=float).reshape(-1, 2) * IMAGE_SCALE
        polygon = np.array(element.find("alto:Shape/alto:Polygon", NAMESPACE).get("POINTS").split(), dtype=float).reshape(-1, 2) * IMAGE_SCALE
        strip = remove_small_components(line_strip(ink, baseline, polygon))
        lines.append(LineData(f"gothic{page}", "G", number, words, ["."] * (len(words) - 1), np.packbits(strip, axis=1), strip.shape, "alto"))

    return lines


if __name__ == "__main__":
    main()
