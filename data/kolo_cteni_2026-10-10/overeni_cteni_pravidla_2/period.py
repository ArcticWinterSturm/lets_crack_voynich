"""
The step of the reading on the texts of the period: where do seven of nine words in a row begin alike?

Question: the proposal found it in 39 windows and 14 places of 218 texts (Latin, Italian, German, Czech, the
first 60 000 words of each) and says none of the places is a sentence of prose. Does the count come out
again? What stands there when the texts are read whole, and in all 675 texts of 87 groups? And is it the
order of the words that makes it, or do the words dealt in any order give it too?

Measure: as in the reader's same_start.py, the first two letters of a word as read_text gives it, a word of
one letter is alike with nothing. Null: the words of every stretch of BLOCK words in a row dealt anew among
its places (BLOCK is the mean number of paragraph words on a page of the book), DEALS deals.

scan    goes through period/*.txt and keeps what it finds in period_cache.json next to this file; it stops
        after BUDGET seconds and goes on from there when run again.
report  prints the tables from the cache.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> scan|report
"""

from __future__ import annotations

import sys
import json
import time
import numpy
from pathlib import Path
from starts import NEEDED
from starts import WINDOW
from starts import places
from starts import ids_of
from lm_gain import read_text
from collections import Counter
from collections import defaultdict
from starts import alike_in_windows

CACHE = Path(__file__).resolve().parent / "period_cache.json"
READER_GROUPS = ("latin", "italian", "enhg", "mhg", "oldczech")
READER_CUT = 60000
READER_FLOOR = 5000
BLOCK = 170
DEALS = 2
BUDGET = 140
SEED = 675
CONTEXT = 4
KEPT_PLACES = 60
KEPT_REPEATS = 4


def main() -> None:
    mode = sys.argv[1]
    if mode == "scan":
        scan()
    elif mode == "report":
        report()
    else:
        raise ValueError(f"unknown mode {mode}")


def scan() -> None:
    began = time.time()
    found = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    rng = numpy.random.default_rng(SEED)
    names = sorted(path.stem for path in Path("period").glob("*.txt"))
    for name in names:
        if name in found:
            continue
        if time.time() - began > BUDGET:
            break
        found[name] = scanned(name, rng)

    CACHE.write_text(json.dumps(found, ensure_ascii=False))
    print(f"{len(found)} of {len(names)} texts scanned")


def scanned(name: str, rng: numpy.random.Generator) -> dict:
    words = read_text(name)
    out: dict = {"group": name.split("_")[0], "words": len(words)}
    if len(words) < WINDOW:
        return out

    starts = [word[:2] if len(word) >= 2 else None for word in words]
    ids = ids_of(starts)
    hits = seven_alike(ids)
    where = places(hits)
    start, count = Counter(s for s in starts if s is not None).most_common(1)[0]
    blocks = numpy.arange(len(ids)) // BLOCK
    dealt = [seven_alike(deal_inside(ids, blocks, rng)) for _ in range(DEALS)]

    out["windows"] = len(hits)
    out["hits"] = int(hits.sum())
    out["places"] = len(where)
    out["top_start"] = start
    out["top_share"] = count / len(words)
    out["dealt_hits"] = [int(d.sum()) for d in dealt]
    out["dealt_places"] = [len(places(d)) for d in dealt]
    out["shown"] = [shown_place(words, starts, place) for place in where[:KEPT_PLACES]]
    out["repeats"] = sum(1 for a, b in zip(words, words[1:]) if a == b and len(a) >= 2)
    out["repeats_shown"] = repeats_shown(words)
    if out["group"] in READER_GROUPS and len(words) >= READER_FLOOR:
        out["reader"] = as_the_reader(ids[:READER_CUT])

    return out


