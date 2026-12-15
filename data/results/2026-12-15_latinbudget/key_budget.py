"""Exact whole-book capacity and certified ceilings on unknown input intervals."""
import csv
import ctypes
from itertools import permutations
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linear_sum_assignment
from route import corpora,read_book

BLOCK = 256


def solver(root):
    lib = ctypes.CDLL(str(root/"cycle.so"))
    vec = np.ctypeslib.ndpointer(np.int32,flags="C_CONTIGUOUS")
    lib.cycle.argtypes = [vec,ctypes.c_int,vec]
    lib.cycle.restype = ctypes.c_int
    def solve(a):
        n = len(a)
        order = np.empty(n,dtype=np.int32)
        val = lib.cycle(np.ascontiguousarray(a,np.int32),n,order)
        assert sorted(order)==list(range(n))
        assert val==sum(a[i,j] for i,j in zip(order,np.roll(order,-1)))
        return val,order
    return solve


def optimal(text,solve):
    t = np.bincount(17*text[:-1]+text[1:],minlength=289).reshape(17,17)
    D,cycle = solve(t)
    position = np.empty(17,dtype=int)
    position[cycle] = (11*np.arange(17))%17
    assert D==np.sum(np.diff(position[text])%17==11)
    key = "".join(chr(65+int(i)) for i in np.argsort(position))
    return D,key


def ceiling(text,lo,hi,block=BLOCK):
    # Every actual interval is contained in an interval snapped outwards.
    # Each extra edge can lower the score by at most one.
    n = len(text)-1
    assert n>=lo
    pad = 2*(block-1)
    cuts = np.r_[np.arange(0,n,block),n]
    pairs = 17*text[:-1]+text[1:]
    sums = np.zeros((len(cuts),17,17),dtype=np.int32)
    for i,(l,r) in enumerate(zip(cuts,cuts[1:])):
        sums[i+1] = sums[i]+np.bincount(pairs[l:r],minlength=289).reshape(17,17)
    sums[:,np.arange(17),np.arange(17)] = 0
    best,where = -10**9,None
    tested = refinements = 0
    for i,left in enumerate(cuts):
        a,b = np.searchsorted(cuts,[left+lo,left+hi+pad+1])
        if b<=a:
            continue
        z = sums[a:b]-sums[i]
        # Independent best successor, and independent best predecessor.
        relaxed = np.minimum(z.max(1).sum(1),z.max(2).sum(1))
        lengths = cuts[a:b]-left
        penalty = np.minimum(lengths-lo,pad)-lengths
        bound = 5*relaxed+penalty
        tested += len(bound)
        # Tighten only if this interval could improve the maximum.
        # Assignment permits several disjoint cycles, hence an upper bound.
        for j in np.argsort(-bound):
            if bound[j]<=best:
                break
            matrix = z[j].copy()
            np.fill_diagonal(matrix,-10000000)
            row,col = linear_sum_assignment(matrix,maximize=True)
            assert all(row!=col)
            upper = 5*int(matrix[row,col].sum())+int(penalty[j])
            refinements += 1
            if upper>best:
                best = upper
                where = (int(left),int(cuts[a+j]))
    return best,where,tested,refinements


def interval(text,lo,hi,solve):
    n = len(text)-1
    if n<lo:
        return None
    upper,(left,right),tested,refined = ceiling(text,lo,hi)
    # Construct real feasible keys as witnesses, without assuming the
    # assignment optimum can be attained by a single 17-cycle.
    intervals = {(left,min(right,left+hi)),(max(left,right-hi),right),(0,min(n,hi))}
    options = []
    for i,j in sorted(intervals):
        assert lo<=j-i<=hi
        count,key = optimal(text[i:j+1],solve)
        score = 5*count-(j-i)
        assert score<=upper
        options.append((score,i,j,count,key))
    return (*max(options),upper,tested,refined)


