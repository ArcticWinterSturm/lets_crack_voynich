"""
Do the words of the wheel of f57v walk through the pieces of a word like examples?

Looks, each with the count 'k of n' and with how often the same comes on a wheel whose words are dealt anew
over the places of words of the same ring (marks stay where they are); the dealing is one more piece of
information next to the look, not a verdict:

1. the first signs of the row as prefixes: consecutive words that begin with consecutive places of the row
   and go on with a tall sign;
2. the marks that stand alone: do they run along the row;
3. the run of e in the same cell of consecutive quarters (ring as four rows of equal count);
4. words with e and words with a by quarter of the row;
5. words of one setting and of two settings along ring 3;
6. what stands over what on the inner disc (ring 3 over ring 4) and across the cut (ring 1 over ring 3), with
   what the two words share.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/chains.py
"""

from __future__ import annotations

import random

from wheel import ROW, glyphs, pack, pieces, run_of_e, table_by_count, tall, three

DEALS = 20000
PLACE = {sign: place + 1 for place, sign in enumerate(ROW)} | {"p": 9, "169": 10}
TALLS = ("k", "t", "p", "f")


def main() -> None:
    rng = random.Random(57)
    wheel = pack()
    prefixes(wheel, rng)
    lone_marks(wheel, rng)
    e_columns(wheel, rng)
    quarters(wheel, rng)
    settings(wheel, rng)
    stacks(wheel)


def words_of(ring: list[dict]) -> list[str]:
    return [item["text"] for item in ring if item["kind"] == "word"]


def dealt(ring: list[dict], rng: random.Random) -> list[dict]:
    words = words_of(ring)
    rng.shuffle(words)
    fresh = iter(words)
    return [dict(item, text=next(fresh)) if item["kind"] == "word" else item for item in ring]


def prefix_run(words: list[str], strict: bool) -> int:
    """
    The longest run of consecutive words whose first signs are consecutive places of the row in rising order;
    strict asks for a tall sign right after the first sign.
    """
    best = run = 0
    last = None
    for word in words:
        signs = glyphs(word)
        place = PLACE.get(signs[0])
        fits = place is not None and len(signs) > 1 and (not strict or signs[1] in TALLS)
        run = run + 1 if fits and last is not None and place == last + 1 else 1 if fits else 0
        last = place if fits else None
        best = max(best, run)
    return best


def prefixes(wheel: dict, rng: random.Random) -> None:
    print("== 1. the first signs of the row as prefixes")
    for ring in ("ring3", "ring1"):
        words = words_of(wheel[ring])
        firsts = [(word, PLACE.get(glyphs(word)[0])) for word in words]
        print(f"  {ring}: " + " ".join(f"{word}({place or '-'})" for word, place in firsts))
        for strict in (True, False):
            seen = prefix_run(words, strict)
            more = sum(1 for _ in range(DEALS) if prefix_run(words_of(dealt(wheel[ring], rng)), strict) >= seen)
            print(f"     longest rising run of row places as first signs{', tall sign next' if strict else ''}: {seen}; as long or longer in {more} of {DEALS} dealings")
    r3, r1 = wheel["ring3"], wheel["ring1"]
    above = [item["text"] for item in r1 if item["kind"] == "word" and overlap(item, next(i for i in r3 if i["text"] == "dkedar")) > 0]
    print(f"  over dkedar in ring 1 stands: {above}")
    tall_first = [item["text"] for ring in ("ring1", "ring3", "ring4") for item in wheel[ring] if item["kind"] == "word" and len(glyphs(item["text"])) > 1 and glyphs(item["text"])[1] in TALLS]
    by_sign: dict[str, list[str]] = {}
    for word in tall_first:
        by_sign.setdefault(glyphs(word)[0], []).append(word)
    print("  words of the wheel with one sign before a tall sign: " + "; ".join(f"{sign}: {' '.join(found)}" for sign, found in by_sign.items()))


