"""
Shared reading for the second count of the report 'prvni_radek' (my own, written before opening the first
agent's scripts). Text of paragraphs from corpus.paragraph_tokens(), raw EVA as written, glyphs by
lines.GLYPHS; nothing merged.
"""

from __future__ import annotations

import json
import corpus
from lines import GLYPHS
from pathlib import Path
from dataclasses import dataclass

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
TALL = ("k", "t", "p", "f")
BENCHED = ("ckh", "cth", "cph", "cfh")
BENCH = ("ch", "sh")


@dataclass
class TextLine:
    page: str
    locus: str
    hand: str
    words: list[tuple[str, ...]]
    written: list[str]
    first: bool
    place: int = 0
    length: int = 0


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def paragraphs(keep_unreadable: bool = False, keep_rare: bool = True) -> list[list[TextLine]]:
    out = []
    for paragraph in corpus.paragraph_tokens():
        lines = []
        for line in paragraph:
            kept = [t for t in line if (keep_unreadable or t.noise != "unreadable") and (keep_rare or t.noise != "rare")]
            if kept:
                lines.append(TextLine(kept[0].page, kept[0].locus, kept[0].hand, [glyphs(t.written) for t in kept], [t.written for t in kept], False))
        if lines:
            lines[0].first = True
            for place, line in enumerate(lines):
                line.place, line.length = place, len(lines)
            out.append(lines)
    return out


def pack() -> dict:
    return json.loads(PACK.read_text())
