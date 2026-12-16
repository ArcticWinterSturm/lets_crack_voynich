"""Use the published B panel, with its layout boundaries."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
TUTORIAL = "qokeeody qokeody qokeody qokar"


def segments():
    with (HERE.parent / "2026-12-15_g9control/eva.tsv").open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            if row["page"] in ("f57v", "f66r") or TUTORIAL in row["real"]:
                continue
            words = row["real"].split()
            start = 0
            breaks = [] if row["breaks"] == "-" else row["breaks"].split(",")
            for end in [int(i)+1 for i in breaks] + [len(words)]:
                assert start < end
                yield row, start, words[start:end]
                start = end
