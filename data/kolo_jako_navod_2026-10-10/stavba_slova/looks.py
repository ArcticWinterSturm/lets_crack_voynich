"""
Looks at the wheel of f57v with the regularity 'how a word is built' in hand. Every look prints k of n with the
list, and where it is cheap how often the same count comes on a wheel with its items dealt anew.

1  The row by the place a sign takes in a word (opens or stands inside / closes), and the same split on other
   material: the sign the text glues before a line, the column of signs of f66r, ring 4.
2  The first places of the row as signs put before one middle (okeeod, lkeeol, dkedar, rkedam) and the single
   marks of ring 3 after them (k, x, vo).
3  The outer disc as four lines of one table: is the item of ring 1 under one place of the row alike in the
   four quarters? The same for the inner disc (ring 3 over the cells of ring 4) and by cells of equal count.
4  Ring 4 as a list of pieces: what follows every tall sign, and which items are more than one glyph.
5  Words with e and words with a by quarter, next to stretches of running text cut the same way.
6  The first glyph of a line against its last glyph (the pairs of neighbouring places of the row).

Text: paragraphs and circles as written, pages f57v and f66r left out; nothing merged but f with p.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/looks.py
"""

from __future__ import annotations

import itertools
import random
import re
from collections import Counter

import corpus
from wheel import ROW, glyphs, on_ray, pack, run_of_e, table_by_count

DEALS = 5000
TALL = ("k", "t", "p", "f")
PLAIN = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "y": 15}
SPECIALS = {"v": 5, "x": 6, "169": 10, "169v": 10, "r?": 12, "192": 12, "170": 13, "171": 14, "c": 16, "172": 17, "195": 17}
PLACE = PLAIN | SPECIALS
F66R_COLUMN = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()
LEFT_OUT = {"f57v", "f66r"}


def text_lines(kind: str, hands: str) -> list[list[str]]:
    found: dict[tuple[str, str], list[str]] = {}
    for token in corpus.tokens():
        if token.page in LEFT_OUT or token.kind not in kind or token.hand not in hands:
            continue
        for word in corpus.words_of(token, ()):
            text = "".join(word)
            if text and "?" not in text:
                found.setdefault((token.page, token.locus), []).append(text)
    return list(found.values())


