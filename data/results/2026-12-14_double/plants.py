"""Generate witnesses requiring an extra turn and test small input boundaries."""
from collections import defaultdict
from itertools import accumulate
from pathlib import Path
import subprocess
import sys

from join import shifted, paths, letters
from double_reader import reader, Y, D, RINGS, CHECK
from functools import lru_cache


def construct(form,a,b):
    g=shifted(a,b)
    # Choose a change of state between the copies, at a repeated letter
    # either ending the first copy or starting the next one.
    right=defaultdict(list)
    for p in paths(g,form):
        right[p[0][0]].append(p)
    plain=reader(a,b,0)
    for p in paths(g,form):
        if "".join(e[3] for e in p)!=form:
            continue
        for q in right[(p[-1][1]+68)%136]:
            if p[-1][2]%17 and q[0][2]%17:
                continue
            seq=[i%17 for i in accumulate((e[2] for e in p+q),initial=0)]
            center=1+len(p)
            if all(center not in plain(seq,i,form*2,len(form))[1] for i in range(center)):
                return seq,center
    return None


def check(exe,root,form,a,b):
    seq,center=construct(form,a,b)
    examples=[seq,seq[1:],seq[:-1],seq[::-1],seq+seq,[2],[0,0],seq[:center],seq[center:]]
    text=[h or "-" for h,_ in RINGS[1]]
    text.extend(w or "-" for k in (3,4) for pair in RINGS[k] for w in pair)
    text.extend(map(letters,examples))
    print(form,a,b,"input",*seq,"second q",center,flush=True)
    for mode in (0,34,1):
        k=68*a+b
        result=subprocess.run([exe,form,str(mode),str(k),str(k+1),root/"test.close"],
                              input="\n".join(text)+"\n",check=True,capture_output=True,text=True)
        counts=list(map(int,result.stdout.split()))[2:]
        follow=reader(a,b,mode)
        for j,sample in enumerate(examples):
            hits=set()
            for start in range(len(sample)):
                length,found=follow(sample,start,form*2,len(form))
                if start:
                    assert follow.prefix(sample,start,form*2)==length
                hits.update(found)
            assert counts[j]==len(hits), (j,counts[j],hits)
            if j==0:
                assert (center in hits)==bool(mode)
        print("mode",mode,"nine counts agree",*counts)


def whole():
    line=next(s for s in Path("ZL3b-n.txt").read_text().splitlines() if s.startswith("<f108v.40,"))
    assert CHECK in line.replace(".","").replace(",","")
    g=shifted(13,32)
    @lru_cache(None)
    def extend(s,i):
        for _,t,d,w,_ in g[s]:
            if w.startswith(CHECK[i:]):
                return [d]
            if CHECK.startswith(w,i):
                suffix=extend(t,i+len(w))
                if suffix:
                    return [d]+suffix
        return None
    ds=next(extend(s,0) for s in g if extend(s,0))
    seq=[x%17 for x in accumulate(ds,initial=0)]
    print("synthetic 38-character target, offsets 13 32, input",*seq)
    for mode in (0,34,1):
        follow=reader(13,32,mode)
        assert follow.prefix(seq,1,CHECK)==follow(seq,1,CHECK)[0]==len(CHECK)
        print("mode",mode,"both readers reach",len(CHECK))


if __name__=="__main__":
    for case in [(Y,49,52),(D,32,32)]:
        check(sys.argv[1],Path(sys.argv[2]),*case)
    whole()
