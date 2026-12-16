"""Replay I530 with one path across overlapping windows.

Usage: python3 overlap.py G9_EVA_TSV SIXORDERS_MANUSCRIPT_TSV
Inputs are the I529 and I530 archives; no data are downloaded by this script.
"""

import sys, json, hashlib,time
from collections import defaultdict,Counter
from functools import lru_cache
T=time.time(),time.process_time()
r={int(k):v for k,v in {"1":[["v","v"],["s","aly"],["sal","y"],["s","os"],["so","s"],["v","s"],["ar","ar"],["o","es"],["ok","s"],["",""],["s","s"],["l","l"],["s","s"],["o","y"],["",""],["",""],["o","o"],["r","dam"],["rk","am"],["sh","sh"],["",""],["o","l"],["s","ar"],["",""],["d","dal"],["dd","al"],["y","y"],["",""],["",""],["d","aiir"],["o","y"],["",""],["d","y"],["",""],["d","als"],["dk","s"],["o","y"],["p","chy"],["pch","y"],["a","a"],["",""],["o","aiin"],["",""],["",""],["k","dy"],["kar","y"],["",""],["",""],["o","y"],["",""],["d","am"],["",""],["q","okar"],["qo","kar"],["qok","ar"],["o","al"],["",""],["o","al"],["d","d"],["l","l"],["sh","eal"],["shk","al"],["d","as"],["dy","s"],["",""],["sh","er"],["she","r"],["s","aiin"]],"3":[["v","v"],["",""],["d","daiin"],["daiin","aiin"],["o","ey"],["ot","y"],["o","chey"],["of","ey"],["ofch","y"],["sh","es"],["she","s"],["o","o"],["d","d"],["o","od"],["ok","d"],["l","l"],["",""],["l","ol"],["lk","l"],["",""],["d","edar"],["dk","dar"],["dke","ar"],["",""],["y","f"],["",""],["ar","os"],["aro","s"],["",""],["",""],["",""],["ch","daiin"],["che","aiin"],["",""],["k","k"],["ch","ety"],["che","ty"],["chet","y"],["",""],["",""],["d","odal"],["de","dal"],["dee","al"],["",""],["v","o"],["",""],["t","chor"],["tch","or"],["tcho","r"],["sh","sh"],["",""],["k","dar"],["ke","ar"],["",""],["",""],["d","al"],["",""],["@172;","@172;"],["",""],["d","daiin"],["daiin","aiin"],["",""],["aiin","aiin"],["",""],["o","al"],["",""],["d","o"],["",""]],"4":[["",""],["l","l"],["",""],["r","r"],["m","m"],["",""],["aiin","aiin"],["aiin","aiin"],["",""],["d","d"],["@170;","@170;"],["e","e"],["f","f"],["s","s"],["",""],["l","l"],["",""],["k","k"],["",""],["x","x"],["l","l"],["",""],["r","r"],["@1171;","@1171;"],["@1171;","@1171;"],["@1171;","@1171;"],["ar","ar"],["",""],["o","o"],["s","s"],["y","y"],["t","t"],["",""],["",""],["s","s"],["",""],["d","d"],["",""],["",""],["",""],["a","as"],["as","s"],["t","teodar"],["te","eodar"],["teo","odar"],["teod","dar"],["teodar","ar"],["",""],["o","otodal"],["ot","todal"],["oto","odal"],["otod","dal"],["otodal","al"],["",""],["sh","eky"],["she","ky"],["shek","y"],["",""],["",""],["o","ody"],["ot","dy"],["ote","y"],["x","x"],["",""],["l","l"],["",""],["",""],["",""]]}.items()}
D=68; FULL=(1<<D)-1
g=defaultdict(list); head=set()
rows=[]
for s in range(136):
    gap,last=divmod(s,2)
    for d in range(68):
        p=(gap*last+d)%68
        h=r[1][(d-(15,52)[last])%68][0]
        for k in range(2):
            w=h+r[3+k][(p-k*gap)%68][int(bool(h))]
            if w and "@" not in w:
                t=2*(p if k else (gap-p)%68)+k
                if not last and k and (d-gap)%68==11 and h:
                    assert w.endswith('e')
                    w+='e'
                rows.append(f'{s} {t} {d} {w}')
                assert "q" not in w[1:]
                g[s,w[0]].append((t,d,w))
                if w.startswith("q"):head.add((t,w))
