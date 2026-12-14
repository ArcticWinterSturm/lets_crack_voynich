"""
Voynich text by page, with the page variables of the ZL transliteration (section, Currier language, hand).

Words are normalized like lines.voynich_paragraphs (free variants merged, glyph tuples).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/pages.py
"""

from __future__ import annotations

import re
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
from q_marker import INLINE_COMMENT
from collections.abc import Iterator

Word = tuple[str, ...]
HANDS = frozenset("12345")
HAND_BY_LOCUS = re.compile(r"(?:^|\s)\$H=@(?=\s|$)")
HAND_TAG = re.compile(r"<@H=([^>]*)>")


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
    # On $H=@ pages, Page.hand stays unknown; these record the finer assignments.
    locus_hands: dict[tuple[str, int], str] = field(default_factory=dict, repr=False)

    def loci_with_hands(self, kind: str = "P") -> Iterator[tuple[str, list[Word]]]:
        """The known hand (or "?") and words of every retained locus in this kind."""
        lines = {"P": self.lines, "L": self.labels, "other": self.other}[kind]
        return ((self.locus_hands.get((kind, i), self.hand), words) for i, words in enumerate(lines))

    @property
    def words(self) -> list[Word]:
        return [w for line in self.lines for w in line]


def sheet_hands(pages: list[Page]) -> dict[tuple[str, str], set[str]]:
    """Hands on each bifolium with running or circular text (label-only loci are excluded)."""
    sheets: dict[tuple[str, str], set[str]] = {}
    for page in pages:
        found = {hand for kind in ("P", "other") for hand, _ in page.loci_with_hands(kind)}
        if found:
            sheets.setdefault((page.quire, page.sheet), set()).update(found)
    return sheets


def sheet_status(hands: set[str]) -> str:
    """An unknown locus cannot establish uniformity, but cannot undo a known mixture."""
    if len(hands & HANDS) > 1:
        return "mixed"
    return "uniform" if hands and hands <= HANDS else "unresolved"


def main() -> None:
    pages = voynich_pages()
    groups = Counter()
    counts = Counter()
    by_hand = Counter()
    for page in pages:
        own = Counter()
        for hand, words in page.loci_with_hands():
            own[hand] += len(words)
        by_hand.update(own)
        for hand, n in (own or {page.hand: 0}).items():
            groups[page.section, page.language, hand] += n
            counts[page.section, page.language, hand] += 1
    for (section, language, hand), words in sorted(groups.items(), key=lambda item: -item[1]):
        count = counts[section, language, hand]
        print(f"  section {section}  language {language}  hand {hand}: {count:4d} pages {words:6d} words")
    print("  paragraph words by hand: " + ", ".join(f"{hand}: {n}" for hand, n in sorted(by_hand.items())))
    sheets = sheet_hands(pages)
    status = Counter(sheet_status(hands) for hands in sheets.values())
    print(f"  bifolia with text: {len(sheets)}; uniform {status['uniform']}, mixed {status['mixed']}, unresolved {status['unresolved']}")
    for (quire, sheet), hands in sorted(sheets.items()):
        if sheet_status(hands) != "uniform":
            print(f"  {quire}{sheet}: {sheet_status(hands)} ({'+'.join(sorted(hands))})")


def voynich_pages(transcription: Path = Path("ZL3b-n.txt")) -> list[Page]:
    """
    Pages in manuscript order; `lines` holds paragraph text, `labels` label loci, `other` circles and rays.
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    pages: list[Page] = []
    by_locus = False
    active_hand = "?"
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = header.group(2)
            page_vars = dict(PAGE_VAR.findall(variables))
            by_locus = bool(HAND_BY_LOCUS.search(variables))
            active_hand = "?"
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
        if not locus or not pages:
            continue

        page = pages[-1]
        text = locus.group(6)
        if by_locus:
            # IVTFF 2.0.1 §6.7: the tag applies to this entire locus and later loci on this page.
            # An unset or conflicting tag is not evidence for a hand. Even an empty locus can set it.
            tags = set(HAND_TAG.findall(INLINE_COMMENT.sub("", text)))
            if tags:
                active_hand = next(iter(tags)) if len(tags) == 1 and tags <= HANDS else "?"

        words = [tuple(GLYPHS.findall(merge(w, variants))) for w in tokenize(text) if "?" not in w]
        if not words:
            continue

        kind = locus.group(4) if locus.group(4) in ("P", "L") else "other"
        target = {"P": page.lines, "L": page.labels, "other": page.other}[kind]
        if by_locus:
            page.locus_hands[kind, len(target)] = active_hand
        target.append(words)

    return pages


if __name__ == "__main__":
    main()
