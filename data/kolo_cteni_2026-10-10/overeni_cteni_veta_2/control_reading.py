"""
Check 3 of the reading 'veta': a reading of the same kind, built by the same procedure, on texts that cannot
mean it.

The procedure of the proposal, made explicit so that it can be run on any text:
  forms   every word is brought to its form by the reader's W1 to W5 (form() of apply_tables.py, unchanged)
  names   a form gets a role name from where it stands in the book (all loci but f57v):
            FIRSTLINE  share of its places in first lines of paragraphs at least twice the book's
            START      first in its line at least twice as often as any word
            END        last in its line at least 1.5 times as often
            EDGE       first at least 1.25 times as often and last no less often than any word
            IN         first at most 0.7 times as often
          (thresholds set so that the namer gives the proposal's own words the proposal's own names)
  steps   read clockwise from the start; the words before the first group of single signs are the opening and
          the last of them is the list word; every group of single signs is a KEY, the word after it a VALUE
  table   the words of the first quarter (ten items) that get a name, and of the rest the six named words
          that are commonest in the book (the proposal added six: aiin, saiin, sar, dal, daram, dairal)
Controls:
  1  rings 3 and 1 with their words in shuffled order and their groups of marks dealt anew among the gaps
     (seed 1 shown in full; 500 deals for the shape of the list)
  2  two paragraphs of ordinary pages, drawn with seed 20261010 in recompute.py before this was written:
     f24r.1 to 20 (hand 1) and f83r.9 to 17 (hand 2); single signs written as words are their 'marks'
Measured for the proposal's table and for every control table: share of the book labelled; how often the
name of a role holds for a place of that role; the lines of the book with most labelled words; whether a
paragraph of the book opens with the first three words. Also: whether the words right after a group of marks
are another kind of word than the rest (wheel-only words), against deals; where dairal stands.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import csv
import sys
import json
import random
import functools
from pathlib import Path
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

HERE = Path(__file__).resolve().parent
PACK = HERE.parent / "pack.json"
PROPOSAL = {"daiin": "EDGE", "otey": "IN1", "ofchey": "IN2", "shes": "ITEM", "aiin": "N", "saiin": "sN", "sar": "sN", "dal": "END", "daram": "END", "dairal": "LINK"}
NAMED_LINES = ["f66r.50", "f66r.63", "f66r.58", "f86v5.7", "f86v5.8", "f103v.39", "f76r.13", "f33v.8"]
HOLDS = {
    "FIRSTLINE": lambda at, size, opens: opens,
    "START": lambda at, size, opens: at == 0,
    "END": lambda at, size, opens: at == size - 1,
    "EDGE": lambda at, size, opens: at == 0 or at == size - 1,
    "IN": lambda at, size, opens: at != 0,
}
SAME = {"EDGE": "EDGE", "IN1": "IN", "IN2": "FIRSTLINE", "N": "IN", "sN": "START", "END": "END", "ITEM": "IN", "LINK": "START"}
DEALS = 5000
SEEDS = 200
SIZE = 9


def main() -> None:
    pack = json.loads(PACK.read_text())
    lines, meta = read()
    book = {locus: words for locus, words in lines.items() if not locus.startswith("f57v.")}
    stats = profile(book, meta)
    total = sum(len(words) for words in book.values())
    base_first = len(book) / total
    paragraph = [(locus, words) for locus, words in book.items() if meta[locus]["kind"] == "P"]
    base_line = sum(len(words) for locus, words in paragraph if meta[locus]["opens"]) / sum(len(words) for _, words in paragraph)

    def name_of(shape: str) -> str | None:
        got = stats.get(shape)
        if got is None or got["n"] < 5:
            return None
        first = got["first"] / got["n"]
        last = got["last"] / got["n"]
        if got["text"] >= 5 and got["firstline"] / got["text"] >= 2 * base_line:
            return "FIRSTLINE"
        if first >= 2 * base_first:
            return "START"
        if last >= 1.5 * base_first:
            return "END"
        if first >= 1.25 * base_first and last >= base_first:
            return "EDGE"
        if first <= 0.7 * base_first:
            return "IN"
        return None

    print("== A. the namer on the proposal's own words")
    for word, role in PROPOSAL.items():
        got = stats[form(word)]
        print(f"   {word:7s} form {form(word):7s} places {got['n']:5d}  first {100 * got['first'] / got['n']:5.1f} %  last {100 * got['last'] / got['n']:5.1f} %  first lines {100 * got['firstline'] / max(got['text'], 1):5.1f} %   proposal {role:5s} namer {name_of(form(word))}   {'same' if SAME[role] == name_of(form(word)) else 'other'}")
    common = [shape for shape, got in stats.items() if got["n"] >= 50]
    named = Counter(name_of(shape) for shape in common)
    print(f"   forms of the book with 50 places or more: {len(common)}; they get the names {dict(named)}; share with a name {100 * sum(n for k, n in named.items() if k) / len(common):.0f} %")
    for floor in (20, 100, 200):
        some = [shape for shape, got in stats.items() if got["n"] >= floor]
        print(f"      with {floor} places or more: {len(some)} forms, {100 * sum(name_of(s) is not None for s in some) / len(some):.0f} % get a name")

    print()
    print("== B. the proposal's table, measured")
    proposal_table = {form(word): SAME[role] for word, role in PROPOSAL.items()}
    measure("proposal (its own names, read as the namer's kinds)", proposal_table, book, meta, lines)

    print()
    print("== C. control 1: rings 3 and 1, words in shuffled order, groups of marks dealt anew (seed 1)")
    rings = {name: [item["text"] if item["kind"] == "word" else f"[{item['text']}]" for item in pack[key]] for name, key in (("ring 3", "ring3"), ("ring 1", "ring1"))}
    rng = random.Random(1)
    dealt = {name: deal(items, rng) for name, items in rings.items()}
    stretch = dealt["ring 3"] + dealt["ring 1"]
    table = build(stretch, name_of, stats)
    reading("ring 3, dealt", dealt["ring 3"], table)
    reading("ring 1, dealt", dealt["ring 1"], table, quarter=False)
    print(f"   table: {', '.join(f'{shape} = {role}' for shape, role in table.items())}")
    measure("control 1", table, book, meta, lines)
    opening(dealt["ring 3"], book, meta)

    got = []
    for seed in range(2, 2 + SEEDS):
        rng = random.Random(seed)
        other = {name: deal(items, rng) for name, items in rings.items()}
        other_table = build(other["ring 3"] + other["ring 1"], name_of, stats)
        head = entries_of(other["ring 3"])[0]
        got.append(score(other_table, book, meta, lines) + (len(head),))
    for at, label in ((0, "share of the book labelled"), (1, "name holds, all roles but IN"), (2, "share of the proposal's eight lines labelled")):
        values = sorted(g[at] for g in got)
        print(f"   {SEEDS} more deals, {label}: least {100 * values[0]:.1f} %, median {100 * values[len(values) // 2]:.1f} %, most {100 * values[-1]:.1f} %")
    print(f"   {SEEDS} more deals: ring 3 has three words or more before its first group in {sum(g[3] >= 3 for g in got)}, four or more in {sum(g[3] >= 4 for g in got)}")
    mine = score(proposal_table, book, meta, lines)
    print(f"   the proposal's table by the same count: {100 * mine[0]:.1f} %, {100 * mine[1]:.1f} %, {100 * mine[2]:.1f} %")

    print()
    print("== D. control 2: two paragraphs of ordinary pages (drawn with seed 20261010 before this script)")
    for name, loci in (("f24r.1 to f24r.20, hand 1", [f"f24r.{n}" for n in range(1, 21)]), ("f83r.9 to f83r.17, hand 2", [f"f83r.{n}" for n in range(9, 18)])):
        stretch = [f"[{word}]" if len(GLYPHS.findall(word)) == 1 else word for locus in loci for word in lines[locus]]
        table = build(stretch, name_of, stats)
        print(f"   -- {name}")
        reading(name, stretch, table)
        print(f"   table: {', '.join(f'{shape} = {role}' for shape, role in table.items())}")
        rest = {locus: words for locus, words in book.items() if locus.split('.')[0] != loci[0].split('.')[0]}
        measure(f"control 2, {loci[0].split('.')[0]}", table, rest, meta, lines)
        opening(stretch, rest, meta)
        keys = defaultdict(list)
        for marks, words in entries_of(stretch)[1]:
            keys[" ".join(m.strip("[]") for m in marks)].append(words[0] if words else "-")
        print("   keys that stand more than once and the word after each: " + "; ".join(f"[{key}]: {', '.join(values)}" for key, values in keys.items() if len(values) > 1))

    print()
    print("== D2. the reader's test of the list word (word after it is short, against words after any word), on the list words")
    rng = random.Random(9)
    for word in ("shes", "or", "qokchdy"):
        print(f"   {item_test(word, book, rng)}")

    print()
    print("== E. shape of the list: the real rings against deals of their groups of marks among the gaps")
    written = book_words(book)
    wheel_only = {word for ring in rings.values() for word in ring if not word.startswith("[") and word not in written}
    for name, items in rings.items():
        real = shape(items, wheel_only)
        rng = random.Random(5)
        got = defaultdict(int)
        for _ in range(DEALS):
            other = shape(deal(items, rng, shuffle=False), wheel_only)
            for key, value in real.items():
                got[key] += other[key] >= value
        print(f"   {name}: " + "; ".join(f"{key} {value} (deals with as much: {100 * got[key] / DEALS:.1f} %)" for key, value in real.items()))
    words3 = [w for w in rings["ring 3"] if not w.startswith("[")]
    print(f"   wheel-only words: {sorted(wheel_only)}")

    print()
    print("== F. where dairal stands (role LINK: 'between saiin and daiin')")
    for locus, words in book.items():
        for at, word in enumerate(words):
            if word == "dairal":
                before = words[at - 1] if at else "(line start)"
                after = words[at + 1] if at + 1 < len(words) else "(line end)"
                print(f"   {locus}: {before} [dairal] {after}; form before {form(before) if at else '-'}, form after {form(after) if at + 1 < len(words) else '-'}; before is sN: {at > 0 and form(before) == 'sN'}; after is dN: {at + 1 < len(words) and form(after) == 'dN'}")
    after_first = Counter()
    count = 0
    for locus, words in book.items():
        if len(words) > 1:
            count += 1
            after_first[form(words[1])] += 1
    print(f"   second word of a line has the form dN in {after_first['dN']} of {count} lines = {100 * after_first['dN'] / count:.1f} %")


def reading(name: str, items: list[str], table: dict[str, str], quarter: bool = True) -> None:
    head, entries = entries_of(items)
    print(f"   {name}: {' '.join(items)}")
    print(f"   {' ' * len(name)}  {' '.join(item if item.startswith('[') else table.get(form(item), '·') for item in items)}")
    if quarter:
        opening_words = head[:-1] if len(head) > 1 else head
        list_word = head[-1] if len(head) > 1 else "-"
        first_two = "; ".join(f"KEY[{' '.join(m.strip('[]') for m in marks)}] VALUE({words[0] if words else '-'})" for marks, words in entries[:2])
        print(f"   reads: OPENING({' '.join(opening_words) or '-'}) ITEM({list_word}) {first_two}")
    print(f"   entries: {' | '.join((f'[' + ' '.join(m.strip('[]') for m in marks) + '] ' + ' '.join(words)).strip() for marks, words in entries)}")
    print(f"   words in an entry: {[len(words) for _, words in entries]}")


def build(stretch: list[str], name_of, stats: dict) -> dict[str, str]:
    table = {}
    for item in stretch[:10]:
        if not item.startswith("[") and name_of(form(item)) and len(table) < SIZE:
            table[form(item)] = name_of(form(item))
    rest = [form(item) for item in stretch[10:] if not item.startswith("[") and name_of(form(item)) and form(item) not in table]
    for shape in sorted(set(rest), key=lambda s: -stats[s]["n"])[:SIZE - len(table)]:
        table[shape] = name_of(shape)
    return table


def score(table: dict[str, str], book: dict[str, list[str]], meta: dict, lines: dict) -> tuple[float, float, float]:
    total = 0
    labelled = 0
    strict = 0
    holds = 0
    for locus, words in book.items():
        total += len(words)
        first_line = meta[locus]["opens"] and meta[locus]["kind"] == "P"
        for at, word in enumerate(words):
            role = table.get(form(word))
            if role is None:
                continue
            labelled += 1
            if role != "IN":
                strict += 1
                holds += HOLDS[role](at, len(words), first_line)
    named = sum(form(w) in table for locus in NAMED_LINES for w in lines[locus]) / sum(len(lines[locus]) for locus in NAMED_LINES)
    return labelled / total, holds / strict if strict else 0.0, named


def item_test(word: str, book: dict[str, list[str]], rng: random.Random) -> str:
    after = []
    every = []
    for words in book.values():
        for at in range(len(words) - 1):
            size = len(GLYPHS.findall(words[at + 1]))
            every.append(size)
            if words[at] == word:
                after.append(size)
    if not after:
        return f"{word}: no place with a word after it"
    mean = sum(after) / len(after)
    draws = [sum(rng.choice(every) for _ in after) / len(after) for _ in range(2000)]
    return f"{word}: {len(after)} places, word after it {mean:.2f} signs (any word {sum(every) / len(every):.2f}); draws as short {100 * sum(d <= mean for d in draws) / len(draws):.2f} %; a single sign after it {sum(s == 1 for s in after)} times"


def measure(name: str, table: dict[str, str], book: dict[str, list[str]], meta: dict, lines: dict) -> None:
    total = sum(len(words) for words in book.values())
    count = Counter()
    holds = Counter()
    best = []
    for locus, words in book.items():
        got = 0
        for at, word in enumerate(words):
            role = table.get(form(word))
            if role is None:
                continue
            got += 1
            count[role] += 1
            holds[role] += HOLDS[role](at, len(words), meta[locus]["opens"] and meta[locus]["kind"] == "P")
        if len(words) >= 9 and meta[locus]["kind"] == "P":
            best.append((got / len(words), got, locus))
    best.sort(reverse=True)
    labelled = sum(count.values())
    strict = sum(n for role, n in count.items() if role != "IN")
    strict_holds = sum(n for role, n in holds.items() if role != "IN")
    print(f"   {name}: {len(table)} forms; labels {labelled} of {total} words = {100 * labelled / total:.1f} %")
    print("      name holds: " + ", ".join(f"{role} {holds[role]} of {n} = {100 * holds[role] / n:.0f} %" for role, n in count.most_common()) + (f"; all but IN: {100 * strict_holds / strict:.0f} %" if strict else ""))
    print("      the five lines of text with the largest share of labelled words: " + "; ".join(f"{locus} {got} of {len(lines[locus])}" for _, got, locus in best[:5]))
    for _, _, locus in best[:2]:
        print(f"         {locus}: {' '.join(lines[locus])}")
        print(f"         {' ' * len(locus)}  {' '.join(table.get(form(w), '·') for w in lines[locus])}")
    named = [sum(form(w) in table for w in lines[locus]) for locus in NAMED_LINES]
    print(f"      on the proposal's eight named lines: labelled {named} of {[len(lines[l]) for l in NAMED_LINES]} = {100 * sum(named) / sum(len(lines[l]) for l in NAMED_LINES):.0f} %")


def opening(stretch: list[str], book: dict[str, list[str]], meta: dict) -> None:
    words = [item for item in stretch if not item.startswith("[")][:3]
    target = tuple(form(w) for w in words)
    anywhere = []
    heads = []
    starts = []
    for locus, line in book.items():
        shapes = [form(w) for w in line]
        for at in range(len(shapes) - 2):
            if tuple(shapes[at:at + 3]) == target:
                anywhere.append(locus)
                if at == 0:
                    starts.append(locus)
                    if meta[locus]["opens"]:
                        heads.append(locus)
    print(f"   the first three words {' '.join(words)} (forms {' '.join(target)}): open a paragraph at {heads or 'no place'}, open a line at {starts or 'no place'}, stand side by side at {anywhere or 'no place'}")


def shape(items: list[str], wheel_only: set[str]) -> dict[str, int]:
    head, entries = entries_of(items)
    sizes = [len(words) for _, words in entries]
    runs = [len(head)] + sizes
    values = [words[0] for _, words in entries if words]
    return {
        "words before the first group": len(head),
        "three words or more before the first group": int(len(head) >= 3),
        "entries of exactly one word": sum(size == 1 for size in sizes),
        "longest run of words": max(runs),
        "runs of four words or more": sum(run >= 4 for run in runs),
        "wheel-only words right after a group": sum(word in wheel_only for word in values),
    }


def deal(items: list[str], rng: random.Random, shuffle: bool = True) -> list[str]:
    words = [item for item in items if not item.startswith("[")]
    groups = [marks for marks, _ in entries_of(items)[1]]
    if shuffle:
        rng.shuffle(words)
        rng.shuffle(groups)
    gaps = sorted(rng.sample(range(len(words) + 1), len(groups)))
    order = groups[:]
    rng.shuffle(order)
    out = []
    for at in range(len(words) + 1):
        if at in gaps:
            out.extend(order[gaps.index(at)])
        if at < len(words):
            out.append(words[at])
    return out


def entries_of(items: list[str]) -> tuple[list[str], list[tuple[list[str], list[str]]]]:
    head = []
    entries = []
    for at, item in enumerate(items):
        if item.startswith("["):
            if at > 0 and items[at - 1].startswith("["):
                entries[-1][0].append(item)
            else:
                entries.append(([item], []))
        elif entries:
            entries[-1][1].append(item)
        else:
            head.append(item)
    return head, entries


def book_words(book: dict[str, list[str]]) -> set[str]:
    return {word for words in book.values() for word in words}


def profile(book: dict[str, list[str]], meta: dict) -> dict[str, dict[str, int]]:
    stats = defaultdict(lambda: {"n": 0, "first": 0, "last": 0, "text": 0, "firstline": 0})
    for locus, words in book.items():
        text = meta[locus]["kind"] == "P"
        for at, word in enumerate(words):
            got = stats[form(word)]
            got["n"] += 1
            got["first"] += at == 0
            got["last"] += at == len(words) - 1
            got["text"] += text
            got["firstline"] += text and meta[locus]["opens"]
    return dict(stats)


def read() -> tuple[dict[str, list[str]], dict[str, dict]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    meta = {}
    for row in rows:
        locus = f"{row['page']}.{row['locus']}"
        lines[locus].append(row["written"])
        meta[locus] = {"kind": row["kind"], "opens": row["opens"] == "1", "hand": row["hand"]}
    return dict(lines), meta


@functools.cache
def form(word: str) -> str:
    word = re.sub(r"^[ptkf](?=d)", "", word)
    word = re.sub(r"^qo", "o", word)
    word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"edy$", "ey", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph")
    return word.replace("t", "k").replace("f", "p")


if __name__ == "__main__":
    sys.exit(main())
