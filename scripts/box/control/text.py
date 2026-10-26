"""
The texts box.control measures and writes. Written is lines of words in units with the page and the paragraph of
every line; hands() is the manuscript, hand by hand, through box.sources in one reading per word type (the reading
the MDL inventory of cipher_units codes cheapest, as the night runs of 25 and 26 Oct 2026 took it); lay_out() puts
n words on the lines of a shape.

Reading  box.sources.pages (his reading where he read the page, ZL elsewhere), the text of paragraphs, the layer
         noise, every word in the canon units of its main spelling (word.units) with all their readings; a type
         takes one reading, the one cipher_units.segment codes cheapest over the whole hand; then the first `size`
         tokens. His {a|b} beyond the main spelling are not used yet (the night runs did not use them either).
"""

from __future__ import annotations

import cipher_units as cu
from dataclasses import field
from dataclasses import dataclass

from box import sources
from box.sources import Source
from box.sources import Alphabet

Units = tuple[str, ...]
HANDS = ("1", "2", "3")
SIZE = 10000
LAYERS = ("noise",)


def hands(size: int = SIZE, which: tuple[str, ...] = HANDS, alphabet: Alphabet = sources.CANON, reading: sources.Reading = "remotefox") -> dict[str, Written]:
    """
    The hands of the manuscript ("hand 1" ...), each its first `size` tokens in the MDL reading of its types.

    Args:
        size: tokens a hand keeps (in reading order; the last line cut).
        which: the hands.
        alphabet: the alphabet of the units (sources.RS_HOOK: a bare r or s read as either).
        reading: "remotefox" (the default: his reading where he made it) or "zl".
    """
    out = {}
    for hand in which:
        text = sources.pages(reading, hands=hand, layers=LAYERS, alphabet=alphabet)
        keys, pages, paragraphs = [], [], []
        for page in text:
            for k, paragraph in enumerate(page.paragraphs):
                for line in paragraph:
                    keys.append([word.units for word in line])
                    pages.append(page.name)
                    paragraphs.append(f"{page.name}:{k}")
        name = f"hand {hand}"
        cut = cu.segment(cu.Text(name, keys))
        lines = [[cut.best[key][0] for key in line] for line in keys]
        out[name] = Written(name, lines, pages, paragraphs, keys, text.provenance, alphabet).first(size)
    return out


def lay_out(n: int, shape: Written) -> list[Slot]:
    """n words on the lines of the shape in reading order, cycling through it (pages and paragraphs prefixed by the cycle)."""
    slots, at, cycle = [], 0, 0
    while at < n:
        for line, page, paragraph in zip(shape.lines, shape.pages, shape.paragraphs):
            if at >= n:
                break

            k = min(len(line), n - at)
            slots.append(Slot(at, k, f"{cycle}:{page}", f"{cycle}:{paragraph}"))
            at += k
        cycle += 1
    return slots


@dataclass
class Written:
    """
    A text in units: its lines, the page and the paragraph of every line. keys (the manuscript only) are the words
    with every reading of their units, provenance and alphabet where the text came from (sources.banner reads them).
    """

    name: str
    lines: list[list[Units]]
    pages: list[str]
    paragraphs: list[str]
    keys: list[list[tuple]] | None = None
    provenance: tuple[Source, ...] = field(default=(), repr=False)
    alphabet: Alphabet | None = field(default=None, repr=False)

    def first(self, n: int) -> Written:
        lines, pages, paragraphs, keys, left = [], [], [], [], n
        for k, (line, page, paragraph) in enumerate(zip(self.lines, self.pages, self.paragraphs)):
            if left <= 0:
                break

            lines.append(line[:left])
            pages.append(page)
            paragraphs.append(paragraph)
            if self.keys is not None:
                keys.append(self.keys[k][:left])
            left -= len(line)
        return Written(self.name, lines, pages, paragraphs, keys if self.keys is not None else None, self.provenance, self.alphabet)

    def tokens(self) -> list[Units]:
        return [w for line in self.lines for w in line]

    def with_words(self, name: str, lines: list[list[Units]], pages: list[str] | None = None, paragraphs: list[str] | None = None) -> Written:
        """The same shape with other words (and pages or paragraphs): what a null or a writer returns."""
        return Written(name, lines, self.pages if pages is None else pages, self.paragraphs if paragraphs is None else paragraphs)


@dataclass(frozen=True)
class Slot:
    at: int
    length: int
    page: str
    paragraph: str
