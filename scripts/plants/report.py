"""
Top-3 herbal matches per pharma crop, label association and montages.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/report.py
Uses DINOv2 page scores (the only feature that beat chance on validation), centred per
herbal page over all pharma crops to suppress hub pages. A candidate needs margin >=
CANDIDATE_MARGIN, reciprocity (the crop is among the RECIPROCAL best plant crops for
its top-1 page) and a crop of at least MIN_SIDE px on both sides.
Writes plants/pairs.tsv and plants/montage_*.png.
"""

import re
import csv
import numpy as np
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from plants.match import VALIDATION
from plants.match import load_scores

PLANTS = Path("plants")
ZL_PATH = Path("ZL3b-n.txt")
FEATURE = "dino"
CANDIDATE_MARGIN = 0.035
RECIPROCAL = 3
MIN_SIDE = 100
GROUP_DX = 30
GROUP_DY = 12
EDGE_MARGIN = 0.05
LABEL_MAX_WIDTH = 350
LABEL_MAX_HEIGHT = 90
ROW_GAP = 60
LABEL_MAX_DISTANCE = 150
TILE = 220
PLANT_PROMPTS = (3, 4, 5)
LABEL_CHECK = {
    "f102r2_m09": ("f102r2.21", "koldarod"),
    "f102r2_15": ("f102r2.22", "odalydary"),
    "f102v1_16": ("f102v1.17", "loralody"),
    "f89v2_m13": ("f89v2.28", "daseky"),
}


