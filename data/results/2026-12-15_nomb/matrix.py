"""Generate scratch acceptance matrices, one per geometry."""
from pathlib import Path
import subprocess
import sys
import numpy as np
from laws import devices

N = 26**4


def table(work,tag):
    return np.fromfile(work/(tag+".bin"),dtype=np.uint8).reshape(68,N).T.copy()


def code(w):
    x = 0
    for c in w:
        x = x*26+ord(c)-97
    return x


def decode(x):
    return "".join(chr(97+(x//26**i)%26) for i in reversed(range(4)))


if __name__=="__main__":
    work = Path(sys.argv[1])
    for name,r in zip(("drawn","deal"),devices()):
        terms = [v for v,_ in r[1]]+[v for k in (3,4) for pair in r[k] for v in pair]
        with (work/(name+".bin")).open("wb") as out:
            subprocess.run([work/"windows"],input="\n".join(v or "-" for v in terms)+"\n",
                           text=True,stdout=out,check=True)
        a = table(work,name)
        print(name,"distinct in any b",a.any(1).sum(),"all",a.all(1).sum(),"heef",
              *np.flatnonzero(a[code("heef")]))
