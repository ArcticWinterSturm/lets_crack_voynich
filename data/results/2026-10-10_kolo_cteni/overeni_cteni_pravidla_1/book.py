"""
The whole transcription locus by locus with the rare signs kept.

label_pages.read() drops every word that holds a rare sign, which makes two single signs look like
neighbours when a numbered sign stood between them. Here a rare sign (@169; and the like) is one sign named
by its number, so runs of single signs can be found as they stand. Nothing else differs from the project's
tokenizer: first reading of [a:b], braces and apostrophes taken off, <-> is a break.
"""

from __future__ import annotations

import re
from lines import GLYPHS
from pathlib import Path
from q_marker import LOCUS
from q_marker import INLINE_TAG
from q_marker import ALTERNATIVE
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from q_marker import INLINE_COMMENT

RARE = re.compile(r"@(\d+);")
PRIVATE = 0xE000

Item = tuple[str, ...]


@dataclass
class Locus:
    page: str
    name: str
    kind: str
    items: list[Item]


def read_loci(source: Path = Path("ZL3b-n.txt"), comma_breaks: bool = True) -> list[Locus]:
    """
    Every locus of the transcription as a list of items cut into signs.

    Args:
        source: IVTFF file in EVA.
        comma_breaks: Take the uncertain space (comma) as a break between items; otherwise it joins.

    Returns:
        Loci in the order of the book.
    """
    loci = []
    page = ""
    for raw in source.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page = header.group(1)
            continue

        locus = LOCUS.match(raw)
        if not locus or not page:
            continue

        loci.append(Locus(page, f"{locus.group(1)}.{locus.group(2)}", locus.group(4) + locus.group(5), items_of(locus.group(6), comma_breaks)))

    return loci


def items_of(text: str, comma_breaks: bool) -> list[Item]:
    text = INLINE_COMMENT.sub("", text)
    text = text.replace("<->", ".").replace("<~>", ".")
    text = INLINE_TAG.sub("", text)
    text = ALTERNATIVE.sub(r"\1", text)
    text = RARE.sub(lambda found: chr(PRIVATE + int(found.group(1))), text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    if not comma_breaks:
        text = text.replace(",", "")

    return [tuple(sign_name(g) for g in GLYPHS.findall(word)) for word in re.split(r"[.,]", text) if word]


def sign_name(glyph: str) -> str:
    if len(glyph) == 1 and ord(glyph) >= PRIVATE:
        return str(ord(glyph) - PRIVATE)

    return glyph


def single_sign_runs(items: list[Item]) -> list[list[str]]:
    """Maximal runs of items that are one sign each, in the order they stand."""
    runs: list[list[str]] = []
    open_run = False
    for item in items:
        if len(item) != 1:
            open_run = False
            continue

        if open_run:
            runs[-1].append(item[0])
        else:
            runs.append([item[0]])
            open_run = True

    return runs
