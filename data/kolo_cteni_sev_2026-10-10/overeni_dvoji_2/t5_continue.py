"""
My own part: every place where the book holds a run of three words twice AS WRITTEN. Does the strip table make
the two writings go on?

Why       The proposal says what two writings of one thing share is the rest, and place, start and dress are free.
          If so, where two lines hold the same run as written, the words next to the run, which differ as
          written (the run ends there), should often be the same rest: the two writings go on and only the dress
          or the start changed. If the table is only a description of the three openings, the words next to a run
          agree in their rest no more often than any two words of those two lines.
Runs      Rows of three neighbouring words equal as written (level raw: the place letter off, nothing else) in
          two different lines, grown to both sides while the words are equal as written.
Counted   aligned     the two words straight after the run and the two straight before it (they differ as
                      written): the share of such pairs that are the same key
          misaligned  in the same two lines, every pair of words outside the run that do not stand against each
                      other and differ as written: the share that are the same key (mean over runs)
          Keys: S, strict, loose (strip.py), and 'dress' = the strict dress with the start KEPT.
Texts     real; S (seam kept) and L (words of every line shuffled), DEALS deals: what the neighbours of a chance
          run do.
Planted   The test must see the thing if it is there. PLANTED stretches of SPAN words are copied from one line
          to a line of another page of the same hand, every word written anew the way the proposal says a second
          writing is made: a word of the book drawn among the places of the same strict rest (so start and dress
          change as often as the book changes them). The same measure on that text, and how many runs the
          planted stretches gave.
Merged    Only what the key says.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t5_continue_run.txt
"""

from __future__ import annotations

import random
import statistics
from collections import defaultdict

import menu
import strip
from t3_rows import deal

DEALS = 20
PLANTED = (100, 300)
SPAN = 6
SEED = 20261102
KEYS = ("S", "strict", "loose", "dress")

Text = list[tuple[str, list[str | None]]]


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    text: Text = [(line.page, line.texts()) for line in lines]
    hands = [line.hand for line in lines]

    real = measured(text)
    print("########## the words next to a run of three held twice as written: share of pairs that are the same key")
    show("real", real)
    print("   the aligned pairs of the real text that are the same strict rest (run in brackets, both places as written):")
    rows = [row for _, row in text]
    for line_one, at_one, line_two, at_two, size in sorted(real["list"]):
        for shift in (-1, size):
            one, two = at_one + shift, at_two + shift
            if not (0 <= one < len(rows[line_one]) and 0 <= two < len(rows[line_two])) or rows[line_one][one] is None or rows[line_two][two] is None:
                continue

            if strip.rest(rows[line_one][one], "strict") == strip.rest(rows[line_two][two], "strict"):
                print(f"        {around(lines[line_one], at_one, size)}   ||   {around(lines[line_two], at_two, size)}")
    for name in ("S", "L"):
        found = [measured(deal(text, name, rng)) for _ in range(DEALS)]
        print(f"   text {name}, {DEALS} deals: runs {statistics.fmean(one['runs'] for one in found):6.1f}, aligned pairs {statistics.fmean(one['pairs'] for one in found):6.1f}")
        for key in KEYS:
            aligned = [one["aligned"][key] for one in found if one["pairs"]]
            misaligned = [one["misaligned"][key] for one in found if one["pairs"]]
            print(f"        {key:6} aligned {statistics.fmean(aligned):6.1%} ± {statistics.pstdev(aligned):5.1%} | misaligned {statistics.fmean(misaligned):6.1%} ± {statistics.pstdev(misaligned):5.1%} | real aligned is {(real['aligned'][key] - statistics.fmean(aligned)) / statistics.pstdev(aligned):+5.1f} sd of the dealt aligned")

    print("\n########## planted: stretches written twice the way the proposal says")
    by_rest = defaultdict(list)
    for _, row in text:
        for word in row:
            if word is not None:
                by_rest[strip.rest(word, "strict")].append(word)
    for count in PLANTED:
        planted, spans = plant(text, hands, by_rest, count, rng)
        found = measured(planted)
        inside = sum(1 for line_one, at_one, line_two, at_two, size in found["list"] if overlaps(spans, line_one, at_one, size) or overlaps(spans, line_two, at_two, size))
        show(f"{count} stretches of {SPAN} words planted ({inside} of the runs lie in a planted stretch)", found)


def around(line: strip.Line, at: int, size: int) -> str:
    texts = ["?" if text is None else text for text in line.texts()]
    return f"{line.where} h{line.hand}: {' '.join(texts[max(0, at - 1) : at])} [{' '.join(texts[at : at + size])}] {' '.join(texts[at + size : at + size + 1])}"


