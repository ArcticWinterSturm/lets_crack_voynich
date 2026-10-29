"""
Dump the loci of the transcription that are not paragraph text: circles (C), rays (R), labels (L) and the rest,
page by page, words as written (raw EVA strings), so that the seam of circular text can be counted apart.

Run from data/ through uv: python build_circles.py OUT
"""

from __future__ import annotations

import json
import sys
import label_pages
from pathlib import Path


def main() -> None:
    out = []
    for name, page in label_pages.read().items():
        for line in page.lines:
            out.append({"page": name, "locus": line.locus, "kind": line.kind, "hand": page.hand, "section": page.section, "words": ["".join(word) for word in line.words]})
    Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False))
    kinds = {}
    for row in out:
        kinds[row["kind"][0]] = kinds.get(row["kind"][0], 0) + len(row["words"])
    print(len(out), "loci", kinds)


if __name__ == "__main__":
    main()