def seven_alike(ids: numpy.ndarray) -> numpy.ndarray:
    """
    For every window of nine: do seven or more of its words share a start? A start held by seven of nine
    stands among the first three words, so only those are tried.
    """
    count = len(ids) - WINDOW + 1
    hit = numpy.zeros(count, dtype=bool)
    for anchor in range(WINDOW - NEEDED + 1):
        same = numpy.zeros(count, dtype=numpy.int8)
        for other in range(WINDOW):
            same += ids[other : other + count] == ids[anchor : anchor + count]
        hit |= same >= NEEDED

    return hit


def deal_inside(ids: numpy.ndarray, groups: numpy.ndarray, rng: numpy.random.Generator) -> numpy.ndarray:
    home = numpy.argsort(groups, kind="stable")
    drawn = numpy.lexsort((rng.random(len(ids)), groups))
    out = numpy.empty_like(ids)
    out[home] = ids[drawn]
    return out


def shown_place(words: list[str], starts: list[str | None], place: int) -> dict:
    """
    The window with a few words around it, how many of its words are alike and how many different words
    those are.
    """
    window = starts[place : place + WINDOW]
    start, alike = Counter(s for s in window if s is not None).most_common(1)[0]
    different = len({words[place + k] for k in range(WINDOW) if window[k] == start})
    text = " ".join(words[max(0, place - CONTEXT) : place]) + " [ " + " ".join(words[place : place + WINDOW]) + " ] " + " ".join(words[place + WINDOW : place + WINDOW + CONTEXT])
    return {"at": place, "start": start, "alike": alike, "different": different, "text": text}


def repeats_shown(words: list[str]) -> list[str]:
    out = []
    for place in range(len(words) - 1):
        if words[place] == words[place + 1] and len(words[place]) >= 2:
            out.append(" ".join(words[max(0, place - 6) : place + 8]))
            if len(out) == KEPT_REPEATS:
                break

    return out


def as_the_reader(ids: numpy.ndarray) -> dict:
    """
    The reader's own count: the first 60 000 words, windows starting at 0 to len - 10, the largest number alike.
    """
    alike = alike_in_windows(ids)[: len(ids) - WINDOW]
    tally = Counter(int(k) for k in alike[alike >= 4])
    return {"windows": len(alike), "tally": {str(k): v for k, v in tally.items()}, "places": len(places(alike >= NEEDED))}


def report() -> None:
    found = json.loads(CACHE.read_text())
    print(f"{len(found)} texts in the cache, {sum(t['words'] for t in found.values())} words")
    print()
    reader_part(found)
    whole_texts(found)
    by_group(found)
    read_places(found)
    repeats(found)


def reader_part(found: dict) -> None:
    print("=== the reader's count again: texts of 5000 words and more, the first 60 000 words of each")
    total_windows, total_hits, total_places = 0, 0, 0
    for group in READER_GROUPS:
        texts = [t["reader"] for t in found.values() if t["group"] == group and "reader" in t]
        tally: Counter = Counter()
        for text in texts:
            tally.update({int(k): v for k, v in text["tally"].items()})
        windows = sum(t["windows"] for t in texts)
        hits = sum(v for k, v in tally.items() if k >= NEEDED)
        group_places = sum(t["places"] for t in texts)
        total_windows, total_hits, total_places = total_windows + windows, total_hits + hits, total_places + group_places
        print(f"  {group}: {len(texts)} texts, {windows} windows; " + ", ".join(f"{k} alike: {tally[k]}" for k in sorted(tally)) + f"; {NEEDED}+: {hits} windows in {group_places} places")
    print(f"  together: {total_windows} windows, {total_hits} with {NEEDED} and more alike, {total_places} places (the proposal: 4 341 386 windows, 39 windows, 14 places)")
    print()


def whole_texts(found: dict) -> None:
    print("=== the same four languages read whole (every text, every word), with the null")
    groups = ("latin", "italian", "italianmed", "enhg", "mhg", "mnd", "oldczech")
    for group in groups:
        texts = [t for t in found.values() if t["group"] == group and "windows" in t]
        line = totals(texts)
        print(f"  {group:<11} {line}")
    print()


