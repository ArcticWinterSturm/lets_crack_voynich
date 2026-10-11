"""
The ledger of the six hypotheses of the report 'sev_zbytek' extended, and their procedures run literally on
places the report did not use.

Places    other circular texts of the book (loci C and R without f57v), with the circles of the two other pages
          with four figures (f85r2, f86v4) step by step; single signs standing as a word inside circular texts
          and inside paragraphs (a sign read as "the end of what stands", as the marks of the wheel are); the
          column of signs of f49v and of f66r (the sign before a line, the first word of the line); lines of
          f66r; the centre of the wheel; ring 4.
Procedure Each hypothesis as a function that returns what the procedure writes before the body of the next
          word, or the step at which it does not say what to do.

Run from data/: PYTHONPATH=../scripts:<here> uv run --project .. --with quickjs --with cairosvg python <here>/extend.py
"""

from __future__ import annotations

import lib
import json
import corpus
import metrics
import word_parts
import label_pages
from pathlib import Path
from collections import Counter

HOOKED, ROUND = ("n", "r", "s", "m"), ("y", "l", "o", "d")
PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
WRITTEN = metrics.LAYERS["written"]


def main() -> None:
    circles = lib.locus_lines("CR", WRITTEN)
    circle_table = lib.table([[lib.glyphs("".join(word)) for word in line] for line in circles.values()])
    paragraph_table = lib.table(lib.paragraph_lines("bucket", "123"))
    hand1_table = lib.table(lib.paragraph_lines("bucket", "1"))
    pages = label_pages.read()

    print("===== hypothesis 0, the procedure run on every circular text of the book (steps 1 to 3)")
    run_h0([(key, line) for key, line in circles.items()], in_line=False, shown=("f85r2", "f86v4"))
    print("\n===== hypothesis 0 on the lines of f66r (steps 1 to 4)")
    leaf = {(page, locus): line for (page, locus), line in lib.locus_lines("P", WRITTEN, without=()).items() if page == "f66r"}
    run_h0(list(leaf.items()), in_line=True, shown=("54", "57"), by_locus=True)
    print("\n===== hypothesis 0 on the paragraphs of hands 1 to 3 (steps 1 to 4)")
    run_h0([(("hands 123", str(number)), line) for number, line in enumerate(line for paragraph in corpus.paragraphs(WRITTEN, hands="123") for line in paragraph)], in_line=True, shown=())

    print("\n===== a single sign that stands as a word, read as the end of what stands; the word after it")
    for said, lines, table in (("circles and rays, circle table", list(circles.values()), circle_table), ("circles and rays, paragraph table", list(circles.values()), paragraph_table), ("paragraphs hands 1-3, paragraph table", [line for paragraph in corpus.paragraphs(WRITTEN, hands="123") for line in paragraph], paragraph_table), ("paragraphs hand 1, table of hand 1", [line for paragraph in corpus.paragraphs(WRITTEN, hands="1") for line in paragraph], hand1_table), ("labels, circle table", list(lib.locus_lines("L", WRITTEN).values()), circle_table)):
        fits = judged = 0
        by_sign: dict[str, list[int]] = {}
        for line in lines:
            for before, word in zip(line, line[1:]):
                if len(before) != 1 or len(word) < 2:
                    continue

                told = lib.judged(table, lib.glyphs("".join(before))[-1], lib.glyphs("".join(word)))
                if told is None:
                    continue

                judged += 1
                fits += told[0]
                by_sign.setdefault(before[0], [0, 0])
                by_sign[before[0]][0] += told[0]
                by_sign[before[0]][1] += 1
        print(f"   {said}: fits {fits} of {judged}   " + ", ".join(f"{sign} {a}/{b}" for sign, (a, b) in sorted(by_sign.items(), key=lambda row: -row[1][1])[:9]))
        every = fits_all(lines, table)
        print(f"        for comparison, a word after a word in the same text: {every[0]} of {every[1]} ({every[0] / every[1]:.0%})")

    print("\n===== the sign before a line as the end, the first word of the line (columns of f49v and of f66r)")
    column = []
    lines49 = pages["f49v"].lines
    for place, line in enumerate(lines49):
        if line.kind.startswith("L") and len(line.words) == 1 and place + 1 < len(lines49) and lines49[place + 1].kind.startswith("P") and lines49[place + 1].words:
            column.append(("".join(line.words[0]), "".join(lines49[place + 1].words[0]), lines49[place + 1].locus))
    pack = json.loads(PACK.read_text())
    leaf_rows = [(row["sign"], row["words"][0], row["locus"]) for block in pack["leaf_project"] for row in block["lines"] if row.get("words") and row.get("locus")]
    for said, rows in (("f49v", column), ("f66r", leaf_rows)):
        for table_name, table in (("paragraph table", paragraph_table), ("table of hand 1", hand1_table), ("circle table", circle_table)):
            fits, judged, notes = 0, 0, []
            for sign, word, locus in rows:
                if any(char.isdigit() for char in sign):
                    notes.append(f"{sign}>{word} -")
                    continue

                told = lib.judged(table, lib.glyphs(sign)[-1], lib.glyphs(word))
                if told is None:
                    notes.append(f"{sign}>{word} -")
                    continue

                judged += 1
                fits += told[0]
                notes.append(f"{sign}>{word} {'ANO' if told[0] else 'ne'}")
            print(f"   {said}, {table_name}: fits {fits} of {judged} (signs with a line {len(rows)})" + ("\n        " + "  ".join(notes) if table_name == "paragraph table" else ""))

    print("\n===== hypothesis 1 (hooked end -> o; round end -> bare or l, d, r; in a line qo)")
    for said, lines in (("circles and rays", list(circles.values())), ("f66r lines", list(leaf.values())), ("paragraphs hands 1-3", [line for paragraph in corpus.paragraphs(WRITTEN, hands="123") for line in paragraph]), ("paragraphs hand 1", [line for paragraph in corpus.paragraphs(WRITTEN, hands="1") for line in paragraph])):
        found = Counter()
        for line in lines:
            for before, word in zip(line, line[1:]):
                form = tall_form(word)
                if form is None or len(before) < 2:
                    continue

                last = before[-1]
                kind = "hooked" if last in HOOKED else "round" if last in ROUND else "other"
                found[kind, "words"] += 1
                found[kind, form[0]] += 1
        hooked, rounded = found["hooked", "words"], found["round", "words"]
        bare = sum(found["round", name] for name in ("nic", "l", "d", "r"))
        print(f"   {said}: after a hooked end o {found['hooked', 'o']} of {hooked} ({found['hooked', 'o'] / hooked:.0%}); after a round end bare or l, d, r {bare} of {rounded} ({bare / rounded:.0%}), qo {found['round', 'qo']} ({found['round', 'qo'] / rounded:.0%}), o {found['round', 'o']} ({found['round', 'o'] / rounded:.0%}), y {found['round', 'y']}; other ends {found['other', 'words']}")
    print("   f66r.51 step by step: " + step_h1(leaf[("f66r", "51")]))
    print("   f66r.54 step by step: " + step_h1(leaf[("f66r", "54")]))
    print("   f85r2.1 step by step: " + step_h1(circles[("f85r2", "1")], in_line=False))

    print("\n===== hypothesis 3 on the leaf: what the words of every line have before a tall sign, beside the sign before the line")
    by_sign: dict[str, Counter] = {}
    for sign, _, locus in leaf_rows:
        line = leaf[("f66r", locus.split(".")[1])]
        forms = Counter(form[0] for word in line if (form := tall_form(word)))
        by_sign.setdefault(sign, Counter()).update(forms)
        print(f"   {locus} sign {sign:4}: " + ", ".join(f"{name} {times}" for name, times in forms.most_common()) + f"   | {' '.join(''.join(word) for word in line)[:95]}")
    print("   by sign: " + "; ".join(f"{sign}: " + ", ".join(f"{name} {times}" for name, times in found.most_common(4)) for sign, found in by_sign.items()))

    print("\n===== hypothesis 4 (after -y the next word gets d)")
    for said, lines in (("circles and rays", list(circles.values())), ("f66r lines", list(leaf.values())), ("paragraphs hands 1-3", [line for paragraph in corpus.paragraphs(WRITTEN, hands="123") for line in paragraph]), ("paragraphs hand 1", [line for paragraph in corpus.paragraphs(WRITTEN, hands="1") for line in paragraph])):
        found = Counter()
        for line in lines:
            for before, word in zip(line, line[1:]):
                if before[-1] != "y" or len(before) < 2 or len(word) < 2:
                    continue

                start, first = lib.shape(word)
                kind = "tall" if first in lib.TALL else "bench" if first in lib.BENCH else first if first in ("a", "y", "e", "o", "l") else "other"
                found[kind, "words"] += 1
                found[kind, start] += 1
                found["all", "words"] += 1
                found["all", "begins with d"] += word[0] == "d"
                line_rule = (kind in ("a", "y") and start == "d") or (kind == "tall" and start == "qo") or (kind == "bench" and start == "nic")
                found["rule", "judged"] += kind in ("a", "y", "tall", "bench")
                found["rule", "fits"] += line_rule
        print(f"   {said}: after -y the next word begins with d in {found['all', 'begins with d']} of {found['all', 'words']} ({found['all', 'begins with d'] / found['all', 'words']:.0%}); d before a {found['a', 'd']} of {found['a', 'words']}, before y {found['y', 'd']} of {found['y', 'words']}, before a tall sign {found['tall', 'd']} of {found['tall', 'words']} (qo {found['tall', 'qo']}), before a bench {found['bench', 'd']} of {found['bench', 'words']}, before e {found['e', 'd']} of {found['e', 'words']}, before o {found['o', 'd']} of {found['o', 'words']}; the rule for lines (d before a and y, qo before tall, nothing before a bench) fits {found['rule', 'fits']} of {found['rule', 'judged']}")

    print("\n===== hypothesis 5 (after an end in d a word with o that ends in d again)")
    for said, lines in (("circles and rays", list(circles.values())), ("paragraphs, every hand", [line for paragraph in corpus.paragraphs(WRITTEN) for line in paragraph]), ("f66r lines", list(leaf.values()))):
        found = Counter()
        examples = []
        for line in lines:
            for before, word in zip(line, line[1:]):
                if before[-1] != "d" or len(word) < 2:
                    continue

                found["after -d"] += 1
                found["begins with o"] += word[0] == "o"
                found["ends in d"] += word[-1] == "d"
                found["same word"] += word == before
                if word[0] == "o" and word[-1] == "d":
                    found["o...d"] += 1
                    examples.append("".join(before) + " " + "".join(word))
        print(f"   {said}: words after an end in d {found['after -d']}; begin with o {found['begins with o']}; end in d {found['ends in d']}; begin with o and end in d {found['o...d']} {examples[:6]}; the same word again {found['same word']}")
    for sign, word, locus in leaf_rows:
        if sign == "d":
            print(f"   f66r, sign d before the line {locus}: first word {word}")
    marks_d = [(item.ring[-1], rings_item_after(item)) for name in ("prstenec1", "prstenec3", "prstenec4") for item in lib.wheel()[name] if item.mark and item.text == "d"]
    print(f"   the mark d on the wheel and the item after it: {marks_d}")

    print("\n===== the centre of the wheel")
    centre = ("otodaram", "oparairdly", "otardaly", "aralarar", "okeely", "ocfhor", "okear", "arkaldy", "olkeedal")
    print("   words: " + ", ".join(f"{word} ({lib.shape(lib.glyphs(word, False))[0]} before {lib.shape(lib.glyphs(word, False))[1]})" for word in centre))
    for table_name, table in (("circle table", circle_table), ("paragraph table", paragraph_table)):
        print(f"   ocfhor > okear, {table_name}: {lib.judged(table, 'r', lib.glyphs('okear'))}")