def look_row(rng: random.Random) -> None:
    print("\n==== 1. the row: a sign that does not close a word, a sign that closes one")
    for hands, kind in (("1", "P"), ("4", "CR"), ("23", "P")):
        first, inner, last = Counter(), Counter(), Counter()
        for line in text_lines(kind, hands):
            for word in line:
                cut = ["p" if g == "f" else g for g in glyphs(word)]
                if len(cut) < 2:
                    continue
                first[cut[0]] += 1
                last[cut[-1]] += 1
                inner.update(cut[1:-1])
        cells = []
        for sign in ("o", "l", "d", "r", "k", "m", "p", "t", "y"):
            total = first[sign] + inner[sign] + last[sign]
            cells.append(f"{sign}({PLACE[sign]}) {100 * last[sign] / total:.0f}")
        print(f"  hand {hands}: share of the sign's standings that close a word, in the order of the row: " + "  ".join(cells))
    places = sorted(set(PLAIN.values()))
    even = [place for place in places if place % 2 == 0]
    combos = list(itertools.combinations(places, len(even)))
    closers3 = {2, 4, 8}
    closers4 = {2, 4, 8, 15}
    print(f"  plain signs stand on places {places}; even places {even} hold l, r, m")
    print(f"  three signs for the even places chosen from nine: {len(combos)} ways; all three from the four that mostly close a word (l r m y): {sum(set(c) <= closers4 for c in combos)}; exactly l r m: {sum(set(c) == closers3 for c in combos)}")
    glued = Counter()
    for token in corpus.tokens():
        if token.kind == "P" and token.page not in LEFT_OUT and token.letter not in ("-", ""):
            glued[token.letter] += 1
    print("  sign the text glues before the first word of a line or paragraph (corpus, column letter): " + ", ".join(f"{sign} {count}" for sign, count in glued.most_common()))
    kinds = Counter()
    for sign, count in glued.items():
        bare = sign.split(":")[-1]
        place = PLACE.get(bare)
        kinds["not on the row" if place is None else "odd place" if place % 2 else "even place"] += count
    print("     by place on the row: " + ", ".join(f"{kind} {count}" for kind, count in kinds.most_common()))
    column = Counter()
    for sign in F66R_COLUMN:
        place = PLACE.get(sign)
        column["not on the row" if place is None else "odd place" if place % 2 else "even place"] += 1
    print(f"  column of signs of f66r ({len(F66R_COLUMN)} signs): " + ", ".join(f"{kind} {count}" for kind, count in column.most_common()))
    print("     even-place signs of the column: " + " ".join(sign for sign in F66R_COLUMN if PLACE.get(sign) and PLACE[sign] % 2 == 0))
    wheel = pack()
    marks = Counter()
    listed = []
    for ring in ("ring1", "ring3"):
        for item in wheel[ring]:
            if item["kind"] != "mark":
                continue
            for sign in (["v", item["text"][1:]] if item["text"] in ("vs", "vo") else ["y", "f"] if item["text"] == "yf" else ["a", "r"] if item["text"] == "ar" else [item["text"]]):
                place = PLACE.get(sign)
                kind = "not on the row" if place is None else "odd place" if place % 2 else "even place"
                marks[kind] += 1
                listed.append(f"{sign}:{place or '-'}")
    print(f"  marks of rings 1 and 3, sign by sign: " + ", ".join(f"{kind} {count}" for kind, count in marks.most_common()) + "   (" + " ".join(listed) + ")")
    ring4 = [item["text"] for item in wheel["ring4"]][:27]
    opens = [n for n, sign in enumerate(ring4) if sign in ("o", "d", "k", "f", "t")]
    gaps = [b - a for a, b in zip(opens, opens[1:])]
    count = 0
    for _ in range(DEALS * 4):
        dealt = ring4[:]
        rng.shuffle(dealt)
        places_dealt = [n for n, sign in enumerate(dealt) if sign in ("o", "d", "k", "f", "t")]
        count += min(b - a for a, b in zip(places_dealt, places_dealt[1:])) >= min(gaps)
    print(f"  ring 4, its 27 single items: signs that do not close a word (o d k f t) stand at {opens}, gaps {gaps}; smallest gap {min(gaps)}; as wide a smallest gap in {count} of {DEALS * 4} orders of the same 27 items")


def look_walk(rng: random.Random) -> None:
    print("\n==== 2. the first places of the row before one middle")
    wheel = pack()
    ring3 = [item for item in wheel["ring3"] if item["kind"] == "word"]
    ring1 = [item for item in wheel["ring1"] if item["kind"] == "word"]

    def lead(word: str) -> int | None:
        cut = glyphs(word)
        return PLAIN.get(cut[0]) if len(cut) > 1 and cut[1] in TALL else None

    def over(item: dict, ring: list[dict]) -> list[dict]:
        return [other for other in ring if (min(item["end"], other["end"]) - max(item["start"], other["start"])) % 360 < 180 and overlap(item, other) > 0]

    def best(words3: list[str], words1: list[str]) -> tuple[int, bool]:
        run, found = 0, False
        for first in range(len(words3)):
            length = 1
            while first + length < len(words3) and lead(words3[first]) is not None and lead(words3[first + length]) == lead(words3[first]) + length:
                length += 1
            if lead(words3[first]) is None:
                length = 0
            if length > run:
                run = length
            if length >= 3:
                last = ring3[first + length - 1]
                wanted = lead(words3[first]) + length
                for other, text in zip(ring1, words1):
                    if overlap(last, other) > 0 and lead(text) == wanted:
                        found = True
        return run, found

    texts3, texts1 = [item["text"] for item in ring3], [item["text"] for item in ring1]
    run, found = best(texts3, texts1)
    print("  ring 3, first sign and its place on the row where a tall sign follows: " + " ".join(f"{text}({lead(text) or '-'})" for text in texts3))
    print(f"  longest run of neighbouring words led by neighbouring places: {run}; the next place leads the word of ring 1 standing over the last word of the run: {found}")
    longer = both = 0
    for _ in range(DEALS * 4):
        dealt3, dealt1 = texts3[:], texts1[:]
        rng.shuffle(dealt3)
        rng.shuffle(dealt1)
        got, also = best(dealt3, dealt1)
        longer += got >= run
        both += got >= run and also
    print(f"  words of both rings dealt anew over their places: a run of {run} or longer in {longer} of {DEALS * 4}; with the next place over it in ring 1 as well in {both} of {DEALS * 4}")
    singles = []
    ring = wheel["ring3"]
    for n, item in enumerate(ring):
        if item["kind"] == "mark" and (n == 0 or ring[n - 1]["kind"] != "mark") and (n + 1 == len(ring) or ring[n + 1]["kind"] != "mark"):
            sign = item["text"][0] if item["text"] in ("vo", "vs") else item["text"]
            singles.append((item["text"], PLACE.get("y" if item["text"] == "yf" else sign), ring[n + 1]["text"] if n + 1 < len(ring) else "|"))
    print("  marks of ring 3 that stand alone, with the place of their first sign and the word after: " + "  ".join(f"[{mark}:{place or '-'}] {word}" for mark, place, word in singles))