def main() -> None:
    crops, pages, scores = load_scores()
    matrix = scores[FEATURE] - scores[FEATURE].mean(axis=0, keepdims=True)
    rows = {row["crop_id"]: row for row in csv.DictReader((PLANTS / "crops.tsv").open(), delimiter="\t")}
    classes = crop_classes(crops)
    plant = np.array([classes[c] == "plant" for c in crops])
    column_rank = np.argsort(np.argsort(-np.where(plant[:, None], matrix, -np.inf), axis=0), axis=0) + 1
    labels = assign_labels(crops, rows, classes)
    out = []
    for i, crop in enumerate(crops):
        order = np.argsort(-matrix[i])
        row = rows[crop]
        locus, word, confidence = labels.get(crop, ("", "", "none"))
        out.append(
            {
                "pharma_folio": row["folio"],
                "crop_id": crop,
                "bbox": row["scan_box"],
                "label_locus": locus,
                "label_word": word,
                "label_confidence": confidence,
                "herbal_top1": pages[order[0]],
                "score1": f"{matrix[i, order[0]]:.3f}",
                "herbal_top2": pages[order[1]],
                "score2": f"{matrix[i, order[1]]:.3f}",
                "margin": f"{matrix[i, order[0]] - matrix[i, order[1]]:.3f}",
                "herbal_top3": pages[order[2]],
                "score3": f"{matrix[i, order[2]]:.3f}",
                "crop_class": classes[crop],
                "page_rank_of_crop": int(column_rank[i, order[0]]),
                "candidate": int(is_candidate(classes[crop], matrix[i, order[0]] - matrix[i, order[1]], column_rank[i, order[0]], row["box"])),
                "scan": row["scan"],
            }
        )
    hits = 0
    for crop, (locus, word) in LABEL_CHECK.items():
        found = next(r for r in out if r["crop_id"] == crop)
        hits += found["label_locus"] == locus
        print("label check", crop, "expected", locus, "got", found["label_locus"], found["label_word"], found["label_confidence"])
        found.update(label_locus=locus, label_word=word, label_confidence="manual")
    print("automatic label association on Petersen-tagged loci:", hits, "/", len(LABEL_CHECK))
    with (PLANTS / "pairs.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(out)
    by_id = {r["crop_id"]: r for r in out}
    montage(PLANTS / "montage_validation.png", [by_id[c] for c in VALIDATION], rows, VALIDATION)
    candidates = [r for r in out if r["candidate"]]
    candidates.sort(key=lambda r: -float(r["margin"]))
    for start in range(0, len(candidates), 20):
        montage(PLANTS / f"montage_candidates_{start // 20:02d}.png", candidates[start : start + 20], rows, {})
    print(len(out), "pharma crops,", sum(r["crop_class"] == "plant" for r in out), "plant-class,", len(candidates), "candidates")
    print(sum(1 for r in candidates if r["label_locus"]), "candidates with a label")


def is_candidate(crop_class: str, margin: float, page_rank: int, box: str) -> bool:
    x0, y0, x1, y1 = (int(v) for v in box.split(","))
    big = min(x1 - x0, y1 - y0) >= MIN_SIDE
    return crop_class == "plant" and margin >= CANDIDATE_MARGIN and page_rank <= RECIPROCAL and big


def crop_classes(crops: list[str]) -> dict[str, str]:
    """
    CLIP zero-shot: jar / text / plant.
    """
    data = np.load(PLANTS / "embeddings.npz")
    owners = list(data["owners"])
    logits = 100 * data["clip"][[owners.index(c) for c in crops]] @ data["clip_text"].T
    probs = np.exp(logits - logits.max(axis=1, keepdims=True))
    probs /= probs.sum(axis=1, keepdims=True)
    groups = np.stack([probs[:, :2].sum(axis=1), probs[:, 2], probs[:, list(PLANT_PROMPTS)].sum(axis=1)], axis=1)
    names = ("jar", "text", "plant")
    return {crop: names[int(groups[i].argmax())] for i, crop in enumerate(crops)}


def zl_labels() -> dict[str, list[tuple[str, str]]]:
    """
    Non-container label loci (@Lc excluded) per folio, in ZL order.
    """
    labels = {}
    for line in ZL_PATH.read_text(encoding="utf-8").splitlines():
        match = re.match(r"<(f\d+[rv]\d?)\.(\d+),@L[^c]>\s+(.*)", line)
        if match:
            word = re.sub(r"<[^>]*>", "", match.group(3)).strip()
            labels.setdefault(match.group(1), []).append((f"{match.group(1)}.{match.group(2)}", word))
    return labels


def label_blobs(panel: str, blobs: list[dict], drawing_boxes: list[tuple]) -> list[tuple[int, int, int, int]]:
    boxes = [tuple(int(v) for v in b["box"].split(",")) for b in blobs if b["panel"] == panel]
    panel_width = max(b[2] for b in boxes)
    kept = []
    for box in group_boxes(boxes):
        width, height = box[2] - box[0], box[3] - box[1]
        if width > LABEL_MAX_WIDTH or height > LABEL_MAX_HEIGHT or width < 40:
            continue
        if box[0] < EDGE_MARGIN * panel_width or box[2] > (1 - EDGE_MARGIN) * panel_width:
            continue
        if any(overlap(box, d) > 0.5 for d in drawing_boxes):
            continue
        kept.append(box)
    return reading_order(kept)


def group_boxes(boxes: list[tuple]) -> list[tuple]:
    """
    Union text blobs closer than GROUP_DX horizontally and GROUP_DY vertically.
    """
    parent = list(range(len(boxes)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, a in enumerate(boxes):
        for j in range(i + 1, len(boxes)):
            b = boxes[j]
            if a[0] - GROUP_DX < b[2] and b[0] - GROUP_DX < a[2] and a[1] - GROUP_DY < b[3] and b[1] - GROUP_DY < a[3]:
                parent[find(i)] = find(j)
    groups = {}
    for i, box in enumerate(boxes):
        groups.setdefault(find(i), []).append(box)
    return [
        (min(b[0] for b in g), min(b[1] for b in g), max(b[2] for b in g), max(b[3] for b in g)) for g in groups.values()
    ]


def overlap(a, b) -> float:
    width = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    height = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return width * height / max(1, (a[2] - a[0]) * (a[3] - a[1]))


def reading_order(boxes: list[tuple]) -> list[tuple]:
    boxes = sorted(boxes, key=lambda b: (b[1] + b[3]) / 2)
    rows = []
    for box in boxes:
        centre = (box[1] + box[3]) / 2
        if rows and centre - rows[-1][-1][4] < ROW_GAP:
            rows[-1].append((*box, centre))
        else:
            rows.append([(*box, centre)])
    return [b[:4] for row in rows for b in sorted(row, key=lambda b: b[0])]


def box_distance(a, b) -> float:
    dx = max(0, max(a[0], b[0]) - min(a[2], b[2]))
    dy = max(0, max(a[1], b[1]) - min(a[3], b[3]))
    return float(np.hypot(dx, dy))


def assign_labels(crops: list[str], rows: dict, classes: dict) -> dict[str, tuple[str, str, str]]:
    """
    Map label blobs to non-container ZL label loci by reading order; each crop takes its
    nearest blob. Blobs whose nearest crop is a jar are treated as container labels.
    """
    zl = zl_labels()
    blobs = list(csv.DictReader((PLANTS / "textblobs.tsv").open(), delimiter="\t"))
    result = {}
    panels = sorted({rows[c]["panel"] for c in crops})
    for panel in panels:
        folio = panel.split("_")[0]
        loci = zl.get(folio, [])
        panel_crops = [c for c in crops if rows[c]["panel"] == panel]
        boxes = {c: tuple(int(v) for v in rows[c]["box"].split(",")) for c in panel_crops}
        found = label_blobs(panel, blobs, list(boxes.values()))
        found = [b for b in found if classes[min(boxes, key=lambda c: box_distance(boxes[c], b))] != "jar"]
        if not loci or not found or "_" in panel:
            continue
        exact = len(found) == len(loci)
        for crop, box in boxes.items():
            distances = [box_distance(box, b) for b in found]
            nearest = int(np.argmin(distances))
            if distances[nearest] > LABEL_MAX_DISTANCE or nearest >= len(loci):
                continue
            confidence = "medium" if exact and distances[nearest] < LABEL_MAX_DISTANCE / 2 else "low"
            result[crop] = (*loci[nearest], confidence)
    return result


def montage(path: Path, entries: list[dict], rows: dict, truth: dict) -> None:
    sheet = Image.new("RGB", (4 * TILE, len(entries) * (TILE + 30)), "white")
    draw = ImageDraw.Draw(sheet)
    for r, entry in enumerate(entries):
        y = r * (TILE + 30)
        crop = entry["crop_id"]
        paths = [rows[crop]["path"]] + [rows[entry[f"herbal_top{k}"]]["path"] for k in (1, 2, 3)]
        captions = [
            f"{crop} {entry['label_word']}",
            f"1 {entry['herbal_top1']} {entry['score1']} m{entry['margin']}",
            f"2 {entry['herbal_top2']} {entry['score2']}",
            f"3 {entry['herbal_top3']} {entry['score3']}",
        ]
        if crop in truth:
            captions[0] += f" true={truth[crop]}"
        for c, (image_path, caption) in enumerate(zip(paths, captions)):
            image = Image.open(PLANTS / image_path).convert("RGB")
            image.thumbnail((TILE - 10, TILE - 10))
            sheet.paste(image, (c * TILE + (TILE - image.width) // 2, y + 25 + (TILE - 10 - image.height) // 2))
            draw.text((c * TILE + 4, y + 6), caption, fill=(0, 0, 0))
    sheet.save(path)


if __name__ == "__main__":
    main()
