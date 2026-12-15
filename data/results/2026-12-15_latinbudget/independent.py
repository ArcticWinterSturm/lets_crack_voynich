"""Post hoc second certificate for the interval scores using prefix ranges."""
import csv
from pathlib import Path
import math
import sys
import numpy as np
from scipy.optimize import linear_sum_assignment
from route import corpora,read_book
from check_budget import load,moment,excludes,panels


def dual(count):
    # Produce integer prices and check feasibility directly.
    w = count.copy()
    np.fill_diagonal(w,-10**8)
    row,match = linear_sum_assignment(w,maximize=True)
    assert np.array_equal(row,np.arange(17)) and np.all(row!=match)
    p = np.zeros(17,dtype=np.int64)
    for _ in range(17):
        p = np.maximum(p,(w+(p[match]-w[row,match])[:,None]).max(0))
    u = (w-p).max(1)
    assert np.all(u[:,None]+p>=w)
    return int(u.sum()+p.sum())


def second(book):
    x = np.array(read_book(book),np.int64)
    n = len(x)-1
    y = 17*x[:-1]+x[1:]
    total = np.bincount(y,minlength=289)
    price = dual(total.reshape(17,17))
    assert 5*price<=n
    # F(t) = n*count up to t - t*total. Check extrema before and
    # after occurrences and at the two endpoints (both zero).
    where = np.argsort(y,kind="stable")
    ranges = np.zeros(289,np.int64)
    i = 0
    for j,k in enumerate(total):
        t = where[i:i+k]
        before = n*np.arange(k,dtype=np.int64)-k*t
        ranges[j] = max(0,int(before.max()+n-k) if k else 0)-int(before.min(initial=0))
        i += k
    spread = dual(ranges.reshape(17,17))
    # For any cycle and interval of length l:
    # n*(5D-l) <= (5*price-n)*l + 5*spread <= 5*spread.
    return n,price,spread,5*spread//n


if __name__=="__main__":
    root = Path(sys.argv[1])
    z = []
    with (root/"independent.tsv").open("w") as out:
        print("book","differences","price","spread","upper",sep="\t",file=out)
        for book in corpora.texts("latin"):
            row = second(book.name)
            z.append(row[-1])
            print(book.name,*row,sep="\t",file=out)
    with (root/"capacities.tsv").open() as f:
        cap = max(int(r["upper"]) for r in csv.DictReader(f,delimiter="\t"))
    print("prefix-range upper, any length",min(z),max(z),"books",len(z))
    table = load(root)
    sizes = [len("".join(p)) for rows in panels().values() for k,h,p in rows]
    M = moment(table,sizes)
    for bound in (cap,max(z)):
        ln = math.fsum(math.log(int(table[n,2])/10**12) for n in sizes)
        threshold = math.ceil((ln+math.log(100)+bound*math.log(1.001))/math.log(1.25))
        assert excludes(threshold,bound,M) and not excludes(threshold-1,bound,M)
        tail = math.exp(ln+bound*math.log(1.001)-573*math.log(1.25))
        print("limit",bound,"threshold",threshold,"hits above",573-threshold,"nominal tail %.8g"%tail)
