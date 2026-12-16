"""A descriptive concordance for the 26 alternating marginal and text loci of f49v."""
import csv
import re
import sys
from itertools import product
from pathlib import Path

from box import sources

PAGE = frozenset(["f49v"])
ARMS = ("remotefox", "zl", "it")
FORMS = ("ckh", "cth", "cph", "cfh")


def lines(arm, kind, unsure="defined"):
    pages = sources.pages(arm, kind=kind, only=PAGE, unsure=unsure)
    out = [line for page in pages for para in page.paragraphs for line in para]
    assert len(out) == 26
    for i, line in enumerate(out, 1):
        assert {w.locus for w in line} == {f"f49v.{2*i-int(kind == 'L')}"}
    return out


def column(arm):
    labels = lines(arm, "L")
    assert all(len(line) == 1 for line in labels)
    marks = [line[0].written for line in labels]
    if arm != "remotefox":
        source = Path({"zl": "ZL3b-n.txt", "it": "IT2a-n.txt"}[arm]).read_text()
        # The project normalises numeric codes to ?. Retain the literal margin for this comparison.
        raw = re.findall(r"^<f49v\.(\d+),.L0>\s+(\S+)", source, re.MULTILINE)
        assert [int(n) for n, _ in raw] == list(range(1, 52, 2))
        for (_, value), mark in zip(raw, marks, strict=True):
            assert value == mark or (value.startswith("@") and mark == "?")
        return [v for _, v in raw]
    return marks


def locations(words, form):
    return [i for i, line in enumerate(words, 1) for word in line for _ in range(word.count(form))]


def check_variants(baseline, mode):
    lines_rf = lines("remotefox", "P", mode)
    alt = [(i, j, w.variants) for i, line in enumerate(lines_rf) for j, w in enumerate(line) if len(w.variants)>1]
    expected = [locations(baseline, form) for form in FORMS]
    n = 0
    for readings in product(*(a[2] for a in alt)):
        words = [[w.written for w in line] for line in lines_rf]
        for (i, j, _), v in zip(alt, readings, strict=True):
            words[i][j] = v
        assert [locations(words, form) for form in FORMS] == expected
        n += 1
    print(mode, "variant words", len(alt), "combinations", n, "unchanged")


def report(root):
    rows = [{"row": i, "margin_locus": 2*i-1, "text_locus": 2*i} for i in range(1, 27)]
    for arm in ARMS:
        margin = column(arm)
        text = lines(arm, "P")
        words = [[w.written for w in line] for line in text]
        print(arm, "margin", *margin)
        print("y rows", [i+1 for i, v in enumerate(margin) if v == "y"])
        print("y e starts", [i+1 for i in range(25) if margin[i:i+2] == ["y", "e"]])
        for form in FORMS:
            print(form, locations(words, form))
        for row, mark, line in zip(rows, margin, words, strict=True):
            row[arm+"_margin"] = mark
            row[arm+"_text"] = " ".join(line)
            for form in FORMS:
                row[arm+"_"+form] = sum(w.count(form) for w in line)
        if arm == "remotefox":
            for mode in ("defined", "wildcard"):
                check_variants(words, mode)
    with (root/"rows.tsv").open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True, exist_ok=True)
    report(target)
