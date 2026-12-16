"""One directional comparison on unused lines and diagnostics on the selected y/o association."""

from __future__ import annotations

import dataclasses
from math import comb
from collections import defaultdict

import numpy as np
from signs import save
from box import sources
from box.language import attached


@dataclasses.dataclass(frozen=True)
class Opening:
    location: str
    page: str
    hand: str
    language: str
    base: str
    y: bool
    o: tuple[int, ...]
    clear: bool
    text: str
    gallery: str
    reference: float


def samples() -> tuple[list[Opening], list[Opening]]:
    rows = attached.evidence()
    lines = sources.lines("zl", kind="P")
    print(sources.banner(lines[0]))
    discovery, other = [], []
    reference = defaultdict(list)
    for line in lines:
        word = line[0]
        row = rows[word.locus + ".1"]
        if row["scope"] != "line":
            continue

        assert row["word"] == word.written
        units = word.readings(1)[0]
        heads = tuple(int(w.readings(1)[0][:1] == ("o",)) for w in line[1:6])
        hit = row["a21"] == "1"
        if not hit and len(line) >= 3:
            reference[word.page].append(heads[1])

        if not hit and (
            len(units) < 2
            or units[0] not in ("p", "t", "s", "d", "y")
            or "?" in units
            or "?" in word.written
            or len(line) < 3
        ):
            continue

        if hit:
            assert word.sign == row["letter"] == units[0]

        (discovery if hit else other).append(
            Opening(
                row["location"],
                word.page,
                word.hand,
                word.language,
                row["base"] if hit else word.written[1:],
                units[0] == "y",
                heads,
                all(w.before == " " for w in line[1:3]),
                " ".join(w.written for w in line[:3]),
                row["gallery"],
                0.0,
            )
        )

    assert len(discovery) == 801
    assert not {r.location for r in other} & {r.location for r in discovery}
    assert all(reference[r.page] for r in discovery)
    return [dataclasses.replace(r, reference=float(np.mean(reference[r.page]))) for r in discovery], other


def groups(rows: list[Opening], key: str) -> list[list[Opening]]:
    cells = defaultdict(list)
    for r in rows:
        k = {"base": (r.hand, r.language, r.base), "page": (r.page,), "strict": (r.page, r.base)}[key]
        cells[k].append(r)
    return [cell for cell in cells.values() if 0 < sum(r.y for r in cell) < len(cell)]


def overlap(n: int, y: int, o: int) -> np.ndarray:
    """Conditional probabilities for all possible y/o overlaps including unattainable low counts."""
    return np.array([comb(y, j) * comb(n - y, o - j) / comb(n, o) for j in range(min(y, o) + 1)])


def exact(cells: list[list[Opening]], j: int) -> dict:
    null = np.ones(1)
    n = y = o = both = 0
    for cell in cells:
        a = sum(r.y for r in cell)
        b = sum(r.o[j] for r in cell)
        n += len(cell)
        y += a
        o += b
        both += sum(r.o[j] for r in cell if r.y)
        null = np.convolve(null, overlap(len(cell), a, b))

    assert np.isclose(null.sum(), 1)
    ii = np.arange(len(null))
    tails = np.cumsum(null[::-1])[::-1]
    tilted = null * (2.5 ** (ii - ii.max()))
    return dict(
        cells=len(cells),
        n=n,
        y=y,
        o=o,
        both=both,
        expected=round(float(null @ ii), 4),
        upper=round(float(tails[both]), 8),
        power=round(float(tilted[tails <= 0.05].sum() / tilted.sum()), 4),
    )


def contrast(cells: list[list[Opening]], page_adjust: bool) -> tuple[float, float]:
    rng = np.random.default_rng(9164)
    total = np.zeros(10000)
    for cell in cells:
        y = np.array([r.y for r in cell], dtype=float)
        value = np.array([r.o[1] - (r.reference if page_adjust else (r.o[0] + r.o[2]) / 2) for r in cell])
        draws = np.tile(y - y.mean(), (len(total), 1))
        rng.permuted(draws[1:], axis=1, out=draws[1:])
        total += draws @ value
    return round(float(total[0]), 4), float(np.mean(total >= total[0] - 1e-10))


def main() -> None:
    primary, outside = samples()
    print("Outside A21, all eligible", len(outside), "directional test", exact(groups(outside, "page"), 1))
    print("A21 lines on pages with a third-word reference", len(primary))
    save(
        "outside.tsv",
        [
            dict(
                location=r.location,
                hand=r.hand,
                language=r.language,
                first_three=r.text,
                clear=int(r.clear),
                y=int(r.y),
                o3=r.o[1],
                gallery=r.gallery,
            )
            for r in outside
        ],
    )
    checks = []
    for sample, rows, key in [
        ("A21", primary, "base"),
        ("A21", primary, "page"),
        ("A21", primary, "strict"),
        ("outside", outside, "page"),
    ]:
        selections = {
            "three": [r for r in rows if len(r.o) >= 2],
            "clear": [r for r in rows if r.clear and len(r.o) >= 2],
        }
        for hand in "123":
            selections["hand" + hand] = [r for r in selections["three"] if r.hand == hand]

        for selection, part in selections.items():
            checks.append(dict(sample=sample, match=key, subset=selection, word=3, **exact(groups(part, key), 1)))
        six = groups([r for r in rows if len(r.o) >= 5], key)
        for j in range(5):
            checks.append(dict(sample=sample, match=key, subset="six", word=j + 2, **exact(six, j)))

        four = groups([r for r in rows if len(r.o) >= 3], key)
        print(sample, key, "word three minus neighbours", contrast(four, False))
        if sample == "A21" and key == "base":
            print(
                "A21 adjusted for non-A21 third positions on the page", contrast(groups(selections["three"], key), True)
            )
    save("checks.tsv", checks)


if __name__ == "__main__":
    main()
