"""Descriptive spelling, deal, permutation and whole-group masking checks."""
from pathlib import Path
import random
import re
import sys
import numpy as np
from scipy import sparse
from sklearn.feature_extraction import DictVectorizer

from deal import dealt
from moves import Reader, groups
from panel import PAGE_HEADER, PAGE_VAR
from score_icount import compare, eligible, fit, text


def sections():
    out = {}
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = PAGE_HEADER.match(line)
        if p:
            out[p[1]] = dict(PAGE_VAR.findall(p[2])).get("I","?")
    return out


def contexts():
    rng = random.Random(151512)
    data = {}
    for name,parts in groups():
        order = list(range(len(parts)))
        rng.shuffle(order)
        masked = [re.sub("ai+n","aiin",s) for s in parts]
        # If another match straddles a join, handling it per group would leak length.
        if "".join(masked)!=re.sub("ai+n","aiin","".join(parts)):
            continue
        start = 0
        for i,word in enumerate(parts):
            j = order.index(i)
            for m,t in zip(re.finditer("ai+n",word),re.finditer("aiin",masked[i])):
                a,b = masked[i][:t.start()],masked[i][t.end():]
                left,right = "".join(masked[:i]),"".join(masked[i+1:])
                x,y = "".join(masked[k] for k in order[:j]),"".join(masked[k] for k in order[j+1:])
                flags = (int(i==0),int(i==len(parts)-1),int(not a),int(not b))
                data[f"{name}@{start+m.start()}"] = (flags,((left+a)[-8:],(b+right)[:8]),
                    ((x+a)[-8:],(b+y)[:8]),(left[-8:],right[:8]))
            start += len(word)
    return data


def main(work):
    rows = eligible()
    original = np.load(work/"m13.npy")
    meta = contexts()
    sec = sections()
    rd = Reader(13,32)
    trial,*control = dealt()
    print("first matching deal",trial,"sources",control[-1])
    other = Reader(13,32,control)
    matrices = {"original":original}
    for key in ("dealt","shuffle","probe"):
        matrices[key] = np.zeros_like(original)
    hand,local = [],[]
    for i,(name,_,h,l,r,_,_) in enumerate(rows):
        extra = {}
        if name in meta:
            flags,base,mixed,probe = meta[name]
            assert base==(l,r)
            for label,window,reader in [("dealt",base,other),("shuffle",mixed,rd),("probe",probe,rd)]:
                if sum(map(len,window))>=6:
                    matrices[label][i] = reader.posterior(*window)
            extra = {f"group{j}={v}":1 for j,v in enumerate(flags)}
        hand.append({"H"+h:1})
        local.append({**text(l,r),**extra,"section"+sec[name.split(".")[0]]:1})
    H = DictVectorizer().fit_transform(hand)
    C = DictVectorizer().fit_transform(local)/8
    # In all comparisons keep the original spelling baseline fixed. Only
    # the added mechanical information changes in the three stress tests.
    hc = sparse.hstack([H,C],format="csr")
    y = np.array([r[5]==1 for r in rows],dtype=float)
    f = np.array([r[1] for r in rows])
    masks = {k:v.any(1) for k,v in matrices.items()}
    for label,ok,keys in (("drawn",masks["original"],["original"]),
                           ("common",masks["original"] & masks["dealt"] & masks["shuffle"],
                            ["original","dealt","shuffle"]),
                           ("probe",masks["original"] & masks["probe"],["original","probe"])):
        print(label,"sites",ok.sum())
        for p in (0,1):
            t = f[ok]%2==p
            yt = y[ok]
            print("train",p)
            base = fit(hc[ok],yt,t)
            compare("context",fit(H[ok],yt,t),base,yt,f[ok],p,151508)
            for k in keys:
                z = sparse.hstack([hc[ok],matrices[k][ok]/8],format="csr")
                compare(k,base,fit(z,yt,t),yt,f[ok],p,151508)


if __name__=="__main__":
    main(Path(sys.argv[1]))
