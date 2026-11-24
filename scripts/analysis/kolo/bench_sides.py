"""
Does the text look different on the two sides of a benched gallows (ckh, cth, cph, cfh)?

RemoteFox 19 Nov 2026: can the text show that the gallows in a bench change the quarters, over more pages, with
patterns? If a bench says the wheel moved to another quarter (or was set anew), the words around a word with a
bench should differ from the words around a word with the same gallows bare.

A pivot is a word with one gallows, benched or bare. Benched pivots are set against bare pivots of the same page,
the same gallows and the same last sign (`same_start`: also the same first sign of the word).

Measure   the total variation distance between benched and bare pivots of: the start of the word after and two
          after, the end of the word before and two before; the starts of all words before the pivot against all
          words after it in the line (benched minus bare); p against f on the two sides of a ckh / cth bench in a
          line (descriptive counts); pages where a q-word after a benched pivot is commoner than after a bare one.
Null      the bench label dealt anew inside the groups (500 deals), z and the deals as far.
sides     the measures on the four pages, language A and language B.
split     the start and end contrasts apart for gallows at the start of the word, after o / qo / y, and inside
          the word; page by page (8 and more of each) for -n before, ch / q / d after.
same_start  A and B, gallows inside the word, the groups also by the first sign of the word; how often a word
          starting with ch, sh, l, d follows -n, benched against bare.

Signs     a word as written in the ZL / RemoteFox transcription (box.language.bench_seam.manuscript); the start of a
          word is a bench (any of the four, as one value), ch, sh, or its first letter; a bench is not read as its
          bare gallows here, it is the thing measured.
Words     `pages`: f66r, f58r, f49v, f85r1 in RemoteFox's reading; `A`, `B`: the ZL pages in Currier's language A
          or B, RemoteFox's four pages among them (A and B are not disjoint from `pages`).
Control   no planted text: every "no" here is weak.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py sides
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py split
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py same_start --words A,B
"""

from __future__ import annotations

import random
import argparse
import collections
from collections.abc import Callable

from box.language import bench_seam

BENCHES = bench_seam.BENCHES
GALLOWS = "ktpf"
DRAWS = 500
SEED = 7
STARTS = ("ckh", "cth", "cph", "cfh", "ch", "sh")
LEAST_BENCHED = 20
LEAST_ON_PAGE = 8

Pivot = dict
Value = Callable[[Pivot], "str | None"]


def main() -> None:
    commands = {"sides": sides, "split": split, "same_start": same_start}
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=tuple(commands))
    parser.add_argument("--words", default="pages,A,B")
    args = parser.parse_args()
    random.seed(SEED)
    commands[args.command](args.words.split(","))


def sides(texts: list[str]) -> None:
    for which in texts:
        lines, pages = text_of(which)
        print(f"\n===== {which}: {len(lines)} lines, {sum(map(len, lines))} words, {len(set(pages))} pages")
        pivots = pivots_of(lines, pages)
        print("pivots:", collections.Counter((p["x"], p["bench"]) for p in pivots).most_common())
        for name, key in (
            ("start of the word after", "after1"),
            ("start of the word two after", "after2"),
            ("end of the word before", "before1"),
            ("end of the word two before", "before2"),
        ):
            contrast(name, pivots, lambda p, key=key: p[key])
        line_halves(pivots)
        p_and_f(lines)
        q_by_page(pivots)


def text_of(which: str) -> tuple[list[list[str]], list[str]]:
    rows = bench_seam.manuscript(which)
    return [[word for word, _ in line] for line in rows], [line[0][1] if line else "" for line in rows]


def pivots_of(lines: list[list[str]], pages: list[str]) -> list[Pivot]:
    out = []
    for line, page in zip(lines, pages):
        for at, word in enumerate(line):
            form = bench_seam.bare(word)
            benches = [bench for bench in BENCHES if bench in word]
            unbenched = word
            for bench in BENCHES:
                unbenched = unbenched.replace(bench, "")
            plain = [sign for sign in GALLOWS if sign in unbenched]
            if len(benches) + len(plain) != 1:
                continue

            out.append(
                {
                    "x": BENCHES[benches[0]] if benches else plain[0],
                    "bench": bool(benches),
                    "page": page,
                    "last": form[-1],
                    "word": word,
                    "at": at,
                    "line": line,
                    "after1": start(line[at + 1]) if at + 1 < len(line) else None,
                    "after2": start(line[at + 2]) if at + 2 < len(line) else None,
                    "before1": line[at - 1][-1] if at else None,
                    "before2": line[at - 2][-1] if at > 1 else None,
                }
            )
    return out


def start(word: str) -> str:
    for sign in STARTS:
        if word.startswith(sign):
            return "bench" if len(sign) == 3 else sign
    return word[0]


