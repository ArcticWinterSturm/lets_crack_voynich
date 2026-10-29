"""
The closed end of a line against the sign before the line, in the text of the book where there is no
column of signs (second count of the report "postupy", procedure 2, point b).

Question   Do lines that begin with y, or with f/p, end in a closed form more often than other lines?
Lines      Lines of the text of paragraphs (corpus/tokens.tsv, kind P) of two words and more, without the
           leaves f66r and f49v. The sign before the line is read two ways: the glyph the rule of the corpus
           takes off the first word (column letter, FAKTA A21), and the first glyph of the first word as
           written.
Closed     REPORT: the last word ends in m, g, ls, ly, ry. PROJECT: m, ly, ry. M: m alone (the count of the
           report).
Expected   Three deals, each keeping more fixed: the share of closed lines of the hand; of the page; of the
           page and the place of the line in its paragraph (first, last, other).
Nothing is merged; the words are as written (first reading of an uncertain glyph).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import corpus
from lines import GLYPHS
from collections import Counter, defaultdict

LEFT_OUT = ("f66r", "f49v")
RULES = {
    "REPORT": lambda word: word.endswith(("m", "g", "ls", "ly", "ry")),
    "PROJECT": lambda word: word.endswith(("m", "ly", "ry")),
    "M": lambda word: word.endswith("m"),
}
HANDS = ("1", "2", "3", "23", "123", "all")


def main() -> None:
    lines: dict[tuple[str, str], list] = defaultdict(list)
    for token in corpus.tokens():
        if token.kind == "P" and token.page not in LEFT_OUT:
            lines[(token.page, token.locus)].append(token)
    rows = []
    for (page, locus), tokens in lines.items():
        tokens.sort(key=lambda token: token.place)
        if len(tokens) < 2:
            continue

        first, last = tokens[0], tokens[-1]
        where = "first" if first.opens else "last" if first.closes else "other"
        rows.append({"page": page, "locus": locus, "hand": first.hand, "where": where, "letter": first.letter, "glyph": GLYPHS.findall(first.written)[0], "last": last.written})
    print("lines of two words and more:", len(rows), Counter(row["hand"] for row in rows))
    print("place in the paragraph:", Counter(row["where"] for row in rows))

    for rule_name, rule in RULES.items():
        print(f"\n=== closed as {rule_name} ===")
        for hands in HANDS:
            chosen = [row for row in rows if hands == "all" or row["hand"] in hands]
            total = sum(rule(row["last"]) for row in chosen)
            print(f"\n  hands {hands}: {total} closed of {len(chosen)} lines ({share(total, len(chosen))})")
            groups = {
                "sign taken off: y (line)": lambda row: row["letter"] == "L:y",
                "sign taken off: d (line)": lambda row: row["letter"] == "L:d",
                "sign taken off: s (line)": lambda row: row["letter"] == "L:s",
                "sign taken off: t (line)": lambda row: row["letter"] == "L:t",
                "sign taken off: p (line)": lambda row: row["letter"] == "L:p",
                "sign taken off: p or f (paragraph)": lambda row: row["letter"] in ("P:p", "P:f"),
                "sign taken off: t or k (paragraph)": lambda row: row["letter"] in ("P:t", "P:k"),
                "no sign taken off": lambda row: row["letter"] == "-",
                "first glyph y": lambda row: row["glyph"] == "y",
                "first glyph f or p": lambda row: row["glyph"] in ("f", "p"),
                "first glyph f or p, not a first line": lambda row: row["glyph"] in ("f", "p") and row["where"] != "first",
                "first glyph f or p, first line": lambda row: row["glyph"] in ("f", "p") and row["where"] == "first",
                "first line, another first glyph": lambda row: row["glyph"] not in ("f", "p") and row["where"] == "first",
                "first glyph d": lambda row: row["glyph"] == "d",
                "first glyph s": lambda row: row["glyph"] == "s",
                "first glyph o": lambda row: row["glyph"] == "o",
                "first glyph t or k": lambda row: row["glyph"] in ("t", "k"),
                "first glyph q": lambda row: row["glyph"] == "q",
                "first glyph ch or sh": lambda row: row["glyph"] in ("ch", "sh"),
            }
            for name, test in groups.items():
                found = [row for row in chosen if test(row)]
                if not found:
                    continue
                hits = sum(rule(row["last"]) for row in found)
                by_hand = expected(chosen, found, rule, lambda row: row["hand"])
                by_page = expected(chosen, found, rule, lambda row: row["page"])
                by_place = expected(chosen, found, rule, lambda row: (row["page"], row["where"]))
                print(f"    {name:40} {hits:4} of {len(found):4} ({share(hits, len(found)):>6}); expected by hand {by_hand:6.1f}, by page {by_page:6.1f}, by page and place {by_place:6.1f}")

    print("\n=== what the lines with the sign y end in (hands 1, 2, 3; REPORT) ===")
    for hand in "123":
        found = [row for row in rows if row["hand"] == hand and row["letter"] == "L:y"]
        print(f"  hand {hand}: " + ", ".join(f"{word} {n}" for word, n in Counter(row["last"] for row in found if RULES["REPORT"](row["last"])).most_common(12)))


def expected(chosen: list[dict], found: list[dict], rule, key) -> float:
    """
    How many of the found lines would be closed if a line were as likely to be closed as any line with the
    same key (the line itself counted in).
    """
    all_of: Counter = Counter()
    closed_of: Counter = Counter()
    for row in chosen:
        all_of[key(row)] += 1
        closed_of[key(row)] += rule(row["last"])
    return sum(closed_of[key(row)] / all_of[key(row)] for row in found)


def share(part: int, whole: int) -> str:
    return f"{100 * part / whole:.1f} %" if whole else "-"


if __name__ == "__main__":
    main()