def rings_item_after(item: lib.Item) -> str:
    ring = lib.wheel()[item.ring]
    return f"{ring[item.place - 1].text} [d] {ring[(item.place + 1) % len(ring)].text} {ring[(item.place + 2) % len(ring)].text}"


def fits_all(lines: list[list[lib.Word]], table: dict) -> tuple[int, int]:
    fits = judged = 0
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            told = lib.judged(table, lib.glyphs("".join(before))[-1], lib.glyphs("".join(word)))
            if told is not None:
                judged += 1
                fits += told[0]
    return fits, judged


def tall_form(word: lib.Word) -> tuple[str, str] | None:
    prefix, core, ending = word_parts.split(word)
    rest = core + ending
    if rest and rest[0] in lib.TALL:
        return "".join(prefix) or "nic", rest[0]

    if not prefix and len(rest) > 1 and rest[0] in ("l", "r") and rest[1] in lib.TALL:
        return rest[0], rest[1]

    return None


def h0(last: str, word: lib.Word, in_line: bool) -> tuple[str | None, str]:
    """
    What the procedure of hypothesis 0 writes before the body of the word, or None and the step where it stops.
    """
    start, first = lib.shape(word)
    if first in lib.BENCH:
        return "nic", ""

    if first == "a":
        if last in ("y", "l", "o"):
            return "d", ""
        if last in ("r", "s"):
            return "nic", ""
        return None, f"step 3: before a after -{last} is not said"

    if first in lib.TALL:
        if in_line and first == "k" and last in ("y", "d", "o"):
            if last == "o":
                return None, "step 4 against step 3: after -o nothing is written, so there is no o to put q before"
            return "qo", ""
        return ("nic" if last == "o" else "o"), ""

    return None, f"step 2: a body that begins with {first} is not said"


