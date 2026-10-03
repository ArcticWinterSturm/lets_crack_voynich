"""
Build the line strips of the given pages (default: all pages of milestone 2) into scans/lines.pkl.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/build_lines.py [f103r ...]
"""

from __future__ import annotations

import sys
import pickle
from glyphs.lines import CACHE
from collections import Counter
from glyphs.lines import build_page_lines
from concurrent.futures import ProcessPoolExecutor

PAGES = (
    "f1r f3r f3v f4r f4v f5r f5v f6r f6v f16r f16v f17r f17v f18r f18v f19r f19v f20r f20v f21r f21v f22v f24r f24v f35v f37v f88r f93r f99r f100r "
    "f31r f75r f75v f76r f76v f77r f77v f78r f78v f79r f79v f80r f80v f81r f81v f82r f82v f83r f83v f84r f84v "
    "f103r f104r f105r f106r f107r f108r f111r f112r f113r f114r f116r "
    "f41r f41v f48r f48v f57r f66r f66v "
    "f67r2 f67v2 f68r1 f68v3 f68v2 f69r f70r2"
).split()


def main() -> None:
    pages = sys.argv[1:] or PAGES
    with ProcessPoolExecutor(max_workers=8) as pool:
        per_page = list(pool.map(build_page_lines, pages * 2, ["old"] * len(pages) + ["blocks"] * len(pages)))

    lines = [line for page_lines in per_page for line in page_lines]
    CACHE.write_bytes(pickle.dumps(lines))
    print(len(lines), "usable lines", Counter(line.method for line in lines))


if __name__ == "__main__":
    main()
