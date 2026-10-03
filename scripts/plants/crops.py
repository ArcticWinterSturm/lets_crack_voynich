"""
Cut herbal drawings and pharma fragments into crops.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/crops.py
Writes plants/crops.tsv, plants/textblobs.tsv, crop images under plants/herbal and
plants/pharma, and plants/overlay_<panel>.png for every pharma panel. Bounding
boxes are in pixels of the normalised panel (height HEIGHT); scan_box maps them
back to the source scan file.
"""

import csv
import cv2
import numpy as np
from PIL import Image
from pathlib import Path
from plants.fetch import herbal_pages
from plants.segment import clusters
from plants.segment import masked_crop
from plants.segment import drawing_mask
from plants.segment import debug_overlay

HEIGHT = 2100
PLANTS = Path("plants")
SCANS = Path("scans")
HERBAL_GAP = 25
HERBAL_KEEP = 0.1
PHARMA_MIN_PIXELS = 800
COARSE_GAP = 45
COARSE_MAX_AREA = 0.2
SPREAD_PANELS = {
    "f88v": ("c_88v_and_89r", 0.05, 0.313),
    "f89r1": ("c_88v_and_89r", 0.313, 0.577),
    "f89r2": ("c_88v_and_89r", 0.577, 0.99),
    "f89v1": ("c_89v_part_and_90r", 0.08, 0.388),
    "f90r1": ("c_89v_part_and_90r", 0.388, 0.69),
    "f90r2": ("c_89v_part_and_90r", 0.69, 0.98),
    "f94v": ("c_94v_and_95r", 0.05, 0.39),
    "f95r1": ("c_94v_and_95r", 0.39, 0.71),
    "f95r2": ("c_94v_and_95r", 0.71, 0.99),
    "f100v": ("c_100v_and_101r", 0.086, 0.39),
    "f101r": ("c_100v_and_101r", 0.39, 0.99),
    "f101v_b": ("c_101v_part_and_102r", 0.054, 0.352),
    "f102r1": ("c_101v_part_and_102r", 0.352, 0.645),
    "f102r2": ("c_101v_part_and_102r", 0.645, 0.99),
}
WHOLE_PANELS = {
    "f89v2": "c_89v_part",
    "f90v1": "c_90v_part",
    "f90v2": "f90r",
    "f95v1": "c_95v_part",
    "f95v2": "f95v",
    "f101v_a": "c_101v_part",
    "f102v1": "c_102v_part",
}
PHARMA_PANELS = (
    "f88r f88v f89r1 f89r2 f89v2 f89v1 f99r f99v f100r f100v f101r f101v_a f101v_b f102r1 f102r2 f102v1"
).split()


def main() -> None:
    (PLANTS / "herbal").mkdir(parents=True, exist_ok=True)
    (PLANTS / "pharma").mkdir(parents=True, exist_ok=True)
    rows = []
    blobs = []
    for folio in herbal_pages():
        source, x0, x1 = panel_source(folio)
        if not (SCANS / f"{source}.jpg").exists():
            print("missing scan", folio)
            continue
        rgb, scale = load_panel(source, x0, x1)
        rows.append(herbal_crop(folio, rgb, scale, source, x0))
        print(folio, rows[-1]["box"], flush=True)
    for panel in PHARMA_PANELS:
        source, x0, x1 = panel_source(panel)
        rgb, scale = load_panel(source, x0, x1)
        panel_rows, panel_blobs = pharma_crops(panel, rgb, scale, source, x0)
        rows += panel_rows
        blobs += panel_blobs
        print(panel, len(panel_rows), "crops", len(panel_blobs), "text blobs", flush=True)
    write_tsv(PLANTS / "crops.tsv", rows)
    write_tsv(PLANTS / "textblobs.tsv", blobs)


def panel_source(panel: str) -> tuple[str, float, float]:
    if panel in SPREAD_PANELS:
        return SPREAD_PANELS[panel]
    return WHOLE_PANELS.get(panel, panel), 0.0, 1.0


def load_panel(source: str, x0: float, x1: float) -> tuple[np.ndarray, float]:
    image = Image.open(SCANS / f"{source}.jpg").convert("RGB")
    image = image.crop((round(x0 * image.width), 0, round(x1 * image.width), image.height))
    scale = HEIGHT / image.height
    image = image.resize((round(image.width * scale), HEIGHT), Image.LANCZOS)
    return np.asarray(image), scale


def scan_box(box, scale: float, source: str, x0: float) -> str:
    width = Image.open(SCANS / f"{source}.jpg").width
    offset = round(x0 * width)
    x_0, y_0, x_1, y_1 = box
    return ",".join(str(v) for v in (round(x_0 / scale) + offset, round(y_0 / scale), round(x_1 / scale) + offset, round(y_1 / scale)))