def totals(texts: list[dict]) -> str:
    words = sum(t["words"] for t in texts)
    windows = sum(t["windows"] for t in texts)
    hits = sum(t["hits"] for t in texts)
    where = sum(t["places"] for t in texts)
    dealt_hits = sum(numpy.mean(t["dealt_hits"]) for t in texts)
    dealt_places = sum(numpy.mean(t["dealt_places"]) for t in texts)
    share = sum(t["top_share"] * t["words"] for t in texts) / words
    return (
        f"{len(texts):>3} texts {words:>8} words | commonest start of a text holds {100 * share:4.1f} % of its words | "
        f"windows that hit {hits:>6} ({1e6 * hits / windows:8.1f} per million), places {where:>5} | dealt anew: windows {dealt_hits:8.1f}, places {dealt_places:7.1f}"
    )


def by_group(found: dict) -> None:
    print("=== all 87 groups, whole texts, ordered by the share of the commonest start")
    groups: dict[str, list[dict]] = defaultdict(list)
    for text in found.values():
        if "windows" in text:
            groups[text["group"]].append(text)

    def share(texts: list[dict]) -> float:
        return sum(t["top_share"] * t["words"] for t in texts) / sum(t["words"] for t in texts)

    for group, texts in sorted(groups.items(), key=lambda pair: -share(pair[1])):
        starts = Counter(t["top_start"] for t in texts).most_common(2)
        print(f"  {group:<15} {totals(texts)} | start: " + ", ".join(f"{s} ({n})" for s, n in starts))
    everything = [t for texts in groups.values() for t in texts]
    print(f"  {'all':<15} {totals(everything)}")
    print()


def read_places(found: dict) -> None:
    print("=== every place in the four languages, whole texts (window in brackets; alike / different words among them)")
    groups = ("latin", "italian", "italianmed", "enhg", "mhg", "mnd", "oldczech")
    for name, text in sorted(found.items()):
        if text["group"] not in groups:
            continue
        for place in text.get("shown", []):
            print(f"  {name} @{place['at']} {place['start']} {place['alike']}/{place['different']}: {place['text']}")
    print()

    print("=== the first three places of the texts of other groups with the most places")
    others = [(name, t) for name, t in found.items() if t["group"] not in groups and t.get("places")]
    by_group_name: dict[str, list[tuple[str, dict]]] = defaultdict(list)
    for name, text in others:
        by_group_name[text["group"]].append((name, text))
    for group, texts in sorted(by_group_name.items(), key=lambda pair: -sum(t["places"] for _, t in pair[1])):
        name, text = max(texts, key=lambda pair: pair[1]["places"])
        print(f"  {group}: {sum(t['places'] for _, t in texts)} places in {len(texts)} texts with a place; {name} has {text['places']}")
        for place in text["shown"][:3]:
            print(f"      @{place['at']} {place['start']} {place['alike']}/{place['different']}: {place['text']}")
    print()


def repeats(found: dict) -> None:
    print("=== a word that follows itself (two letters and more), per 10 000 words")
    groups: dict[str, list[dict]] = defaultdict(list)
    for text in found.values():
        if "windows" in text:
            groups[text["group"]].append(text)
    for group in ("latin", "italian", "italianmed", "enhg", "mhg", "mnd", "oldczech"):
        texts = groups[group]
        words = sum(t["words"] for t in texts)
        count = sum(t["repeats"] for t in texts)
        with_any = sum(1 for t in texts if t["repeats"])
        print(f"  {group:<11} {count:>5} in {words} words ({1e4 * count / words:.2f} per 10 000), in {with_any} of {len(texts)} texts")
    print("  examples, at most one a text, the first 60:")
    shown = 0
    for name, text in sorted(found.items()):
        if text["group"] in ("latin", "italian", "enhg", "mhg", "oldczech") and text.get("repeats_shown") and shown < 60:
            shown += 1
            print(f"      {name}: {text['repeats_shown'][0]}")


if __name__ == "__main__":
    main()
