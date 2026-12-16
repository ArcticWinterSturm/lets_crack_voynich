"""I548. Build the observed equations without deciding the unknown steps."""
import csv
import re
from collections import Counter, defaultdict
from dataclasses import dataclass

import numpy as np
from box import sources
from box.sources import f66r, wheel

Q = 17
TOK = re.compile("c[ktpf]h|ch|sh|[a-z]")


def row_places():
    readings = defaultdict(set)
    for i, item in enumerate(wheel.row()):
        if "@" not in item.text:
            readings[item.text].add(i % Q)
    return {k: next(iter(v)) for k, v in readings.items() if len(v) == 1}


def aligned66():
    labels = [v for v in f66r.column() if v.kind == "sign"]
    multiplicity = Counter(v.line for v in labels)
    paper = []
    i = 0
    for row in f66r.paper_rows():
        i += bool(row.text)
        if row.sign:
            paper.append(i if row.text else None)
    assert i == 32 and len(paper) == len(labels) == 34
    return {i: v.word.written for i, v in zip(paper, labels, strict=True)
            if i == v.line and multiplicity[i] == 1}


def anchors(page, text):
    if page == "f66r":
        return aligned66()
    labels = sources.pages("remotefox", only=frozenset([page]), kind="L")
    by_locus = {int(w.locus.split(".")[1])+1: w.written for pg in labels for ln in pg.lines() for w in ln}
    return {i: by_locus[n] for i, line in enumerate(text.lines(), 1)
            if (n := int(line[0].locus.split(".")[1])) in by_locus}


@dataclass
class Gap:
    page: str
    left: int
    right: int
    start: str
    end: str
    delta: int
    uncertain: bool
    canon: Counter
    eva: Counter
    text: str

    @property
    def name(self):
        return f"{self.page}/{self.left}-{self.right}"


def interval(page, a, b, marks, pos, lines):
    span = lines[a-1:b-1]
    words = [w for line in span for w in line]
    initial = {"#word": len(words), "#line": len(span)}
    canon, eva = Counter(initial), Counter(initial)
    uncertain = False
    for word in words:
        uncertain |= bool(word.uncertain or len(word.variants) > 1 or "?" in word.written)
        signs = TOK.findall(word.written)
        assert "".join(signs) == word.written
        eva.update(signs)
        canon.update(unit[0][0] for unit in word.units)
    text = " / ".join(" ".join(w.written for w in line) for line in span)
    return Gap(page, a, b, marks[a], marks[b], (pos[marks[b]]-pos[marks[a]]) % Q,
               uncertain, canon, eva, text)


def extract():
    pos = row_places()
    gaps = []
    for page in ("f49v", "f76r", "f66r"):
        pg = next(iter(sources.pages("remotefox", only=frozenset([page]))))
        marks = anchors(page, pg)
        lines = pg.lines()
        i = 0
        for para in pg.paragraphs:
            left = None
            for line in para:
                i += 1
                if page == "f66r" and i == 5:
                    assert line[0].locus == "f66r.54"
                    left = None
                elif marks.get(i) in pos:
                    if left is not None:
                        gaps.append(interval(page, left, i, marks, pos, lines))
                    left = i
    assert Counter(g.page for g in gaps) == {"f49v": 19, "f76r": 7, "f66r": 12}
    return gaps


def matrix(gaps, mode):
    counts = [getattr(g, mode) for g in gaps]
    names = sorted({k for c in counts for k in c})
    return names, np.array([[c[k] for k in names] for c in counts], dtype=np.int64)


def save(path, records):
    with path.open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=records[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
