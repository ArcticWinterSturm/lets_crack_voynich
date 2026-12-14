"""Cross-check unknown alphabet pruning using equality patterns of complete walks."""
from collections import Counter
import math
from pathlib import Path
import random
import sys
import numpy as np
from branch_order import A,B,anchor,cuts,extend,pattern,windows,load_books
from independent import solve
from inputs import stretches,read_atlas


def expected(seq,positions):
    # Assign distinct letters to distinct residues without replacement.
    sizes=list(Counter(positions).values())
    ways=[1]+[0]*((1<<len(sizes))-1)
    for count in Counter(seq).values():
        weights=[math.perm(count,v) for v in sizes]
        for mask in range(len(ways)-1,-1,-1):
            for i,factor in enumerate(weights):
                if not mask>>i&1:
                    ways[mask|1<<i]+=ways[mask]*factor
    return ways[-1]*(len(seq)-len(positions)+1)/math.perm(len(seq),len(positions))


def flanks(live,lo,hi,final):
    left=set()
    right=set()
    def enumerate_paths(i,s,stop,ds):
        if i==stop:
            if stop==A:
                if s==129:
                    r=0
                    prior=[]
                    for d in reversed(ds):
                        r=(r-d)%17
                        prior.append(r)
                    left.add(tuple(reversed(prior)))
            else:
                r=0
                following=[]
                for d in ds:
                    r=(r+d)%17
                    following.append(r)
                right.add(tuple(following))
            return
        for a,t,d,w in live[i]:
            if a==s:
                enumerate_paths(i+len(w),t,stop,ds+[d])
    for s in {e[0] for e in live[lo]}:
        enumerate_paths(lo,s,A,[])
    enumerate_paths(B,final,hi,[])
    return left,right


def compatible(seq,i,pos,pre,post):
    prefix=[p for p in pre if i>=len(p) and
            pattern(p+pos)==pattern(seq[i-len(p):i+11])]
    if not prefix:
        return False
    for p in post:
        after=tuple((v+pos[-1])%17 for v in p)
        if pattern(pos+after)!=pattern(seq[i:i+11+len(p)]):
            continue
        for q in prefix:
            if pattern(q+pos+after)==pattern(seq[i-len(q):i+11+len(p)]):
                return True
    return False


def plant(x,live,steps,positions,tables,rng):
    # Take a full connected path with this branch. Assign a random bijection.
    prefix=[]
    state=steps[0][0]
    j=A
    while j:
        choices=[]
        for i in range(j):
            for s,t,d,w in sorted(live[i]):
                if t==state and (i+len(w)==j or (i==0 and w.endswith(x[:j]))):
                    choices.append((i,s,d))
        j,state,d=rng.choice(choices)
        prefix.append(d)
    suffix=[]
    state=steps[-1][1]
    j=B
    while j<len(x):
        _,state,d,w=rng.choice([e for e in sorted(live[j]) if e[0]==state])
        suffix.append(d)
        j+=len(w)
    key=list(range(17))
    rng.shuffle(key)
    r=rng.randrange(17)
    seq=[key[r]]
    for d in prefix[::-1]+[e[2] for e in steps]+suffix:
        r=(r+d)%17
        seq.append(key[r])
    seq=np.array(seq)
    start=len(prefix)
    assert start in list(windows(seq,positions))
    assert extend(tables,seq,start,steps,positions,0,len(x))
    return seq,start


def main(root):
    text=dict(stretches())
    atlas=dict(read_atlas(root/"atlas"))
    chains=[]
    for name,x in text.items():
        rows=atlas[name]
        if rows is None or not any(not r[0] and r[4]==1 for r in rows):
            continue
        live,skip=solve(x)
        singles={i:i+len(next(iter(row))[3]) for i,row in enumerate(live)
                 if i>0 and i not in skip and len(row)==1 and i+len(next(iter(row))[3])<=len(x)}
        for start in set(singles)-set(singles.values()):
            j=start
            n=0
            while j in singles:
                n+=1
                j=singles[j]
            chains.append((n,name,start,j))
    print("maximal chains",len(chains),"whole edges",sum(r[0] for r in chains),
          "runs",len({r[1] for r in chains}),"lengths",sorted(Counter(r[0] for r in chains).items()))
    print("longest",sorted(chains,reverse=True)[:4])
    books=load_books(root)[:50]
    x=text["f111r.17.1"]
    live,skip=solve(x)
    tables=cuts(x,live)
    rng=random.Random(141202)
    records=["branch\tbook_index\tfirst_letter_index\tthrough_30_49\tthrough_30_51\tthrough_30_54\tthrough_30_55\tthrough_27_51\tthrough_27_54\tthrough_24_55"]
    for idx,(positions,steps) in enumerate(anchor(x,live)):
        print("branch",idx,"expected windows after within-book shuffling",
              round(sum(expected(seq,positions) for seq in books[:25]),5))
        samples=[plant(x,live,steps,positions,tables,rng) for _ in range(10)]
        print("positive whole-run tests",len(samples))
        starts=[(j,i) for j,seq in enumerate(books) for i in windows(seq,positions)]
        rows={(j,i):[idx,j,i] for j,i in starts}
        for lo,hi in [(30,49),(30,51),(30,54),(30,55),(27,51),(27,54),(24,55)]:
            assert lo not in skip and hi not in skip
            pre,post=flanks(live,lo,hi,steps[-1][1])
            for seq,i in samples:
                assert compatible(seq,i,positions,pre,post)
            got=[]
            for j,i in starts:
                match=compatible(books[j],i,positions,pre,post)
                assert match==extend(tables,books[j],i,steps,positions,lo,hi)
                rows[j,i].append(int(match))
                if match:
                    got.append(j)
            print(lo,hi,"left and right signatures",len(pre),len(post),
                  "project",sum(j<25 for j in got),"shuffle",sum(j>=25 for j in got),
                  "agreements",len(starts))
        records.extend("\t".join(map(str,row)) for row in rows.values())
    (root/"branches.tsv").write_text("\n".join(records)+"\n")


if __name__=="__main__":
    main(Path(sys.argv[1]))
