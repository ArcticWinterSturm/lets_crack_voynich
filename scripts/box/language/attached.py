"""
Possible extra signs on paragraph and line openings (A21, ZL via box.sources).

    from box.language import attached
    for hit in attached.candidates(page="f66r", base="daiin"):
        print(hit.location, hit.word.written, hit.letter, hit.base)

The sign is a corpus annotation. The original word stays intact. The optional
evidence table includes E14, which can skip unreadable words at the left edge.
"""

from __future__ import annotations

import csv
import dataclasses
from typing import Literal

from box import sources
from box.sources import paths

Scope = Literal["paragraph", "line"]


def candidates(
    *, page: str | None = None, scope: Scope | None = None, letter: str | None = None, base: str | None = None
) -> list[Candidate]:
    """
    Return A21 splits in manuscript order from unmodified ZL paragraph text.

    Scope "paragraph" selects paragraph starts and "line" the other line starts.
    All filters are exact and optional. Read ZL explicitly because the default
    reading may carry ZL's sign on a word spelled differently by RemoteFox.
    """
    if scope not in (None, "paragraph", "line"):
        raise ValueError(f"Unknown scope {scope!r}, expected 'paragraph' or 'line'")

    hits = []
    for word in sources.words(reading="zl", page=page, kind="P"):
        if not word.sign or (letter is not None and word.sign != letter):
            continue

        hit = Candidate(word)
        if scope is not None and hit.scope != scope:
            continue
        if base is not None and hit.base != base:
            continue

        hits.append(hit)

    return hits


def evidence() -> dict[str, dict[str, str]]:
    """
    Index all published opening rows by gallery location, including non-matches.

    Requires the repository's results directory. Each row keeps the original TSV
    strings, including "0" and "1" for a21 and e14. Use place == "1" to exclude
    shifted E14 positions. See the field guide beside starts.tsv.
    """
    table = paths.DATA / "results" / "2026-12-16_attached" / "starts.tsv"
    with table.open(encoding="utf-8", newline="") as stream:
        return {row["location"]: row for row in csv.DictReader(stream, delimiter="\t")}


@dataclasses.dataclass(frozen=True, slots=True)
class Candidate:
    """One possible split of a ZL word, with the original reading and provenance."""

    word: sources.Word

    def __post_init__(self) -> None:
        if self.word.source.reading != "zl" or self.word.index != 0 or self.word.sign_kind not in ("P", "L"):
            raise ValueError("Expected a ZL opening with an A21 sign")
        if not self.letter or not self.word.written.startswith(self.letter):
            raise ValueError(f"Missing opening sign at {self.word.locus}")

    @property
    def source(self) -> sources.Source:
        return self.word.source

    @property
    def location(self) -> str:
        return f"{self.word.locus}.{self.word.index + 1}"

    @property
    def scope(self) -> Scope:
        return "paragraph" if self.word.sign_kind == "P" else "line"

    @property
    def letter(self) -> str:
        return self.word.sign

    @property
    def base(self) -> str:
        return self.word.written.removeprefix(self.letter)