def lone_marks(wheel: dict, rng: random.Random) -> None:
    print("\n== 2. marks that stand alone between two words, in the order of the ring, with their place in the row")
    for ring in ("ring3", "ring1"):
        items = wheel[ring]
        groups, group = [], []
        for item in items:
            if item["kind"] == "mark":
                group.append(item["text"])
            elif group:
                groups.append(group)
                group = []
        if group:
            groups.append(group)
        print(f"  {ring}: " + " | ".join(" ".join(f"{mark}({PLACE.get(mark, PLACE.get(mark[0], '-')) if len(mark) < 3 or mark.isdigit() else '-'})" for mark in group) for group in groups))
        lone = [PLACE.get(group[0], PLACE.get(group[0][0])) for group in groups if len(group) == 1]
        print(f"     groups of one mark, places of their first sign: {lone}")
    lone = ["yf", "k", "x", "vo", "sh", "172", "v"]
    places = [PLACE.get(mark, PLACE.get(mark[0])) for mark in lone]
    seen = falling_run(places)
    more = 0
    for _ in range(DEALS):
        shuffled = places[:]
        rng.shuffle(shuffled)
        more += falling_run(shuffled) >= seen
    print(f"  ring 3, groups of one: {list(zip(lone, places))}; longest run of neighbouring places falling by one: {seen}; as long or longer in {more} of {DEALS} orders of the same marks")


def falling_run(places: list[int | None]) -> int:
    best = run = 1
    for before, after in zip(places, places[1:]):
        run = run + 1 if before is not None and after is not None and after == before - 1 else 1
        best = max(best, run)
    return best


def e_columns(wheel: dict, rng: random.Random) -> None:
    print("\n== 3. the run of e in the same cell of the next quarter (ring as four rows of equal count)")
    for ring in ("ring3", "ring1", "ring4"):
        for bar in (True, False):
            rows = table_by_count(wheel[ring], bar)
            width = len(rows[0])
            print(f"  {ring}, {'with' if bar else 'without'} the start bar:")
            for column in range(width):
                cells = [row[column] if column < len(row) else "" for row in rows]
                runs = [run_of_e(cell) if len(cell) > 2 or cell in ("ar",) else None for cell in cells]
                if sum(1 for run in runs if run) >= 2:
                    print(f"     column {column}: " + " / ".join(f"{cell or '.'}[{run if run is not None else '-'}]" for cell, run in zip(cells, runs)))
    ring = wheel["ring3"]
    seen = counter_column([item["text"] for item in ring])
    more = sum(1 for _ in range(DEALS) if counter_column([item["text"] for item in dealt(ring, rng)]))
    print(f"  ring 3: a column that counts e as 1, 2, 3 down three quarters in a row (either cut): {seen}; in {more} of {DEALS} dealings of its words")
    texts = [item["text"] for item in ring]
    more = 0
    for _ in range(DEALS):
        shuffled = texts[:]
        rng.shuffle(shuffled)
        more += counter_column(shuffled)
    print(f"     with all 31 items of the ring dealt anew: in {more} of {DEALS}")


