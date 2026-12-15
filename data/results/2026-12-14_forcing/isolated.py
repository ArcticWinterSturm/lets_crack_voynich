"""Use the absolute-pointer solver to test the block without its outer flanks."""
from itertools import permutations, accumulate
from collections import Counter
from independent import solve
from source_runs import groups
from branch_order import pattern
from functools import lru_cache

WORDS=dict(groups())["f111r.17.1"][5:9]
TEXT="".join(WORDS)
TARGET={"ABCBDEFBEGH","ABCBDEFBABC"}


def windows(x):
    answer=solve(x)
    if not answer:
        return None
    live,skip=answer

    @lru_cache(None)
    def spans(i,s,b):
        if i==b:
            return 0,0
        sizes=[spans(i+len(w),t,b) for a,t,d,w in live[i] if a==s]
        return min(p for p,q in sizes)+1,max(q for p,q in sizes)+1

    def signatures(i,s,b):
        if i==b:
            yield ()
        else:
            for a,t,d,w in sorted(live[i]):
                if a==s:
                    for tail in signatures(i+len(w),t,b):
                        yield (d,)+tail

    out={}
    for a in range(1,len(x)):
        if a in skip:
            continue
        starts={e[0] for e in live[a]}
        for b in range(a+10,len(x)):
            if b in skip:
                continue
            if any(spans(a,s,b)!=(10,10) for s in starts):
                continue
            seen=Counter()
            for s in starts:
                for ds in signatures(a,s,b):
                    pos=tuple(v%17 for v in accumulate(ds,initial=0))
                    seen[pattern(pos)]+=1
                    if not set(seen)<=TARGET:
                        break
                if not set(seen)<=TARGET:
                    break
            if set(seen)==TARGET:
                out[a,b]=dict(sorted(seen.items()))
    spans.cache_clear()
    return out


if __name__=="__main__":
    print("locus f111r.17 groups",*WORDS)
    kept=[]
    for left in range(1,4):
        for right in range(1,3):
            text=TEXT[3-left:len(TEXT)-2+right]
            hits=windows(text)
            counts=hits.get((left,left+16),{})
            if counts:
                kept.append((len(text),text))
            print("margins",left,right,text,counts)
    print("shortest retaining both with positive margins",min(kept))
    ok=match=0
    for order in permutations(WORDS):
        answer=windows("".join(order))
        ok+=answer is not None
        match+=bool(answer)
        if answer:
            print("match",".".join(order),answer)
    print("internal orders 24 writable",ok,"same two patterns anywhere",match)
