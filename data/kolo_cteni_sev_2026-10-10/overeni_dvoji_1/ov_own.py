"""
Step 1, my own part: the same table and the same steps on parts of the wheel the reader did not look up.

Parts     (A) runs of three of rings 1, 3 and 4 that cross a group of marks (the marks left out), 30 runs; runs
              over the joint of the rings (end of ring 1 > start of ring 3, end of ring 3 > start of ring 1) and
              'dairal' set before the start of ring 1 and of ring 3, 6 runs. If the pages write stretches of the
              rings again, these stretches are as much ring text as the 18 runs the reader took.
          (B) every run of TWO neighbouring words of the rings with no mark between (31), the pairs lying inside
              the four found runs apart from the 22 others. A pair row has many places, so the share of the
              three named pages can be read off: places on f66r, f86v5, f86v6 against all places, beside the
              share that the vocabulary of the pages gives (every page: windows times the shares of the two
              classes on that page, 'words free inside the page' in closed form).
          (C) one word further: at each of the ten places the word before and the word after, against the item
              before and after the run on the wheel.
          (D) the leaf the reader names as the kill test, f49v, and which pages the vocabulary alone makes the
              likeliest holders of a wheel run (closed form as in B, for the 18 rows of three).
Text      form clean, level loose, f57v left out of the book.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > ov_own_run.txt
"""

from __future__ import annotations

from collections import Counter
from collections import defaultdict

import ov_base as base

LEVEL = "loose"


