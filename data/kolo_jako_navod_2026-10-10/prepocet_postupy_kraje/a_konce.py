"""
The closed end of a line against the sign in the margin, leaves f66r and f49v (second count of the report
"postupy", procedure 2). Written without the script of the first agent.

Question   Does a line end in a closed form when its margin sign stands at the end of the row of f57v
           (y, c, 172) or at its middle (f/p), and not otherwise?
Closed     Fixed before counting, three ways:
           REPORT   the last word ends in m, g, ls, or in y after l or r (the words of the report);
           PROJECT  the last word ends in m, or in y after l or r (FAKTA A28, A32: am, m, om, im, ry, ly);
           PROJECT+G  PROJECT and g (RUKOPIS: g and m are one final stroke, on a curve and on a stroke).
Row        Places of the row: o1 l2 d3 r4 v5 x6 k7 m8 f/p9 169=10 t11 "two"(192)=12 170=13 171=14 y15 c16 172=17.
           READING "report": e of f49v is c (16), 140 of f49v is 172 (17), 195 of f66r is 172 (17).
           READING "E22": e and 140 have no place in the row (FAKTA E22), 195 is 172 (RemoteFox).
           READING "transcript": e, 140 and 195 have no place in the row.
Pairings   f66r has 34 signs for 32 lines. PROJECT is f66r_figure.paired_off (o between the paragraphs and t
           under line 72 stand alone). A: t goes to line 73 and o under it stands alone. B: t to 73, o to 74,
           195 stands alone. Q: o d s go to 67 68 69 and f stands alone (signs one line up).
Nothing is merged. A word ends at a certain or an uncertain space (label_pages).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import math
import random
import itertools
import label_pages
import f66r_figure as leaf
from collections import Counter

PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "169": 10, "t": 11, "192": 12, "170": 13, "171": 14, "y": 15, "c": 16, "172": 17}
READINGS = {
    "report": {"e": 16, "140": 17, "195": 17},
    "E22": {"195": 17},
    "transcript": {},
}
END_PLACES = (15, 16, 17)
MIDDLE = (9,)
SECOND = {"f66r.65": "sy", "f49v.38": "qokd"}
DEALS = 200000


def closed_report(word: str) -> bool:
    return word.endswith(("m", "g", "ls", "ly", "ry"))


def closed_project(word: str) -> bool:
    return word.endswith(("m", "ly", "ry"))


def closed_project_g(word: str) -> bool:
    return word.endswith(("m", "g", "ly", "ry"))


CLOSED = {"REPORT": closed_report, "PROJECT": closed_project, "PROJECT+G": closed_project_g}


def main() -> None:
    pages = label_pages.read()
    f49v = lines_f49v(pages["f49v"])
    rows = leaf.read_rows()
    signs = [row.text.replace("@", "").replace(";", "") for row in rows["znak"]]
    loci = [line.locus for line in pages["f66r"].lines if line.kind.startswith("P")]
    last = {line.locus: "".join(line.words[-1]) for line in pages["f66r"].lines if line.kind.startswith("P")}
    count = {line.locus: len(line.words) for line in pages["f66r"].lines if line.kind.startswith("P")}
    project = {loci[line]: [signs[sign]] for sign, line in leaf.paired_off(rows) if sign is not None and line is not None}
    alone = [(sign, signs[sign], rows["znak"][sign].middle) for sign, line in leaf.paired_off(rows) if line is None]
    print("f66r: signs", len(signs), "lines", len(loci), "; signs left alone by the project pairing:", alone)

    pairings = {"PROJECT": project}
    a = dict(project)
    a["f66r.73"] = ["t"]
    pairings["A (t-73, o alone)"] = a
    b = dict(a)
    b["f66r.74"] = ["o"]
    pairings["B (t-73, o-74, 195 alone)"] = b
    for name in list(pairings):
        q = dict(pairings[name])
        q["f66r.67"], q["f66r.68"], q["f66r.69"] = ["o"], ["d"], ["s"]
        pairings[name + " + Q (o-67 d-68 s-69, f alone)"] = q

    print("\n=== every line, project pairing ===")
    print("leaf line   sign  place(report/E22)  words  last word        REPORT PROJECT PROJECT+G")
    table = [("f66r", locus, project[locus][0], last[locus], count[locus]) for locus in loci] + [("f49v", locus, sign, word, n) for locus, sign, word, n in f49v]
    for page, locus, sign, word, n in table:
        places = "/".join(str(place_of(sign, reading) or "-") for reading in ("report", "E22"))
        marks = "   ".join(("closed" if rule(word) else "open  ") for rule in CLOSED.values())
        note = f"   (second reading {SECOND[locus]})" if locus in SECOND else ""
        print(f"{page} {locus:8} {sign:4}  {places:7}            {n:2}     {word:16} {marks}{note}")

    print("\n=== counts ===")
    for pairing, of_line in pairings.items():
        both = [(locus, of_line[locus][0], last[locus]) for locus in loci] + [(locus, sign, word) for locus, sign, word, _ in f49v]
        print(f"\n--- pairing {pairing} ---")
        for reading in READINGS:
            for rule_name, rule in CLOSED.items():
                account(both, reading, rule_name, rule, {})
        account(both, "report", "REPORT, second readings of f66r.65 and f49v.38", closed_report, SECOND)
        account(both, "E22", "PROJECT, second readings", closed_project, SECOND)

    print("\n=== y alone, project pairing ===")
    for rule_name, rule in CLOSED.items():
        ys = [(locus, word) for _, locus, sign, word, _ in table if sign == "y"]
        print(rule_name, sum(rule(word) for _, word in ys), "of", len(ys), [(locus, word, "closed" if rule(word) else "open") for locus, word in ys])

    print("\n=== by sign, project pairing, REPORT rule ===")
    by_sign: dict[str, list[str]] = {}
    for page, locus, sign, word, _ in table:
        by_sign.setdefault(sign, []).append(f"{locus}:{word}{'*' if closed_report(word) else ''}")
    for sign, found in sorted(by_sign.items(), key=lambda item: (PLACE.get(item[0], 99), item[0])):
        print(f"  {sign:4} place {PLACE.get(sign, '-')!s:3} lines {len(found):2} closed {sum(f.endswith('*') for f in found)}: " + " ".join(found))

    print("\n=== dealt anew ===")
    deal_report(table)


def lines_f49v(page: label_pages.Page) -> list[tuple[str, str, str, int]]:
    """
    The signs of the column read from the transliteration itself: label_pages drops a sign written by number.
    """
    raw = {}
    for line in open("ZL3b-n.txt", encoding="latin-1"):
        found = re.match(r"<(f49v\.\d+),[^>]*L0>\s+(\S+)", line)
        if found:
            raw[found[1]] = found[2].replace("@", "").replace(";", "")
    out, sign = [], None
    for line in page.lines:
        if line.kind.startswith("L"):
            sign = raw[line.locus]
            continue
        if line.kind.startswith("P"):
            out.append((line.locus, sign, "".join(line.words[-1]), len(line.words)))
            sign = None
    return out


def place_of(sign: str, reading: str) -> int | None:
    return PLACE.get(sign, READINGS[reading].get(sign))


def account(both: list[tuple[str, str, str]], reading: str, rule_name: str, rule, second: dict[str, str]) -> None:
    groups = {"end 15-17": [], "middle 9": [], "other place": [], "not in the row": []}
    for locus, sign, word in both:
        word = second.get(locus, word)
        place = place_of(sign, reading)
        key = "not in the row" if place is None else "end 15-17" if place in END_PLACES else "middle 9" if place in MIDDLE else "other place"
        groups[key].append((locus, sign, word, rule(word)))
    said = "; ".join(f"{key} {sum(hit for *_, hit in found)}/{len(found)}" for key, found in groups.items())
    inside = groups["end 15-17"] + groups["middle 9"]
    outside = groups["other place"] + groups["not in the row"]
    misfits = [f"{locus} {sign} {word}" for locus, sign, word, hit in outside if hit]
    print(f"  row as {reading:10} closed as {rule_name:48}: {said}  => end or middle {sum(h for *_, h in inside)}/{len(inside)}, other {sum(h for *_, h in outside)}/{len(outside)}" + (f"   closed with another sign: {misfits}" if misfits else ""))


def deal_report(table: list[tuple[str, str, str, str, int]]) -> None:
    """
    What the deal of the report keeps fixed: the number of closed lines and the number of lines with a sign of
    the end or the middle; every line is as likely to be closed as any other, on both leaves together.
    """
    rng = random.Random(1)
    for reading in ("report", "E22"):
        for rule_name, rule in CLOSED.items():
            marked = [place_of(sign, reading) in END_PLACES + MIDDLE for _, _, sign, _, _ in table]
            hits = [rule(word) for _, _, _, word, _ in table]
            inside = sum(m and h for m, h in zip(marked, hits))
            k, n, m = sum(hits), len(table), sum(marked)
            exact = sum(math.comb(m, x) * math.comb(n - m, k - x) for x in range(inside, min(k, m) + 1)) / math.comb(n, k)
            per_leaf = 1.0
            for page in ("f66r", "f49v"):
                rows = [(place_of(sign, reading) in END_PLACES + MIDDLE, rule(word)) for p, _, sign, word, _ in table if p == page]
                kk, nn, mm = sum(h for _, h in rows), len(rows), sum(mk for mk, _ in rows)
                got = sum(mk and h for mk, h in rows)
                per_leaf *= sum(math.comb(mm, x) * math.comb(nn - mm, kk - x) for x in range(got, min(kk, mm) + 1)) / math.comb(nn, kk)
            print(f"  row as {reading:8} closed as {rule_name:10}: {inside} of {k} closed lines on {m} marked lines of {n}; all lines alike: p = {exact:.2e}; closed ends dealt inside each leaf (product of the two leaves): p = {per_leaf:.2e}")

    print("\n  the places picked after the look: the kinds of sign that stand at a closed line, and how many lines carry them")
    for merge_name, merge in (("signs as transcribed", lambda s: s), ("f=p, 195=172", lambda s: {"p": "f", "195": "172"}.get(s, s))):
        for rule_name, rule in CLOSED.items():
            kinds = [merge(sign) for _, _, sign, _, _ in table]
            hits = [rule(word) for _, _, _, word, _ in table]
            real = covered(kinds, hits)
            fewer = 0
            for _ in range(DEALS // 10):
                dealt = hits[:]
                rng.shuffle(dealt)
                fewer += covered(kinds, dealt) <= real
            print(f"    {merge_name:22} closed as {rule_name:10}: the kinds of sign at the {sum(hits)} closed lines stand at {real} lines of {len(table)}; closed ends dealt among all lines give as few or fewer in {fewer} of {DEALS // 10}")
            fewer = 0
            pages = [page for page, *_ in table]
            for _ in range(DEALS // 10):
                dealt = hits[:]
                for page in ("f66r", "f49v"):
                    where = [at for at, p in enumerate(pages) if p == page]
                    part = [hits[at] for at in where]
                    rng.shuffle(part)
                    for at, hit in zip(where, part):
                        dealt[at] = hit
                fewer += covered(kinds, dealt) <= real
            print(f"    {'':22} {'':20}  dealt inside each leaf: {fewer} of {DEALS // 10}")


def covered(kinds: list[str], hits: list[bool]) -> int:
    with_hit = {kind for kind, hit in zip(kinds, hits) if hit}
    return sum(kind in with_hit for kind in kinds)


if __name__ == "__main__":
    main()
