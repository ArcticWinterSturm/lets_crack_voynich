"""Intersect supported shifts over isolated bench commands after the prediction test."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys
import numpy as np
from benchturn import LETTERS, groups, Reader, prepare


def isolated():
    expected = {r[0]:r[6] for r in prepare() if r[4]}
    count = Counter()
    sites = []
    for name,parts in groups():
        words = [re.sub("ai+n","aiin",re.sub("c([ktpf])h",lambda m:m[1].upper(),p)) for p in parts]
        for i,word in enumerate(words):
            for m in re.finditer("[KTPF]",word):
                z = m.start()
                key = f"{name}@{i}.{z}"
                l = ("".join(words[:i])+word[:z])[-8:]
                r = (word[z+1:]+"".join(words[i+1:]))[:8]
                assert (l.lower(),r.lower())==expected.pop(key)
                if min(len(l),len(r))<2:
                    count["edge"] += 1
                elif (l+r).lower()!=l+r:
                    count["nearby"] += 1
                else:
                    sites.append((key,m[0].lower(),l,r))
    assert not expected
    print("short flank",count["edge"],"neighbor bench",count["nearby"],"isolated",len(sites))
    return sites


def test(sites,a,b,out):
    rd = Reader(a,b)
    sets = defaultdict(list)
    dead = Counter()
    grid = np.arange(136)[:,None]
    shifts = np.arange(68)[None,:]
    after = 2*((grid//2+shifts)%68)+grid%2
    for name,k,l,r in sites:
        left,right = rd.forward(l)>0,rd.backward(r)>0
        if not left.any() or not right.any():
            dead[k] += 1
            continue
        masks = np.concatenate([right[after[left]^toggle].any(0) for toggle in (0,1)])
        sets[k].append((name,masks))
    print("offsets",a,b,"failed flanks",sum(dead.values()))
    for k in LETTERS:
        names,flags = zip(*sets[k])
        flags = np.stack(flags)
        scores = flags.sum(0)
        q = scores[[0,17,34,51]]
        print(k,"failed flanks",dead[k],"n",len(names),"any command",flags.any(1).sum(),
              "quarters",q.tolist(),"all admitted by one shift",int((scores[:68]==len(names)).sum()),
              "with toggle",int((scores[68:]==len(names)).sum()))
        print("best fixed",scores[:68].max(),"best allowing toggle",scores.max(),
              "fully unrestricted sites",flags.all(1).sum())
        # Greedily find an auditable subset witnessing the final intersection.
        remain = np.ones(136,bool)
        while True:
            sizes = (flags & remain).sum(1)
            i = sizes.argmin()
            if sizes[i]==remain.sum():
                break
            remain &= flags[i]
            print("witness",names[i],"remaining",remain.sum())
        assert np.array_equal(remain,flags.all(0))
        for j,score in enumerate(scores):
            fails = np.flatnonzero(~flags[:,j])
            print(a,b,k,j//68,j%68,len(names),score,names[fails[0]] if len(fails) else "-",
                  sep="\t",file=out)


if __name__=="__main__":
    sites = isolated()
    with (Path(sys.argv[1])/"commands.tsv").open("w") as out:
        print("a","b","letter","toggle","shift","sites","passed","first_failure",sep="\t",file=out)
        for a,b in [(13,32),(15,52)]:
            test(sites,a,b,out)
