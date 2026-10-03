"""
Voynich text by page, with the page variables of the ZL transliteration (section, Currier language, hand).

Words are normalized like lines.voynich_paragraphs (free variants merged, glyph tuples).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/pages.py
"""

from __future__ import annotations

from pathlib import Path
from variants import merge
from lines import GLYPHS
from q_marker import LOCUS
from collections import Counter
from q_marker import tokenize
from q_marker import PAGE_VAR
from dataclasses import field
from variants import FREE_VARIANTS
from dataclasses import dataclass
from q_marker import PAGE_HEADER

Word = tuple[str, ...]


@dataclass
class Page:
    name: str
    language: str
    hand: str
    section: str
    quire: str = "?"
    sheet: str = "?"
    leaf: str = "?"
    lines: list[list[Word]] = field(default_factory=list)
    labels: list[list[Word]] = field(default_factory=list)
    other: list[list[Word]] = field(default_factory=list)

    @property
    def words(self) -> list[Word]:
        return [w for line in self.lines for w in line]


def main() -> None:
    pages = voynich_pages()
    groups = Counter()
    for page in pages:
        groups[page.section, page.language, page.hand] += len(page.words)
    for (section, language, hand), words in sorted(groups.items(), key=lambda item: -item[1]):
        count = sum(1 for p in pages if (p.section, p.language, p.hand) == (section, language, hand))
        print(f"  section {section}  language {language}  hand {hand}: {count:4d} pages {words:6d} words")


def voynich_pages(transcription: Path = Path("ZL3b-n.txt")) -> list[Page]:
    """
    Pages in manuscript order; `lines` holds paragraph text, `labels` label loci, `other` circles and rays.
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    pages: list[Page] = []
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page_vars = dict(PAGE_VAR.findall(header.group(2)))
            pages.append(
                Page(
                    name=header.group(1),
                    language=page_vars.get("L", "?"),
                    hand=page_vars.get("H", "?"),
                    section=page_vars.get("I", "?"),
                    quire=page_vars.get("Q", "?"),
                    sheet=page_vars.get("B", "?"),
                    leaf=page_vars.get("F", "?"),
                )
            )
            continue

        locus = LOCUS.match(raw)
        if not locus:
            continue

        words = [tuple(GLYPHS.findall(merge(w, variants))) for w in tokenize(locus.group(6)) if "?" not in w]
        if not words:
            continue

        target = {"P": pages[-1].lines, "L": pages[-1].labels}.get(locus.group(4), pages[-1].other)
        target.append(words)

    return pages


if __name__ == "__main__":
    main()
