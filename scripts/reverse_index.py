"""
Reverse index of the words of the manuscript as written (the transliteration data/ZL3b-n.txt, nothing cut):
for every word and every kind of occurrence, one number per page.

  {"pages": ["f1r", "f1v", ..., "f67r1", "f67r2", ...],      in the order of the book
   "flags": {"MISSING": 0, "PRESENT": 1, "UNCERTAIN": 2},
   "index": {"daiin": {"paragraph": [1, 0, 3, ...], "page": [...], ...}, ...}}

Kinds of occurrence: paragraph, label, circular, radial (the type of the locus in the transliteration),
line_start and line_end (first and last word of a locus, any type), paragraph_start (first word of a locus
that opens a paragraph, <%>) and page (anywhere on the page). They overlap. A kind whose vector would be all
zeros is left out of the word.

A number ORs the flags of every occurrence of that kind on the page: PRESENT for a sure reading, UNCERTAIN for
one that may be otherwise, so 3 is "once surely and once maybe". Uncertain are:
  - every reading of a word with alternatives, [o:a] gives both, two places give all four combinations;
  - every word of a stretch with an uncertain space (a comma): or,y gives or, y and ory.
A reading with an unreadable glyph (?) is left out. Rare glyphs keep their code (@169;).

Check: with the first alternative of every bracket, a comma read as a space and a rare glyph as ?, the words
are word for word the column written of data/corpus/tokens.tsv.

The same data goes to tools/reverse_index/data.js for the page there, which opens from a file and so cannot fetch JSON, with the scan of every page (the page links to the scan).

Run from the project root: uv run python scripts/reverse_index.py
"""

from __future__ import annotations

import re
import csv
import json
import itertools
from pathlib import Path
from q_marker import LOCUS
from q_marker import PAGE_HEADER
from q_marker import INLINE_TAG
from q_marker import RARE_GLYPH
from q_marker import INLINE_COMMENT
from label_pages import SCANS

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "ZL3b-n.txt"
TOKENS = ROOT / "data" / "corpus" / "tokens.tsv"
OUT = ROOT / "data" / "reverse_index.json"
PAGE_DATA = ROOT / "tools" / "reverse_index" / "data.js"
FLAGS = {"MISSING": 0, "PRESENT": 1, "UNCERTAIN": 2}
TYPES = {"P": "paragraph", "L": "label", "C": "circular", "R": "radial"}
KINDS = ("page", "paragraph", "label", "circular", "radial", "line_start", "line_end", "paragraph_start")
BRACKET = re.compile(r"\[([^\]]*)\]")
SCAN_DIRECTORY = ROOT / "data" / "scans"


def main() -> None:
    pages, occurrences, first_choice = read_source()
    check(first_choice)
    column = {page: k for k, page in enumerate(pages)}
    index: dict[str, dict[str, list[int]]] = {}
    for page, word, kinds, flag in occurrences:
        vectors = index.setdefault(word, {})
        for kind in kinds:
            vectors.setdefault(kind, [0] * len(pages))[column[page]] |= flag
    index = {word: {kind: index[word][kind] for kind in KINDS if kind in index[word]} for word in sorted(index)}
    written = json.dumps({"pages": pages, "flags": FLAGS, "index": index}, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text(written, encoding="utf-8")
    scans = json.dumps({page: scan_of(page) for page in pages}, separators=(",", ":"))
    PAGE_DATA.write_text(f"window.REVERSE_INDEX = {written};\nwindow.REVERSE_INDEX_SCANS = {scans};\n", encoding="utf-8")
    sure = sum(any(value & FLAGS["PRESENT"] for value in vectors["page"]) for vectors in index.values())
    print(f"{len(pages)} pages, {len(index)} words ({sure} with at least one sure reading), {OUT.stat().st_size / 1e6:.1f} MB -> {OUT.relative_to(ROOT)}")
    for kind in KINDS:
        print(f"  {kind:<16} {sum(kind in vectors for vectors in index.values()):6} words")


def read_source() -> tuple[list[str], list[tuple[str, str, tuple[str, ...], int]], list[str]]:
    """The pages in the order of the book, every occurrence (page, word, kinds, flag) and the words of the check."""
    pages, occurrences, first_choice, page = [], [], [], ""
    for raw in SOURCE.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page = header.group(1)
            pages.append(page)
            continue
        locus = LOCUS.match(raw)
        if not locus:
            continue
        text = locus.group(6)
        kind = TYPES[locus.group(4)]
        opens = "<%>" in text
        text = INLINE_TAG.sub(".", INLINE_COMMENT.sub("", text).replace("{", "").replace("}", "").replace("'", ""))
        stretches = [stretch for stretch in text.split(".") if stretch]
        for place, stretch in enumerate(stretches):
            first_choice += [RARE_GLYPH.sub("?", word) for word in BRACKET.sub(lambda m: m.group(1).split(":")[0], stretch).split(",") if word]
            uncertain = "," in stretch or "[" in stretch
            for reading in readings(stretch):
                for k, word in enumerate(reading):
                    if "?" in word:
                        continue
                    kinds = ["page", kind]
                    if place == 0 and k == 0:
                        kinds.append("line_start")
                        if opens:
                            kinds.append("paragraph_start")
                    if place == len(stretches) - 1 and k == len(reading) - 1:
                        kinds.append("line_end")
                    occurrences.append((page, word, tuple(kinds), FLAGS["UNCERTAIN"] if uncertain else FLAGS["PRESENT"]))
    return pages, occurrences, first_choice


def readings(stretch: str) -> set[tuple[str, ...]]:
    """Every way to read a stretch between sure spaces: each alternative of each bracket, each comma a space or not."""
    pieces = BRACKET.split(stretch)
    choices = [[piece] if k % 2 == 0 else piece.split(":") for k, piece in enumerate(pieces)]
    out = set()
    for chosen in itertools.product(*choices):
        written = "".join(chosen)
        commas = written.count(",")
        for joins in itertools.product((",", ""), repeat=commas):
            parts = written.split(",")
            joined = parts[0] + "".join(join + part for join, part in zip(joins, parts[1:]))
            out.add(tuple(word for word in joined.split(",") if word))
    return out


def scan_of(page: str) -> str | None:
    """The scan that shows a page, chosen as scripts/build_site.py chooses it (parts of foldouts are on the scan of the whole leaf)."""
    for name in [*SCANS.get(page, []), page, page.rstrip("0123456789")]:
        if (SCAN_DIRECTORY / f"{name}.jpg").is_file():
            return f"{name}.jpg"
    return None


def check(first_choice: list[str]) -> None:
    with TOKENS.open(encoding="utf-8") as table:
        written = [row["written"] for row in csv.DictReader(table, delimiter="\t")]
    if first_choice != written:
        at = next((k for k, (a, b) in enumerate(zip(first_choice, written)) if a != b), min(len(first_choice), len(written)))
        raise ValueError(f"word {at}: {first_choice[at - 2 : at + 3]} against tokens.tsv {written[at - 2 : at + 3]} ({len(first_choice)} against {len(written)} words)")


if __name__ == "__main__":
    main()
