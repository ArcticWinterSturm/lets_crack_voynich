"""
Does the text of a ring begin with a word that is a label on the same page? (a reader's observation, 2 Oct 2026)

On the zodiac and astronomical pages the text runs in rings and rays (loci C and R) and figures or stars have
labels (loci L). The reader of docs/pozorovani/popisky_zodiak_astro.md saw several rings whose first words are a
label of the same page. Counted for every ring or ray with at least six words: is one of its first three words a
label word of its page (three glyphs or more; as written, and with the beginning of the word taken off)?
Compared with the same share for three-word windows elsewhere in the same rings and with the first three words
against the labels of the other pages of the section.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ring_start.py
"""

from __future__ import annotations

from label_pages import read
from word_parts import parts

WINDOW = 3


def main() -> None:
    pages = read()
    for title, form in (("as written", lambda w: w), ("without the beginning", lambda w: tuple(parts(w)[1:]))):
        for sections in ("Z", "AC", "ZAC"):
            chosen = [p for p in pages.values() if p.section in sections]
            labels = {p.name: {form(w) for line in p.lines if line.kind.startswith("L") for w in line.words if len(w) >= 3} for p in chosen}
            first = other = rings = elsewhere = windows = 0
            examples = []
            for page in chosen:
                foreign = set().union(*(labels[q.name] for q in chosen if q.name != page.name and q.section == page.section)) - labels[page.name]
                for line in page.lines:
                    if line.kind[0] not in "CR" or len(line.words) < 2 * WINDOW:
                        continue
                    words = [form(w) for w in line.words]
                    rings += 1
                    hit = [w for w in words[:WINDOW] if w in labels[page.name]]
                    first += bool(hit)
                    other += any(w in foreign for w in words[:WINDOW])
                    if hit and len(examples) < 6:
                        examples.append(f"{line.locus} {''.join(line.words[0])} {''.join(line.words[1])}")
                    for start in range(WINDOW, len(words) - WINDOW + 1):
                        windows += 1
                        elsewhere += any(w in labels[page.name] for w in words[start : start + WINDOW])
            share = len(set().union(*labels.values()))
            print(f"  {title:<22} sections {sections:<4} {rings} rings and rays: a label word of the page among the first {WINDOW} words {first} ({first / rings:.0%}); in a window of {WINDOW} elsewhere in the ring {elsewhere / windows:.0%}; first {WINDOW} words against labels of other pages only {other / rings:.0%}   e.g. " + "; ".join(examples[:4]))


if __name__ == "__main__":
    main()
