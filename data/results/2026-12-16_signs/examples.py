"""List the 45 exploratory y/o sites. The input is the table produced by run.py."""

import csv
import sys
from collections import Counter
from collections import defaultdict

from signs import HERE
from box import sources
from box.language import attached


def main() -> None:
    with (HERE / "sites.tsv").open(encoding="utf-8") as stream:
        lines = [r for r in csv.DictReader(stream, delimiter="\t") if r["scope"] == "line"]

    groups = defaultdict(set)
    for r in lines:
        groups[(r["hand"], r["language"], r["base"])].add(r["sign"])
    sample = [r for r in lines if len(groups[(r["hand"], r["language"], r["base"])]) > 1]
    y = [r for r in sample if r["sign"] == "y"]
    hits = [r for r in y if r["third"] == "o"]
    assert (len(sample), len(y), len(hits)) == (532, 147, 45)

    pictures = {p.name: p.picture for p in sources.pages("zl")}
    evidence = attached.evidence()
    by_page = Counter(r["page"] for r in y)
    per_page = Counter(r["page"] for r in hits)
    by_picture = Counter(pictures[r["page"]] for r in y)
    per_picture = Counter(pictures[r["page"]] for r in hits)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(
        (
            "location",
            "page",
            "picture",
            "hand",
            "language",
            "first",
            "second",
            "third",
            "hits_page",
            "y_page",
            "hits_picture",
            "y_picture",
            "gallery",
        )
    )
    for r in hits:
        page = r["page"]
        picture = pictures[page]
        entry = evidence[r["location"]]
        assert entry["word"] == "y" + r["base"]
        writer.writerow(
            (
                r["location"],
                page,
                picture,
                r["hand"],
                r["language"],
                entry["word"],
                *r["continuation"].split()[:2],
                per_page[page],
                by_page[page],
                per_picture[picture],
                by_picture[picture],
                entry["gallery"],
            )
        )


if __name__ == "__main__":
    main()
