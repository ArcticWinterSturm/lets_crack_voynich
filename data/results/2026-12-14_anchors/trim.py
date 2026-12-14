"""Find shorter observations preserving every live edge between cuts 27 and 54."""
from functools import lru_cache

from inputs import stretches
from independent import solve

x=dict(stretches())["f111r.17.1"]
target,skip=solve(x)
a,b=27,54
assert a not in skip and b not in skip


@lru_cache(None)
def same(lo,hi):
    live,passed=solve(x[lo:hi])
    return (a-lo not in passed and b-lo not in passed and
            live[a-lo:b-lo]==target[a:b])


# Longer observations can only remove alternatives. Keep at least one sign
# on either side to avoid treating a clipped move as a full one at the cut.
if __name__=="__main__":
    pairs=[]
    for lo in range(a):
        if not same(lo,len(x)):
            break
        low,high=b,len(x)
        while high-low>1:
            mid=(low+high)//2
            if same(lo,mid):
                high=mid
            else:
                low=mid
        pairs.append((high-lo,lo,high))
    length,lo,hi=min(pairs)
    print("shortest equal support with margins",length,"of",len(x),"interval",lo,hi,x[lo:hi])
    print("equal after dropping one more left",same(lo+1,hi),"right",same(lo,hi-1))
    print("interior",a,b,x[a:b],"live edges",sum(len(row) for row in target[a:b]))
