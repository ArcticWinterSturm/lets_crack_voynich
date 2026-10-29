"""
Check 2 of the reading 'veta': its free choices counted again, and what each of them buys.

For every merging rule of the reader's form() taken out alone (the others stay): how many words of the book it
changes, how many labels of the book are lost, which labels of the rings and of the eight named lines are
lost, and whether f66r.50 and f86v5.7 still open alike. For every table entry: how many labels it gives on the
built-on quarter, on the rest of the rings, on the eight named lines and in the book. The list of choices at
the end is counted by hand from the proposal's text and from apply_tables.py; the numbers above say which of
them the claimed output needs.

Rules: G leading tall sign before d dropped; Q q before o dropped; N1 ain, N2 air, N3 aiir, N4 ar, N5 aiiin
written as the sign of aiin; E runs of e as one; EDY final edy as ey; KT t as k; PF f as p; CKH cth as ckh;
CPH cfh as cph.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import csv
import sys
from collections import Counter
from collections import defaultdict

RULES = ("G", "Q", "N1", "N2", "N3", "N4", "N5", "E", "EDY", "KT", "PF", "CKH", "CPH")
ROLES = {"daiin": "EDGE", "otey": "IN1", "ofchey": "IN2", "shes": "ITEM", "aiin": "N", "saiin": "sN", "sar": "sN", "dal": "END", "daram": "END", "dairal": "LINK"}
RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]".split()
RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin".split()
NAMED = ["f66r.50", "f66r.63", "f66r.58", "f86v5.7", "f86v5.8", "f103v.39", "f76r.13", "f33v.8"]
CHOICES = {
    "writing": [
        "W1 a leading tall sign before d is dropped (pdaiin = daiin)",
        "W1 which signs and before what: p t k f, only before d",
        "W2 q before o is dropped",
        "W3 a run of e is one e",
        "W3 final edy is ey",
        "W4 t is k",
        "W4 f is p",
        "in the code only: cth is ckh",
        "in the code only: cfh is cph",
        "W5 ain is the sign of aiin",
        "W5 air is the sign of aiin",
        "W5 aiir is the sign of aiin",
        "W5 ar is the sign of aiin",
        "in the code only: aiiin is the sign of aiin",
        "W5 holds inside longer words too (daram = d N am, dairal = d N al)",
        "sh and ch are kept apart (the project brings them together; shes would be ches)",
    ],
    "roles": [
        "daiin > EDGE", "otey > IN1", "ofchey > IN2", "the three side by side > OPENING", "shes > ITEM",
        "single signs between words > KEY", "the word right after a KEY > VALUE", "aiin > N", "saiin > sN", "sar > sN",
        "dal > END", "daram > END", "dairal > LINK",
    ],
    "steps": [
        "ring 3 is read first, from its start bar",
        "clockwise",
        "the four words before the first group are cut three and one (opening, list word)",
        "a group of single signs opens an entry (it does not close one, and is not a divider)",
        "at the last [v] of ring 3 the reading steps out to ring 1",
        "at saiin it goes through dairal back to daiin",
        "a word gets a role only when its whole form is the form of a table word",
    ],
    "readings of the wheel the proposal needs (the project's, not its own)": [
        "saiin at the end of ring 1 is one word (the transcription has s,aiin)",
        "[ar] in ring 1 is a mark, although W5 makes ar the same sign as aiin",
        "aiin in ring 3 is a word with a role, although W5 makes it one sign and single signs are KEYs",
    ],
}


def main() -> None:
    lines = read()
    book = {locus: words for locus, words in lines.items() if not locus.startswith("f57v.")}
    total = sum(len(words) for words in book.values())
    every = frozenset(RULES)
    full = labels(book, every)
    print(f"all rules: {sum(full.values())} of {total} words of the book labelled = {100 * sum(full.values()) / total:.1f} %")
    base_rings = ring_labels(every)
    base_named = {locus: [role(word, every) for word in lines[locus]] for locus in NAMED}
    print()
    print("== every rule taken out alone")
    for rule in RULES:
        chosen = every - {rule}
        changed = sum(form(word, frozenset((rule,))) != form(word, frozenset()) for words in book.values() for word in words)
        got = labels(book, chosen)
        lost_rings = [f"{name} {word} ({was})" for (name, word, was), now in zip(base_rings, ring_roles(chosen)) if was != now]
        lost_named = [f"{locus} {word} ({was})" for locus in NAMED for word, was, now in zip(lines[locus], base_named[locus], [role(w, chosen) for w in lines[locus]]) if was != now]
        alike = [form(w, chosen) for w in lines["f66r.50"][:3]] == [form(w, chosen) for w in lines["f86v5.7"][:3]]
        ring_alike = [form(w, chosen) for w in lines["f66r.50"][:3]] == [form(w, chosen) for w in RING3[:3]]
        print(f"   without {rule:4s}: the rule alone changes {changed:5d} words; labelled {sum(got.values()):5d} ({sum(got.values()) - sum(full.values()):+d}); lost on the rings: {', '.join(lost_rings) or '-'}; lost on the named lines: {', '.join(lost_named) or '-'}; f66r.50 and f86v5.7 open alike: {alike}; f66r.50 opens like ring 3: {ring_alike}")
    print()
    print("== every table entry: labels it gives")
    quarter = RING3[:10]
    rest = RING3[10:] + RING1
    for word, name in ROLES.items():
        shape = form(word, every)
        in_quarter = sum(form(item, every) == shape for item in quarter if not item.startswith("["))
        in_rest = sum(form(item, every) == shape for item in rest if not item.startswith("["))
        own = sum(item == word for item in rest)
        in_named = sum(form(w, every) == shape for locus in NAMED for w in lines[locus])
        in_book = sum(form(w, every) == shape for words in book.values() for w in words)
        print(f"   {word:7s} > {name:5s} form {shape:6s}: built-on quarter {in_quarter}, rest of the rings {in_rest} (of them this very word {own}), eight named lines {in_named}, book {in_book}")
    print()
    print("== the choices, counted")
    count = 0
    for group, items in CHOICES.items():
        print(f"   {group}: {len(items)}")
        for item in items:
            print(f"      {item}")
        if not group.startswith("readings"):
            count += len(items)
    print(f"   choices of the proposal itself: {count}; the proposal says 17")
    quarter_words = [item for item in quarter if not item.startswith("[")]
    rest_words = [item for item in rest if not item.startswith("[")]
    blind = [item for item in rest_words if form(item, every) in {form(w, every) for w in ("daiin", "otey", "ofchey", "shes")}]
    print(f"   against them: signs read as letters 0; words of the built-on quarter with a role from the table {sum(role(w, every) is not None for w in quarter_words)} of {len(quarter_words)}; words of the rest of the rings labelled by the four built-on entries {len(blind)} of {len(rest_words)} ({', '.join(blind)})")


def labels(book: dict[str, list[str]], chosen: frozenset) -> Counter:
    table = {form(word, chosen): name for word, name in ROLES.items()}
    got = Counter()
    for words in book.values():
        for word in words:
            name = table.get(form(word, chosen))
            if name:
                got[name] += 1
    return got


def role(word: str, chosen: frozenset) -> str | None:
    table = {form(w, chosen): name for w, name in ROLES.items()}
    return table.get(form(word, chosen))


def ring_labels(chosen: frozenset) -> list[tuple[str, str, str | None]]:
    return [(name, item, role(item, chosen)) for name, ring in (("ring 3", RING3), ("ring 1", RING1)) for item in ring if not item.startswith("[")]


def ring_roles(chosen: frozenset) -> list[str | None]:
    return [got for _, _, got in ring_labels(chosen)]


def form(word: str, chosen: frozenset) -> str:
    if "G" in chosen:
        word = re.sub(r"^[ptkf](?=d)", "", word)
    if "Q" in chosen:
        word = re.sub(r"^qo", "o", word)
    parts = [text for rule, text in (("N5", "aiiin"), ("N3", "aiir"), ("N1", "ain"), ("N2", "air"), ("N4", "ar")) if rule in chosen]
    word = re.sub("|".join(["aiin"] + parts), "N", word)
    if "E" in chosen:
        word = re.sub(r"e+", "e", word)
    if "EDY" in chosen:
        word = re.sub(r"edy$", "ey", word)
    if "CKH" in chosen:
        word = word.replace("cth", "ckh")
    if "CPH" in chosen:
        word = word.replace("cfh", "cph")
    if "KT" in chosen:
        word = re.sub(r"(?<!c)t(?!h)", "k", word) if "CKH" not in chosen else word.replace("t", "k")
    if "PF" in chosen:
        word = re.sub(r"(?<!c)f(?!h)", "p", word) if "CPH" not in chosen else word.replace("f", "p")
    return word


def read() -> dict[str, list[str]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    for row in rows:
        lines[f"{row['page']}.{row['locus']}"].append(row["written"])
    return dict(lines)


if __name__ == "__main__":
    sys.exit(main())
