"""
Rank herbal pages for every pharma crop and validate on the known strong pairs.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/match.py
Page score = max cosine similarity between the pharma crop and any window of the
herbal drawing. "combo" averages the per-crop z-scored clip and dino page scores.
"""

import csv
import numpy as np
from pathlib import Path

PLANTS = Path("plants")
FEATURES = ("clip", "dino", "baseline", "combo")
VALIDATION = {
    "f102r1_13": "f37v",
    "f102r1_15": "f1v",
    "f102r2_00": "f47v",
    "f102r2_02": "f32v",
    "f102r2_m09": "f18v",
    "f102r2_15": "f23r",
    "f102v1_16": "f19r",
    "f89v2_09": "f48v",
    "f89v2_m13": "f48r",
}


def main() -> None:
    crops, pages, scores = load_scores()
    for feature in FEATURES:
        ranks = validation_ranks(crops, pages, scores[feature])
        print(f"{feature:9s} median {np.median(list(ranks.values())):6.1f}  ", " ".join(f"{v}" for v in ranks.values()))
    print("pages:", len(pages), "chance median ~", (len(pages) + 1) / 2)


def load_scores() -> tuple[list[str], list[str], dict[str, np.ndarray]]:
    """
    Return pharma crop ids, herbal page ids and {feature: crops x pages score matrix}.
    """
    rows = list(csv.DictReader((PLANTS / "crops.tsv").open(), delimiter="\t"))
    kinds = {row["crop_id"]: row["kind"] for row in rows}
    data = np.load(PLANTS / "embeddings.npz")
    owners = data["owners"]
    pages = [row["crop_id"] for row in rows if row["kind"] == "herbal"]
    crops = [row["crop_id"] for row in rows if row["kind"] != "herbal"]
    crop_index = {owner: i for i, owner in enumerate(owners) if kinds[owner] != "herbal"}
    page_windows = [np.nonzero(owners == page)[0] for page in pages]
    scores = {}
    for feature in ("clip", "dino", "baseline"):
        vectors = data[feature]
        similarity = vectors[[crop_index[c] for c in crops]] @ vectors.T
        scores[feature] = np.stack([similarity[:, windows].max(axis=1) for windows in page_windows], axis=1)
    scores["combo"] = (zscore(scores["clip"]) + zscore(scores["dino"])) / 2
    return crops, pages, scores


def zscore(matrix: np.ndarray) -> np.ndarray:
    return (matrix - matrix.mean(axis=1, keepdims=True)) / matrix.std(axis=1, keepdims=True)


def validation_ranks(crops, pages, matrix) -> dict[str, int]:
    ranks = {}
    for crop, page in VALIDATION.items():
        row = matrix[crops.index(crop)]
        ranks[crop] = int((row > row[pages.index(page)]).sum()) + 1
    return ranks


if __name__ == "__main__":
    main()