def show(name: str, found: dict) -> None:
    print(f"   {name}: {found['runs']} runs, {found['pairs']} aligned pairs")
    for key in KEYS:
        print(f"        {key:6} aligned {found['aligned'][key]:6.1%} ({found['equal'][key]} of {found['pairs']}) | misaligned {found['misaligned'][key]:6.1%}")


def measured(text: Text) -> dict:
    rows = [row for _, row in text]
    places = strip.held(strip.windows(rows))
    runs = set()
    for found in places.values():
        for one in range(len(found)):
            for two in range(one + 1, len(found)):
                if found[one][0] != found[two][0]:
                    runs.add(grown(rows, found[one], found[two]))
    cache: dict[tuple[str, str], str] = {}
    equal = {key: 0 for key in KEYS}
    shares = {key: [] for key in KEYS}
    pairs = 0
    for line_one, at_one, line_two, at_two, size in runs:
        first, second = rows[line_one], rows[line_two]
        aligned = []
        for shift in (-1, size):
            one, two = at_one + shift, at_two + shift
            if 0 <= one < len(first) and 0 <= two < len(second) and first[one] is not None and second[two] is not None:
                aligned.append((first[one], second[two]))
        if not aligned:
            continue

        pairs += len(aligned)
        outside = [
            (first[one], second[two])
            for one in range(len(first))
            for two in range(len(second))
            if not at_one <= one < at_one + size and not at_two <= two < at_two + size and one - at_one != two - at_two and first[one] is not None and second[two] is not None and first[one] != second[two]
        ]
        for key in KEYS:
            equal[key] += sum(keyed(cache, a, key) == keyed(cache, b, key) for a, b in aligned)
            if outside:
                shares[key].append(sum(keyed(cache, a, key) == keyed(cache, b, key) for a, b in outside) / len(outside))
    return {
        "runs": len(runs),
        "pairs": pairs,
        "equal": equal,
        "aligned": {key: equal[key] / pairs if pairs else float("nan") for key in KEYS},
        "misaligned": {key: statistics.fmean(shares[key]) if shares[key] else float("nan") for key in KEYS},
        "list": runs,
    }


def keyed(cache: dict[tuple[str, str], str], word: str, key: str) -> str:
    if (word, key) not in cache:
        cache[word, key] = menu.key(strip.Word(word, word), frozenset(("E", "D", "K", "P"))) if key == "dress" else strip.rest(word, key)
    return cache[word, key]


def grown(rows: list[list[str | None]], one: tuple[int, int], two: tuple[int, int]) -> tuple[int, int, int, int, int]:
    """
    Two places of a row of three grown to both sides while the words are equal as written.
    """
    first, second = rows[one[0]], rows[two[0]]
    at_one, at_two, size = one[1], two[1], 3

    def same(a: int, b: int) -> bool:
        return 0 <= a < len(first) and 0 <= b < len(second) and first[a] is not None and first[a] == second[b]

    while same(at_one - 1, at_two - 1):
        at_one, at_two, size = at_one - 1, at_two - 1, size + 1
    while same(at_one + size, at_two + size):
        size += 1
    return one[0], at_one, two[0], at_two, size


def overlaps(spans: dict[int, int], line: int, at: int, size: int) -> bool:
    return line in spans and at < spans[line] + SPAN and spans[line] < at + size


def plant(text: Text, hands: list[str], by_rest: dict[str, list[str]], count: int, rng: random.Random) -> tuple[Text, dict[int, int]]:
    """
    `count` stretches of SPAN words copied into a line of another page of the same hand, every word drawn anew
    among the places of its strict rest. Returns the text and, for every line that got a copy, where it starts.
    """
    out = [(page, list(row)) for page, row in text]
    fit = [number for number, (_, row) in enumerate(text) if len(row) >= SPAN + 2 and None not in row]
    spans: dict[int, int] = {}
    used: set[int] = set()
    while len(spans) < count:
        source, target = rng.choice(fit), rng.choice(fit)
        if source in used or target in used or text[source][0] == text[target][0] or hands[source] != hands[target]:
            continue

        used.update((source, target))
        at_source = rng.randrange(1, len(text[source][1]) - SPAN)
        at_target = rng.randrange(1, len(text[target][1]) - SPAN)
        for shift in range(SPAN):
            word = text[source][1][at_source + shift]
            out[target][1][at_target + shift] = rng.choice(by_rest[strip.rest(word, "strict")])
        spans[target] = at_target
    return out, spans


if __name__ == "__main__":
    main()
