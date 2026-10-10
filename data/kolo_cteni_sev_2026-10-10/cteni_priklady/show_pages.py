"""
Print the loci of the pages named on the command line as the transcription has them (raw EVA, every locus).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> f86v5 f86v6
"""

from __future__ import annotations

import sys
import label_pages


def main() -> None:
    pages = label_pages.read()
    for name in sys.argv[1:]:
        page = pages[name]
        print(f"== {name} hand {page.hand} section {page.section} sheet {page.sheet}")
        for line in page.lines:
            print(f"   {line.locus:12} {line.kind:4} " + " ".join("".join(word) for word in line.words))


if __name__ == "__main__":
    main()
