"""
VM2, layer 3: sections, where the state of the machine starts again (README.md beside this file, "Úseky").

RemoteFox 1 Nov 2026: "mělo by to být nějak specifikovatelné. pro celou stránku, nebo něco co ti dává rozdělení.
třeba po odstavcích"; "nechal bych to konfigurovatelné. na stránkách jako 66 to chceš měnit po řádku. na některých
jiných asi ne". A section is a page, a paragraph, a line, or a list of places (line loci, or `locus:k` for the k-th
word of a line, from 0), chosen per page (Spec). At the start of a section the state goes back to 0 and the first
letter is weighed by log_start (core.Text.seg_start).

Text      box.sources: his reading where he read the page (f49v, f58r, f85r1 ... remotefox/cteni), ZL elsewhere;
          f66r is the paper (box.sources.f66r.lines("paper"), the truth of the canon), its paragraphs from the
          page's paragraphs (box.sources.page) by line locus. The paragraphs of box.sources are the paragraphs of ZL's
          loci; on f49v, f58r, f85r1, f85r2 and f66r they are the blank lines of his reading (checked 1 Nov 2026 for
          the text of paragraphs; the other differences are labels and the column, kind L and C).
Default   f66r by line, every other page by paragraph (DEFAULT; the brief: "f66r po řádku, f49v, f58r, f85r1 po
          stránce nebo odstavci"; paragraph chosen, a page is one `--sections page` away).
"""

from __future__ import annotations

from dataclasses import field
from dataclasses import dataclass

import numpy as np

from vm2 import core
from box import sources
from box.sources import f66r
from box.sources.manuscript import Word

KINDS = ("page", "paragraph", "line")
PAPER_PAGE = "f66r"


@dataclass(frozen=True)
class Spec:
    """Per page how it is cut into sections: a kind (KINDS) or the places where a section starts; default for the rest."""

    default: str = "paragraph"
    pages: tuple[tuple[str, str | tuple[str, ...]], ...] = ((PAPER_PAGE, "line"),)

    def __post_init__(self) -> None:
        for _, how in ((None, self.default),) + self.pages:
            if isinstance(how, str) and how not in KINDS:
                raise ValueError(f"a section is one of {KINDS} or a list of places, not {how!r}")

    def of(self, page: str) -> str | tuple[str, ...]:
        return dict(self.pages).get(page, self.default)

    def text(self) -> str:
        parts = [self.default] + [f"{page}={how if isinstance(how, str) else '+'.join(how)}" for page, how in self.pages]
        return ",".join(parts)


DEFAULT = Spec()


def parse(text: str) -> Spec:
    """
    `paragraph`, `line,f58r=page`, `page,f49v=f49v.2+f49v.28:3` (the first item is the default; page=kind or
    page=place+place ...) into a Spec.

    Raises:
        ValueError: An unknown kind.
    """
    items = [x.strip() for x in text.split(",") if x.strip()]
    default = items[0] if items and "=" not in items[0] else DEFAULT.default
    pages = []
    for item in items:
        if "=" not in item:
            continue
        page, _, how = item.partition("=")
        pages.append((page, how if how in KINDS else tuple(how.split("+"))))
    return Spec(default, tuple(pages))


@dataclass
class Layout:
    """
    The words of some pages in order with where they stand: per word its page, line and paragraph (indices into
    pages / lines / paragraphs) and whether a section starts at it; the line loci; per line its paragraph.
    """

    words: list[Word]
    page: np.ndarray
    line: np.ndarray
    paragraph: np.ndarray
    seg_start: np.ndarray
    pages: list[str]
    lines: list[str]
    spec: Spec = field(default_factory=Spec)

    @property
    def section(self) -> np.ndarray:
        """The section of every word (from 0)."""
        return np.cumsum(self.seg_start) - 1

    def sections(self) -> list[tuple[int, int]]:
        """Every section as (first word, last word + 1)."""
        starts = np.flatnonzero(self.seg_start).tolist() + [len(self.words)]
        return list(zip(starts[:-1], starts[1:]))

    def text(self, holes: np.ndarray, w0_inputs: np.ndarray | None = None) -> core.Text:
        """The core's Text: holes per line (lines x holes), or one row for every line."""
        holes = np.asarray(holes)
        if holes.ndim == 1:
            holes = np.repeat(holes[None, :], len(self.lines), axis=0)
        return core.Text(self.line.astype(np.int32), self.seg_start.copy(), holes.astype(np.int32), w0_inputs)

    def describe(self) -> str:
        n = int(self.seg_start.sum())
        return f"{len(self.words)} words, {len(self.lines)} lines, {n} sections ({self.spec.text()}) on {', '.join(self.pages)}"


def page_lines(name: str, reading: sources.Reading = "remotefox") -> list[tuple[list[Word], int]]:
    """
    The lines of a page with their paragraph (from 0): f66r from paper, the paragraphs of the page by line locus.

    Raises:
        ValueError: A page with no text of paragraphs.
    """
    page = sources.page(name, reading)[0]
    paragraph_of = {line[0].locus: k for k, paragraph in enumerate(page.paragraphs) for line in paragraph}
    if name == PAPER_PAGE:
        return [(line, paragraph_of.get(line[0].locus, 0)) for line in f66r.lines("paper")]
    return [(line, k) for k, paragraph in enumerate(page.paragraphs) for line in paragraph]


def layout(names: list[str] | tuple[str, ...], spec: Spec = DEFAULT, reading: sources.Reading = "remotefox") -> Layout:
    """
    The pages in order, cut into sections by the spec.

    Raises:
        ValueError: A place of the spec that is not on its page.
    """
    words: list[Word] = []
    page, line, paragraph, start = [], [], [], []
    loci: list[str] = []
    for p, name in enumerate(names):
        how = spec.of(name)
        places = set() if isinstance(how, str) else set(how)
        seen = set()
        last_paragraph = None
        for k, (ws, par) in enumerate(page_lines(name, reading)):
            loci.append(ws[0].locus)
            for i, w in enumerate(ws):
                here = {f"{w.locus}:{i}"} | ({w.locus} if i == 0 else set())
                if isinstance(how, str):
                    begins = (
                        (k == 0 and i == 0)
                        or (how == "line" and i == 0)
                        or (how == "paragraph" and i == 0 and par != last_paragraph)
                    )
                else:
                    begins = (k == 0 and i == 0) or bool(here & places)
                    seen |= here & places
                words.append(w)
                page.append(p)
                line.append(len(loci) - 1)
                paragraph.append(par)
                start.append(begins)
            last_paragraph = par
        if places - seen:
            raise ValueError(f"{name}: no word at {sorted(places - seen)}")
    return Layout(
        words,
        np.array(page, dtype=np.int32),
        np.array(line, dtype=np.int32),
        np.array(paragraph, dtype=np.int32),
        np.array(start, dtype=bool),
        list(names),
        loci,
        spec,
    )