def overlap(one: dict, other: dict) -> float:
    start = max(0.0, 0.0)
    a0, a1 = one["start"], one["start"] + (one["end"] - one["start"]) % 360
    best = 0.0
    for shift in (-360, 0, 360):
        b0 = other["start"] + shift
        b1 = b0 + (other["end"] - other["start"]) % 360
        best = max(best, min(a1, b1) - max(a0, b0))
    return max(best, start)


def alike(one: str, other: str) -> bool:
    """
    Two items are alike when they share two glyphs standing side by side, or one of them is a single glyph that
    opens or closes the other.
    """
    a, b = glyphs(one), glyphs(other)
    if len(a) == 1 or len(b) == 1:
        short, long = (a, b) if len(a) == 1 else (b, a)
        return len(long) > 0 and short[0] in (long[0], long[-1])
    pairs = {(x, y) for x, y in zip(a, a[1:])}
    return any((x, y) in pairs for x, y in zip(b, b[1:]))


def look_table(rng: random.Random) -> None:
    print("\n==== 3. one place of the row in four quarters: is what stands under it alike?")
    wheel = pack()
    for ring in ("ring1", "ring3", "ring4"):
        items = wheel[ring]

        def score(texts: list[str], show: bool = False) -> int:
            dealt = [dict(item, text=text) for item, text in zip(items, texts)]
            total = 0
            for place in range(17):
                cells = []
                for quarter in range(4):
                    found = on_ray(dealt, wheel["row"][quarter * 17 + place]["middle"])
                    cells.append(found["text"] if found else None)
                pairs = sum(1 for one, other in itertools.combinations([c for c in cells if c], 2) if alike(one, other))
                total += pairs
                if show and pairs >= 2:
                    print(f"     place {place + 1:2d} {ROW[place]:5s}: {' / '.join(c or '.' for c in cells)}   alike pairs {pairs}")
            return total

        texts = [item["text"] for item in items]
        print(f"  {ring} under the places of the row as drawn:")
        seen = score(texts, show=True)
        more = 0
        for _ in range(DEALS):
            dealt = texts[:]
            rng.shuffle(dealt)
            more += score(dealt) >= seen
        print(f"     alike pairs over the 17 places: {seen}; as many with the items of the ring dealt anew over its places in {more} of {DEALS}")
    for ring in ("ring1", "ring3", "ring4"):
        for bar in (True, False):
            texts = [item["text"] for item in wheel[ring]]

            def columns(order: list[str], show: bool = False) -> int:
                cells = (["|"] if bar else []) + order
                width = -(-len(cells) // 4)
                rows = [cells[row * width : (row + 1) * width] for row in range(4)]
                total = 0
                for column in range(width):
                    down = [row[column] for row in rows if column < len(row) and row[column] != "|"]
                    pairs = sum(1 for one, other in itertools.combinations(down, 2) if alike(one, other))
                    total += pairs
                    if show and pairs >= 2:
                        print(f"     cell {column:2d}: {' / '.join(down)}   alike pairs {pairs}")
                return total

            print(f"  {ring} as four rows of equal count, {'with' if bar else 'without'} the start bar as a cell:")
            seen = columns(texts, show=True)
            more = 0
            for _ in range(DEALS):
                dealt = texts[:]
                rng.shuffle(dealt)
                more += columns(dealt) >= seen
            print(f"     alike pairs down the cells: {seen}; as many with the items dealt anew in {more} of {DEALS}")


def look_ring4(rng: random.Random) -> None:
    print("\n==== 4. ring 4 as a list of pieces")
    wheel = pack()
    items = [item["text"] for item in wheel["ring4"]]
    print("  ring 4: " + " ".join(items))
    print("  items of more than one glyph among the 30 that are not words of the end: " + ", ".join(item for item in items[:27] + items[32:] if len(glyphs(item)) > 1 and not item.isdigit()))
    book = Counter()
    endings = Counter()
    for kind, hands in (("P", "12345"), ("CR", "12345")):
        for line in text_lines(kind, hands):
            for word in line:
                book[word] += 1
                cut = glyphs(word)
                for n, glyph in enumerate(cut):
                    if glyph in TALL:
                        endings[("p" if glyph == "f" else glyph, "".join(cut[n + 1 :]))] += 1
                        break
    singles = items[:27]
    for n, sign in enumerate(singles):
        if sign not in ("k", "t", "f"):
            continue
        tall = "p" if sign == "f" else sign
        after = []
        for follower in singles[n + 1 : n + 5]:
            if follower in ("k", "t", "f", "o"):
                break
            after.append(follower)
        total = sum(count for (t, _), count in endings.items() if t == tall)
        cells = [f"{follower}: {endings[(tall, follower)]} ({1000 * endings[(tall, follower)] / total:.1f} of 1000)" for follower in after]
        top = ", ".join(f"{rest or '-'} {1000 * count / total:.0f}" for (t, rest), count in sorted(endings.items(), key=lambda kv: -kv[1]) if t == tall)[:150]
        print(f"  after {sign} on the ring: {' '.join(after)};  words of the book whose body ends in {tall} + that item: " + "; ".join(cells))
        print(f"     what the book writes after {tall} to the end of the word (of 1000): {top}")


def has(word: str, glyph: str) -> bool:
    return glyph in glyphs(word) or (glyph == "e" and run_of_e(word) > 0)


def look_quarters(rng: random.Random) -> None:
    print("\n==== 5. words with e and words with a by quarter of the wheel")
    wheel = pack()
    for cut_name, key in (("quarters of the row by angle", "quarter_by_row_angle"), ("quarters by count with the start bar", "quarter_by_count_with_start_bar")):
        words = [(item["text"], item[key]) for ring in ("ring1", "ring3") for item in wheel[ring] if item["kind"] == "word"]
        for glyph in ("e", "a"):
            rows = [[has(text, glyph) for text, quarter in words if quarter == q] for q in range(4)]
            shares = [sum(row) / len(row) for row in rows]
            spread = max(shares) - min(shares)
            rise = shares[3] - shares[0]
            wider = 0
            for _ in range(DEALS):
                dealt = [text for text, _ in words]
                rng.shuffle(dealt)
                dealt_rows = [[has(text, glyph) for text, (_, quarter) in zip(dealt, words) if quarter == q] for q in range(4)]
                dealt_shares = [sum(row) / len(row) for row in dealt_rows]
                wider += abs(dealt_shares[3] - dealt_shares[0]) >= abs(rise)
            print(f"  {cut_name}, rings 1 and 3, words with {glyph}: " + "  ".join(f"Q{q + 1} {sum(row)} of {len(row)}" for q, row in enumerate(rows)) + f";  last quarter minus first {rise:+.2f}; as far apart with the words dealt anew in {wider} of {DEALS}")
    n_words = sum(1 for ring in ("ring1", "ring3") for item in wheel[ring] if item["kind"] == "word")
    for hands, kind, name in (("4", "CR", "circles and rays of hand 4"), ("1", "P", "paragraphs of hand 1"), ("23", "P", "paragraphs of hands 2 and 3")):
        stretches = []
        if kind == "CR":
            stretches = [line for line in text_lines(kind, hands) if len(line) >= 16]
        else:
            pages: dict[str, list[str]] = {}
            for token in corpus.tokens():
                if token.page in LEFT_OUT or token.kind != "P" or token.hand not in hands:
                    continue
                for word in corpus.words_of(token, ()):
                    text = "".join(word)
                    if text and "?" not in text:
                        pages.setdefault(token.page, []).append(text)
            for page_words in pages.values():
                stretches += [page_words[first : first + 30] for first in range(0, len(page_words) - 29, 30)]
        for glyph, seen in (("a", 0.76), ("e", 0.60)):
            far = 0
            for stretch in stretches:
                size = len(stretch) // 4
                shares = [sum(has(word, glyph) for word in stretch[q * size : (q + 1) * size]) / size for q in range(4)]
                far += abs(shares[3] - shares[0]) >= seen
            print(f"  {name}: {len(stretches)} stretches of text cut in four; first and last quarter as far apart in words with {glyph} as on the wheel ({seen:.2f}) in {far}")
    if kind == "CR":
        pass
    lines = text_lines("P", "1") + text_lines("P", "23")
    for name, chosen in (("hand 1", text_lines("P", "1")), ("hands 2 and 3", text_lines("P", "23")), ("hand 4 circles", [line for line in text_lines("CR", "4") if len(line) >= 8])):
        by_quarter = {glyph: [[0, 0] for _ in range(4)] for glyph in ("e", "a")}
        for line in chosen:
            if len(line) < 8:
                continue
            for n, word in enumerate(line):
                quarter = min(3, 4 * n // len(line))
                for glyph in ("e", "a"):
                    by_quarter[glyph][quarter][0] += has(word, glyph)
                    by_quarter[glyph][quarter][1] += 1
        for glyph in ("e", "a"):
            print(f"  {name}, lines of eight and more words, share of words with {glyph} by quarter of the line: " + "  ".join(f"{100 * hit / total:.0f} %" for hit, total in by_quarter[glyph]))
    del lines, n_words


def look_lines(rng: random.Random) -> None:
    print("\n==== 6. the first glyph of a line against its last glyph")
    for hands in ("1", "23"):
        pages: dict[str, list[tuple[str, str]]] = {}
        found: dict[tuple[str, str], list[str]] = {}
        for token in corpus.tokens():
            if token.page in LEFT_OUT or token.kind != "P" or token.hand not in hands:
                continue
            for word in corpus.words_of(token, ()):
                text = "".join(word)
                if text and "?" not in text:
                    found.setdefault((token.page, token.locus), []).append(text)
        for (page, _), words in found.items():
            if len(words) >= 3:
                first, last = glyphs(words[0])[0], glyphs(words[-1])[-1]
                pages.setdefault(page, []).append(("p" if first == "f" else first, last))
        rows = [row for page_rows in pages.values() for row in page_rows]
        print(f"  hand {hands}: {len(rows)} lines of three and more words")
        for first, last in (("o", "l"), ("d", "r"), ("k", "m"), ("t", "r"), ("p", "m"), ("y", "l"), ("d", "l"), ("o", "r"), ("t", "m")):
            seen = sum(row == (first, last) for row in rows)
            dealt = []
            for _ in range(500):
                count = 0
                for page_rows in pages.values():
                    lasts = [row[1] for row in page_rows]
                    rng.shuffle(lasts)
                    count += sum(1 for row, end in zip(page_rows, lasts) if row[0] == first and end == last)
                dealt.append(count)
            print(f"     line opens with {first} and closes with {last}: {seen}; ends dealt anew among the lines of the page: mean {sum(dealt) / len(dealt):.1f}, at least as many in {sum(d >= seen for d in dealt)} of 500")


def main() -> None:
    rng = random.Random(1757)
    look_row(rng)
    look_walk(rng)
    look_table(rng)
    look_ring4(rng)
    look_quarters(rng)
    look_lines(rng)


if __name__ == "__main__":
    main()
