from __future__ import annotations

import re
import sys
from pathlib import Path
from dataclasses import dataclass

PAGE_HEADER = re.compile(r"^<(f\w+)>\s+<!(.*)>")
LOCUS = re.compile(r"^<(f\w+)\.(\d+),(.)(.)(.)>\s*(.*)$")
PAGE_VAR = re.compile(r"\$(\w)=(\w)")
INLINE_COMMENT = re.compile(r"<![^>]*>")
PARAGRAPH_TAGS = re.compile(r"<[%$]>")
UNCERTAIN = re.compile(r"[?@\[\]{}<>!*%$'\-=]")
EVA_GLYPHS = re.compile(r"[a-z]")


@dataclass
class EvaLine:
    page: str
    number: int
    scribe: str
    words: list[str]
    gaps: list[str]
    clean: bool

    @property
    def glyph_count(self) -> int:
        return sum(len(word) for word in self.words)


def main() -> None:
    page = sys.argv[1]
    for line in read_page_lines(Path("ZL3b-n.txt"), page):
        print(line.number, line.clean, line.words, "".join(line.gaps))


def read_page_lines(transcription: Path, page: str) -> list[EvaLine]:
    """
    Read paragraph lines (locus type P) of one page.

    Args:
        transcription: Path to ZL3b in IVTFF.
        page: Folio name, e.g. `f103r`.

    Returns:
        Lines in order, each with words, the space kind after each word
        (`.` certain, `,` uncertain) and a flag whether the line contains
        only plain glyphs (no rare glyphs, alternatives, ligatures, drawing breaks).
    """
    lines = []
    scribe = "?"
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            scribe = dict(PAGE_VAR.findall(header.group(2))).get("H", "?")
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(1) != page or locus.group(4) != "P":
            continue

        lines.append(parse_line(page, int(locus.group(2)), scribe, locus.group(6)))

    return lines


def parse_line(page: str, number: int, scribe: str, text: str) -> EvaLine:
    text = INLINE_COMMENT.sub("", text)
    text = PARAGRAPH_TAGS.sub("", text)
    clean = UNCERTAIN.search(text) is None
    pieces = re.split(r"([.,])", text)
    words = [piece for piece in pieces[0::2] if piece]
    gaps = [piece for word, piece in zip(pieces[0::2], pieces[1::2]) if word]
    gaps = gaps[: max(len(words) - 1, 0)]
    clean = clean and all(EVA_GLYPHS.fullmatch(ch) for word in words for ch in word)
    return EvaLine(page, number, scribe, words, gaps, clean)


if __name__ == "__main__":
    main()