def groups_of(pivots: list[Pivot], by_start: bool = False) -> dict:
    """Pivots by page, gallows and last sign (and first sign of the word), only groups with both labels."""
    groups = collections.defaultdict(list)
    for pivot in pivots:
        key = (pivot["page"], pivot["x"], pivot["last"])
        if by_start:
            key += (start(bench_seam.bare(pivot["word"])),)
        groups[key].append(pivot)
    return {key: group for key, group in groups.items() if len({p["bench"] for p in group}) == 2}


def dealt(groups: dict) -> list[tuple[Pivot, bool]]:
    out = []
    for group in groups.values():
        labels = [p["bench"] for p in group]
        random.shuffle(labels)
        out.extend(zip(group, labels))
    return out


def distance(pairs: list[tuple[Pivot, bool]], value: Value) -> float:
    counts = {True: collections.Counter(), False: collections.Counter()}
    for pivot, label in pairs:
        if value(pivot) is not None:
            counts[label][value(pivot)] += 1
    totals = {label: sum(counts[label].values()) or 1 for label in counts}
    keys = sorted(set(counts[True]) | set(counts[False]))
    return sum(abs(counts[True][key] / totals[True] - counts[False][key] / totals[False]) for key in keys) / 2


def contrast(name: str, pivots: list[Pivot], value: Value, by_start: bool = False) -> None:
    groups = groups_of(pivots, by_start)
    own = [(p, p["bench"]) for group in groups.values() for p in group]
    seen = distance(own, value)
    null = [distance(dealt(groups), value) for _ in range(DRAWS)]
    centre = sum(null) / len(null)
    spread = (sum((one - centre) ** 2 for one in null) / len(null)) ** 0.5 or 1e-9
    benched = collections.Counter(value(p) for p, label in own if label and value(p) is not None)
    plain = collections.Counter(value(p) for p, label in own if not label and value(p) is not None)
    print(
        f"\n{name}: distance {seen:.3f}, dealt {centre:.3f} ({min(null):.3f}-{max(null):.3f}), z "
        f"{(seen - centre) / spread:+.1f}, {sum(one >= seen for one in null)}/{DRAWS}; benched "
        f"{sum(benched.values())}, plain {sum(plain.values())}"
    )
    keys = sorted(set(benched) | set(plain), key=lambda key: (-(benched[key] + plain[key]), key))[:12]
    print(
        "   "
        + "  ".join(
            f"{key} {benched[key] / max(1, sum(benched.values())):.2f}/{plain[key] / max(1, sum(plain.values())):.2f}"
            for key in keys
        )
    )


def line_halves(pivots: list[Pivot]) -> None:
    """The starts of all the words before the pivot against all the words after it, benched against plain."""

    def gap(pairs: list[tuple[Pivot, bool]]) -> tuple[float, dict]:
        out = {}
        for label in (True, False):
            before, after = collections.Counter(), collections.Counter()
            for pivot, own in pairs:
                if own != label:
                    continue

                before.update(start(word) for word in pivot["line"][: pivot["at"]])
                after.update(start(word) for word in pivot["line"][pivot["at"] + 1 :])
            a, b = sum(before.values()) or 1, sum(after.values()) or 1
            out[label] = sum(abs(before[key] / a - after[key] / b) for key in sorted(set(before) | set(after))) / 2
        return out[True] - out[False], out

    groups = groups_of(pivots)
    own = [(p, p["bench"]) for group in groups.values() for p in group]
    seen, parts = gap(own)
    null = [gap(dealt(groups))[0] for _ in range(DRAWS)]
    centre = sum(null) / len(null)
    spread = (sum((one - centre) ** 2 for one in null) / len(null)) ** 0.5 or 1e-9
    print(
        f"\nthe line before against the line after (starts of words): benched {parts[True]:.3f}, plain "
        f"{parts[False]:.3f}, difference {seen:+.3f}, dealt {centre:+.3f}, z {(seen - centre) / spread:+.1f}, "
        f"{sum(one >= seen for one in null)}/{DRAWS}"
    )


def p_and_f(lines: list[list[str]]) -> None:
    """p and f on the two sides: the nearest p/f word before and after, the same letter or not, by what lies between."""

    def letter(word: str) -> str | None:
        found = {sign for sign in "pf" if sign in word}
        return found.pop() if len(found) == 1 else None

    def kt_bench_before(line: list[str], at: int) -> bool:
        return any(bench in word for word in line[:at] for bench in ("ckh", "cth"))

    found = collections.Counter()
    for line in lines:
        marks = [(at, letter(word)) for at, word in enumerate(line) if letter(word)]
        for (left, a), (right, b) in zip(marks, marks[1:]):
            between = line[left + 1 : right]
            kind = (
                "kt bench between"
                if any(bench in word for word in between for bench in ("ckh", "cth"))
                else "no bench between"
            )
            ends = (
                "one is benched"
                if any(bench in line[at] for at in (left, right) for bench in ("cph", "cfh"))
                else "both plain"
            )
            found[(kind, ends, min(right - left, 4), a == b)] += 1
    print("\np / f neighbours in a line (next p/f word): same letter / all, by words apart (4 = four and more)")
    for kind in ("no bench between", "kt bench between"):
        for ends in ("both plain", "one is benched"):
            cells = [
                f"{apart}: {found[(kind, ends, apart, True)]}/{found[(kind, ends, apart, True)] + found[(kind, ends, apart, False)]}"
                for apart in (1, 2, 3, 4)
            ]
            print(f"   {kind}, {ends}:  " + "   ".join(cells))
    total = collections.Counter(sign for line in lines for word in line for sign in "pf" if sign in word)
    print(f"   all words: p {total['p']}, f {total['f']} (f share {total['f'] / max(1, sum(total.values())):.2f})")
    for name, after_bench in (("after a kt bench in the line", True), ("before any kt bench / no bench", False)):
        count = collections.Counter(
            sign
            for line in lines
            for at, word in enumerate(line)
            if kt_bench_before(line, at) == after_bench
            for sign in "pf"
            if sign in word
        )
        print(f"   {name}: p {count['p']}, f {count['f']} (f share {count['f'] / max(1, sum(count.values())):.2f})")


