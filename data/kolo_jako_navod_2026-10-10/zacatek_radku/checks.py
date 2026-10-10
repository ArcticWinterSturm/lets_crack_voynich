"""
Cheap checks around the extra sign at the start of a line, each a count 'k of n' with its list.

A  Who begins words with a line sign (d y s t p f): first words of lines, words inside lines, circular texts of
   other pages, labels, and the words of the wheel by what stands before them.
C  The row of seventeen by parity of the place: how often each sign the book writes begins a word and ends one.
D  The count of lines: the extra sign by the number of the line in its paragraph.
E  Do the lines of f66r, f49v and f76r carry extra signs of their own at the rate of the book?
F  The sign of the column against the first glyph of its line and against the sign the book puts before such a
   stem (the top two of the table).
G  The walk of a sign column forward along the row (1 to 8 places on), for f66r, f49v and f76r, and how often
   the same column in shuffled order walks as far.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import sys
import json
import random
import corpus
import label_pages
from pathlib import Path
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

PACK = json.loads((Path(__file__).parent.parent.parent / "isolog" / "pack.json").read_text())
SIGNS = {"d", "y", "s", "t", "p", "f"}
ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172"]
PLACE = {sign: i + 1 for i, sign in enumerate(ROW)} | {"p": 9, "195": 17}
F66R = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()
F49V = "f o r y e 140 k s p o 192 y e 140 164 p o 192 y e 140 d y e k y".split()
F76R = "s d q s o l k r s".split()
TOP = {"ch": ("y", "d"), "sh": ("d", "y"), "o": ("s", "t"), "a": ("t", "y"), "d": ("y",), "y": ("d",), "k": ("y",), "t": ("y",)}


def glyphs(word) -> list[str]:
    return GLYPHS.findall(word) if isinstance(word, str) else list(word)


def share(words: list[str]) -> str:
    hits = sum(glyphs(w)[0] in SIGNS for w in words)
    return f"{hits} of {len(words)} ({hits / len(words):.1%})"


def check_a(tokens) -> None:
    print("A  words beginning with d, y, s, t, p or f")
    text = [t for t in tokens if t.kind == "P" and t.noise == "-" and t.length > 1]
    print("   first words of lines:", share([t.written for t in text if t.place == 1 and not t.opens]))
    print("   words inside lines:  ", share([t.written for t in text if t.place > 1]))
    for hand in "12345":
        print(f"   hand {hand}: first {share([t.written for t in text if t.place == 1 and not t.opens and t.hand == hand])}; inside {share([t.written for t in text if t.place > 1 and t.hand == hand])}")
    for kind, name in (("C", "circular texts of other pages"), ("R", "texts along rays of other pages"), ("L", "labels of other pages")):
        other = [t.written for t in tokens if t.kind == kind and t.noise == "-" and t.length > 1 and t.page != "f57v"]
        print(f"   {name}: {share(other)}")
        firsts = [t.written for t in tokens if t.kind == kind and t.noise == "-" and t.length > 1 and t.page != "f57v" and t.place == 1]
        print(f"      first word of such a locus: {share(firsts)}")
    unwritten = {"v", "x", "172", "vo"}
    groups = defaultdict(list)
    for ring in ("ring1", "ring3", "ring4"):
        items = PACK[ring]
        for i, item in enumerate(items):
            if item["kind"] != "word" or len(glyphs(item["text"])) < 2:
                continue
            before = items[i - 1]
            context = "the bar or a sign the book does not write" if i == 0 or before["text"] in unwritten else "a word" if before["kind"] == "word" else "the mark m" if before["text"] == "m" and ring == "ring1" else "a written mark"
            groups[context].append(item["text"])
            groups[f"{ring}: {context}"].append(item["text"])
    groups["the bar or a sign the book does not write"].append("dairal")
    for name in sorted(groups):
        words = groups[name]
        print(f"   wheel, after {name}: {share(words)}: " + " ".join(f"{w.upper() if glyphs(w)[0] in SIGNS else w}" for w in words))


def check_c(tokens) -> None:
    print("\nC  the row by parity of the place: how often the sign begins a word and ends one (text of paragraphs)")
    words = [glyphs(t.written) for t in tokens if t.kind == "P" and t.noise == "-" and t.length > 1]
    first = Counter(w[0] for w in words)
    last = Counter(w[-1] for w in words)
    extra = Counter(t.letter[2:] for t in tokens if t.letter != "-")
    for i, sign in enumerate(ROW):
        looked = ["f", "p"] if sign == "f" else [sign]
        a = sum(first[g] for g in looked)
        b = sum(last[g] for g in looked)
        e = sum(extra[g] for g in looked)
        kind = "-" if a + b < 20 else "BEGINS" if a > 2 * b else "ENDS" if b > 2 * a else "both"
        print(f"   place {i + 1:>2} ({'odd ' if i % 2 == 0 else 'even'}) {sign:<4} begins {a:>5} ({a / len(words):5.1%})  ends {b:>5} ({b / len(words):5.1%})  taken off as an extra sign {e:>3}   {kind}")


def check_d(tokens) -> None:
    print("\nD  the extra sign by the number of the line in its paragraph (lines with a sign taken off)")
    text = [t for t in tokens if t.kind == "P" and t.noise == "-"]
    lines = defaultdict(list)
    for t in text:
        lines[t.page, t.locus].append(t)
    number, table, bench = 0, defaultdict(Counter), defaultdict(Counter)
    for key, row in lines.items():
        number = 1 if row[0].opens else number + 1
        head = row[0]
        if head.letter.startswith("L:") and head.place == 1:
            slot = min(number, 6)
            table[slot][head.letter[2:]] += 1
            if glyphs(head.stem)[0] in ("ch", "sh"):
                bench[slot][head.letter[2:]] += 1
    for name, counted in (("all stems", table), ("stems on ch or sh", bench)):
        print(f"   {name}:  line     " + "".join(f"{s:>6}" for s in "ydtsp") + "     n")
        for slot in sorted(counted):
            n = sum(counted[slot].values())
            print(f"                 {str(slot) + ('+' if slot == 6 else ''):<8} " + "".join(f"{counted[slot][s] / n:>6.0%}" for s in "ydtsp") + f"  {n:>4}")


def check_e(tokens) -> None:
    print("\nE  extra signs of their own on the pages with a sign column (first words of lines, not of paragraphs)")
    text = [t for t in tokens if t.kind == "P" and t.place == 1 and not t.opens and t.noise == "-" and t.length > 1]
    by_page = defaultdict(list)
    for t in text:
        by_page[t.page].append(t)
    rates = {page: sum(glyphs(t.written)[0] in SIGNS for t in rows) / len(rows) for page, rows in by_page.items() if len(rows) >= 8}
    taken = {page: sum(t.letter != "-" for t in rows) / len(rows) for page, rows in by_page.items() if len(rows) >= 8}
    for page in ("f66r", "f49v", "f76r"):
        rows = by_page[page]
        hand = rows[0].hand
        peers = sorted(rates[p] for p in rates if by_page[p][0].hand == hand)
        peers_taken = sorted(taken[p] for p in taken if by_page[p][0].hand == hand)
        below = sum(r <= rates[page] for r in peers)
        print(f"   {page} (hand {hand}): begin with d, y, s, t, p, f: {share([t.written for t in rows])}; taken off by the rule of the corpus {sum(t.letter != '-' for t in rows)} of {len(rows)}; pages of the hand: median {peers[len(peers) // 2]:.0%} and {peers_taken[len(peers_taken) // 2]:.0%}; {below} of {len(peers)} pages of the hand have as low a share or lower")
        print("      " + " ".join(f"{t.written}{'*' if t.letter != '-' else ''}" for t in rows))


def lines_of(page: str) -> list[tuple[str, list[str]]]:
    """
    The lines of the text of a page with a column of signs: the sign of the line and its words, in order.
    """
    found = label_pages.read()[page].lines
    if page == "f66r":
        signs = [s for i, s in enumerate(F66R) if i not in (17, 24)]
        text = [line.words for line in found if line.kind.startswith("P")]
        return list(zip(signs, text))
    out, sign = [], None
    for line in found:
        if line.kind.startswith("L") and len(line.words) == 1:
            sign = "".join(glyphs(line.words[0]))
        elif line.kind.startswith("P"):
            out.append((sign, line.words))
            sign = None
    return out


def check_f(tokens) -> None:
    print("\nF  the sign of the column against the first word of its line")
    stems = {(t.page, t.locus): (t.letter[2:] if t.letter != "-" else "", t.stem, t.opens) for t in tokens if t.kind == "P" and t.place == 1}
    for page in ("f66r", "f49v", "f76r"):
        rows = lines_of(page)
        same = top = judged = 0
        shown = []
        for sign, words in rows:
            if sign is None or not words:
                continue
            g = glyphs(words[0])
            own = g[0] if g[0] in SIGNS and len(g) > 1 else ""
            stem_start = g[1] if own else g[0]
            same += sign == g[0]
            wanted = TOP.get(stem_start)
            if wanted:
                judged += 1
                top += sign in wanted or (sign == "f" and "p" in wanted)
            shown.append(f"{sign}|{''.join(g)}")
        print(f"   {page}: sign = first glyph of its line {same} of {len(shown)}; sign = one of the two signs the book puts before such a stem {top} of {judged}")
        print("      " + "  ".join(shown))


def walk(column: list[str]) -> tuple[int, int]:
    on_row = [PLACE.get(s) for s in column]
    pairs = [(a, b) for a, b in zip(on_row, on_row[1:]) if a and b]
    return sum(1 <= (b - a) % 17 <= 8 for a, b in pairs), len(pairs)


def check_g() -> None:
    print("\nG  the walk forward along the row (the next sign 1 to 8 places on; neighbours both on the row)")
    rng = random.Random(5)
    for name, column, extra in (("f66r", F66R, {}), ("f66r, sign 9 read 170", [s if i != 8 else "170" for i, s in enumerate(F66R)], {}), ("f49v, 192 as place 12, e and 140 not on the row", F49V, {"192": 12, "r": 4}), ("f49v, e as c and 140 as 172", F49V, {"192": 12, "r": 4, "e": 16, "140": 17}), ("f76r", F76R, {})):
        PLACE.update(extra)
        hits, pairs = walk(column)
        as_good = 0
        dealt = column[:]
        for _ in range(20000):
            rng.shuffle(dealt)
            as_good += walk(dealt)[0] / max(walk(dealt)[1], 1) >= hits / max(pairs, 1)
        print(f"   {name}: {hits} of {pairs}; the same signs in shuffled order walk as far in {as_good} of 20000")
        for key in extra:
            PLACE.pop(key)
        PLACE.update({"p": 9, "195": 17})


def main() -> None:
    tokens = corpus.tokens()
    if "all" in sys.argv:
        check_a(tokens)
        check_c(tokens)
        check_d(tokens)
        check_e(tokens)
    check_f(tokens)
    check_g()


main()
