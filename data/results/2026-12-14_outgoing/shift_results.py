"""Bounds for a second-q pointer change with the preceding input preserved."""

import sys
import numpy as np
from pathlib import Path
from join import corpora, read_book, reference


def main(root):
    c,units,raw=reference()
    need=np.array([c[10],c[15]],dtype=np.int64)
    books=corpora.texts("latin")
    sizes=np.array([len(read_book(b.name)) for b in books])
    n=sizes.sum()
    arrays=[]
    for name in ("qokeey","qokeedy"):
        grid=np.loadtxt(root/(name+".grid"),dtype=np.int64)
        table=np.fromfile(root/(name+".bin"),dtype=np.uint32).reshape(4624,len(books),71)
        assert np.array_equal(grid[:,6:],table[:,:,0])
        assert np.array_equal(grid[:,5],table[:,:,70].sum(axis=1))
        assert np.all(table[:,:,:68]<=table[:,:,69,None])
        assert np.all(table[:,:,68]<=table[:,:,69])
        assert np.all(table[:,:,69]<=table[:,:,70])
        arrays.append(table)
    a=np.stack(arrays,axis=-1).astype(np.int64)
    print("counts",need,"units",units,"raw",raw,"letters",n)
    print("after first q interval move inactive pointer by a fixed offset")
    for mode,names in (([0],"unchanged"),([34],"opposite"),([68],"optional opposite"),
                       ([17,51],"quarter turns"),(list(range(68)),"any fixed shift"),
                       ([69],"choose a shift per site"),([70],"free state per site")):
        b=a[:,:,mode,:]
        miss=np.maximum(0,need-b).sum(axis=-1)
        full=(miss==0)
        totals=b.sum(axis=1)
        scaled=(totals*units>=need*n).all(axis=-1)
        scaled_raw=(totals*raw>=need*n).all(axis=-1)
        rate=(b*units>=need*sizes[None,:,None,None]).all(axis=-1)
        print(names,"settings and book combinations",miss.size,"full",full.sum(),"within one",(miss<=1).sum(),
              "minimum missing",miss.min(),"individual book rate",rate.sum(),
              "pooled settings at rate units raw",scaled.sum(),scaled_raw.sum())
        i,j,h=np.unravel_index(miss.argmin(),miss.shape)
        print("nearest",*divmod(int(i),68),mode[h],books[j].name,*b[i,j,h])
        print("pooled maxima",*totals.max(axis=(0,1)))
        if np.any(scaled):
            print("pooled examples",[(int(i//68),int(i%68),mode[h],*map(int,totals[i,h])) for i,h in np.argwhere(scaled)[:5]])
        if mode in ([34],[68],[69],[70]):
            print("at 13 32 pooled",*totals[13*68+32,0],"at 15 52 pooled",*totals[15*68+52,0])


if __name__=="__main__":
    main(Path(sys.argv[1]))
