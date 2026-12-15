"""Post hoc all-alphabet check for the four shortlisted offsets."""
from audit import direct
from compare import SHORT
from pathlib import Path
from matrix import code,decode,table,N
from laws import devices
import numpy as np
import sys


if __name__=="__main__":
    root = Path(sys.argv[1])
    drawn = table(root,"drawn")[:,SHORT]
    r = devices()[0]
    for j,b in enumerate(SHORT):
        check = direct(r,b)
        for i in range(N):
            assert bool(drawn[i,j])==check(decode(i)),(decode(i),b)
        print("checked",b,N,flush=True)
    mask = drawn.max(1)!=drawn.min(1)
    diff = np.flatnonzero(mask)
    free = [i for i in diff if "m" not in decode(i)]
    print("different",len(diff),"without m",len(free),"of",25**4)
    for i in free:
        print(decode(i),*drawn[i])
