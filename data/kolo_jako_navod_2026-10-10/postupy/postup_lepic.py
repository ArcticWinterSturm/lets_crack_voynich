"""
Hand run of the procedure "gluer" (the wheel as a table of word edges, nothing turns).

For every word of the opening of f66r.50 and of line f66r.51: what already stands (the last glyph of the word
before, or nothing), what the body of the word begins with, the start the seam table gives there (paragraph text
of hands 1 to 3, circular text of the book, hand 1 alone), the entries of the wheel that carry the same join (an
item, mark or word, ending in the same glyph, followed by a word whose body begins with the same kind of glyph)
with the start each of them shows, and the start the leaf writes. Then the line with the starts taken off.

Free variants are merged as in the seam table of the project (t as k, f as p, sh as ch). The tables are those of
navod/sev_zbytek (seamlib, text_cache.json, loci_cache.json); nothing is counted anew but the two table rows per
word. A look, no test.

Run: python3 postup_lepic.py > postup_lepic_run.txt
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
SEV = HERE.parent / "sev_zbytek"
sys.path.insert(0, str(SEV))

import seamlib as s  # noqa: E402

RINGS = {
    "1": "[v] saly soeos [vs ar] okees [o d] soefchees [l m] sos okey defo [f o] rkedam [sh] ofol sar ddal yty [s y] daiir otey dshdy dkals oty pchchy [a r] opaiin dal karody [v r] okeey daram qokar okal okal [d o l] shkeal dydas [o k] sher saiin",
    "3": "daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar [yf] aros [s y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]",
    "4": "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] ar [o] [r] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]",
}
OPENING = ["pdaiin", "oteedy", "opchedy"]
LINE_51 = ["sair", "shekey", "qokeedar", "okal", "okedy", "qokeedy", "qokal", "okedy", "qokshd"]
TALL = {"k", "p"}
BENCH = {"ch"}
NOT_WRITTEN = {"v", "x", "172", "vo", "170", "171", "169"}


def kind(glyph: str) -> str:
    if glyph in TALL or glyph in {"ckh", "cph"}:
        return "tall"

    if glyph in BENCH:
        return "bench"

    return glyph


def flat(written: str) -> list[tuple[str, bool]]:
    items, inside = [], False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token in "[]":
            inside = token == "["
            continue

        items.append((token, inside))
    return items


def wheel_entries() -> list[dict]:
    entries = []
    for ring, written in RINGS.items():
        items = flat(written)
        for place, (word, is_mark) in enumerate(items):
            glyphs = s.glyphs(word)
            if is_mark or len(glyphs) < 2:
                continue

            before, before_mark = items[place - 1] if place else ("", True)
            start, first = s.shape(glyphs)
            last = s.glyphs(before)[-1] if before else "bar"
            if before in NOT_WRITTEN or not before:
                last = "nothing"
            entries.append({"ring": ring, "before": f"[{before}]" if before_mark else before, "last": last, "word": word, "start": start, "first": kind(first)})
    return entries


def circle_table() -> dict:
    loci = json.loads((SEV / "loci_cache.json").read_text())
    starts: dict[tuple[str, str], Counter] = {}
    for row in loci:
        if row["kind"][0] not in "CR" or row["page"] == "f57v":
            continue

        words = [s.glyphs(word) for word in row["words"] if "?" not in word]
        for before, word in zip(words, words[1:]):
            if len(before) > 1 and len(word) > 1:
                start, first = s.shape(word)
                starts.setdefault((before[-1], first), Counter())[start] += 1
    return starts


def line_start_table(lines: list[dict], hands: str) -> dict[str, Counter]:
    """
    The first word of a line that does not open a paragraph, as written: its first glyph by the first glyph of
    the rest of the word, when the first glyph is one of the signs put in front (d y s t p k q o).
    """
    found: dict[str, Counter] = {}
    for line in lines:
        if line["hand"] not in hands or line["line_in_paragraph"] == 0 or not line["raw"]:
            continue

        word = [s.MERGE.get(glyph, glyph) for glyph in line["raw"][0]]
        if len(word) < 3:
            continue

        found.setdefault(kind(word[1]), Counter())[word[0]] += 1
    return found


def said(found: Counter, many: int = 4) -> str:
    total = sum(found.values())
    return ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(many)) + f" (of {total})" if total else "no pairs"


def run(words: list[str], opens_paragraph: bool, tables: dict, entries: list[dict], heads: dict) -> list[str]:
    lines, rests = [], []
    before = None
    for word in words:
        glyphs = s.glyphs(word)
        if before is None and opens_paragraph:
            glyphs = glyphs[1:]
        start, first = s.shape(glyphs)
        rest = s.rest_of(glyphs)
        rests.append(rest)
        lines.append(f"  {word}")
        if before is None:
            lines.append(f"    stands before: nothing ({'first word of a paragraph: the sign ' + word[0] + ' is put in front of the whole' if opens_paragraph else 'first word of a line'})")
            lines.append(f"    body {rest}, begins with {kind(first)}; the leaf writes the start: {start}")
            lines.append(f"    first words of other lines before {kind(first)}, hands 1 to 3: {said(heads.get(kind(first), Counter()))}")
            same = [entry for entry in entries if entry["last"] == "nothing" and entry["first"] == kind(first)]
            other = [entry for entry in entries if entry["before"][0] != "[" and entry["first"] == kind(first)]
            lines.append("    wheel, word after the bar or after a sign the book does not write: " + (", ".join(f"{entry['before']} {entry['word']} ({entry['start']})" for entry in same) or "none"))
            lines.append("    wheel, word after a word, the same kind of body: " + (", ".join(f"{entry['word']} ({entry['start']})" for entry in other) or "none"))
        else:
            last = s.glyphs(before)[-1]
            lines.append(f"    stands before: {before}, ends in -{last}; body {rest}, begins with {kind(first)}; the leaf writes the start: {start}")
            for name, table in tables.items():
                found = Counter()
                for (end, begins), starts in table.items():
                    if end == last and kind(begins) == kind(first):
                        found.update(starts)
                lines.append(f"    {name}: {said(found)}")
            same = [entry for entry in entries if entry["last"] == last and entry["first"] == kind(first)]
            lines.append("    wheel entries with this join: " + (", ".join(f"ring {entry['ring']} {entry['before']} {entry['word']} ({entry['start']})" for entry in same) or "none"))
        before = word
    lines.append("  with the starts taken off: " + " ".join(rests))
    return lines


def main() -> None:
    text = s.text_lines()
    tables = {
        "seam table, paragraphs of hands 1 to 3": s.starts_table(text, "123"),
        "seam table, paragraphs of hand 1": s.starts_table(text, "1"),
        "seam table, circular text of the book": circle_table(),
    }
    entries = wheel_entries()
    heads = line_start_table(text, "123")
    print("OPENING OF f66r.50 (first line of a paragraph)\n")
    print("\n".join(run(OPENING, True, tables, entries, heads)))
    print("\nLINE f66r.51 (second line of the paragraph)\n")
    print("\n".join(run(LINE_51, False, tables, entries, heads)))


if __name__ == "__main__":
    main()
