"""
Embed plant crops with CLIP, DINOv2 and a colour/shape baseline.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/embed.py
Reads plants/crops.tsv, writes plants/embeddings.npz. Herbal crops are embedded as
the full drawing plus vertical bands, because a pharma fragment is often only the
root or the top of the herbal plant.
"""

import csv
import cv2
import timm
import torch
import numpy as np
import open_clip
from PIL import Image
from pathlib import Path

PLANTS = Path("plants")
BAND_FRACTIONS = (1 / 3, 1 / 2, 2 / 3)
BAND_STEP = 1 / 6
CLIP_PROMPTS = (
    "a drawing of a jar",
    "a drawing of a decorated container or vase",
    "handwritten text",
    "a drawing of a plant",
    "a drawing of a root",
    "a drawing of leaves",
)


def main() -> None:
    torch.set_num_threads(8)
    rows = list(csv.DictReader((PLANTS / "crops.tsv").open(), delimiter="\t"))
    items = []
    for row in rows:
        image = Image.open(PLANTS / row["path"]).convert("RGB")
        windows = herbal_windows(image) if row["kind"] == "herbal" else [image]
        items += [(row["crop_id"], window) for window in windows]
    print(len(rows), "crops", len(items), "windows", flush=True)
    owners = np.array([crop_id for crop_id, _ in items])
    images = [square(window) for _, window in items]
    clip_model, _, clip_preprocess = open_clip.create_model_and_transforms("ViT-B-32", pretrained="laion2b_s34b_b79k")
    clip_vectors = embed(lambda batch: clip_model.encode_image(batch), clip_preprocess, images)
    tokenizer = open_clip.get_tokenizer("ViT-B-32")
    with torch.no_grad():
        text = clip_model.encode_text(tokenizer(list(CLIP_PROMPTS))).numpy()
    dino_model = timm.create_model("vit_small_patch14_dinov2.lvd142m", pretrained=True, num_classes=0, img_size=224).eval()
    dino_config = timm.data.resolve_data_config({}, model=dino_model)
    dino_config["input_size"] = (3, 224, 224)
    dino_vectors = embed(dino_model, timm.data.create_transform(**dino_config), images)
    baseline_vectors = np.stack([baseline(image) for image in images])
    np.savez(
        PLANTS / "embeddings.npz",
        owners=owners,
        clip=normalise(clip_vectors),
        dino=normalise(dino_vectors),
        baseline=normalise(baseline_vectors),
        clip_text=normalise(text),
        prompts=np.array(CLIP_PROMPTS),
    )


def herbal_windows(image: Image.Image) -> list[Image.Image]:
    windows = [image]
    for fraction in BAND_FRACTIONS:
        top = 0.0
        while top + fraction <= 1.0 + 1e-6:
            window = image.crop((0, round(top * image.height), image.width, round((top + fraction) * image.height)))
            windows.append(tighten(window))
            top += BAND_STEP
    return windows


def tighten(image: Image.Image) -> Image.Image:
    ink = (np.asarray(image) < 250).any(axis=-1)
    if ink.sum() < 50:
        return image
    ys, xs = ink.nonzero()
    return image.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))


def square(image: Image.Image) -> Image.Image:
    side = max(image.size)
    canvas = Image.new("RGB", (side, side), (255, 255, 255))
    canvas.paste(image, ((side - image.width) // 2, (side - image.height) // 2))
    return canvas.resize((224, 224), Image.LANCZOS)


def embed(model, preprocess, images: list[Image.Image], batch_size: int = 64) -> np.ndarray:
    vectors = []
    with torch.no_grad():
        for start in range(0, len(images), batch_size):
            batch = torch.stack([preprocess(image) for image in images[start : start + batch_size]])
            vectors.append(model(batch).numpy())
            print("  embedded", start + len(batch), flush=True)
    return np.concatenate(vectors)


def baseline(image: Image.Image) -> np.ndarray:
    """
    Hue/saturation histogram of drawn pixels plus a 16x16 occupancy grid.
    """
    rgb = np.asarray(image)
    ink = (rgb < 245).any(axis=-1)
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    hist = cv2.calcHist([hsv], [0, 1], ink.astype(np.uint8), [12, 4], [0, 180, 0, 256]).ravel()
    hist = hist / (hist.sum() + 1e-6)
    grid = cv2.resize(ink.astype(np.float32), (16, 16), interpolation=cv2.INTER_AREA).ravel()
    grid = grid / (np.linalg.norm(grid) + 1e-6)
    return np.concatenate([np.sqrt(hist), 0.7 * grid])


def normalise(vectors: np.ndarray) -> np.ndarray:
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


if __name__ == "__main__":
    main()
