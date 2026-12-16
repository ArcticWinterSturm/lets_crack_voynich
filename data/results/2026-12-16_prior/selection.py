"""Exploratory test of the preceding y and choice of y among A21 signs, including short lines."""

import argparse
from pathlib import Path
from collections import defaultdict

from box import sources
from lines_prior import save
from law import conditioned


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    dest = parser.parse_args().out
    dest.mkdir(parents=True, exist_ok=True)
    reports = []
    for reading in ["zl", "it"]:
        book = sources.pages(reading)
        print(sources.banner(book))
        page_cells = defaultdict(list)
        base_cells = defaultdict(list)
        for page in book:
            for para in page.paragraphs:
                for prev, current in zip(para, para[1:]):
                    word = current[0]
                    if word.sign_kind != "L" or prev[0].line + 1 != word.line:
                        continue

                    end = prev[-1].readings(1)[0][-1]
                    if end == "?":
                        continue

                    pair = (end == "y", word.sign == "y")
                    page_cells[page.name].append(pair)
                    base_cells[word.hand, word.language, word.written.removeprefix(word.sign)].append(pair)

        pairs = [p for cell in page_cells.values() for p in cell]
        for key, cells in (("page", page_cells), ("base", base_cells)):
            result = conditioned(list(cells.values())).report()
            reports.append(
                dict(
                    reading=reading,
                    match=key,
                    n=len(pairs),
                    ending_y=sum(a for a, _ in pairs),
                    opening_y=sum(b for _, b in pairs),
                    **result,
                )
            )
            print(reading, key, result)

    save(dest / "selection.tsv", reports)


if __name__ == "__main__":
    main()
