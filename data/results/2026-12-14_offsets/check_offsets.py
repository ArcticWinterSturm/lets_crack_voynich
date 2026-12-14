"""Summarize every cell and audit selected cells by absolute pointer replay."""
from collections import Counter
import sys
from pathlib import Path
from itertools import accumulate
import independent
from branch_order import pattern
from inputs import stretches,order
from plain import rings

R=next(rings())
KNOWN={"ABCBDEFBEGH","ABCBDEFBABC"}
CATEGORIES=("blocked","crossed","pair","subset","other")


def category(x):
    if x in ("blocked","crossed"):
        return x
    values=set(x.split(","))
    if values==KNOWN:
        return "pair"
    if values<KNOWN:
        return "subset"
    return "other"


def prepare(a,b):
    # Rebuild the independent solver's lookup tables from the physical slots.
    independent.FIRST.clear()
    independent.NEXT.clear()
    for gap in range(68):
        pos=[23,(23+gap)%68]
        for last in range(2):
            s=gap*2+last
            for target in range(68):
                d=(target-pos[last])%68
                head=R[1][(d-(a,b)[last])%68][0]
                for k in (0,1):
                    slot=(target-pos[k])%68
                    item=R[k+3][slot][bool(head)]
                    if k==1 and last==0 and head and slot==11:
                        item*=2
                    word=head+item
                    if not word or "@" in word:
                        continue
                    final=pos.copy()
                    final[k]=target
                    end=2*((final[1]-final[0])%68)+k
                    edge=(s,end,d,word)
                    independent.NEXT[s,word[0]].append(edge)
                    for i,ch in enumerate(word):
                        independent.FIRST[ch].append((edge,word[i:]))


def verify(x,a,b):
    result=independent.solve(x)
    if not result:
        return "blocked"
    live,passed=result
    if a in passed or b in passed:
        return "crossed"
    seen=set()
    def visit(i,s,path):
        if i==b:
            seen.add(pattern([p%17 for p in accumulate(path,initial=0)]))
            return
        for start,end,d,w in live[i]:
            if s is None or s==start:
                visit(i+len(w),end,path+[d])
                if len(seen)>=3:
                    return
    visit(a,None,[])
    return "many" if len(seen)>=3 else ",".join(sorted(seen))


def main(root):
    line=dict(stretches())["f111r.17.1"]
    keys=[(a,b) for a in range(68) for b in range(68)]
    sample=set(sorted(keys,key=lambda k:order(str(k)))[:24])|{(13,32),(52,52)}
    grids={}
    for mode in ("scan","swap"):
        table={}
        for row in (root/(mode+".tsv")).read_text().splitlines():
            a,b,short,full=row.split()
            table[int(a),int(b)]=short,full
            if short not in ("blocked","crossed","many") and full!="blocked":
                assert set(full.split(","))<=set(short.split(","))
            if full!="blocked":
                assert short!="blocked"
        assert list(table)==keys
        grids[mode]=table
        print(mode,"13 32",*table[13,32])
        for j in (0,1):
            values=[r[j] for r in table.values()]
            counts=Counter(map(category,values))
            print(mode,(18,65)[j],"of",len(table),*CATEGORIES,*[counts[c] for c in CATEGORIES])
            singles=sum(v not in ("blocked","crossed","many") and "," not in v for v in values)
            pairs=sum("," in v for v in values)
            print("writable",len(values)-counts["blocked"],"one two three-or-more",singles,pairs,values.count("many"))
            print("exact pair offsets",[k for k in keys if category(table[k][j])=="pair"])
            for c in counts:
                sample.add(next(k for k in keys if category(table[k][j])==c))
            for k in keys:
                if category(table[k][j]) in ("pair","subset"):
                    sample.add(k)
    for j in (0,1):
        a,b=[{k for k in keys if grids[mode][k][j]!="blocked"} for mode in ("scan","swap")]
        print((18,65)[j],"writable both, original only, swap only",len(a&b),len(a-b),len(b-a))
    for k in sorted(sample):
        prepare(*k)
        for mode,x in [("scan",line),("swap",line[:36]+"kalchey"+line[43:])]:
            result=verify(x[32:50],1,17),verify(x,33,49)
            assert result==grids[mode][k],(k,mode,result,grids[mode][k])
    print("absolute-pointer audit",len(sample),"settings",4*len(sample),"classifications agree")


if __name__=="__main__":
    main(Path(sys.argv[1]))
