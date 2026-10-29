"""
Step 1 of the check: the proposal's table and steps applied anew to the part it was built on and to the unseen
parts it names.

Printed   (1) my strip against the reader's on every written word of the book, at S, strict and loose;
          (2) the runs of three of rings 1, 3 and 4 with no mark between them, their rows at every level;
          (3) the places of every run in the book at every level (form clean), with the word before and after
              as written; the opening (built on) apart from the other 17 runs (unseen);
          (4) the opening in the bucket form;
          (5) the words of the three named pages and their share of the book; how common the classes of the
              found rows are, and how many places each found row would have if the three classes stood
              independently of each other.

Run from data/: PYTHONPATH=../scripts:<this folder>:<reader's folder> uv run --project .. python <this file> > ov_reproduce_run.txt
"""

from __future__ import annotations

from collections import Counter
from collections import defaultdict

import ov_base as base
import dvoji_base as reader


def main() -> None:
    lines = base.book("clean")
    rings = base.wheel()
    words = [word for line in lines for word in line if word is not None]
    order = base.page_order(lines)
    print(f"book: {len(lines)} loci, {len(words)} words, {len(order)} pages")

    print("\n(1) my strip against the reader's, every different written word of the book and of the wheel")
    spellings = {word.text for word in words} | {word.text for ring in rings.values() for word in ring if not word.mark}
    for level in ("S", "strict", "loose"):
        differing = [(text, base.key(text, level), reader.key(text, level)) for text in sorted(spellings) if base.key(text, level) != reader.key(text, level)]
        print(f"   level {level}: {len(spellings)} spellings, {len(differing)} differ {differing[:8]}")

    print("\n(2) runs of three of the rings, no mark between")
    sources = []
    for ring, items in rings.items():
        mine = base.runs(items)
        print(f"   {ring}: {len(mine)} runs")
        for run in mine:
            sources.append((ring, run))
            print(f"      {' '.join(word.text for word in run):28} S: {' '.join(base.key(word.text, 'S') for word in run):24} strict: {' '.join(base.key(word.text, 'strict') for word in run):24} loose: {' '.join(base.key(word.text, 'loose') for word in run)}")
    opening = sources[[ring for ring, _ in sources].index("R3")]
    print(f"   {len(sources)} runs; built on: {' '.join(word.text for word in opening[1])}")

    print("\n(3) places of the runs in the book, level by level (form clean)")
    for level in base.LEVELS:
        index = defaultdict(list)
        for line in lines:
            for at in range(len(line) - 2):
                three = line[at : at + 3]
                if all(word is not None for word in three):
                    index[tuple(base.key(word.text, level) for word in three)].append((line, at))
        total = pages = 0
        on_named = 0
        print(f"   ----- level {level}")
        for ring, run in sources:
            row = tuple(base.key(word.text, level) for word in run)
            for line, at in index.get(row, []):
                total += 1
                on_named += line[at].page in base.NAMED
                around = " ".join(("?" if word is None else word.text) for word in line[max(0, at - 1) : at + 4])
                tag = "BUILT ON" if run is opening[1] else "unseen  "
                print(f"      {tag} {ring} {' '.join(word.text for word in run):24} = {' '.join(row):16} at {line[at].where:10} hand {line[at].hand} {line[at].kind} place {at + 1:2} of {len(line):2}: {'| ' if at == 0 else ''}{around}{' |' if at + 3 == len(line) else ''}")
        found_pages = {line[at].page for ring, run in sources for line, at in index.get(tuple(base.key(word.text, level) for word in run), [])}
        print(f"      places {total} on {len(found_pages)} pages; on the three named pages {on_named}")

    print("\n(4) the opening in the bucket form, level loose")
    bucket = base.book("bucket")
    row = tuple(base.key(word.text, "loose") for word in opening[1])
    for line in bucket:
        for at in range(len(line) - 2):
            three = line[at : at + 3]
            if all(word is not None for word in three) and tuple(base.key(word.text, "loose") for word in three) == row:
                print(f"      {line[at].where:10} hand {line[at].hand} {line[at].kind} place {at + 1} of {len(line)}: {' '.join(word.text for word in three)}")

    print("\n(5) the named pages and the classes of the found rows")
    per_page = Counter(word.page for word in words)
    named = sum(per_page[page] for page in base.NAMED)
    print(f"   words: " + ", ".join(f"{page} {per_page[page]}" for page in base.NAMED) + f"; together {named} of {len(words)} = {named / len(words):.2%}")
    windows = sum(1 for line in lines for at in range(len(line) - 2) if all(word is not None for word in line[at : at + 3]))
    windows_named = Counter(line[at].page for line in lines for at in range(len(line) - 2) if all(word is not None for word in line[at : at + 3]))
    print(f"   windows of three: {windows} in the book; " + ", ".join(f"{page} {windows_named[page]}" for page in base.NAMED) + f"; together {sum(windows_named[page] for page in base.NAMED) / windows:.2%}")
    classes = Counter(base.key(word.text, "loose") for word in words)
    ranks = {name: at for at, (name, _) in enumerate(classes.most_common(), 1)}
    print(f"   different loose classes in the book: {len(classes)}")
    for ring, run in sources:
        row = tuple(base.key(word.text, "loose") for word in run)
        expected = windows
        for name in row:
            expected *= classes[name] / len(words)
        print(f"      {ring} {' '.join(row):22} classes: " + ", ".join(f"{name} {classes[name]} (rank {ranks.get(name, '-')})" for name in row) + f"; places if independent {expected:.2f}")


if __name__ == "__main__":
    main()
