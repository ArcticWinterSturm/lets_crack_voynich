"""
Every place in the book where a rarer word of the wheel stands, with its whole line. Text as written. Run from data/.
"""
import csv
import sys
from collections import defaultdict

rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
lines = defaultdict(list)
meta = {}
for r in rows:
    key = f"{r['page']}.{r['locus']}"
    lines[key].append(r["written"])
    meta[key] = (r["kind"], r["hand"], r["language"], r["opens"])
targets = sys.argv[1:] or "shes okees opaiin ofchey lkeeol kedar saly sos dshdy karody daiir daram dairal teodar otodal oteeody yty okear olkeedal".split()
for word in targets:
    print(f"== {word}")
    for key, words in lines.items():
        if word in words and not key.startswith("f57v."):
            kind, hand, language, opens = meta[key]
            shown = " ".join(w.upper() if w == word else w for w in words)
            if len(words) > 26:
                at = words.index(word)
                shown = "… " + " ".join(w.upper() if w == word else w for w in words[max(0, at - 8): at + 9]) + " …"
            print(f"   {key:10s} {kind} hand {hand} {language} {'¶' if opens == '1' else ' '} {shown}")