def main() -> None:
    lines = [line for line in base.book("clean") if next(word for word in line if word is not None).page != "f57v"]
    rings = base.wheel()
    index3, index2 = indexed(lines, 3), indexed(lines, 2)
    words_on, classes_on = Counter(), defaultdict(Counter)
    for line in lines:
        for word in line:
            if word is not None:
                words_on[word.page] += 1
                classes_on[word.page][base.key(word.text, LEVEL)] += 1
    windows = {size: Counter(line[at].page for line in lines for at in range(len(line) - size + 1) if all(word is not None for word in line[at : at + size])) for size in (2, 3)}

    def by_vocabulary(row: tuple[str, ...]) -> tuple[float, float]:
        """
        Places the vocabulary of the pages gives a row: in the book and on the named pages.
        """
        everywhere = named = 0.0
        for page, count in windows[len(row)].items():
            value = float(count)
            for name in row:
                value *= classes_on[page][name] / words_on[page]
            everywhere += value
            named += value if page in base.NAMED else 0.0
        return everywhere, named

    print("(A) runs of three that cross a group of marks, over the joint of the rings, and with dairal")
    reader_runs = {tuple(word.text for word in run) for items in rings.values() for run in base.runs(items)}
    crossing = []
    for ring, items in rings.items():
        bare = [word for word in items if not word.mark]
        for run in base.runs(bare):
            if tuple(word.text for word in run) not in reader_runs:
                crossing.append((f"{ring} across marks", [word.text for word in run]))
    first1, first3 = [word.text for word in rings["R1"] if not word.mark], [word.text for word in rings["R3"] if not word.mark]
    crossing += [
        ("joint R1 > R3", first1[-2:] + first3[:1]),
        ("joint R1 > R3", first1[-1:] + first3[:2]),
        ("joint R3 > R1", first3[-2:] + first1[:1]),
        ("joint R3 > R1", first3[-1:] + first1[:2]),
        ("dairal + R1", ["dairal"] + first1[:2]),
        ("dairal + R3", ["dairal"] + first3[:2]),
    ]
    total = named = 0
    expected_all = expected_named = 0.0
    for name, run in crossing:
        row = tuple(base.key(word, LEVEL) for word in run)
        places = index3.get(row, [])
        everywhere, on_named = by_vocabulary(row)
        expected_all += everywhere
        expected_named += on_named
        total += len(places)
        named += sum(line[at].page in base.NAMED for line, at in places)
        shown = "; ".join(f"{line[at].where} {' '.join(word.text for word in line[at : at + 3])}" for line, at in places[:6])
        print(f"   {name:18} {' '.join(run):26} = {' '.join(row):20} places {len(places):2} (vocabulary gives {everywhere:5.2f})  {shown}")
    print(f"   {len(crossing)} runs: places {total}, on the named pages {named}; the vocabulary of the pages gives {expected_all:.2f} and {expected_named:.2f}")

    print("\n(B) runs of two neighbouring words, no mark between")
    found_rows = [tuple(base.key(word, LEVEL) for word in run.split()) for run in ("daiin otey ofchey", "daiir otey dshdy", "qokar okal okal", "daiin aiin otal")]
    inside_found = {pair for row in found_rows for pair in zip(row, row[1:])}
    pairs = []
    for ring, items in rings.items():
        for run in base.runs(items, 2):
            pairs.append((ring, [word.text for word in run]))
    pairs += [("dairal + R3", ["dairal", "daiin"]), ("dairal + R1", ["dairal", "saly"])]
    tally = defaultdict(lambda: [0, 0, 0.0, 0.0, 0])
    seen = set()
    for ring, run in pairs:
        row = tuple(base.key(word, LEVEL) for word in run)
        if row in seen:
            continue

        seen.add(row)
        places = index2.get(row, [])
        on_named = [f"{line[at].where} {' '.join(word.text for word in line[at : at + 2])}" for line, at in places if line[at].page in base.NAMED]
        everywhere, vocabulary_named = by_vocabulary(row)
        group = "inside a found run" if row in inside_found else "outside the found runs"
        cell = tally[group]
        cell[0] += len(places)
        cell[1] += len(on_named)
        cell[2] += everywhere
        cell[3] += vocabulary_named
        cell[4] += 1
        print(f"   {ring:12} {' '.join(run):18} = {' '.join(row):12} [{group:22}] places {len(places):3}, named {len(on_named):2} (vocabulary: {everywhere:6.1f} and {vocabulary_named:5.2f})  {'; '.join(on_named[:5])}")
    for group, (places, on_named, everywhere, vocabulary_named, rows) in tally.items():
        share = on_named / places if places else float("nan")
        print(f"   {group}: {rows} rows, places {places}, on the named pages {on_named} = {share:.1%}; the vocabulary gives {everywhere:.1f} and {vocabulary_named:.2f} = {vocabulary_named / everywhere:.1%}")
    print(f"   the named pages hold {sum(windows[2][page] for page in base.NAMED) / sum(windows[2].values()):.1%} of the windows of two")

    print("\n(C) one word further at each place of a run of three")
    for ring, items in rings.items():
        for at in range(len(items) - 2):
            three = items[at : at + 3]
            if any(word.mark for word in three):
                continue

            row = tuple(base.key(word.text, LEVEL) for word in three)
            places = index3.get(row, [])
            if not places:
                continue

            before = items[at - 1] if at else None
            after = items[at + 3] if at + 3 < len(items) else None
            print(f"   wheel {ring}: {shown_item(before)} | {' '.join(word.text for word in three)} | {shown_item(after)}")
            for line, place in places:
                left = line[place - 1] if place else None
                right = line[place + 3] if place + 3 < len(line) else None
                agree_left = before is not None and left is not None and not before.mark and base.key(before.text, LEVEL) == base.key(left.text, LEVEL)
                agree_right = after is not None and right is not None and not after.mark and base.key(after.text, LEVEL) == base.key(right.text, LEVEL)
                print(f"      {line[place].where:10} {shown_item(left)} | {' '.join(word.text for word in line[place : place + 3])} | {shown_item(right)}   before agrees: {agree_left}, after agrees: {agree_right}")

    print("\n(D) the pages the vocabulary alone makes the likeliest holders of a wheel run (18 rows of three, closed form)")
    rows = {tuple(base.key(word.text, LEVEL) for word in run) for items in rings.values() for run in base.runs(items)}
    likely = Counter()
    for page, count in windows[3].items():
        for row in rows:
            value = float(count)
            for name in row:
                value *= classes_on[page][name] / words_on[page]
            likely[page] += value
    ranked = [page for page, _ in likely.most_common()]
    print(f"   expected places in the book {sum(likely.values()):.2f}; on the named pages {sum(likely[page] for page in base.NAMED):.3f}")
    print("   top 15: " + ", ".join(f"{page} {value:.3f}" for page, value in likely.most_common(15)))
    for page in base.NAMED + ("f49v", "f69r", "f89v1", "f107r", "f107v", "f113v"):
        print(f"   {page:6} expected {likely[page]:.4f}, rank {ranked.index(page) + 1 if page in ranked else '-'} of {len(ranked)}; words {words_on[page]}, windows of three {windows[3][page]}")


def indexed(lines: list, size: int) -> dict:
    index = defaultdict(list)
    for line in lines:
        for at in range(len(line) - size + 1):
            run = line[at : at + size]
            if all(word is not None for word in run):
                index[tuple(base.key(word.text, LEVEL) for word in run)].append((line, at))
    return index


def shown_item(word) -> str:
    if word is None:
        return "(edge)"
    return f"[{word.text}]" if word.mark else f"{word.text}={base.key(word.text, LEVEL)}"


if __name__ == "__main__":
    main()
