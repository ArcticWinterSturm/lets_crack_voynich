"""Does the last unit above a marked line predict o in word three? Run as described in README.md."""

import argparse
import dataclasses
from pathlib import Path
from collections import defaultdict

from lines_prior import save
from lines_prior import Pair
from lines_prior import collect
from lines_prior import omnibus
from law import Law
from law import conditioned
from law import interaction


def component(rows: list[Pair], match: str, is_y: bool) -> Law:
    cells = defaultdict(list)
    for r in rows:
        if (r.sign == "y") == is_y:
            cells[r.key(match), r.sign].append((r.final == "y", r.initial == "o"))
    return conditioned(list(cells.values()))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    dest = parser.parse_args().out
    dest.mkdir(parents=True, exist_ok=True)
    tests, summaries, diagnostics = [], [], []
    for i, reading in enumerate(("zl", "it")):
        rows = collect(reading)
        save(dest / f"{reading}.tsv", [dataclasses.asdict(r) for r in rows])
        diagnostic = omnibus(rows, 26850 + i)
        diagnostics.append(dict(reading=reading, **diagnostic))
        print("all endings", diagnostic)

        for sign in "ydstp":
            for end in (True, False):
                selected = [r for r in rows if r.sign == sign and (r.final == "y") == end]
                summaries.append(
                    dict(
                        reading=reading,
                        sign=sign,
                        ending="y" if end else "other",
                        lines=len(selected),
                        third_o=sum(r.initial == "o" for r in selected),
                        pages=len({r.page for r in selected}),
                    )
                )
        for match in ("page", "base", "clear_page"):
            subset = [r for r in rows if r.clear] if match == "clear_page" else rows
            key = "page" if match == "clear_page" else match
            y = component(subset, key, True)
            other = component(subset, key, False)
            for name, law in [("y", y), ("other", other), ("ratio", interaction(y, other))]:
                result = law.report()
                tests.append(dict(reading=reading, match=match, term=name, **result))
                if match == "page":
                    print(reading, name, result)

    save(dest / "counts.tsv", summaries)
    save(dest / "conditional.tsv", tests)
    save(dest / "omnibus.tsv", diagnostics)


if __name__ == "__main__":
    main()
