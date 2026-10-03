"""
Segment plant drawings from page scans.

Foreground = pixels whose Lab colour differs from a smooth parchment background
estimated from parchment-like pixels only. Components after a small dilation are
text words (short and thin-stroked) or drawing parts (tall, or containing thick
painted areas). Drawing parts closer than MERGE_GAP form one cluster.
"""

import cv2
import numpy as np
from PIL import Image

WIDTH = 1500
DELTA_E = 14.0
TEXT_HEIGHT = 110
THICK = 7
THICK_MIN = 300
MIN_AREA = 900
JOIN = 3
MERGE_GAP = 12
EDGE = 0.08
EDGE_STRIP = 0.06
BORDER_ZONE = 70
BORDER_SPAN = 0.4


def load_page(path) -> np.ndarray:
    image = Image.open(path).convert("RGB")
    height = round(image.height * WIDTH / image.width)
    return np.asarray(image.resize((WIDTH, height), Image.LANCZOS))


def page_mask(rgb: np.ndarray) -> np.ndarray:
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    bright = (cv2.GaussianBlur(gray, (0, 0), 15) > 120).astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(bright)
    largest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    mask = (labels == largest).astype(np.uint8)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    filled = np.zeros_like(mask)
    cv2.drawContours(filled, contours, -1, 1, cv2.FILLED)
    filled = cv2.morphologyEx(filled, cv2.MORPH_CLOSE, np.ones((151, 151), np.uint8))
    return cv2.erode(filled, np.ones((61, 61), np.uint8), borderType=cv2.BORDER_CONSTANT, borderValue=0) > 0


def foreground(rgb: np.ndarray) -> np.ndarray:
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    lab[..., 0] *= 100 / 255
    lab[..., 1:] -= 128
    page = page_mask(rgb)
    size = (rgb.shape[1] // 8, rgb.shape[0] // 8)
    small = cv2.resize(lab, size, interpolation=cv2.INTER_AREA)
    small_page = cv2.resize(page.astype(np.uint8), size, interpolation=cv2.INTER_NEAREST) > 0
    background = np.broadcast_to(np.median(small[small_page], axis=0), small.shape)
    for _ in range(2):
        distance = np.linalg.norm(small - background, axis=-1)
        parchment = (small_page & (distance < DELTA_E * 0.6)).astype(np.float32)
        weight = cv2.GaussianBlur(parchment, (0, 0), 10) + 1e-6
        background = np.stack(
            [cv2.GaussianBlur(small[..., i] * parchment, (0, 0), 10) / weight for i in range(3)], axis=-1
        )
    background = cv2.resize(background, (rgb.shape[1], rgb.shape[0]), interpolation=cv2.INTER_LINEAR)
    fg = (np.linalg.norm(lab - background, axis=-1) > DELTA_E) & page
    return strip_border(fg, page)


def strip_border(fg: np.ndarray, page: np.ndarray) -> np.ndarray:
    """
    Cut page-edge discolouration: components touching the page boundary and spanning
    more than BORDER_SPAN of the panel lose their pixels within BORDER_ZONE of the edge.
    """
    page8 = page.astype(np.uint8)
    rim = page & ~(cv2.erode(page8, np.ones((11, 11), np.uint8), borderType=cv2.BORDER_CONSTANT, borderValue=0) > 0)
    zone = page & ~(cv2.erode(page8, np.ones((2 * BORDER_ZONE, 2 * BORDER_ZONE), np.uint8), borderType=cv2.BORDER_CONSTANT, borderValue=0) > 0)
    grown = cv2.dilate(fg.astype(np.uint8), np.ones((7, 7), np.uint8))
    count, labels, stats, _ = cv2.connectedComponentsWithStats(grown)
    touching = np.zeros(count, bool)
    touching[np.unique(labels[rim & (grown > 0)])] = True
    wide = (stats[:, cv2.CC_STAT_WIDTH] > BORDER_SPAN * fg.shape[1]) | (stats[:, cv2.CC_STAT_HEIGHT] > BORDER_SPAN * fg.shape[0])
    border = (touching & wide)[labels] & (labels > 0)
    return fg & ~(border & zone)


def drawing_mask(rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Return (drawing mask, text mask).
    """
    fg = foreground(rgb).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    joined = cv2.dilate(fg, np.ones((JOIN, JOIN), np.uint8))
    count, labels, stats, _ = cv2.connectedComponentsWithStats(joined)
    thick = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((THICK, THICK), np.uint8)) > 0
    thick_count = np.bincount(labels.ravel(), weights=thick.ravel(), minlength=count)
    keep = np.zeros(count, bool)
    for index in range(1, count):
        x, y, w, h, area = stats[index]
        if area < MIN_AREA or (w < EDGE_STRIP * fg.shape[1] and h > 8 * w):
            continue
        keep[index] = h > TEXT_HEIGHT or thick_count[index] > THICK_MIN
    text = ~keep[labels] & (labels > 0) & (fg > 0)
    return keep[labels] & (fg > 0), text


def clusters(drawing: np.ndarray, gap: int = MERGE_GAP) -> tuple[list[tuple[int, int, int, int]], np.ndarray]:
    """
    Return cluster boxes (x0, y0, x1, y1) and a label map (box index + 1, 0 = none).
    """
    grown = cv2.dilate(drawing.astype(np.uint8), np.ones((gap, gap), np.uint8))
    count, labels, stats, _ = cv2.connectedComponentsWithStats(grown)
    width = drawing.shape[1]
    kept = []
    for index in range(1, count):
        x, y, w, h, area = stats[index]
        if area < MIN_AREA or x + w < EDGE * width or x > (1 - EDGE) * width:
            continue
        kept.append(index)
    kept.sort(key=lambda i: (stats[i][1], stats[i][0]))
    remap = np.zeros(count, np.int32)
    for order, index in enumerate(kept, start=1):
        remap[index] = order
    boxes = [(int(s[0]), int(s[1]), int(s[0] + s[2]), int(s[1] + s[3])) for s in stats[kept]]
    return boxes, np.where(drawing, remap[labels], 0)


def masked_crop(rgb: np.ndarray, keep: np.ndarray, box, pad: int = 8) -> Image.Image:
    x0, y0, x1, y1 = box
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(rgb.shape[1], x1 + pad), min(rgb.shape[0], y1 + pad)
    region = rgb[y0:y1, x0:x1].copy()
    grown = cv2.dilate(keep[y0:y1, x0:x1].astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    region[~grown] = 255
    return Image.fromarray(region)


def debug_overlay(rgb: np.ndarray, drawing: np.ndarray, boxes, names=None) -> Image.Image:
    overlay = rgb.copy()
    overlay[drawing] = (overlay[drawing] * 0.4 + np.array([255, 0, 255]) * 0.6).astype(np.uint8)
    for index, (x0, y0, x1, y1) in enumerate(boxes):
        cv2.rectangle(overlay, (x0, y0), (x1, y1), (0, 0, 255), 3)
        name = str(index) if names is None else names[index]
        cv2.putText(overlay, name, (x0 + 4, y0 + 30), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 3)
    return Image.fromarray(overlay)
