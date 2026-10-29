"""
Check 1 of the reading 'veta' (roles of the words of rings 3 and 1): its table and steps applied again, by
my own code, to the part it was built on, to the unseen parts it names and to parts I chose.

Question: does the same come out as claimed, and is what comes out elsewhere of the same quality?
Two implementations of the writing rules W1 to W5: 'stated' follows the text of the proposal (W1 only on the
first word of a paragraph, k = t, p = f, runs of e, final edy, aiin / ain / air / aiir / ar as N); 'coded'
is the reader's function form() (W1 on any word, also cth = ckh, cfh = cph, aiiin). Nothing else is merged.
Compared: every claimed string of the proposal, token by token.
Counted: how many labels on the 'unseen' ring parts come from table entries that were made from those very
words; whether the nine known ring > leaf pairs come to one form; where the roles stand in their lines against
what their names say (whole book without f57v); the same table on ring 4, the centre, the rest of f66r and on
two paragraphs drawn with a fixed seed.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import csv
import sys
import json
import random
from pathlib import Path
from collections import Counter
from collections import defaultdict

HERE = Path(__file__).resolve().parent
PACK = HERE.parent / "pack.json"
ROLES = {"daiin": "EDGE", "otey": "IN1", "ofchey": "IN2", "shes": "ITEM", "aiin": "N", "saiin": "sN", "sar": "sN", "dal": "END", "daram": "END", "dairal": "LINK"}
BUILT_ON = ["daiin", "otey", "ofchey", "shes"]
CLAIMED = {
    "ring 3": "EDGE IN1 IN2 ITEM [o] [d] · [l] [o] · · [yf] · [s] [y] · [k] · [x] · [vo] · [sh] · END [172] EDGE N · · [v]",
    "ring 1": "[v] · · [vs] [ar] · [o] [d] · [l] [m] · IN1 · [f] [o] · [sh] · sN · · [s] [y] EDGE IN1 · · · · [a] [r] · END · [v] [r] IN1 END · · · [d] [o] [l] · · [o] [k] · sN",
    "f66r.50": "EDGE IN1 IN2 · · · · · ·",
    "f66r.63": "· · · · · · EDGE · ·",
    "f66r.58": "· · · · · · EDGE IN1 · ·",
    "f86v5.7": "EDGE IN1 IN2 · · · IN2 · ·",
    "f86v5.8": "· · · · · · N · N · ·",
    "f103v.39": "· · IN1 · · · ITEM N · ·",
    "f76r.13": "IN1 · · · · · IN1 IN1 END · · · sN",
    "f33v.8": "EDGE N · · · · IN1 · EDGE · · EDGE N ·",
}
CLAIMED_ENTRIES = {
    "ring 3": "(dkedar) | [yf] aros | [s y] chedaiin | [k] eeety | [x] deeodal | [vo] tchor | [sh] kedar dal | [172] daiin aiin otal daro | [v]",
    "ring 1": "[v] saly soeos | [vs ar] okees | [o d] soefchees | [l m] sos okey defo | [f o] rkedam | [sh] ofol sar ddal yty | [s y] daiir otey dshdy dkals oty pchchy | [a r] opaiin dal karody | [v r] okeey daram qokar okal okal | [d o l] shkeal dydas | [o k] sher saiin",
}
KNOWN_PAIRS = [("daiin", "pdaiin", True), ("otey", "oteedy", False), ("ofchey", "opchedy", False), ("shes", "ypches", False), ("okeeod", "okedals", False), ("daiin", "sholfordaiin", False), ("otal", "otalor", False), ("daro", "dar", False), ("daiin", "odair", False)]
POSITION_CLAIMS = {
    "EDGE": ("first or last in its line", lambda at, size: at == 0 or at == size - 1),
    "IN1": ("not first in its line", lambda at, size: at != 0),
    "sN": ("first in its line", lambda at, size: at == 0),
    "END": ("last in its line", lambda at, size: at == size - 1),
}


def main() -> None:
    pack = json.loads(PACK.read_text())
    lines, meta = read()
    rings = {name: [item["text"] if item["kind"] == "word" else f"[{item['text']}]" for item in pack[key]] for name, key in (("ring 3", "ring3"), ("ring 1", "ring1"), ("ring 4", "ring4"))}

    print("== 1. the table on the rings and on the named lines, 'coded' rules, against the claimed strings")
    table = {coded(word): role for word, role in ROLES.items()}
    print("   forms:", ", ".join(f"{form} = {role}" for form, role in table.items()))
    for name in ("ring 3", "ring 1"):
        got = [item if item.startswith("[") else table.get(coded(item), "·") for item in rings[name]]
        compare(name, got)
    for locus in list(CLAIMED)[2:]:
        got = [table.get(coded(word), "·") for word in lines[locus]]
        compare(locus, got, " ".join(lines[locus]))

    print()
    print("== 2. the same with the rules as the proposal states them (W1 only on the first word of a paragraph)")
    stated_table = {stated(word, False): role for word, role in ROLES.items()}
    differ = 0
    for locus, words in lines.items():
        for at, word in enumerate(words):
            first = at == 0 and meta[locus]["opens"]
            one = table.get(coded(word))
            other = stated_table.get(stated(word, first))
            if one != other:
                differ += 1
                if differ <= 12:
                    print(f"   {locus} {word}: coded {one}, stated {other}")
    print(f"   words of the book where the two implementations give another role: {differ}")

    print()
    print("== 3. the steps on the rings: opening, list word, entries (a group of single signs opens an entry)")
    for name in ("ring 3", "ring 1"):
        head, entries = entries_of(rings[name])
        shown = " | ".join(f"[{' '.join(m.strip('[]') for m in marks)}] {' '.join(words)}".strip() for marks, words in entries)
        print(f"   {name}: words before the first group: {' '.join(head) or '-'}")
        print(f"   {name}: {shown}")
        print(f"   {name}: words in an entry: {[len(words) for _, words in entries]}")
        claimed = CLAIMED_ENTRIES[name]
        if name == "ring 3":
            rest = " | ".join(f"[{' '.join(m.strip('[]') for m in marks)}] {' '.join(words)}".strip() for marks, words in entries[2:])
            print(f"   {name}: claimed for the rest: {claimed}")
            print(f"   {name}: mine for the rest:    {rest}")
            print(f"   {name}: by step 3 'dkedar' is the second word of the entry [l o] lkeeol dkedar; the proposal sets it apart in brackets")
        else:
            print(f"   {name}: same as claimed: {shown == claimed}")
    keys = defaultdict(list)
    for name in ("ring 3", "ring 1"):
        for marks, words in entries_of(rings[name])[1]:
            keys[" ".join(m.strip("[]") for m in marks)].append((name, " ".join(words) or "-"))
    print("   keys that stand more than once, and what follows them:")
    for key, places in keys.items():
        if len(places) > 1:
            print(f"      [{key}]: " + "; ".join(f"{ring}: {words}" for ring, words in places))
    sets = defaultdict(list)
    for key, places in keys.items():
        sets[" ".join(sorted(key.split()))].append(key)
    print("   keys with the same signs in another order: " + "; ".join(" / ".join(f"[{k}]" for k in ks) for ks in sets.values() if len(ks) > 1))

    print()
    print("== 4. how much of the 'unseen' ring parts is labelled by entries made from those very words")
    quarter = ["daiin", "otey", "ofchey", "shes", "[o]", "[d]", "okeeod", "[l]", "[o]", "lkeeol"]
    rest3 = rings["ring 3"][len(quarter):]
    for name, items in (("ring 3, rest", rest3), ("ring 1", rings["ring 1"])):
        words = [item for item in items if not item.startswith("[")]
        labelled = [(word, table[coded(word)]) for word in words if coded(word) in table]
        own = [(word, role) for word, role in labelled if word in ROLES and word not in BUILT_ON]
        blind = [(word, role) for word, role in labelled if not (word in ROLES and word not in BUILT_ON)]
        print(f"   {name}: {len(words)} words, labelled {len(labelled)}; by an entry made from this very word {len(own)} {own}; by an entry of the built-on quarter {len(blind)} {blind}")

    print()
    print("== 5. the nine known pairs ring 3 > leaf (lines f66r.50 and f66r.63): do W1 to W5 bring them to one form?")
    same = 0
    for ring_word, leaf_word, first in KNOWN_PAIRS:
        a = coded(ring_word)
        b = coded(leaf_word)
        same += a == b
        print(f"   {ring_word:8s} > {leaf_word:13s} {a:8s} {b:12s} {'same' if a == b else 'not the same'}")
    print(f"   same form: {same} of {len(KNOWN_PAIRS)}")

    print()
    print("== 6. where the roles stand, whole book without f57v, against what their names say")
    book = {locus: words for locus, words in lines.items() if not locus.startswith("f57v.")}
    total = sum(len(words) for words in book.values())
    count = Counter()
    first = Counter()
    last = Counter()
    firstline = Counter()
    holds = Counter()
    paragraph_words = 0
    paragraph_first = 0
    for locus, words in book.items():
        if meta[locus]["kind"] == "P":
            paragraph_words += len(words)
            paragraph_first += len(words) * meta[locus]["opens"]
        for at, word in enumerate(words):
            role = table.get(coded(word))
            if role is None:
                continue
            count[role] += 1
            first[role] += at == 0
            last[role] += at == len(words) - 1
            firstline[role] += meta[locus]["opens"] and meta[locus]["kind"] == "P"
            if role in POSITION_CLAIMS:
                holds[role] += POSITION_CLAIMS[role][1](at, len(words))
    lines_count = len(book)
    print(f"   words {total}, lines {lines_count}; any word is first in its line in {100 * lines_count / total:.1f} %, last in {100 * lines_count / total:.1f} %; share of paragraph words that stand in a first line {100 * paragraph_first / paragraph_words:.1f} %")
    print(f"   labelled {sum(count.values())} = {100 * sum(count.values()) / total:.1f} % of the words")
    for role, n in count.most_common():
        line = f"   {role:5s} {n:5d}  first {100 * first[role] / n:5.1f} %  last {100 * last[role] / n:5.1f} %  in a paragraph's first line {100 * firstline[role] / n:5.1f} %"
        if role in POSITION_CLAIMS:
            line += f"  | name says '{POSITION_CLAIMS[role][0]}': holds for {100 * holds[role] / n:.1f} % of its places"
        print(line)
    exact = Counter()
    exact_first = Counter()
    for locus, words in book.items():
        for at, word in enumerate(words):
            if word in ROLES:
                exact[word] += 1
                exact_first[word] += at == 0
    print("   the table words as written (not their forms): " + ", ".join(f"{w} {exact[w]} (first {exact_first[w]})" for w in ROLES))

    print()
    print("== 7. the claims of the role names inside the eight named lines")
    for locus in list(CLAIMED)[2:]:
        words = lines[locus]
        for at, word in enumerate(words):
            role = table.get(coded(word))
            if role in POSITION_CLAIMS:
                ok = POSITION_CLAIMS[role][1](at, len(words))
                print(f"   {locus:9s} {word:9s} {role:5s} place {at + 1} of {len(words)}: '{POSITION_CLAIMS[role][0]}' {'holds' if ok else 'does not hold'}")

    print()
    print("== 8. my own parts")
    print("   ring 4: " + " ".join(item if item.startswith("[") else table.get(coded(item), "·") for item in rings["ring 4"]))
    head, entries = entries_of(rings["ring 4"])
    print("   ring 4 by step 3: " + " | ".join(f"[{' '.join(m.strip('[]') for m in marks)}] {' '.join(words)}".strip() for marks, words in entries))
    print(f"   ring 4: signs in a key: {[len(marks) for marks, _ in entries]}, words in an entry: {[len(words) for _, words in entries]}")
    centre = ["otodaram", "oparairdly", "otardaly", "aralarar", "okeely", "ocfhor", "okear", "arkaldy", "olkeedal", "dairal"]
    print("   centre and dairal: " + " ".join(f"{word}={table.get(coded(word), '·')}" for word in centre))
    leaf = [locus for locus in lines if locus.startswith("f66r.") and meta[locus]["kind"] == "P"]
    got = 0
    size = 0
    for locus in leaf:
        roles = [table.get(coded(word), "·") for word in lines[locus]]
        got += sum(role != "·" for role in roles)
        size += len(roles)
        if locus in ("f66r.51", "f66r.62", "f66r.66", "f66r.68"):
            print(f"   {locus}: {' '.join(lines[locus])}")
            print(f"   {' ' * len(locus)}  {' '.join(roles)}")
    print(f"   leaf f66r, all {len(leaf)} lines of text: {got} of {size} words labelled = {100 * got / size:.1f} %")
    rng = random.Random(20261010)
    paragraphs = paragraphs_of(lines, meta)
    for hands, name in (("1", "hand 1"), ("23", "hand 2 or 3")):
        pool = [p for p in paragraphs if meta[p[0]]["hand"] in hands and len(p) >= 3 and not p[0].startswith(("f57v.", "f66r."))]
        chosen = rng.choice(pool)
        print(f"   paragraph drawn with seed 20261010 from {len(pool)} paragraphs of {name}: {chosen[0]} to {chosen[-1]}")
        got = 0
        size = 0
        for locus in chosen:
            roles = [table.get(coded(word), "·") for word in lines[locus]]
            got += sum(role != "·" for role in roles)
            size += len(roles)
            print(f"      {locus}: {' '.join(lines[locus])}")
            print(f"      {' ' * len(locus)}  {' '.join(roles)}")
            for at, word in enumerate(lines[locus]):
                role = table.get(coded(word))
                if role in POSITION_CLAIMS and not POSITION_CLAIMS[role][1](at, len(lines[locus])):
                    print(f"      {' ' * len(locus)}  {word} = {role}, place {at + 1} of {len(lines[locus])}: '{POSITION_CLAIMS[role][0]}' does not hold")
        print(f"      labelled {got} of {size} = {100 * got / size:.1f} %")
    share = []
    for paragraph in paragraphs:
        words = [word for locus in paragraph for word in lines[locus]]
        if len(words) >= 20 and not paragraph[0].startswith(("f57v.", "f66r.")):
            share.append(sum(coded(word) in table for word in words) / len(words))
    share.sort()
    print(f"   every paragraph of 20 words or more ({len(share)}): share of labelled words, median {100 * share[len(share) // 2]:.1f} %, tenth {100 * share[len(share) // 10]:.1f} %, ninetieth {100 * share[9 * len(share) // 10]:.1f} %")
    named = [sum(coded(w) in table for w in lines[locus]) / len(lines[locus]) for locus in list(CLAIMED)[2:]]
    every = sorted(sum(coded(w) in table for w in words) / len(words) for locus, words in book.items() if len(words) >= 9 and meta[locus]["kind"] == "P")
    print(f"   the eight named lines: labelled {', '.join(f'{100 * s:.0f} %' for s in named)}; mean {100 * sum(named) / len(named):.1f} %; lines of text of nine words or more: mean {100 * sum(every) / len(every):.1f} %, ninetieth {100 * every[9 * len(every) // 10]:.1f} %")


def compare(name: str, got: list[str], words: str = "") -> None:
    claimed = CLAIMED[name].split()
    verdict = "same as claimed" if got == claimed else "NOT as claimed"
    if words:
        print(f"   {name}: {words}")
    print(f"   {name}: {' '.join(got)}   <- {verdict}")
    if got != claimed:
        print(f"   {name} claimed: {' '.join(claimed)}")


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


def paragraphs_of(lines: dict[str, list[str]], meta: dict[str, dict]) -> list[list[str]]:
    paragraphs = []
    for locus in lines:
        if meta[locus]["kind"] != "P":
            continue
        if meta[locus]["opens"] or not paragraphs or paragraphs[-1][-1].split(".")[0] != locus.split(".")[0]:
            paragraphs.append([])
        paragraphs[-1].append(locus)
    return paragraphs


def read() -> tuple[dict[str, list[str]], dict[str, dict]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    meta = {}
    for row in rows:
        locus = f"{row['page']}.{row['locus']}"
        lines[locus].append(row["written"])
        meta[locus] = {"kind": row["kind"], "opens": row["opens"] == "1", "closes": row["closes"] == "1", "hand": row["hand"], "language": row["language"], "page": row["page"]}
    return dict(lines), meta


def coded(word: str) -> str:
    word = re.sub(r"^[ptkf](?=d)", "", word)
    word = re.sub(r"^qo", "o", word)
    word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"edy$", "ey", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph")
    return word.replace("t", "k").replace("f", "p")


def stated(word: str, first_of_paragraph: bool) -> str:
    if first_of_paragraph and re.match(r"^[ptkf]d", word):
        word = word[1:]
    if word.startswith("qo"):
        word = word[1:]
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"edy$", "ey", word)
    word = re.sub(r"aiin|aiir|ain|air|ar", "N", word)
    return re.sub(r"(?<!c)t(?!h)", "k", re.sub(r"(?<!c)f(?!h)", "p", word))


if __name__ == "__main__":
    sys.exit(main())
