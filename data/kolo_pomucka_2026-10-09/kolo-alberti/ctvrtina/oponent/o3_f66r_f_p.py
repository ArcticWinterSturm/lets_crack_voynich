"""
Opponent's own recount of candidate 1 on the leaf f66r, and of the one place where the leaf and the wheel can
be laid side by side (the first line of the leaf against the start of ring 3).

Part 1  every f and p of the leaf (cfh counts as f, cph as p) with the line it stands at: in the text, in
        the column of signs and in the column of words. The gallows that opens a paragraph is listed apart.
        Then the rule "lines A to B write f, the other lines p": how many signs fit for the searcher's block
        (14 to 21) and for the best block of all.
Part 2  the same with the f and p of the leaf dealt again among their own places, 300 times, and the best
        block looked for anew each time: "the real leaf k of n, dealt again usually so many".
Part 3  other pages of the book with as many f and p in the text (the gallows opening a paragraph left
        out): the best block and what the same signs dealt again usually give. Counted as "pages where the
        real page beats nine of ten of its dealings".
Part 4  the first line of the leaf against the start of ring 3 of the wheel: where the three words of the
        wheel stand, which half that is, and which of f and p the leaf writes.

Nothing is merged. Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import random
import statistics
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from q_marker import read_lines
from collections import defaultdict

KIND = re.compile(r"cph|cfh|p|f")
SAID = {"p": "p", "cph": "p", "f": "f", "cfh": "f"}
SIGNS = "y o s sh y d o f 169 x air d sh y f f y - d s f c 172 x - o 195 l r t o x p d".split()
ALONE = {17: "o", 23: "t"}
WORDS = {1: "rary", 3: "sals", 5: "qor", 8: "dary", 10: "ykeol", 13: "saly", 15: "salf", 17: "fary", 18: "qotesy", 21: "ykaly", 23: "doly", 24: "saiin", 27: "qokal", 29: "qolsa", 32: "raral"}
BLOCK = (14, 21)
TRIES = 300
ENOUGH = 15


def page_lines(page: str) -> list:
    return [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == page and line.locus_type.startswith("P")]


def first_lines(page: str) -> set[int]:
    """
    The numbers (from 1, in the order of the page) of the lines that open a paragraph, read off the marks
    <%> of the transliteration.
    """
    out, number = set(), 0
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        if raw.startswith(f"<{page}.") and re.match(rf"<{re.escape(page)}\.\d+,.P", raw):
            number += 1
            if "<%>" in raw:
                out.add(number)
    return out


def in_text(page: str) -> tuple[list[tuple[int, str, str]], list[tuple[int, str, str]]]:
    """
    The f and p of the text of a page as (line, kind, word); apart those that are the gallows opening a
    paragraph (the first glyph of the first word of its first line).
    """
    opening = first_lines(page)
    kept, apart = [], []
    for number, line in enumerate(page_lines(page), 1):
        for place, word in enumerate(line.words):
            word = word.replace(",", "")
            for found in KIND.finditer(word):
                where = apart if number in opening and place == 0 and found.start() == 0 else kept
                where.append((number, SAID[found.group(0)], word))
    return kept, apart


def best_block(points: list[tuple[int, str]], last: int) -> tuple[int, int, int]:
    best = (0, 0, 0)
    for start in range(1, last + 1):
        for end in range(start, last + 1):
            hits = sum(1 for line, kind in points if (start <= line <= end) == (kind == "f"))
            if hits > best[0]:
                best = (hits, start, end)
    return best


def dealt_again(points: list[tuple[int, str]], last: int, rng: random.Random) -> list[int]:
    lines = [line for line, _ in points]
    kinds = [kind for _, kind in points]
    out = []
    for _ in range(TRIES):
        rng.shuffle(kinds)
        out.append(best_block(list(zip(lines, kinds)), last)[0])
    return out


def leaf(rng: random.Random) -> None:
    kept, apart = in_text("f66r")
    signs = [(number, SAID[sign], f"sign {sign}") for number, sign in enumerate((sign for sign in SIGNS if sign != "-"), 1) if sign in SAID]
    column = [(number, SAID[found], f"word {word}") for number, word in WORDS.items() for found in KIND.findall(word)]
    print("## part 1: f and p of f66r")
    for said, found in (("text", kept), ("gallows opening a paragraph (kept apart)", apart), ("column of signs", signs), ("column of words", column)):
        print(f"  {said}: " + "  ".join(f"{line}:{kind}:{word}" for line, kind, word in found))
    every = [(line, kind) for line, kind, _ in kept + signs + column]
    with_opening = every + [(line, kind) for line, kind, _ in apart]
    last = len(page_lines("f66r"))
    for said, points in (("without the gallows opening a paragraph", every), ("with them", with_opening), ("text alone", [(line, kind) for line, kind, _ in kept])):
        inside = [kind for line, kind in points if BLOCK[0] <= line <= BLOCK[1]]
        outside = [kind for line, kind in points if not BLOCK[0] <= line <= BLOCK[1]]
        fits = inside.count("f") + outside.count("p")
        hits, start, end = best_block(points, last)
        print(f"  {said}: block {BLOCK[0]} to {BLOCK[1]} fits {fits} of {len(points)} (inside f {inside.count('f')} p {inside.count('p')}, outside f {outside.count('f')} p {outside.count('p')}); best block {start} to {end} fits {hits} of {len(points)}")
    by_line = defaultdict(list)
    for line, kind in every:
        by_line[line].append(kind)
    print("  lines that carry any: " + "  ".join(f"{line}:{''.join(kinds)}" for line, kinds in sorted(by_line.items())))
    print()

    print("## part 2: the f and p of the leaf dealt again among their places")
    for said, points in (("all three columns", every), ("text alone", [(line, kind) for line, kind, _ in kept])):
        real = best_block(points, last)[0]
        counts = dealt_again(points, last, rng)
        print(f"  {said}: real leaf {real} of {len(points)}; dealt again usually {statistics.median(counts):.0f} (from {min(counts)} to {max(counts)}); {real} or more came {sum(1 for count in counts if count >= real)} times of {TRIES}")
    print()


def book(rng: random.Random) -> None:
    print(f"## part 3: other pages with {ENOUGH} or more f and p in the text")
    pages = list(dict.fromkeys(line.page for line in read_lines(Path("ZL3b-n.txt")) if line.locus_type.startswith("P")))
    stands_out = 0
    listed = []
    for page in pages:
        kept, _ = in_text(page)
        if len(kept) < ENOUGH:
            continue

        points = [(line, kind) for line, kind, _ in kept]
        if len({kind for _, kind in points}) < 2:
            continue

        last = len(page_lines(page))
        real = best_block(points, last)[0]
        counts = dealt_again(points, last, rng)
        above = sum(1 for count in counts if count >= real)
        beats = above <= TRIES // 10
        stands_out += beats
        listed.append(f"  {page:<7} f {sum(1 for _, kind in points if kind == 'f'):>2} p {sum(1 for _, kind in points if kind == 'p'):>2}  best block fits {real} of {len(points)}; dealt again usually {statistics.median(counts):.0f}; as good or better {above} of {TRIES}{'  <- beats nine of ten' if beats else ''}")
    print("\n".join(listed))
    print(f"  -> pages where the real page beats nine of ten of its dealings: {stands_out} of {len(listed)}\n")


def first_line() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing("prstenec2")
    print("## part 4: the first line of f66r against the start of ring 3")
    for item in wheel.standing("prstenec3")[:4]:
        nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, item.middle))
        quarter = nearest // 17 + 1
        print(f"  ring 3  {item.text:<8} {item.start:6.1f} to {item.end:6.1f}  Q{quarter}, the half where the ninth place of the row is {'f' if quarter <= 2 else 'p'}")
    line = page_lines("f66r")[0]
    print("  leaf, line 1: " + " ".join(line.words))
    print("  f and p of line 1: " + " ".join(f"{SAID[found]}:{word}" for word in line.words for found in KIND.findall(word)))
    sign = next(item for item in row[51:] if item.text == "y")
    print(f"  the sign before line 1 is y; the y of the row just before the start of ring 3 stands at {sign.middle:.1f} (Q4), the words read from there stand in Q1")


def main() -> None:
    rng = random.Random(66)
    leaf(rng)
    book(rng)
    first_line()


if __name__ == "__main__":
    main()
