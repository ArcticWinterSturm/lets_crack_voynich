"""
Which lines of the book begin like a ring of the wheel f57v begins, or carry a stretch of a ring in order?

A ring is the list of its words clockwise from its start bar (marks left out). A word of a line carries a word
of the ring when, with the spelling evened out (t as k, f as p, sh as ch, cth as ckh, cfh as cph, runs of e as
one e, edy as ey), the two are the same or the word of the line is the word of the ring with one or two signs
in front (p f t k d y s o q). A stretch is ring words i, i+1, ... carried by words of the line in the same
order with at most GAP other words between two of them. Every locus of the book is searched (the wheel page
itself left out), every start on every ring.

Next to it: the same search with the words of each ring dealt anew over its places (DEALS times).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import json
import random
import label_pages
from pathlib import Path
from collections import Counter
from collections import defaultdict

PACK = Path(__file__).resolve().parents[2] / "isolog" / "pack.json"
GAP = 3
DEALS = 200
FRONT = set("pftkdysoq")
EVEN = [("cth", "ckh"), ("cfh", "cph"), ("sh", "ch"), ("t", "k"), ("f", "p")]
PLACES = None


def main() -> None:
    pack = json.loads(PACK.read_text())
    rings = {name: [item["text"] for item in pack[name] if item["kind"] == "word"] for name in ("ring1", "ring3", "ring4")}
    for name, words in rings.items():
        print(name, " ".join(words))
    lines = book_lines()
    print(f"\nlines of the book outside f57v: {len(lines)}; first lines of paragraphs {sum(1 for l in lines if l['first'])}, other lines of paragraphs {sum(1 for l in lines if l['kind'] == 'P' and not l['first'])}, circles {sum(1 for l in lines if l['kind'] == 'C')}, rays {sum(1 for l in lines if l['kind'] == 'R')}, labels {sum(1 for l in lines if l['kind'] == 'L')}")

    found = search(rings, lines)
    report(found, lines)

    rng = random.Random(57)
    print(f"\n== the rings with their words dealt anew, {DEALS} times: lines with a stretch of 3 and more / 4 and more, and among them first lines of paragraphs")
    real3 = [hit for hit in found if hit[0] >= 3]
    real4 = [hit for hit in found if hit[0] >= 4]
    lines3 = {hit[1] for hit in real3}
    lines4 = {hit[1] for hit in real4}
    first3 = {i for i in lines3 if lines[i]["first"]}
    counts3, counts4, firsts3 = [], [], []
    for _ in range(DEALS):
        dealt = {name: rng.sample(words, len(words)) for name, words in rings.items()}
        hits = search(dealt, lines)
        got3 = {hit[1] for hit in hits if hit[0] >= 3}
        counts3.append(len(got3))
        counts4.append(len({hit[1] for hit in hits if hit[0] >= 4}))
        firsts3.append(sum(1 for i in got3 if lines[i]["first"]))
    print(f"   wheel as it is: {len(lines3)} lines with 3+, {len(lines4)} with 4+, first lines among the 3+: {len(first3)}")
    print(f"   dealt anew: 3+ mean {sum(counts3) / DEALS:.1f} (as many or more in {sum(c >= len(lines3) for c in counts3)} of {DEALS}); 4+ mean {sum(counts4) / DEALS:.2f} (as many or more in {sum(c >= len(lines4) for c in counts4)} of {DEALS}); first lines among 3+ mean {sum(firsts3) / DEALS:.2f} (as many or more in {sum(c >= len(first3) for c in firsts3)} of {DEALS})")


def book_lines() -> list[dict]:
    out = []
    for name, page in label_pages.read().items():
        if name == "f57v":
            continue
        opened = False
        for line in page.lines:
            words = [w if isinstance(w, str) else "".join(w) for w in line.words]
            first = line.kind.startswith("P") and getattr(line, "opens", None)
            out.append({"page": name, "locus": line.locus, "kind": line.kind[0], "words": words, "even": [even(w) for w in words], "first": False, "hand": page.hand})
    mark_first_lines(out)
    return out


def mark_first_lines(lines: list[dict]) -> None:
    """
    The first lines of paragraphs are taken from the corpus table (token.opens on the first word of the locus).
    """
    import corpus

    opening = {(token.page, str(token.locus)) for token in corpus.tokens() if token.kind == "P" and token.place == 1 and token.opens}
    for line in lines:
        number = line["locus"].split(".")[-1]
        line["first"] = (line["page"], number) in opening


def even(word: str) -> str:
    for old, new in EVEN:
        word = word.replace(old, new)
    word = re.sub(r"e+", "e", word)
    return re.sub(r"edy$", "ey", word)


def carries(line_word: str, ring_word: str) -> bool:
    if line_word == ring_word:
        return True
    if line_word.endswith(ring_word):
        front = line_word[: len(line_word) - len(ring_word)]
        return 0 < len(front) <= 2 and set(front) <= FRONT
    return False


def carried_places(lines: list[dict], vocabulary: set[str]) -> list[dict[str, list[int]]]:
    """
    For every line: evened ring word -> places of the line words that carry it.
    """
    out = []
    for line in lines:
        here: dict[str, list[int]] = {}
        for at, word in enumerate(line["even"]):
            for ring_word in vocabulary:
                if carries(word, ring_word):
                    here.setdefault(ring_word, []).append(at)
        out.append(here)
    return out


def search(rings: dict[str, list[str]], lines: list[dict]) -> list[tuple]:
    """
    Every stretch of two and more ring words: (length, line index, ring, start in the ring, pairs).
    """
    global PLACES
    evened = {name: [even(w) for w in words] for name, words in rings.items()}
    if PLACES is None:
        PLACES = carried_places(lines, {w for ring in evened.values() for w in ring})
    out = []
    for index, here in enumerate(PLACES):
        if len(here) < 1:
            continue
        for name, ring in evened.items():
            n = len(ring)
            for start in range(n):
                for at in here.get(ring[start], ()):
                    pairs = [(at, start)]
                    place, last = start, at
                    while len(pairs) < n:
                        place = (place + 1) % n
                        step = next((j for j in here.get(ring[place], ()) if last < j <= last + 1 + GAP), None)
                        if step is None:
                            break
                        pairs.append((step, place))
                        last = step
                    if len(pairs) >= 2:
                        out.append((len(pairs), index, name, start, tuple(pairs)))
    return out


def report(found: list[tuple], lines: list[dict]) -> None:
    best: dict[int, tuple] = {}
    for hit in found:
        if hit[1] not in best or hit[0] > best[hit[1]][0]:
            best[hit[1]] = hit
    by_length = Counter((hit[0], kind_of(lines[hit[1]])) for hit in best.values())
    print("\n== best stretch of every line: how many lines, by length of the stretch and by kind of line")
    kinds = ["first line", "other line", "circle", "ray", "label"]
    totals = Counter(kind_of(line) for line in lines)
    print("length  " + "  ".join(f"{k:>11}" for k in kinds))
    for length in sorted({key[0] for key in by_length}, reverse=True):
        print(f"{length:>6}  " + "  ".join(f"{by_length[(length, k)]:>11}" for k in kinds))
    print(" lines  " + "  ".join(f"{totals[k]:>11}" for k in kinds))

    print("\n== every line with a stretch of three and more ring words")
    rings = None
    for hit in sorted(best.values(), key=lambda h: (-h[0], h[1])):
        if hit[0] < 3:
            continue
        line = lines[hit[1]]
        carried = " | ".join(f"{line['words'][at]}" for at, _ in hit[4])
        print(f"  {hit[0]}  {line['locus']:<10} {kind_of(line):<10} hand {line['hand']}  {hit[2]} from word {hit[3] + 1}: {carried}")
        print(f"       {' '.join(line['words'])}")

    print("\n== where on the rings the stretches of two and more begin (lines counted once per ring start), first lines of paragraphs against other lines of paragraphs")
    starts: dict[tuple[str, int], Counter] = defaultdict(Counter)
    seen = set()
    for length, index, name, start, pairs in found:
        if (index, name, start) in seen or pairs[0][0] != 0:
            continue
        seen.add((index, name, start))
        starts[(name, start)][kind_of(lines[index])] += 1
    print("   (only stretches whose first ring word is carried by the FIRST word of the line)")
    for (name, start), c in sorted(starts.items(), key=lambda item: -sum(item[1].values()))[:25]:
        print(f"   {name} word {start + 1:>2}: first lines {c['first line']:>3}, other lines {c['other line']:>3}, circles {c['circle']}, rays {c['ray']}, labels {c['label']}")


def kind_of(line: dict) -> str:
    if line["kind"] == "P":
        return "first line" if line["first"] else "other line"
    return {"C": "circle", "R": "ray", "L": "label"}.get(line["kind"], "other line")


if __name__ == "__main__":
    main()