def counter_column(texts: list[str]) -> bool:
    for bar in (True, False):
        cells = (["|"] if bar else []) + texts
        width = -(-len(cells) // 4)
        rows = [cells[row * width : (row + 1) * width] for row in range(4)]
        for column in range(width):
            runs = [run_of_e(row[column]) if column < len(row) and len(row[column]) > 2 else 0 for row in rows]
            for start in range(4):
                turned = runs[start:] + runs[:start]
                if turned[:3] == [1, 2, 3] or turned[:3] == [3, 2, 1]:
                    return True
    return False


def quarter_of(item: dict, wheel: dict) -> int:
    starts = wheel["row_quarter_starts"]
    angle = item["middle"]
    for quarter in range(4):
        if (angle - starts[quarter]) % 360 < (starts[(quarter + 1) % 4] - starts[quarter]) % 360:
            return quarter
    return 3


def quarters(wheel: dict, rng: random.Random) -> None:
    print("\n== 4. words with e and words with a, by quarter of the row (rings 1 and 3)")
    for name, test in (("has e", lambda w: "e" in w), ("has a", lambda w: "a" in w), ("ends in s", lambda w: w.endswith("s"))):
        seen = [[0, 0] for _ in range(4)]
        for ring in ("ring1", "ring3"):
            for item in wheel[ring]:
                if item["kind"] == "word":
                    cell = seen[quarter_of(item, wheel)]
                    cell[0] += test(item["text"])
                    cell[1] += 1
        print(f"  {name}: " + "  ".join(f"Q{q + 1} {k} of {n}" for q, (k, n) in enumerate(seen)))
        spread = max(k / n for k, n in seen) - min(k / n for k, n in seen)
        more = 0
        for _ in range(DEALS // 4):
            counts = [[0, 0] for _ in range(4)]
            for ring in ("ring1", "ring3"):
                for item in dealt(wheel[ring], rng):
                    if item["kind"] == "word":
                        cell = counts[quarter_of(item, wheel)]
                        cell[0] += test(item["text"])
                        cell[1] += 1
            more += max(k / n for k, n in counts) - min(k / n for k, n in counts) >= spread
        print(f"     spread between quarters {spread:.2f}; as wide or wider in {more} of {DEALS // 4} dealings")


def settings(wheel: dict, rng: random.Random) -> None:
    print("\n== 5. words of one setting (1) and of more settings along the rings")
    for ring in ("ring3", "ring1", "ring4"):
        words = words_of(wheel[ring])
        print(f"  {ring}: " + " ".join(f"{word}:{len(pieces(word))}" for word in words))
    words = words_of(wheel["ring3"])
    kinds = [len(pieces(word)) > 1 for word in words]
    seen = longest(kinds)
    more = 0
    for _ in range(DEALS):
        shuffled = kinds[:]
        rng.shuffle(shuffled)
        more += longest(shuffled) >= seen
    print(f"  ring 3: longest run of words of two settings {seen}; as long or longer in {more} of {DEALS} orders")


def longest(kinds: list[bool]) -> int:
    best = run = 0
    for kind in kinds:
        run = run + 1 if kind else 0
        best = max(best, run)
    return best


def overlap(one: dict, other: dict) -> float:
    start = (other["start"] - one["start"]) % 360
    start = start - 360 if start > 180 else start
    a0, a1 = 0.0, (one["end"] - one["start"]) % 360
    b0, b1 = start, start + (other["end"] - other["start"]) % 360
    return max(0.0, min(a1, b1) - max(a0, b0))


def shared(one: str, other: str) -> str:
    a, b = glyphs(one), glyphs(other)
    best = ""
    for i in range(len(a)):
        for j in range(i + 2, len(a) + 1):
            piece = a[i:j]
            if any(b[k : k + len(piece)] == piece for k in range(len(b))) and len("".join(piece)) > len(best):
                best = "".join(piece)
    notes = [f"both hold {best}"] if best else []
    if tall(one) and tall(other):
        notes.append(f"tall {tall(one)}/{tall(other)}")
    if one[-1] == other[-1]:
        notes.append(f"both end in {one[-1]}")
    if run_of_e(one) and run_of_e(other):
        notes.append(f"e {run_of_e(one)}/{run_of_e(other)}")
    return "; ".join(notes) or "-"


def stacks(wheel: dict) -> None:
    print("\n== 6. what stands over what (words only, overlap of at least 3 degrees)")
    for upper, lower in (("ring3", "ring4"), ("ring1", "ring3")):
        print(f"  {upper} over {lower}:")
        for item in wheel[upper]:
            if item["kind"] != "word":
                continue
            for under in wheel[lower]:
                if under["kind"] == "word" and overlap(item, under) >= 3:
                    print(f"     {item['text']:10s} over {under['text']:10s} {overlap(item, under):5.1f} deg   {shared(item['text'], under['text'])}")


if __name__ == "__main__":
    main()
