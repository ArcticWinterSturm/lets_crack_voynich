"""One fixed equal-UNIT deal preserving the target source count and clipping convention."""
from collections import defaultdict
import numpy as np

from class_forecast import SPECIAL
from cutstep import arcs
from plain import Discs, RINGS, cut, layout


def dealt():
    device = Discs.drawn()
    rng = np.random.default_rng(151511)
    for trial in range(1,1001):
        items = {}
        for ring in RINGS:
            arr = list(cut.ring_atoms(ring,cut.UNIT))
            pools = defaultdict(list)
            for i,group in enumerate(arr):
                if (ring,i)==(4,8) or any(t.text in SPECIAL for t in group):
                    continue
                if ring==1 and any("i" in t.text for t in group):
                    continue
                pools[len(group)].append(i)
            row = arr.copy()
            for indices in pools.values():
                for i,j in zip(indices,rng.permutation(indices)):
                    row[i] = arr[j]
            items[ring] = row
        r = layout(device,cut.UNIT,False,inscriptions=items)
        assert r[4][11][1]=="e"
        table = arcs(r,(13,32))
        sources = set()
        valid = True
        for s,row in table.items():
            for n,(_,t,d,w,_) in enumerate(row):
                k = t%2
                slot = (d+(s%2-k)*(s//2))%68
                if not s%2 and k and slot==11 and r[1][(d-13)%68][0]:
                    w += "e"
                    row[n] = (s,t,d,w,None)
                if "i" in w:
                    sources.add((3+k,slot))
                    valid &= w.endswith("aiin") and w.count("i")==2
                valid &= len(w)<10
        if valid and len(sources)==9:
            return trial,r,table,tuple(sorted(sources))
    raise RuntimeError("no suitable control")