def run_h0(lines: list[tuple[tuple[str, str], list[lib.Word]]], in_line: bool, shown: tuple[str, ...], by_locus: bool = False) -> None:
    found, stops = Counter(), Counter()
    for (page, locus), line in lines:
        steps = []
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                stops["step 1: a single sign beside the word"] += 1
                continue

            start, first = lib.shape(word)
            said, stop = h0(before[-1], word, in_line)
            kind = "tall" if first in lib.TALL else "bench" if first in lib.BENCH else "a" if first == "a" else "other"
            if said is None:
                stops[stop.split(":")[0] + ": " + ("a body the steps do not name" if "body" in stop else stop.split(": ")[1] if "after -" in stop and "before a" in stop else stop.split(": ")[1])] += 1
                steps.append(f"{''.join(word)}[?]")
                continue

            found[kind, "said"] += 1
            found[kind, "fits"] += said == start
            found["all", "said"] += 1
            found["all", "fits"] += said == start
            steps.append(f"{''.join(word)}[{said}{'=' if said == start else '≠' + start}]")
        key = locus if by_locus else page
        if key in shown and len(steps) > 2:
            print(f"   {page}.{locus}: {''.join(line[0])} " + " ".join(steps[:14]))
        if in_line and line and len(line[0]) > 1:
            form = tall_form(line[0])
            if form and form[1] == "k":
                found["line start k", "said"] += 1
                found["line start k", "fits"] += form[0] == "qo"
    said_all = found["all", "said"]
    print(f"   the procedure says something for {said_all} words and what it says is written at {found['all', 'fits']} ({found['all', 'fits'] / said_all:.0%}): bench {found['bench', 'fits']} of {found['bench', 'said']}, a {found['a', 'fits']} of {found['a', 'said']}, tall {found['tall', 'fits']} of {found['tall', 'said']}" + (f"; first word of a line with k: qo {found['line start k', 'fits']} of {found['line start k', 'said']}" if in_line else ""))
    print("   where it does not say: " + "; ".join(f"{stop} {times}" for stop, times in stops.most_common(8)))


def step_h1(line: list[lib.Word], in_line: bool = True) -> str:
    out = ["".join(line[0])]
    for before, word in zip(line, line[1:]):
        form = tall_form(word)
        name = "".join(word)
        if form is None:
            out.append(f"{name}[no tall sign: not said]")
            continue

        last = before[-1]
        if last in HOOKED:
            out.append(f"{name}[hooked -{last}: o {'=' if form[0] == 'o' else '≠' + form[0]}]")
        elif last in ROUND:
            wanted = ("qo",) if in_line else ("nic", "l", "d", "r")
            out.append(f"{name}[round -{last}: {'qo' if in_line else 'bare/l/d/r'} {'=' if form[0] in wanted else '≠' + form[0]}]")
        else:
            out.append(f"{name}[-{last}: not said]")
    return " ".join(out[:13])


if __name__ == "__main__":
    main()
