"""Reconstruct the table, count all readings and all permutations of the selected words."""
from search import ROOT,Path,BASE,LINE,prepare,allowed,domain,complete,paths,verify,save,argparse,Counter
from gaps import NEAR,MID,HIT,R,ITEM,SPLIT,test,details,raw_cells,read,decode,write,product
from line import TABLE,read_word,encode
from functools import lru_cache

KEY=[[tuple(SPLIT.findall(w)) for w in row] for row in TABLE]


def best(text,reset,t=KEY,d=1):
    dp=[{} for _ in range(len(text)+1)]
    dp[0][None]=(0,1)
    for i,starts in enumerate(dp[:-1]):
        if not starts:
            continue
        for p,row in enumerate(t):
            for w in row:
                if text[i:i+len(w)]!=w:
                    continue
                here=dp[i+len(w)]
                q=(p+d)%4
                for expected,(cost,n) in starts.items():
                    extra=expected is not None and expected!=p
                    if extra and i not in reset:
                        continue
                    v=cost+extra
                    if q not in here or v<here[q][0]:
                        here[q]=v,n
                    elif v==here[q][0]:
                        here[q]=v,n+here[q][1]
    if not dp[-1]:
        return None,0
    m=min(v[0] for v in dp[-1].values())
    return m,sum(n for v,n in dp[-1].values() if v==m)


def ordering():
    kinds=sorted(set(LINE))
    info=[]
    for w in kinds:
        options=[(p,read_word(w,p)) for p in range(4) if read_word(w,p)]
        assert len(options)==1
        p,slots=options[0]
        info.append((p,(p+len(slots))%4))
    @lru_cache(None)
    def walk(left,expected):
        if not sum(left):
            return Counter({0:1})
        c=Counter()
        for i,k in enumerate(left):
            if k:
                p,q=info[i]
                extra=int(expected>=0 and p!=expected)
                for cost,n in walk(left[:i]+(k-1,)+left[i+1:],q).items():
                    c[cost+extra]+=n
        return c
    counts=walk(tuple(LINE.count(w) for w in kinds),-1)
    assert sum(counts.values())==302400
    print('word-boundary permutations',sorted(counts.items()),'at most three',sum(n for v,n in counts.items() if v<=3))


def run(out):
    t,e=prepare(LINE)
    dom=domain('clip','follow',3,1079)
    sol=paths(dom,1,t,allowed(t,e,'word'))
    assert complete(dom,sol[2])==KEY
    verify(KEY,1,t,sol[1])
    instructions=[]
    for i,p,x,w,jump in sol[1]:
        if i and i in e:
            instructions.append('/')
        if not i or jump:
            instructions.append('@'+str(p+1))
        instructions.append(str(x+1))
    assert encode(instructions)==' '.join(LINE)
    print('python3 line.py --write',' '.join(instructions))
    print('used slots',len(sol[2]),'longer than minimum',sum(w!=dom[p][x][0] for (p,x),w in sol[2].items()))
    rows=[]
    for p,row in enumerate(KEY):
        rays=details(1079,'follow',3,p)
        starts,_=raw_cells(rays,'clip')
        for x,w in enumerate(row):
            a=rays[x]
            j=starts[x]
            rows.append(dict(arm=p+1,quarter=(p+3)%4+1,slot=x+1,cell=a,nearest=MID[NEAR[a]],
                clip=int(j!=NEAR[a]),direct=int(HIT[a]==j),source=R.texts[ITEM[j]],copy=''.join(w),
                uses=sum((p,x)==(k,z) for _,k,z,_,_ in sol[1]),extended=int(w!=dom[p][x][0])))
    save(out/'key.tsv',rows)
    for mode in ('none','q','word','any'):
        print(mode,best(t,allowed(t,e,mode)))
    ordering()
    # Read a known message with no forced changes.
    seq=list(range(17))*4
    for p in range(4):
        txt=write(KEY,p,1,seq)
        assert decode(KEY,p,1,txt)==seq
        assert best(txt,set())[0]==0
    print('4 unbroken round trips')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
