"""
Visible text of a downloaded web page, without scripts, styles and markup, for reading a source whole.
No measurement.

The page is untrusted data: it lives in a folder of its own and comes here as an argument; Python runs
isolated.

Run: python3 -I html_text.py <page.html> > <page>_text.txt
"""

from __future__ import annotations

import sys
from pathlib import Path
from html.parser import HTMLParser

UNSEEN = {"script", "style", "noscript", "svg", "head"}
BREAKING = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "td", "th", "blockquote", "pre", "dt", "dd"}


def main() -> None:
    page = Path(sys.argv[1]).read_bytes().decode("utf-8", errors="replace")
    reader = VisibleText()
    reader.feed(page)
    print(reader.text())


class VisibleText(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.pieces: list[str] = []
        self.hidden = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in UNSEEN:
            self.hidden += 1

        if tag in BREAKING:
            self.pieces.append("\n")

        if tag == "img":
            described = dict(attrs)
            self.pieces.append(f"[img {described.get('src', '')} | {described.get('alt', '')}]")

    def handle_endtag(self, tag: str) -> None:
        if tag in UNSEEN and self.hidden:
            self.hidden -= 1

        if tag in BREAKING:
            self.pieces.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.hidden:
            self.pieces.append(data)

    def text(self) -> str:
        lines = [" ".join(line.split()) for line in "".join(self.pieces).splitlines()]

        return "\n".join(line for line in lines if line)


if __name__ == "__main__":
    main()