def q_by_page(pivots: list[Pivot]) -> None:
    """Page by page: the share of q-words right after a benched pivot against a plain one ending the same (in y)."""
    rows = collections.defaultdict(collections.Counter)
    for pivot in pivots:
        if pivot["last"] == "y" and pivot["after1"]:
            rows[pivot["page"]][(pivot["bench"], pivot["after1"] == "q")] += 1
    up = down = 0
    for row in rows.values():
        benched, plain = row[(True, True)] + row[(True, False)], row[(False, True)] + row[(False, False)]
        if benched >= 5 and plain >= 5:
            a, b = row[(True, True)] / benched, row[(False, True)] / plain
            up += a > b
            down += a < b
    print(
        f"\npages (at least 5 of each, pivot ends in y): q-word after a benched pivot more often than after a plain one on {up}, less often on {down}"
    )


def place_of_gallows(word: str) -> str:
    form = bench_seam.bare(word)
    if form[0] in GALLOWS:
        return "start"
    return "after o/qo/y" if form.lstrip("qoy")[:1] in tuple(GALLOWS) else "inside"


def split(texts: list[str]) -> None:
    """The contrasts of `sides` split by where the bench stands in the word, and page by page."""
    for which in texts:
        lines, pages = text_of(which)
        pivots = pivots_of(lines, pages)
        print(f"\n===== {which}")
        for where in ("start", "after o/qo/y", "inside"):
            part = [p for p in pivots if place_of_gallows(p["word"]) == where]
            benched = sum(p["bench"] for p in part)
            print(f"\n--- gallows {where}: benched {benched}, plain {sum(not p['bench'] for p in part)}")
            if benched < LEAST_BENCHED:
                continue

            contrast("end of the word before", part, lambda p: p["before1"])
            contrast("start of the word after", part, lambda p: p["after1"])
        for name, key, sign in (
            ("word before ends in n", "before1", "n"),
            ("word after starts with ch", "after1", "ch"),
            ("word after starts with q", "after1", "q"),
            ("word after starts with d", "after1", "d"),
        ):
            up = down = 0
            for page in sorted(set(pages)):
                cells = collections.Counter(
                    (p["bench"], p[key] == sign) for p in pivots if p["page"] == page and p[key] is not None
                )
                benched, plain = (
                    cells[(True, True)] + cells[(True, False)],
                    cells[(False, True)] + cells[(False, False)],
                )
                if benched >= LEAST_ON_PAGE and plain >= LEAST_ON_PAGE:
                    up += cells[(True, True)] / benched > cells[(False, True)] / plain
                    down += cells[(True, True)] / benched < cells[(False, True)] / plain
            print(f"pages with 8+ of each: {name}: more often by a benched word on {up}, less often on {down}")


def same_start(texts: list[str]) -> None:
    """Gallows inside the word, the groups also by the first sign of the word: is -n before still a bench sign?"""
    for which in texts:
        lines, pages = text_of(which)
        pivots = [p for p in pivots_of(lines, pages) if place_of_gallows(p["word"]) == "inside"]
        print("=====", which, "gallows inside, groups also by the first sign of the word")
        contrast("end of the word before", pivots, lambda p: p["before1"], by_start=True)
        contrast("start of the word after", pivots, lambda p: p["after1"], by_start=True)
        pairs = collections.Counter()
        for group in groups_of(pivots, by_start=True).values():
            for p in group:
                pairs[(start(bench_seam.bare(p["word"])), p["bench"], p["before1"] == "n")] += 1
        for sign in ("ch", "sh", "l", "d"):
            benched = pairs[(sign, True, True)], pairs[(sign, True, True)] + pairs[(sign, True, False)]
            plain = pairs[(sign, False, True)], pairs[(sign, False, True)] + pairs[(sign, False, False)]
            print(
                f"   word starts with {sign}: after -n benched {benched[0]}/{benched[1]}, plain {plain[0]}/{plain[1]}"
            )


if __name__ == "__main__":
    main()
