"""
Files for reading the text by eye (RemoteFox, 2 Oct 2026: "let the agents use their eyes").

The whole ZL transliteration in raw EVA (no merging of variants), page by page, every line with its address
(f1r.3), a blank line before every new paragraph, non-paragraph loci marked with their type in brackets.
Cut at page boundaries into parts of about PART words: cteni/cast_1.txt, cast_2.txt, ...

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/reading_files.py
"""

from __future__ import annotations

from pathlib import Path
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from q_marker import PAGE_HEADER

PART = 5500
SECTIONS = {"H": "herbář", "B": "lázně", "S": "hvězdy/recepty", "P": "farmacie", "Z": "zodiak", "C": "kosmologie", "A": "astronomie", "T": "text"}
TYPES = {"L": "popisek", "C": "kruh", "R": "paprsek"}


def main() -> None:
    pages = []
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = dict(PAGE_VAR.findall(header.group(2)))
            title = f"=== {header.group(1)} | {SECTIONS.get(variables.get('I'), '?')} | ruka {variables.get('H', '?')} | jazyk {variables.get('L', '?')} | složka {variables.get('Q', '?')} ==="
            pages.append([title, [], 0])
            continue
        locus = LOCUS.match(raw)
        if not locus or not pages:
            continue
        words = tokenize(locus.group(6))
        if not words:
            continue
        mark = "" if locus.group(4) == "P" else f"[{TYPES.get(locus.group(4), locus.group(4))}] "
        if "<%>" in locus.group(6) and locus.group(4) == "P" and pages[-1][1]:
            pages[-1][1].append("")
        pages[-1][1].append(f"{locus.group(1)}.{locus.group(2)}: {mark}{' '.join(words)}")
        pages[-1][2] += len(words)

    out = Path("cteni")
    out.mkdir(exist_ok=True)
    parts, size = [[]], 0
    for title, lines, count in pages:
        if not lines:
            continue
        if size + count > PART * 1.15 and size > 0:
            parts.append([])
            size = 0
        parts[-1].append((title, lines, count))
        size += count
    for number, part in enumerate(parts, 1):
        body = "\n\n".join(title + "\n" + "\n".join(lines) for title, lines, _ in part)
        (out / f"cast_{number}.txt").write_text(body + "\n")
        print(f"  cast_{number}.txt: {part[0][0].split()[1]} – {part[-1][0].split()[1]}, {len(part)} pages, {sum(c for _, _, c in part)} words, {body.count(chr(10)) + 1} lines")


if __name__ == "__main__":
    main()
