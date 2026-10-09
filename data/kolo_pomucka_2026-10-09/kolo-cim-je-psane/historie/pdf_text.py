"""
Text of a downloaded PDF, page by page, for reading a source with my own eyes instead of through a
summarising tool. No measurement: it only prints what the file holds.

The PDF is untrusted data: it lives in a folder of its own, this script lives elsewhere and gets the path as
an argument, and Python runs isolated.

Run: uv run --with pypdf python -I pdf_text.py <file.pdf> > <file>_text.txt
"""

from __future__ import annotations

import sys
from pathlib import Path

from pypdf import PdfReader


def main() -> None:
    source = Path(sys.argv[1])

    for number, text in enumerate(pages_of(source), start=1):
        print(f"===== page {number} =====")
        print(text)


def pages_of(source: Path) -> list[str]:
    reader = PdfReader(str(source))

    return [page.extract_text() or "" for page in reader.pages]


if __name__ == "__main__":
    main()
