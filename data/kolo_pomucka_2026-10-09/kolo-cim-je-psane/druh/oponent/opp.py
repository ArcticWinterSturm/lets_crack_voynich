"""
Shared for the opponent's checks of the finder's readings of the words of the wheel of f57v. Not run by itself.

Rarity    Of a written word: how often it stands elsewhere in the book as written, without its own page and
          without f57v (wheel_kind.Book.elsewhere), in the four bins of wheel_kind.ELSEWHERE: 0, 1-5, 6-50,
          51+. The profile of a part of the wheel is the number of its written words in every bin.
Matched   A piece of a class of the book with the profile of a part of the wheel, taken from one place: from
          a start in the rows of the class (in the order of the book) the next rows of every bin are taken
          until the bin holds as many as the profile asks; the walk goes round the end of the class. The
          rows are chosen by the rarity of the written word and read in any form of the corpus, as the
          words of the wheel are (the rows of the book are the same in every form). The piece is read as
          the finder reads hers: its pages left out of every side and of the book.
Merged    Nothing; wheel_kind.py says what its features merge.
"""

from __future__ import annotations

import numpy as np
import wheel_kind as wk

BINS = len(wk.ELSEWHERE)
RINGS = ("ring 1", "ring 3", "ring 4")


def parts_of_wheel() -> dict[str, list[list[wk.Word]]]:
    """
    The runs of the parts the opponent reads: the finder's parts and the three rings together.
    """
    runs = wk.wheel_runs()
    out = {part: runs[part] for part in ("wheel", "ring 1", "ring 3", "centre")}
    out["rings"] = [run for place in RINGS for run in runs[place]]
    return out


def rarity_of_rows(written: wk.Book) -> np.ndarray:
    """
    The bin of rarity of the written word of every row of the book, -1 for a row with no readable word.
    """
    start = wk.column("elsewhere", wk.ELSEWHERE[0])
    block = written.vectors[:, start : start + BINS]
    return np.where(block.sum(axis=1) == 1, block.argmax(axis=1), -1)


def profile_of(words: list[wk.Word], written: wk.Book) -> np.ndarray:
    place = list(wk.FEATURES).index("elsewhere")
    out = np.zeros(BINS, dtype=int)
    for word in words:
        out[wk.features(word, written, None)[place]] += 1
    return out


class Matcher:
    """
    The rows of one class by bin of rarity, ready to give pieces with a wanted profile.
    """

    def __init__(self, rows: np.ndarray, rarity: np.ndarray) -> None:
        self.rows = rows
        self.places = [np.flatnonzero(rarity[rows] == at) for at in range(BINS)]

    def piece(self, profile: np.ndarray, start: int) -> tuple[np.ndarray, int] | None:
        """
        The rows of a matched piece from a start, and how many rows of the class the walk passed; None when
        the class has too few rows of a bin.
        """
        taken, span = [], 0
        for mine, wanted in zip(self.places, profile):
            if wanted > len(mine):
                return None

            if not wanted:
                continue

            first = int(np.searchsorted(mine, start))
            found = mine[(first + np.arange(wanted)) % len(mine)]
            taken.append(found)
            span = max(span, int((found[-1] - start) % len(self.rows)) + 1)
        return self.rows[np.sort(np.concatenate(taken))], span

    def pieces(self, profile: np.ndarray, wanted: int, rng: np.random.Generator) -> list[tuple[np.ndarray, int]]:
        if len(self.rows) == 0:
            return []

        starts = np.arange(len(self.rows)) if len(self.rows) <= wanted else rng.choice(len(self.rows), wanted, replace=False)
        found = [self.piece(profile, int(start)) for start in starts]
        return [piece for piece in found if piece is not None]


def read_rows(shelf: wk.Shelf, name: str, rows: np.ndarray, sides: dict[str, tuple[str, ...]]) -> wk.Reading:
    """
    Rows of the book that do not follow one another, read with their pages left out of every side.
    """
    pages = {int(page) for page in shelf.book.page_of[rows]}
    return shelf.read(name, shelf.book.vectors[rows].sum(axis=0), shelf.pairs.of_rows(rows), sides, pages, int(shelf.book.page_of[rows[0]]))


def share(values: list[bool]) -> float:
    return float(np.mean(values)) if values else float("nan")