sha=hashlib.sha256((str(len(rows))+'\n'+'\n'.join(rows)+'\n').encode()).hexdigest()
assert sha=='8d5f994f029862e77531dfaf0f64b54ad7f753a1d6843afd824f431f64b01db9',sha
orders=('1234','1243','1432')
masks=[]
for o in orders:
    nxt=[int(o[(o.index(str(i))+1)%4])-1 for i in range(1,5)]
    masks.append([sum(1<<j for j in range(68) if ((j+d)%68)//17==nxt[j//17]) for d in range(68)])
mask=list(zip(*masks))
@lru_cache(maxsize=1500000)
def scan(s,x):
    if not x:return True,FULL,FULL,FULL
    f=False;a=b=c=0
    for t,d,w in g[s,x[0]]:
        if not(x.startswith(w) or w.startswith(x)):continue
        v=scan(t,x[len(w):])
        if v[0]:
            f=True
            m=mask[d]
            a|=((v[1]>>d)|(v[1]<<(68-d)))&m[0]
            b|=((v[2]>>d)|(v[2]<<(68-d)))&m[1]
            c|=((v[3]>>d)|(v[3]<<(68-d)))&m[2]
    return f,a,b,c
@lru_cache(maxsize=None)
def solve(x):
    p=0
    for t,w in head:
        if x.startswith(w) or w.startswith(x):
            u=scan(t,x[len(w):])
            p|=int(u[0]) + (2 if u[1] else 0)+(4 if u[2] else 0)+(8 if u[3] else 0)
            if p==15:break
    return p

# Cross-check the backward reader with a forward traversal of each real union.
def ff(x):
    front=[defaultdict(lambda:[0,0,0]) for i in range(len(x)+1)]
    for t,w in head:
        if w.startswith(x) or x.startswith(w):front[min(len(x),len(w))][t]=[FULL]*3
    for i in range(1,len(x)):
        for s,values in front[i].items():
            for t,d,w in g[s,x[i]]:
                if not(w.startswith(x[i:]) or x[i:].startswith(w)):continue
                k=min(i+len(w),len(x)); old=front[k][t]
                for j,z in enumerate(values):
                    z&=mask[d][j]
                    old[j]|=((z<<d)|(z>>(68-d)))&FULL
    return int(bool(front[-1]))+sum((2<<j)for j in range(3)if any(z[j] for z in front[-1].values()))

# Inputs: archived g9control/eva.tsv and sixorders/manuscript.tsv (in that order)
import csv, re
with open(sys.argv[1]) as f:
    tab=csv.DictReader(f,delimiter='\t'); names=tab.fieldnames[7:]; rec=list(tab)
assert len(rec)==2478
with open(sys.argv[2]) as f:
    expected=list(csv.DictReader(f,delimiter='\t'))
assert len(expected)==977
def comps(name):
    for a in rec:
        words=a[name].split(); left=0
        ends=([int(x)+1 for x in a['breaks'].split(',')] if a['breaks']!='-' else [])+[len(words)]
        for right in ends:
            seq=''.join(words[left:right]);left=right
            ix=[i for i in range(len(seq)-6) if seq[i]=='q']
            t=0
            while t<len(ix):
                u=t+1
                while u<len(ix) and ix[u]<ix[u-1]+7:u+=1
                yield a['page'],int(a['odd']),a['hand'],seq[ix[t]:ix[u-1]+7],[v-ix[t] for v in ix[t:u]]
                t=u
allc={name:list(comps(name)) for name in names}
X=[]; by=Counter(); byodd=Counter()
for n,cc in allc.items():
    for page,odd,hand,seq,starts in cc:
        if n!='real' and len(starts)<2:continue
        X.append(seq)
        for i,k in enumerate(starts):
            w=seq[k:k+7]; X.append(w)
            if i:X.append(seq[starts[i-1]:k+7])
            if n=='real':by[w]+=1;byodd[w]+=odd
W=list(dict.fromkeys(X))
assert len(W)==8922
V={w:solve(w) for w in W}
assert len(by)==977 and sum(byodd.values())==2009
for a in expected:
    w=a['window']; assert by[w]==int(a['all']) and byodd[w]==int(a['odd'])
    assert len(set(a[y]for y in ['1243','1324','1342','1423']))==1
    assert V[w]==sum(int(a[key])<<j for j,key in enumerate(['free','1234','1243','1432']))
print('Backward solver',len(W),time.time()-T[0],time.process_time()-T[1])
for name,cc in allc.items():
    overlap=[]
    for page,odd,hand,seq,starts in cc:
        if len(starts)<2:continue
        independent=15
        for k in starts:independent&=V[seq[k:k+7]]
        joint=V[seq];assert not joint&~independent
        if name=='real':assert joint==ff(seq)
        overlap.append((page,odd,hand,seq,independent,joint))
    for panel in (1,0,-1):
        sel=[r for r in overlap if panel==-1 or panel==r[1]]
        common=[r for r in sel if r[4]&6==6]
        drop=[]
        for bit in [1,2,4,8]:drop.append((sum(bool(r[4]&bit)for r in sel),sum(bool(r[5]&bit)for r in sel)))
        total=[sum(bool(r[5]&bit)for r in common)for bit in (1,2,4)]
        leaf=Counter()
        for r in common:leaf[re.sub(r'[rv]\d*$','',r[0])]+=int(bool(r[5]&4))-int(bool(r[5]&2))
        print(name,panel,'overlap',len(sel),'independent-to-joint',drop,'common',len(common),'free 1234 1243',total,'delta pp',100*(total[2]-total[1])/len(common),'leaves',Counter((d>0)-(d<0)for d in leaf.values()))
print('time',time.time()-T[0],time.process_time()-T[1])
