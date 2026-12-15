"""Invert the registered conditional moment and verify the integer boundary."""
from pathlib import Path
import sys
from check_budget import load,moment,cutoff,excludes,targets,panels


def limits(root):
    table = load(root)
    rows = sum(panels().values(),[])
    sizes = [len("".join(p)) for k,h,p in rows]
    low,high = sum((n+8)//9 for n in sizes),sum(sizes)
    forms = {s for s in targets() if s.endswith("tee")}
    h = sum(x[j:j+4] in forms for _,_,p in rows for x in ["".join(p)] for j in range(len(x)-3))
    assert h==573
    points = []
    for delay in (1,2):
        M = moment(table,sizes,delay)
        k = cutoff(h,M)
        assert excludes(h,k,M) and not excludes(h,k+1,M)
        points.append(k)
    return low,high,h,*points


if __name__=="__main__":
    lo,hi,h,k1,k = limits(Path(sys.argv[1]))
    print("L range",lo,hi,"H",h,"one-step c",k1,"two-step c",k)
    for n in [lo,50000,60000,70000,100000,hi]:
        v = max(h,(n+k)//5+1)
        print("L",n,"required D",v,"rate %.6f"%(v/n))
