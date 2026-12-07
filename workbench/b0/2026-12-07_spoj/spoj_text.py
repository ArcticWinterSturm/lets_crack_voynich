"""
The texts of the probe 2026-12-07_spoj as columns: per word its stem N4, its edit (box.battery.edit_digits), its
written form and locus, and the page, paragraph and line it stands in. Shared by every script of the probe.

Word      the first reading of box.sources (`ch`, `sh` signs of the wheel, a bench with a tall sign one unit).
Units     "hand 2" f75r .. f80v, "hand 3" f103r .. f108v (the twelve pages of the readers of 5 and 7 Dec 2026; the
          first 6 and 3 of them are the short stretches) and "f57r+f66r" (f66r first: the key is learned on f66r
          and f57r is read).
Split     pages alternately: the 1st, 3rd, ... are the learning part, the 2nd, 4th, ... the held-out part.
Merged    what the stem N4 and the edit merge; nothing else.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from box import sources
from box.battery import edit_digits

UNITS = {
    "hand 2": ("f75r", "f75v", "f76r", "f76v", "f77r", "f77v", "f78r", "f78v", "f79r", "f79v", "f80r", "f80v"),
    "hand 3": (
        "f103r", "f103v", "f104r", "f104v", "f105r", "f105v", "f106r", "f106v", "f107r", "f107v", "f108r", "f108v",
    ),
    "f57r+f66r": ("f66r", "f57r"),
}  # fmt: skip
RESETS = ("line", "paragraph")


@dataclass(frozen=True)
class Text:
    name: str
    pages: tuple[str, ...]
    stems: tuple[edit_digits.Units, ...]
    edits: tuple[edit_digits.Edit, ...]
    written: tuple[str, ...]
    loci: tuple[str, ...]
    page: np.ndarray
    paragraph: np.ndarray
    line: np.ndarray

    def __len__(self) -> int:
        return len(self.stems)

    def with_words(self, name: str, source: np.ndarray, edits: tuple[edit_digits.Edit, ...] | None = None) -> Text:
        """The text with the word `source[i]` at the place of word i (its page, paragraph and line stay)."""
        return Text(
            name,
            self.pages,
            tuple(self.stems[at] for at in source),
            tuple(self.edits[at] for at in source) if edits is None else edits,
            tuple(self.written[at] for at in source),
            tuple(self.loci[at] for at in source),
            self.page,
            self.paragraph,
            self.line,
        )

    def segments(self, reset: str) -> list[list[np.ndarray]]:
        """Per page the word numbers of its segments (lines or paragraphs) in reading order."""
        column = {"line": self.line, "paragraph": self.paragraph}[reset]
        out = []
        for number in range(len(self.pages)):
            mine = np.flatnonzero(self.page == number)
            cuts = np.flatnonzero(np.diff(column[mine])) + 1
            out.append([piece for piece in np.split(mine, cuts) if len(piece)])
        return out

    def learning(self) -> np.ndarray:
        """Per word whether its page is a learning page."""
        return self.page % 2 == 0


def manuscript(unit: str, pages: int | None = None) -> Text:
    """The first `pages` pages of a unit (UNITS) from box.sources."""
    names = UNITS[unit][:pages]
    return text_of(f"{unit} {len(names)} pages", names)


def text_of(title: str, names: tuple[str, ...]) -> Text:
    """Pages of box.sources as columns, first reading of every word."""
    stems, edits, written, loci, page_of, paragraph_of, line_of = [], [], [], [], [], [], []
    paragraph = line = 0
    for number, name in enumerate(names):
        for lines in sources.page(name)[0].paragraphs:
            for words in lines:
                for word in words:
                    units = tuple(word.readings()[0])
                    if not units:
                        continue

                    stems.append(edit_digits.stem(units))
                    edits.append(edit_digits.edit(units))
                    written.append(word.written)
                    loci.append(word.locus)
                    page_of.append(number)
                    paragraph_of.append(paragraph)
                    line_of.append(line)
                line += 1
            paragraph += 1
    return Text(
        title, names, tuple(stems), tuple(edits), tuple(written), tuple(loci),
        np.array(page_of), np.array(paragraph_of), np.array(line_of),
    )  # fmt: skip
