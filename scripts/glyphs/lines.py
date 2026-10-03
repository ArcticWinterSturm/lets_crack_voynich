"""
Straightened ink strips of whole text lines paired with the EVA tokens of the line.

Unlike words.py this does not cut words: the line-level HMM (linehmm.py) places words and
glyphs jointly. `?` and rare `@NNN` glyphs become the wildcard token `*`; lines with other
uncertainty markers are dropped.

Built by build_lines.py.
"""

from __future__ import annotations

import re
import pickle
import numpy as np
from pathlib import Path
from dataclasses import dataclass
from glyphs.eva_text import LOCUS
from glyphs.eva_text import PAGE_VAR
from glyphs.align import TRANSCRIPTION
from glyphs.eva_text import PAGE_HEADER
from glyphs.segment import segment_page
from glyphs.eva_text import INLINE_COMMENT
from glyphs.eva_text import PARAGRAPH_TAGS
from glyphs.blocks import segment_page_blocks
from glyphs.align import remove_small_components

CACHE = Path("scans/lines.pkl")
RARE_GLYPH = re.compile(r"@\d+|\?")
ALTERNATIVES = re.compile(r"\[[^\]]*\]")
LIGATURE = re.compile(r"\{([^}]*)\}")
BAD_MARKER = re.compile(r"[\[\]{}<>!*%$'\-=&]")
WILDCARD = "*"


@dataclass
class LineData:
    page: str
    scribe: str
    number: int
    words: list[str]
    gaps: list[str]
    packed: np.ndarray
    shape: tuple[int, int]
    method: str = ""

    @property
    def strip(self) -> np.ndarray:
        bits = np.unpackbits(self.packed, axis=1)[:, : self.shape[1]]
        return bits.reshape(self.shape)


def load_lines() -> list[LineData]:
    return pickle.loads(CACHE.read_bytes())


def scan_name(folio: str) -> str:
    return re.sub(r"(?<=[rv])\d$", "", folio) if re.fullmatch(r"f\d+[rv]\d", folio) else folio


def read_tokenized_lines(page: str) -> tuple[list[tuple[str, int, list[str] | None, list[str]]], list[bool]]:
    rows, starts = [], []
    scribe = "?"
    for raw in TRANSCRIPTION.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            scribe = dict(PAGE_VAR.findall(header.group(2))).get("H", "?")
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(1) != page or locus.group(4) != "P":
            continue

        starts.append("<%>" in locus.group(6))
        rows.append((scribe, int(locus.group(2))) + tokenize(locus.group(6)))

    return rows, starts


def tokenize(text: str) -> tuple[list[str] | None, list[str]]:
    text = PARAGRAPH_TAGS.sub("", INLINE_COMMENT.sub("", text)).strip()
    text = re.sub(r"[-=]+$", "", text)
    text = text.replace("<->", ".")
    text = LIGATURE.sub(r"\1", ALTERNATIVES.sub(WILDCARD, text))
    text = RARE_GLYPH.sub(WILDCARD, text)
    if BAD_MARKER.search(text.replace(WILDCARD, "")):
        return None, []

    pieces = re.split(r"([.,])", text)
    words = [piece for piece in pieces[0::2] if piece]
    gaps = [piece for word, piece in zip(pieces[0::2], pieces[1::2]) if word][: max(len(words) - 1, 0)]
    if not all(re.fullmatch(r"[a-z*]+", word) for word in words):
        return None, []

    return words, gaps


def paragraph_sizes(starts: list[bool]) -> list[int]:
    sizes = []
    for index, starts_here in enumerate(starts):
        if starts_here or index == 0:
            sizes.append(0)

        sizes[-1] += 1

    return sizes


def build_page_lines(page: str, method: str) -> list[LineData]:
    rows, starts = read_tokenized_lines(page)
    if method == "blocks":
        segmentation, traced = segment_page_blocks(scan_name(page), paragraph_sizes(starts))
    else:
        segmentation = segment_page(scan_name(page), len(rows))
        traced = list(range(len(rows))) if len(segmentation.curves) == len(rows) else []

    if segmentation is None:
        return []

    lines = []
    for index, row in enumerate(traced):
        scribe, number, words, gaps = rows[row]
        if not words:
            continue

        strip = remove_small_components(segmentation.line_strip(index))
        lines.append(LineData(page, scribe, number, words, gaps, np.packbits(strip, axis=1), strip.shape, method))

    print(page, method, len(lines), "of", len(rows), "lines usable,", len(traced), "traced", flush=True)
    return lines
