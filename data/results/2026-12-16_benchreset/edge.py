"""Post hoc context for o and l. Distinguish the sign after the marker from the scored flank."""
from pathlib import Path
from collections import Counter
import sys
import paired
from reset import original, read

source = read(paired.SOURCE)
pairs = original(source)
ref = {p["position"]:p for p in read(Path(sys.argv[1])/"positions.tsv")}
context = {}
for r, words, lo, hi in paired.input_lines(source,"real")[0]:
    for j in range(lo,hi):
        loc = f'{r["page"]}.{r["line"]}.{j+1}'
        context[loc] = (words[j],sum(words[j+1:hi],()))
for side, name in enumerate(("bench","bare")):
    literal, across, before = Counter(), Counter(), Counter()
    adj = Counter()
    for pair in pairs:
        e = pair[side]
        w, nxt = context[e.loc]
        assert w[e.offset] == e.mark and nxt[1:7] == e.right
        after = w[e.offset+1:]+nxt
        literal.update([after[:2]])
        across.update([nxt[:2]])
        if e.right[0] == "o":
            before[nxt[0]] += 1
        for k,pos in (("after_gallows",after),("after_word",nxt),("scored",e.right)):
            for sign in ("o","l"):
                adj[k,sign] += (pos[0]==sign)
            adj[k,"ol"] += pos[:2]==("o","l")
    assert sum(before.values()) == int(ref["1"][name+"_o"])
    print(name,len(pairs),"immediate o, l and ordered ol by start")
    for k in ("after_gallows","after_word","scored"):
        print(k, *(adj[k,s] for s in ("o","l","ol")))
    print("before first scored o", sorted(before.items()))
    print("most common two after the gallows",literal.most_common(5))
    print("most common two after the word",across.most_common(5))
