"""
Check 1 of the reading 'veta': its table of dress and its steps applied mechanically.

Table as the proposal words it: D1 the first word of a paragraph gets p before it; D2 e after t is doubled;
D3 d is set before the last y; D4 f is written p. Steps: take the words of ring 3 from the start bar, D1 on
the first word if the line opens a paragraph, D2 D3 D4 on every word.

The wording leaves two things open, so the table is run in two forms that give the same on the built-on part:
'as worded' (every e straight after t gets a second e; d before the last y of the word wherever it stands)
and 'narrowest' (only a single e after t is doubled; only final ey becomes edy).

Measure for a pair (ring word, word of the page): glyph edit distance of the ring word to the page word
(what the page changed, the table not used) and of the table's output to the page word (what is left wrong
after the table). The table helps where the second is smaller. Printed too: the changes themselves.

Parts: A built on (ring 3 words 1 to 3, f66r.50 words 1 to 3); B the rest of f66r.50; C f86v5.7; D f95v1.8;
E (mine) f66r.63, the other line that copies ring 3, with the pairing of the task; F, G, H (mine) three more
stretches of the wheel that the leaf or the book may hold a second time (F and G are candidates seen by eye,
not shown to be copies; H is the only other run of three ring words with a place in the book, control.py).
Then: every word class of the wheel that the leaf f66r writes anywhere, the form the table gives against the
forms the leaf writes; and the table as a habit: what the leaf, and each hand of the book, writes where the
table says d, ee, p.

Nothing is merged except where a class is named: strict() = q before o, number of e, edy as ey, k as t,
p as f (the free forms the proposal names).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> > apply_table_run.txt
"""

from __future__ import annotations

import re
import sys
from collections import Counter

from common import RING1
from common import RING3
from common import RING4
from common import TABLES
from common import book
from common import edits
from common import glyphs
from common import strict
from common import dressed
from common import distance
from common import words_of

PARTS = (
    ("A built on: ring 3 words 1 to 3 > f66r.50 words 1 to 3", True, [("daiin", "pdaiin"), ("otey", "oteedy"), ("ofchey", "opchedy")]),
    ("B unseen, same line: ring 3 words 4 and 5 > f66r.50 words 7 and 9", False, [("shes", "ypches"), ("okeeod", "okedals")]),
    ("C unseen: ring 3 words 1 to 3 > f86v5.7 words 1 to 3 (opens a paragraph, hand 2)", True, [("daiin", "pdaiin"), ("otey", "qoteedy"), ("ofchey", "opchey")]),
    ("D unseen: ring 3 words 1 to 3 > f95v1.8 words 6 to 8 (inside a line, hand 3)", False, [("daiin", "dar"), ("otey", "okedy"), ("ofchey", "okchedy")]),
    ("E mine: end of ring 3 over the bar > f66r.63 (opens a paragraph; pairing of the task)", True, [("daiin", "sholfordaiin"), ("otal", "otalor"), ("daro", "dar"), ("daiin", "odair")]),
    ("F mine, candidates only: ring 4 sheky oteeody > f66r.54 words 5 and 6 (the pair stands side by side nowhere else)", False, [("sheky", "sheky"), ("oteeody", "qokeeody")]),
    ("G mine, candidates only: ring 1 daiir otey dshdy > f66r.58 words 7 to 9", False, [("daiir", "dar"), ("otey", "okeey"), ("dshdy", "shdy")]),
    ("H mine: ring 1 qokar okal okal > f107v.14 (the only other run of three ring words with a place in the book)", False, [("qokar", "qokar"), ("okal", "qokal"), ("okal", "qokal")]),
)


def main() -> None:
    lines = book()
    leaf = [line for line in lines.values() if line.page == "f66r"]
    for name, rules in TABLES.items():
        print(f"==== table '{name}'")
        totals = {}
        for title, opens, pairs in PARTS:
            totals[title] = part(title, opens, pairs, rules)
        print("   sums (changes the page made / left wrong after the table / changes the table made that the page did not):")
        for title, (before, after, wrong) in totals.items():
            print(f"      {title[:1]}: {before} / {after} / {wrong}")
        print()
    whole_line(lines)
    classes_on_the_leaf(leaf)
    habit(lines)


def part(title: str, opens: bool, pairs: list[tuple[str, str]], rules: tuple) -> tuple[int, int, int]:
    print(f"-- {title}")
    out = dressed([source for source, _ in pairs], opens, rules)
    before = after = wrong = 0
    for (source, page), table in zip(pairs, out):
        needed = Counter(edits(glyphs(source), glyphs(page)))
        made = Counter(edits(glyphs(source), glyphs(table)))
        hit = needed & made
        before += distance(glyphs(source), glyphs(page))
        after += distance(glyphs(table), glyphs(page))
        wrong += sum((made - hit).values())
        print(
            f"   {source:8s} table {table:10s} page {page:13s} page changed: {' '.join(needed.elements()) or '-':22s}"
            f" table changed: {' '.join(made.elements()) or '-':14s} left wrong {distance(glyphs(table), glyphs(page))}"
        )
    print(f"   changes the page made {before}; left wrong after the table {after}; changes of the table the page does not have {wrong}")
    return before, after, wrong


