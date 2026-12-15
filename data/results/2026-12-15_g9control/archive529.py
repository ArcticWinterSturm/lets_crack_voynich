"""Lossless portable layout and words. No source checkout is needed to score again."""

import csv
from pathlib import Path
import json
import hashlib
import sys
from words import NAMES, save


def pack(root):
    panels = {n: json.loads((root / (n + ".json")).read_text()) for n in NAMES}
    rows = []
    for i, pg in enumerate(panels["real"]):
        for j, ln in enumerate(pg["lines"]):
            row = dict(
                page=pg["page"],
                odd=i % 2,
                line=j + 1,
                hand=ln["hand"],
                start=int(ln["is_para_start"]),
                end=int(ln["is_para_end"]),
                breaks=",".join(map(str, ln["break_after"])) or "-",
            )
            for n, pages in panels.items():
                target = pages[i]["lines"][j]
                assert pages[i]["page"] == pg["page"]
                assert all(target[k] == v for k, v in ln.items() if k != "words")
                assert len(target["words"]) == len(ln["words"])
                row[n] = " ".join(target["words"])
            rows.append(row)
    save(root / "eva.tsv", rows)


def unpack(table, root, log):
    streams = {n: [] for n in NAMES}
    with table.open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 2478
    for r in rows:
        for n in NAMES:
            pages = streams[n]
            if int(r["line"]) == 1:
                assert len(pages) % 2 == int(r["odd"])
                pages.append(dict(page=r["page"], lines=[]))
            ln = dict(
                hand=r["hand"],
                is_para_start=bool(int(r["start"])),
                is_para_end=bool(int(r["end"])),
                break_after=[] if r["breaks"] == "-" else list(map(int, r["breaks"].split(","))),
                words=r[n].split(" "),
            )
            pages[-1]["lines"].append(ln)
    digests = {s.split()[0]: s.split()[-1] for s in log.read_text().splitlines() if s.split()[0] in NAMES}
    for n, pages in streams.items():
        b = json.dumps(pages, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode()
        assert hashlib.sha256(b).hexdigest() == digests[n], n
        (root / (n + ".json")).write_bytes(b)
    print("Round trip verified", len(streams), "streams,", len(rows), "lines each")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if len(sys.argv) == 2:
        pack(root)
    else:
        source = Path(sys.argv[2])
        unpack(source / "eva.tsv", root, source / "generate_run.txt")
