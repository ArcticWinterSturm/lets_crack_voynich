"""Exploratory conditioning on word two, with the other transcription processed separately."""

from __future__ import annotations

import dataclasses
from collections import defaultdict

from signs import save
from follow import exact
from box import sources


@dataclasses.dataclass(frozen=True)
class Record:
    locus: str
    page: str
    hand: str
    language: str
    y: bool
    base: str
    middle: str
    ending: str
    last: str
    o: tuple[bool, ...]


def material(reading: str) -> list[Record]:
    lines = sources.lines(reading, kind="P")
    print(sources.banner(lines[0]))
    rows = []
    for line in lines:
        w = line[0]
        if w.sign_kind != "L" or len(line) < 3:
            continue

        assert w.sign in "ypstd" and w.written.startswith(w.sign)
        last = line[2].readings(1)[0]
        ending = line[1].readings(1)[0][-1]
        rows.append(
            Record(
                w.locus,
                w.page,
                w.hand,
                w.language,
                w.sign == "y",
                w.written[1:],
                line[1].written,
                ending,
                line[2].written,
                (last[0] == "o", last[:2] == ("q", "o"), last[0] == "o" or last[:2] == ("q", "o")),
            )
        )
    return rows


def match(rows: list[Record], fields: tuple[str, ...]) -> list[list[Record]]:
    cells = defaultdict(list)
    for r in rows:
        cells[tuple(getattr(r, f) for f in fields)].append(r)

    return [cell for cell in cells.values() if len({r.y for r in cell}) == 2]


def main() -> None:
    checks = []
    for reading in ["zl", "it"]:
        rows = material(reading)
        print(reading, len(rows), "y", sum(r.y for r in rows))
        for key in [
            ("hand", "language", "base"),
            ("page",),
            ("page", "base"),
            ("hand", "language", "base", "ending"),
            ("page", "ending"),
            ("hand", "language", "middle"),
            ("hand", "language", "base", "middle"),
        ]:
            cells = match(rows, key)
            for i, t in enumerate(["o", "qo", "either"]):
                checks.append(dict(reading=reading, match="+".join(key), target=t, **exact(cells, i)))
    save("seams.tsv", checks)


if __name__ == "__main__":
    main()