def calibrate(root,solve):
    rng = np.random.default_rng(152860)
    for n in range(2,10):
        for _ in range(4):
            w = rng.integers(0,100,(n,n))
            def value(t):
                return sum(w[i,j] for i,j in zip((0,)+t,t+(0,)))
            brute = max(value(t) for t in permutations(range(1,n)))
            assert solve(w)[0]==brute
    print("32 exact comparisons to brute force through 9 symbols")
    for _ in range(6):
        x = rng.integers(0,17,28)
        cap = ceiling(x,12,22,4)[0]
        for i in range(len(x)):
            for j in range(i+12,min(i+23,len(x))):
                a = np.bincount(17*x[i:j]+x[i+1:j+1],minlength=289).reshape(17,17)
                np.fill_diagonal(a,-10000000)
                idx = linear_sum_assignment(a,maximize=True)
                assert 5*a[idx].sum()-(j-i)<=cap
    print("six small panels checked against every interval and its assignment bound")
    with (root/"calibration.tsv").open() as f:
        plant = next(r for r in csv.DictReader(f,delimiter="\t") if float(r["dose"])==1)
    n = int(plant["L"])
    text = (11*np.arange(n+1))%17
    v,key = optimal(text,solve)
    assert v==n and int(plant["D"])==n and int(plant["excluded"])==0
    cap = ceiling(text,n,n)[0]
    assert cap==4*n
    print("known +11 panel",n,"capacity",v,"key",key,"ceiling",cap)


if __name__=="__main__":
    root = Path(sys.argv[1])
    solve = solver(root)
    if len(sys.argv)==2:
        calibrate(root,solve)
    elif sys.argv[2]=="merge":
        from limits import limits
        lo,hi,h,k1,k = limits(root)
        summary = []
        with (root/"capacities.tsv").open("w") as out:
            for i in range(5):
                with (root/f"part{i}.txt").open() as f:
                    header = next(f)
                    if i==0:
                        out.write(header)
                    for line in f:
                        out.write(line)
                        fields = line.rstrip().split("\t")
                        assert fields[-1]==("short" if fields[11]=="-" else "below" if int(fields[11])<=k
                                            else "clears" if int(fields[6])>k else "open")
                        summary.append((float(fields[3]),fields[-1],float(fields[5])))
        assert len(summary)==25
        print("whole rates %.7f to %.7f"%(min(summary)[0],max(summary)[0]))
        print("I523 tee share %.6f to %.6f"%(min(r[2] for r in summary),max(r[2] for r in summary)))
        print("c",k,"classification",[(name,sum(r[1]==name for r in summary)) for name in ("below","open","clears","short")])
    else:
        batch = int(sys.argv[2])
        from limits import limits
        lo,hi,h,k1,k = limits(root)
        old = Path(__file__).parent.parent/"2026-12-15_inputbound"/"books.tsv"
        with old.open() as f:
            panels = {r["book"]:r for r in csv.DictReader(f,delimiter="\t")}
        summary = []
        with (root/f"part{batch}.txt").open("w") as out:
            print("book","differences","best_D","max_share","alphabet","I523_tee_share","attained",
                  "start","stop","D","interval_key","upper","tested","refined","classification",
                  sep="\t",file=out)
            for book in list(corpora.texts("latin"))[5*batch:5*batch+5]:
                x = np.array(read_book(book.name),dtype=np.int32)
                n = len(x)-1
                assert len(x)==int(panels[book.name]["letters"])
                v,key = optimal(x,solve)
                share = float(panels[book.name]["tee_mean"])/float(panels[book.name]["mean"])
                z = interval(x,lo,hi,solve)
                label = "short" if z is None else "below" if z[5]<=k else "clears" if z[0]>k else "open"
                print(book.name,n,v,f"{v/n:.7f}",key,f"{share:.6f}",*(z or ["-"]*8),label,
                      sep="\t",file=out,flush=True)
