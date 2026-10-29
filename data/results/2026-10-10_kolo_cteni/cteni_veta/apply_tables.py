"""
Three gloss tables built on the first quarter of ring 3 (daiin otey ofchey shes [o][d] okeeod [l][o] lkeeol),
applied unchanged to parts they were not built on, and what comes out, word for word.

Rules of writing that hold everywhere (each is a table entry and is counted):
  W1  a tall sign (p t k f) written before d at the start of a word is the mark of a new paragraph: pdaiin = daiin
  W2  q before o is dress: qoteedy = oteedy
  W3  a run of e is one e, and final edy is ey: oteedy = otey, okeey = okey
  W4  k and t are one sign, p and f are one sign (free forms): okey = otey, opchey = ofchey
  W5  (RemoteFox) aiin, ain, air, aiir, ar are one sign N: daiin = dair = dar, saiin = sar, aiin = ar
A word is glossed when its form after W1 to W5 is the form of a table word; everything else comes out as '·'.
Printed also: how many words of the whole book each gloss would stand for, how often it is first and last in
a line and last in a paragraph, and how often it stands twice in a row.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import csv
import sys
from collections import Counter
from collections import defaultdict

RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]".split()
RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin".split()
UNSEEN = ["f66r.50", "f66r.63", "f66r.58", "f86v5.7", "f86v5.8", "f103v.39", "f76r.13", "f33v.8"]
TABLES = {
    "roles": {"daiin": "EDGE", "otey": "IN1", "ofchey": "IN2", "shes": "ITEM", "aiin": "N", "saiin": "sN", "dal": "END", "daram": "END", "dairal": "LINK"},
    "Latin, invocation": {"daiin": "In", "otey": "nomine", "ofchey": "Domini", "shes": "amen", "chap": "nostri", "chefchy": "Jesu", "shddy": "Christi"},
    "Latin, rule": {"daiin": "Item", "otey": "pro", "ofchey": "litteris", "shes": "sic"},
}


def main() -> None:
    lines, last_of_paragraph = read()
    for name, table in TABLES.items():
        forms = {form(word): gloss for word, gloss in table.items()}
        print(f"== table '{name}': " + ", ".join(f"{w} = {g}" for w, g in table.items()))
        print("   forms: " + ", ".join(f"{f} = {g}" for f, g in forms.items()))
        for label, ring in (("ring 3", RING3), ("ring 1", RING1)):
            print(f"   {label}: " + " ".join(item if item.startswith("[") else forms.get(form(item), "·") for item in ring))
        for key in UNSEEN:
            words = lines[key]
            print(f"   {key}: {' '.join(words)}")
            print(f"   {' ' * len(key)}  " + " ".join(forms.get(form(w), "·") for w in words))
        glossed = Counter()
        first = Counter()
        last = Counter()
        closes = Counter()
        twice = Counter()
        total = 0
        for key, words in lines.items():
            if key.startswith("f57v."):
                continue
            got = [forms.get(form(w)) for w in words]
            total += len(words)
            for at, gloss in enumerate(got):
                if gloss is None:
                    continue
                glossed[gloss] += 1
                first[gloss] += at == 0
                last[gloss] += at == len(words) - 1
                closes[gloss] += at == len(words) - 1 and key in last_of_paragraph
                twice[gloss] += at > 0 and got[at - 1] == gloss
        print(f"   in the whole book ({total} words) the table glosses {sum(glossed.values())} words = {100 * sum(glossed.values()) / total:.1f} %:")
        for gloss, count in glossed.most_common():
            print(f"      {gloss:9s} {count:5d}  first in a line {first[gloss]:4d}  last in a line {last[gloss]:4d}  last in a paragraph {closes[gloss]:3d}  twice in a row {twice[gloss]:3d}")
        print()


def read() -> tuple[dict[str, list[str]], set[str]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    closing = set()
    for row in rows:
        key = f"{row['page']}.{row['locus']}"
        lines[key].append(row["written"])
        if row["kind"] == "P" and row["closes"] == "1":
            closing.add(key)
    return dict(lines), closing


def form(word: str) -> str:
    word = re.sub(r"^[ptkf](?=d)", "", word)
    word = re.sub(r"^qo", "o", word)
    word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"edy$", "ey", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph")
    word = word.replace("t", "k").replace("f", "p")
    return word


if __name__ == "__main__":
    sys.exit(main())
