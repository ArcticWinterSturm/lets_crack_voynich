"""
The labels of the manuscript (RemoteFox, 2 Oct 2026): every folio with labels as pages of lines of words read from
the transcription (read, Page, Line, Word), the scans they stand on (SCANS) and the shortest label kept (MINIMUM).
Taken verbatim from label_pages.py in phase 1b of the refactor.
"""

from __future__ import annotations

import re
from lines import GLYPHS
from pathlib import Path
from q_marker import LOCUS
from dataclasses import field
from q_marker import PAGE_VAR
from q_marker import tokenize
from q_marker import PAGE_HEADER
from dataclasses import dataclass

SCANS = {
    "f67r1": ["f67r"], "f67r2": ["f67r"], "f67v1": ["f67v"], "f67v2": ["f67v"],
    "f68r1": ["f68r"], "f68r2": ["f68r"], "f68r3": ["f68r"], "f68v1": ["f68v"], "f68v2": ["f68v"], "f68v3": ["f68v"],
    "f69v": ["f70r"],
    "f70v1": ["c_70v_part"], "f70v2": ["c_70v_part"],
    "f71v": ["c_71v_and_72r"], "f72r1": ["c_71v_and_72r"], "f72r2": ["c_71v_and_72r"], "f72r3": ["c_71v_and_72r"],
    "f72v1": ["c_72v_part"], "f72v2": ["c_72v_part"], "f72v3": ["c_72v_part"],
    "fRos": ["c_85v_and_86r_foldout"],
    "f85r1": ["c_85r_part_part_of_85_86_foldout"],
    "f85r2": ["c_85r_part_86v_part_part_of_85_86_foldout"], "f86v4": ["c_85r_part_86v_part_part_of_85_86_foldout"],
    "f86v6": ["c_85r_part_86v_part_part_of_85_86_foldout"],
    "f86v5": ["c_86v_part_part_of_85_86_foldout"], "f86v3": ["c_86v_part_part_of_85_86_foldout"],
    "f88v": ["c_88v_and_89r"], "f89r1": ["c_88v_and_89r"], "f89r2": ["c_88v_and_89r"],
    "f89v1": ["c_89v_part_and_90r", "c_89v_part"], "f89v2": ["c_89v_part", "c_89v_part_and_90r"],
    "f90r1": ["c_89v_part_and_90r"], "f90r2": ["c_89v_part_and_90r"],
    "f100v": ["c_100v_and_101r"], "f101r": ["c_100v_and_101r"],
    "f101v": ["c_101v_part", "c_101v_part_and_102r"],
    "f102r1": ["c_101v_part_and_102r"], "f102r2": ["c_101v_part_and_102r"], "f102v1": ["c_102v_part"],
    "f102v2": ["c_102v_part_2"],
    "f90v1": ["c_90v_part"], "f90v2": ["f90r"],
    "f94v": ["c_94v_and_95r"], "f95r1": ["c_94v_and_95r"], "f95r2": ["c_94v_and_95r"],
    "f95v2": ["c_95v_part"],
}
MINIMUM = 3
Word = tuple[str, ...]


@dataclass
class Line:
    locus: str
    kind: str
    words: list[Word]


@dataclass
class Page:
    name: str
    section: str
    hand: str
    sheet: str
    lines: list[Line] = field(default_factory=list)


def read(source: Path = Path("ZL3b-n.txt")) -> dict[str, Page]:
    pages = {}
    page = None
    for raw in source.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = dict(PAGE_VAR.findall(header.group(2)))
            page = Page(header.group(1), variables.get("I", "?"), variables.get("H", "?"), variables.get("Q", "?") + variables.get("B", "?"))
            pages[page.name] = page
            continue
        locus = LOCUS.match(raw)
        if not locus or page is None:
            continue
        words = [tuple(GLYPHS.findall(w)) for w in tokenize(re.sub(r"<![^>]*>", "", locus.group(6))) if w and "?" not in w]
        page.lines.append(Line(f"{locus.group(1)}.{locus.group(2)}", locus.group(4) + locus.group(5), [w for w in words if w]))
    return pages