def herbal_crop(folio: str, rgb: np.ndarray, scale: float, source: str, x0: float) -> dict:
    drawing, _ = drawing_mask(rgb)
    boxes, labels = clusters(drawing, HERBAL_GAP)
    sizes = np.bincount(labels.ravel(), minlength=len(boxes) + 1)[1:]
    solid = [i for i in range(len(boxes)) if not thin(boxes[i])]
    largest = max(sizes[i] for i in solid)
    kept = [i for i in solid if sizes[i] >= HERBAL_KEEP * largest]
    box = (
        min(boxes[i][0] for i in kept),
        min(boxes[i][1] for i in kept),
        max(boxes[i][2] for i in kept),
        max(boxes[i][3] for i in kept),
    )
    keep = np.isin(labels, [i + 1 for i in kept])
    path = f"herbal/{folio}.png"
    masked_crop(rgb, keep, box).save(PLANTS / path)
    return crop_row(folio, "herbal", folio, folio, path, box, scale, source, x0)


def thin(box) -> bool:
    width, height = box[2] - box[0], box[3] - box[1]
    return min(width, height) < 40 or max(width, height) > 12 * min(width, height)


def pharma_crops(panel: str, rgb: np.ndarray, scale: float, source: str, x0: float):
    folio = panel.split("_")[0]
    drawing, text = drawing_mask(rgb)
    boxes, labels = clusters(drawing)
    sizes = np.bincount(labels.ravel(), minlength=len(boxes) + 1)[1:]
    rows = []
    names = []
    for index, box in enumerate(boxes):
        crop_id = f"{panel}_{index:02d}"
        usable = sizes[index] >= PHARMA_MIN_PIXELS and not thin(box)
        names.append(f"{index:02d}" if usable else "")
        if not usable:
            continue
        path = f"pharma/{crop_id}.png"
        masked_crop(rgb, labels == index + 1, box).save(PLANTS / path)
        rows.append(crop_row(crop_id, "pharma", folio, panel, path, box, scale, source, x0))
    fine = {int(name) for name in names if name}
    coarse_boxes, coarse_labels = clusters(drawing, COARSE_GAP)
    panel_area = rgb.shape[0] * rgb.shape[1]
    for index, box in enumerate(coarse_boxes):
        members = set(np.unique(labels[coarse_labels == index + 1]) - 1) & fine
        area = (box[2] - box[0]) * (box[3] - box[1])
        if len(members) < 2 or area > COARSE_MAX_AREA * panel_area:
            continue
        crop_id = f"{panel}_m{index:02d}"
        path = f"pharma/{crop_id}.png"
        keep = np.isin(labels, [m + 1 for m in members]) & (coarse_labels == index + 1)
        masked_crop(rgb, keep, box).save(PLANTS / path)
        rows.append(crop_row(crop_id, "pharma_merged", folio, panel, path, box, scale, source, x0))
    overlay = debug_overlay(rgb, drawing, boxes, names)
    overlay_text = np.asarray(overlay).copy()
    blob_boxes = text_blobs(text)
    for x_0, y_0, x_1, y_1 in blob_boxes:
        cv2.rectangle(overlay_text, (x_0, y_0), (x_1, y_1), (0, 160, 0), 2)
    Image.fromarray(overlay_text).save(PLANTS / f"overlay_{panel}.png")
    blobs = [
        {"panel": panel, "folio": folio, "box": ",".join(str(v) for v in box), "width": box[2] - box[0]}
        for box in blob_boxes
    ]
    return rows, blobs


def text_blobs(text: np.ndarray) -> list[tuple[int, int, int, int]]:
    """
    Horizontal runs of text (words joined into line segments).
    """
    joined = cv2.dilate(text.astype(np.uint8), np.ones((5, 31), np.uint8))
    count, labels, stats, _ = cv2.connectedComponentsWithStats(joined)
    boxes = []
    for x, y, w, h, area in stats[1:]:
        if area < 400 or h < 15:
            continue
        boxes.append((int(x), int(y), int(x + w), int(y + h)))
    return sorted(boxes, key=lambda b: (b[1], b[0]))


def crop_row(crop_id, kind, folio, panel, path, box, scale, source, x0) -> dict:
    return {
        "crop_id": crop_id,
        "kind": kind,
        "folio": folio,
        "panel": panel,
        "path": path,
        "box": ",".join(str(v) for v in box),
        "scan": f"{source}.jpg",
        "scan_box": scan_box(box, scale, source, x0),
    }


def write_tsv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
