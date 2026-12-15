"""Independent floating point check and known-input calibration."""
from collections import Counter,defaultdict
from pathlib import Path
import math
import random
import sys
import numpy as np
from model import Memory,targets
from join import shifted
from reference import panels

SCALE = 10**12


def check_short(table,forms):
    m = Memory(forms)
    edges = [(s,d%17,t,w) for s,row in shifted(15,52).items() for _,t,d,w,_ in row]
    edges.sort()
    ix = np.array([s*17+d for s,d,t,w in edges])
    starts = np.flatnonzero(np.r_[True,ix[1:]!=ix[:-1]])
    sizes = np.diff(np.r_[starts,len(ix)])
    assert len(starts)==136*17
    t = np.array([z[2] for z in edges])
    words = [z[3] for z in edges]
    lengths = np.array(list(map(len,words)))
    factor = np.where(np.arange(17)==11,1.001**-4,1.001)
    qindex = np.array([[m.state(p+w) for w in words] for p in m.rep])
    for delay in (1,2):
        k = 17**delay
        values = np.ones((7,136,len(m.rep),k))
        for n in range(1,7):
            remaining = np.maximum(n-lengths,0)
            for q,p in enumerate(m.rep):
                x = values[remaining,t,qindex[q]]
                if p+"e" in forms:
                    x[np.array(words)=="e"] *= 1.25
                mean = np.add.reduceat(x,starts,axis=0)/sizes[:,None]
                opt = mean.reshape(136,17,k//17,17).max(3)*factor[None,:,None]
                values[n,:,q,:] = opt.reshape(136,k)
            # Process each retained length independently. Only existing
            # clips contribute, and no trigger can occur on that edge.
            first = np.zeros((len(edges),k))
            for z in range(1,max(lengths)+1):
                ids = np.where(lengths>=z)[0]
                states = [m.state(words[j][-z:]) for j in ids]
                first[ids] = np.maximum(first[ids],values[max(0,n-z),t[ids],states])
            mean = np.add.reduceat(first,starts,axis=0)/sizes[:,None]
            best = (mean.reshape(136,17,k).max(2)*factor).max()
            diff = table[n,delay]/SCALE-best
            assert -1e-13<=diff<=2e-11,(delay,n,diff)
        print("short check",delay,"through 6, error under 2e-11",flush=True)


def moment(table,sizes,delay=2):
    return math.prod(int(table[n,delay])**c for n,c in Counter(sizes).items()),SCALE**len(sizes)


def excludes(h,score,M):
    num,den = M
    # (5/4)^h * (1001/1000)^(-score) >= 100 M
    a,b = (1000,1001) if score>=0 else (1001,1000)
    return 5**h*den*a**abs(score) >= 100*num*4**h*b**abs(score)


def cutoff(h,M):
    num,den = M
    k = math.floor((h*math.log(1.25)-math.log(100)-math.log(num)+math.log(den))/math.log(1.001))
    while not excludes(h,k,M):
        k -= 1
    while excludes(h,k+1,M):
        k += 1
    return k


def simulate(rng,dose,sizes,pool,forms):
    h = D = L = 0
    for n in sizes:
        s = rng.randrange(136)
        x = ""
        offsets = {}
        while len(x)<n:
            d = 11 if rng.random()<dose else rng.randrange(17)
            L += 1
            D += d==11
            s,w = rng.choice(pool[s,d])
            if not x:
                w = w[rng.randrange(len(w)):]
            offsets[len(x)] = d
            x += w
        for j in range(3,n):
            if x[j-3:j+1] in forms:
                assert offsets[j]==11
                h += 1
    return h,D,L


def load(root):
    data = np.loadtxt(root/"moments.tsv",skiprows=1,dtype=np.int64)
    assert np.array_equal(data[:,0],np.arange(1,112))
    return np.vstack(([0,SCALE,SCALE],data))


if __name__=="__main__":
    root = Path(sys.argv[1])
    table = load(root)
    forms = {s for s in targets() if s.endswith("tee")}
    assert len(forms)==18
    check_short(table,forms)
    sizes = [len("".join(p)) for rows in panels().values() for k,h,p in rows]
    M = moment(table,sizes)
    pool = defaultdict(list)
    for s,row in shifted(15,52).items():
        for _,t,d,w,_ in row:
            pool[s,d%17].append((t,w))
    with (root/"calibration.tsv").open("w") as out:
        print("dose","trial","hits","D","L","score","excluded",sep="\t",file=out)
        for i,dose in enumerate((0,.25,.5,.75,1)):
            rng = random.Random(152800+i)
            totals = []
            for j in range(1 if dose==1 else 10):
                h,D,L = simulate(rng,dose,sizes,pool,forms)
                bad = excludes(h,5*D-L,M)
                print(dose,j,h,D,L,5*D-L,int(bad),sep="\t",file=out)
                assert D>=h and not bad
                if dose==1:
                    assert D==L
                totals.append((h,D,L))
            print("dose",dose,"panels",len(totals),"mean H D L",*np.mean(totals,0),"excluded 0",flush=True)
