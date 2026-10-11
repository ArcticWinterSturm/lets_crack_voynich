"""
Second count of the claim 'the closing form comes when the row has run out': the sign beside a line of f66r
and f49v against the form of the last word of that line; then the same on the two other pages of the book
with single signs beside lines (f75v, f76r), and the step of the sign along the row from line to line.

Closing form = the last word of the line ends in m or g, or in y after l or r (the list of the report);
shown also with -ls added. Sign of a line: f66r by the pairing of the project (pack.json, leaf_project),
f49v, f75v, f76r by the transcription (a locus L with one sign and the paragraph locus after it).
The words are the raw EVA of the transcription (first reading of [a:b]).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import re
import json
import random
import label_pages
from pathlib import Path

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172"]
PLACE = {sign: place + 1 for place, sign in enumerate(ROW)} | {"p": 9}
LAST = {"y", "c", "172"}
MIDDLE = {"f", "p"}
SURE_F66R = set(range(50, 67)) | {70, 71, 72, 81}
RARE = re.compile(r"@(\d+);")
DEALS = 20000


def main() -> None:
    pages = label_pages.read()
    raw = raw_loci()
    leaf = f66r(raw)
    column = beside(raw, "f49v")
    print("== f66r, pairing of the project")
    for number, sign, words in leaf:
        print(f"f66r.{number} {sign:4} {'sure' if number in SURE_F66R else 'open'} last {words[-1]:10} {flag(words[-1])}")
    print("== f49v")
    for count, (locus, sign, words) in enumerate(column, 1):
        print(f"line {count:2} {locus:9} {sign:4} last {words[-1]:10} {flag(words[-1])}")

    sure = [(f"f66r.{number}", sign, words) for number, sign, words in leaf if number in SURE_F66R] + column
    tally("sure lines of the two leaves (the report)", sure)
    exact(sure)
    per_leaf(sure)
    tally("the same with -ls counted as a closing form", sure, with_ls=True)
    everything = [(f"f66r.{number}", sign, words) for number, sign, words in leaf] + column
    tally("all lines of the two leaves, lower half of f66r by the pairing of the project, 195 as itself", everything)
    tally("all lines, 195 read as 172", [(locus, "172" if sign == "195" else sign, words) for locus, sign, words in everything])

    for page in ("f75v", "f76r"):
        found = beside(raw, page)
        print(f"\n== {page}: the line right after each single sign")
        for locus, sign, words in found:
            print(f"{locus:9} {sign:4} last {words[-1]:10} {flag(words[-1])}")
        tally(page, found)

    print("\n== the step of the sign along the row from one line to the next (1 to 8 places on = forward)")
    for name, signs in (("f66r", [sign for _, sign, _ in leaf_signs(raw)]), ("f49v", [sign for _, sign, _ in column])):
        for label, mapping in (("r as place 4, 192 not on the row", PLACE), ("192 as place 12", PLACE | {"192": 12}), ("r as place 12", PLACE | {"r": 12})):
            pairs = [(one, other) for one, other in zip(signs, signs[1:]) if one in mapping and other in mapping]
            forward = [(one, other) for one, other in pairs if 1 <= (mapping[other] - mapping[one]) % 17 <= 8]
            rng = random.Random(49)
            reached = 0
            for _ in range(DEALS):
                dealt = signs[:]
                rng.shuffle(dealt)
                found = [(one, other) for one, other in zip(dealt, dealt[1:]) if one in mapping and other in mapping]
                reached += sum(1 for one, other in found if 1 <= (mapping[other] - mapping[one]) % 17 <= 8) >= len(forward)
            print(f"{name}, {label}: forward {len(forward)} of {len(pairs)} pairs; signs dealt anew reach {len(forward)} forward in {reached} of {DEALS}")
        print(f"   {name} column: {' '.join(signs)}")

    print("\n== how often a line of the same hand ends in a closing form at all (paragraph lines of the hand)")
    for hand in "125":
        lines = [line for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith("P") and line.words]
        closed = sum(1 for line in lines if flag("".join(line.words[-1])))
        print(f"hand {hand}: {closed} of {len(lines)} lines = {closed / len(lines):.1%}")
    for name in ("f49v", "f66r", "f75v", "f76r"):
        lines = [line for line in pages[name].lines if line.kind.startswith("P") and line.words]
        closed = [line.locus for line in lines if flag("".join(line.words[-1]))]
        print(f"{name}: {len(closed)} of {len(lines)} paragraph lines end in a closing form: {closed}")


def raw_loci() -> list[tuple[str, int, str, str]]:
    out = []
    for line in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        locus = label_pages.LOCUS.match(line)
        if locus:
            out.append((locus.group(1), int(locus.group(2)), locus.group(4) + locus.group(5), re.sub(r"<![^>]*>", "", locus.group(6))))
    return out


def words_of(text: str) -> list[str]:
    text = RARE.sub(lambda found: f"#{found.group(1)}#", text)
    return [word for word in label_pages.tokenize(text) if word]


def beside(raw, page: str) -> list[tuple[str, str, list[str]]]:
    """
    Every single sign of the page (a locus L with one sign) with the paragraph line right after it.
    """
    out = []
    rows = [row for row in raw if row[0] == page]
    for place, (_, number, kind, text) in enumerate(rows):
        sign = RARE.sub(lambda found: found.group(1), text.strip())
        if kind[0] != "L" or not re.fullmatch(r"[a-z]|\d+", sign):
            continue
        after = next((row for row in rows[place + 1 :] if row[2][0] == "P"), None)
        between = [row for row in rows[place + 1 : rows.index(after)]] if after else []
        if after and not between:
            out.append((f"{page}.{after[1]}", sign, words_of(after[3])))
        elif after:
            print(f"   ({page}.{number} sign {sign} has no line of its own: next is another sign)")
    return out


def leaf_signs(raw) -> list[tuple[int, str, str]]:
    rows = [row for row in raw if row[0] == "f66r" and 16 <= row[1] <= 49]
    return [(number, RARE.sub(lambda found: found.group(1), text.strip()), "") for _, number, _, text in rows]


def f66r(raw) -> list[tuple[int, str, list[str]]]:
    pack = json.loads(PACK.read_text())
    texts = {number: words_of(text) for page, number, kind, text in raw if page == "f66r" and kind[0] == "P"}
    out = []
    for block in pack["leaf_project"]:
        for line in block["lines"]:
            if not line["locus"]:
                print(f"   (f66r: sign {line['sign']} beside {block['column_word']} has no line of its own)")
                continue
            number = int(line["locus"].split(".")[1])
            out.append((number, str(line["sign"]), texts[number]))
    return sorted(out)


def flag(word: str, with_ls: bool = False) -> str:
    if word.endswith(("m", "g")):
        return "CLOSED -" + word[-1]
    if word.endswith(("ly", "ry")):
        return "CLOSED -" + word[-2:]
    if with_ls and word.endswith("ls"):
        return "CLOSED -ls"
    return ""


def group(sign: str) -> str:
    return "last places y c 172" if sign in LAST else "middle f p" if sign in MIDDLE else "other"


def tally(name: str, lines, with_ls: bool = False) -> None:
    print(f"\n-- {name}")
    for wanted in ("last places y c 172", "middle f p", "other"):
        found = [(locus, sign, words) for locus, sign, words in lines if group(sign) == wanted]
        closed = [(locus, sign, words[-1]) for locus, sign, words in found if flag(words[-1], with_ls)]
        print(f"{wanted:20} {len(closed)} of {len(found)}   {closed}")


def choose(n: int, k: int) -> int:
    out = 1
    for i in range(k):
        out = out * (n - i) // (i + 1)
    return out if 0 <= k <= n else 0


def exact(lines) -> None:
    total = len(lines)
    closed = sum(1 for _, _, words in lines if flag(words[-1]))
    last = [line for line in lines if group(line[1]) == "last places y c 172"]
    both = [line for line in lines if group(line[1]) != "other"]
    on_last = sum(1 for _, _, words in last if flag(words[-1]))
    on_both = sum(1 for _, _, words in both if flag(words[-1]))
    reach = sum(choose(len(last), k) * choose(total - len(last), closed - k) for k in range(on_last, closed + 1)) / choose(total, closed)
    reach_both = sum(choose(len(both), k) * choose(total - len(both), closed - k) for k in range(on_both, closed + 1)) / choose(total, closed)
    print(f"exact, {closed} closing forms dealt anew among the {total} lines: {on_last} or more on the {len(last)} lines = {reach:.4%}; {on_both} or more on the {len(both)} lines (with f, p) = {reach_both:.4%}")


def per_leaf(lines) -> None:
    """
    One deal that keeps more fixed: the closing forms stay on their leaf.
    """
    rng = random.Random(66)
    leaves = {}
    for locus, sign, words in lines:
        leaves.setdefault(locus.split(".")[0], []).append((group(sign), bool(flag(words[-1]))))
    seen_last = sum(1 for rows in leaves.values() for kind, closed in rows if closed and kind == "last places y c 172")
    seen_both = sum(1 for rows in leaves.values() for kind, closed in rows if closed and kind != "other")
    reach_last = reach_both = 0
    for _ in range(DEALS):
        on_last = on_both = 0
        for rows in leaves.values():
            flags = [closed for _, closed in rows]
            rng.shuffle(flags)
            on_last += sum(1 for (kind, _), closed in zip(rows, flags) if closed and kind == "last places y c 172")
            on_both += sum(1 for (kind, _), closed in zip(rows, flags) if closed and kind != "other")
        reach_last += on_last >= seen_last
        reach_both += on_both >= seen_both
    print(f"closing forms dealt anew inside each leaf: {seen_last} or more on the last places in {reach_last} of {DEALS}; {seen_both} or more on last places and f, p in {reach_both} of {DEALS}")
    for name, rows in leaves.items():
        print(f"   {name}: {len(rows)} lines, {sum(closed for _, closed in rows)} closing forms, {sum(1 for kind, _ in rows if kind == 'last places y c 172')} lines with y c 172, {sum(1 for kind, _ in rows if kind == 'middle f p')} with f p")


if __name__ == "__main__":
    main()