def whole_line(lines: dict) -> None:
    print("==== the steps on whole lines: ring 3 from the start bar, as many words as the line has")
    ring = words_of(RING3)
    for key, opens in (("f66r.50", True), ("f86v5.7", True)):
        page = lines[key].words
        for name, rules in TABLES.items():
            out = dressed(ring[: len(page)], opens, rules)
            same = sum(a == b for a, b in zip(out, page))
            print(f"   {key} table '{name}': {' '.join(out)}")
            print(f"   {key} page: {' '.join(page)}   words the same in place: {same} of {len(page)}")
    print()


def classes_on_the_leaf(leaf: list) -> None:
    print("==== word classes of the wheel on the leaf f66r (class = strict(): q before o, number of e, edy as ey, k as t, p as f)")
    written = Counter(word for line in leaf for word in line.words)
    by_class = {}
    for word, count in written.items():
        by_class.setdefault(strict(word), Counter())[word] += count
    wheel = sorted(set(words_of(RING1) + words_of(RING3) + words_of(RING4) + ["dairal"]))
    wheel_by_class = {}
    for word in wheel:
        wheel_by_class.setdefault(strict(word), []).append(word)
    print(f"   leaf: {sum(written.values())} words in {len(leaf)} loci; wheel: {len(wheel)} different words in {len(wheel_by_class)} classes")
    for name, rules in TABLES.items():
        as_ring = as_table = total = changed_total = changed_table = changed_ring = 0
        print(f"   table '{name}': forms of the wheel, what the table makes of them, and every form of the class the leaf writes")
        for sources in wheel_by_class.values():
            forms = by_class.get(strict(sources[0]))
            if not forms:
                continue
            outputs = sorted({dressed([word], False, rules)[0] for word in sources})
            size = sum(forms.values())
            ring_count = sum(forms[word] for word in sources)
            table_count = sum(forms[word] for word in outputs)
            total += size
            as_ring += ring_count
            as_table += table_count
            if outputs != sorted(sources):
                changed_total += size
                changed_ring += ring_count
                changed_table += table_count
            print(f"      wheel {'/'.join(sources):18s} table {'/'.join(outputs):22s} leaf: " + ", ".join(f"{form} {count}" for form, count in forms.most_common()))
        print(
            f"      leaf words in a class of a wheel word {total}: written as the wheel writes {as_ring}, as the table says {as_table};"
            f" in the classes where the table changes a word {changed_total}: as the wheel {changed_ring}, as the table {changed_table}"
        )
    print()


def habit(lines: dict) -> None:
    print("==== the table as a habit of the writer (paragraph text and the leaf; every word counted)")
    groups = {"leaf f66r (hand 5)": [line for line in lines.values() if line.page == "f66r" and line.kind == "P"]}
    for hand in "1235":
        groups[f"hand {hand}"] = [line for line in lines.values() if line.hand == hand and line.kind == "P" and line.page != "f66r"]
    groups["wheel f57v, rings 1 3 4"] = None
    print("   D3: words ending e..y without d / with d;  D2: t+e+not e / t+ee;  D4: words with f / with p (first word of a paragraph left out);")
    print("   D1: first words of paragraphs that begin with p / t / k / f / other")
    for name, group in groups.items():
        if group is None:
            words = words_of(RING1) + words_of(RING3) + words_of(RING4)
            first = []
        else:
            words = [word for line in group for at, word in enumerate(line.words) if not (line.opens and at == 0)]
            first = [line.words[0] for line in group if line.opens]
        ey = sum(bool(re.search(r"e+y$", w)) for w in words)
        edy = sum(bool(re.search(r"e+dy$", w)) for w in words)
        te = sum(len(re.findall(r"te(?!e)", w)) for w in words)
        tee = sum(len(re.findall(r"tee", w)) for w in words)
        f = sum("f" in w for w in words)
        p = sum("p" in w for w in words)
        opening = Counter(w[0] if w[0] in "ptkf" else "other" for w in first)
        share = lambda a, b: f"{100 * a / (a + b):.0f} %" if a + b else "-"
        print(
            f"   {name:24s} {len(words):6d} words  ey {ey:4d} edy {edy:4d} (d in {share(edy, ey)})   te {te:4d} tee {tee:4d} (ee in {share(tee, te)})"
            f"   f {f:4d} p {p:4d} (p in {share(p, f)})   openings {dict(opening.most_common())}"
        )
    print()
    leaf = [line for line in lines.values() if line.page == "f66r" and line.kind == "P"]
    print("   the leaf itself, words where the table would have changed something had the writer followed it:")
    for label, pattern in (("final ey kept (D3 says edy)", r"e+y$"), ("single e after t kept (D2 says ee)", r"te(?!e)"), ("f kept (D4 says p)", r"f")):
        found = [f"{word} ({line.key})" for line in leaf for at, word in enumerate(line.words) if re.search(pattern, word)]
        print(f"   {label}: {len(found)}: " + ", ".join(found))
    print("   first words of the five paragraphs of the leaf: " + ", ".join(f"{line.words[0]} ({line.key})" for line in leaf if line.opens))


if __name__ == "__main__":
    sys.exit(main())
