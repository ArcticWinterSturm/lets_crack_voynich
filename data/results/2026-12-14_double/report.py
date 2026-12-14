"""Summarize deficits, then replay every potential pair of adjacent D joins."""
import hashlib
from pathlib import Path
import sys
import numpy as np
from plain import corpora
from double_reader import reader, Y, D, CHECK

ORIGINAL=Path(__file__).resolve().parent.parent/"2026-12-14_outgoing"
GROUPS=("project","shuffle","alternate")


def load(root,mode):
    tables=[]
    for form,short in [(Y,"y"),(D,"dy")]:
        path=root/f"{form}.{mode}.grid"
        table=np.loadtxt(path,dtype=np.int64)
        print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
        assert table.shape==(4624,77 if mode else 27)
        assert np.array_equal(table[:,0]*68+table[:,1],np.arange(4624))
        if mode==0:
            previous=np.loadtxt(ORIGINAL/f"grid_{short}_run.txt",dtype=np.int64)
            assert np.array_equal(table[:,2:],previous[:,6:])
        tables.append(table[:,2:])
    return np.stack(tables,axis=2)


def replay(root,mode,books,methods):
    # For q1 q2 q3 the two D centers q2 and q3 are at most seven inputs
    # apart. Even if other candidate positions intervene, the next position
    # after q2 must also be within seven. Keep every possible q2.
    starts={}
    path=root/f"{D}.{mode}.close"
    for line in path.read_text().splitlines():
        k,b,j,t=map(int,line.split())
        assert 0<t-j<=7
        starts.setdefault((k,b),set()).update(range(max(1,j-7),j))
    print("D settings with at least 15 hits and neighboring centers",len(starts))
    results={}
    previous=None
    for (k,b),indices in sorted(starts.items()):
        if not any(mask[k,b] for mask in methods):
            continue
        a,c=divmod(k,68)
        if k!=previous:
            follow=reader(a,c,mode)
            previous=k
        best=max(follow.prefix(books[b],i,CHECK) for i in sorted(indices))
        results[k,b]=best
    return results


def main(root,modes):
    names=[b.name for b in corpora.texts("latin")]
    assert len(names)==25
    books=[bytes(ord(c)-65 for c in seq) for seq in (root/"controls").read_text().splitlines()[340:]]
    assert len(books)==75
    print("books",len(names),"sizes",sum(map(len,books[:25])))
    for j,label in enumerate(GROUPS):
        repeats=sum(sum(a==b for a,b in zip(s,s[1:])) for s in books[j*25:(j+1)*25])
        print(label,"equal consecutive letters",repeats)
    base=load(root,0)
    print("unchanged counts agree with I493",base.size)
    for mode in modes:
        a=load(root,mode)
        diff=a[:,:25]-base
        assert (diff>=0).all()
        if mode==1:
            assert (a>=load(root,34)).all()
        print("mode",mode,"project gains summed over settings Y D",*diff.sum(axis=(0,1)),
              "book settings with gain",*(diff>0).sum(axis=(0,1)))
        thresholds=[(11,17),(10,16)]
        misses=[np.maximum(need-a,0).sum(axis=-1) for need in thresholds]
        results=replay(root,mode,books,[m<=1 for m in misses])
        for j,label in enumerate(GROUPS):
            section=slice(j*25,(j+1)*25)
            print(label,"book settings",a[:,section,0].size)
            for need,m in zip(thresholds,misses):
                part=m[:,section]
                near={(k,b):v for (k,b),v in results.items() if b//25==j and m[k,b]<=1}
                top=max(near.values(),default=0)
                print("need",*need,"minimum",part.min(),"full",int((part==0).sum()),
                      "within one",int((part<=1).sum()),"close",len(near),
                      "triple",sum(v>=21 for v in near.values()),
                      "through qotey",sum(v>=26 for v in near.values()),
                      "through both Y forms",sum(v>=len(CHECK) for v in near.values()),
                      "best prefix at close sites",top)
                k,col=np.unravel_index(part.argmin(),part.shape)
                print("first minimum",k//68,k%68,names[col],*a[k,section][col])
                if top:
                    k,b=next(key for key,v in near.items() if v==top)
                    print("best close",k//68,k%68,names[b%25],*a[k,b],CHECK[:top])
        sys.stdout.flush()


if __name__=="__main__":
    main(Path(sys.argv[1]),[int(s) for s in sys.argv[2:]])
