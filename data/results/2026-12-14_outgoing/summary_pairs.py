"""Summarize upper bounds per setting and book, including a free new start."""

import sys
import numpy as np
from pathlib import Path
from join import reference, read_book, corpora


def main():
    c,n,raw=reference()
    need=np.array([c[10],c[15]])
    books=corpora.texts("latin")
    sizes=np.array([len(read_book(b.name)) for b in books])
    print("books",len(books),"letters",sizes.sum(),"targets",need,"units",n,"raw",raw)
    print("at least",np.ceil(need*sizes.sum()/n).astype(int),"raw",np.ceil(need*sizes.sum()/raw).astype(int))
    data=[]
    for name,file in zip(("qokeey","qokeedy"),sys.argv[1:]):
        z=np.loadtxt(file,dtype=np.int64)
        assert z.shape==(4624,6+len(books))
        assert np.array_equal(z[:,0]*68+z[:,1],np.arange(len(z)))
        assert np.all(z[:,3]==z[:,6:].sum(axis=1))
        data.append(z)
        print(name,"largest counts for one setting in the pool")
        for i in np.argsort(-z[:,3],kind="stable")[:5]:
            print(*z[i,:6])
        print("top book contributions at best",[(books[i].name,int(v)) for i,v in enumerate(z[z[:,3].argmax(),6:]) if v])
    for a,b in [(13,32),(15,52),(66,32),(52,52)]:
        print("setting",a,b,[int(z[a*68+b,3]) for z in data])
    pooled=np.stack([z[:,3:6] for z in data],axis=-1)
    for den in (n,raw):
        ok=pooled*den>=need*sizes.sum()
        print("denominator",den,"settings clearing both, joined free-first separate",ok.all(axis=-1).sum(axis=0))
        for mode in (1,2):
            print("example settings for",mode,[divmod(int(i),68) for i in np.flatnonzero(ok[:,mode].all(axis=-1))[:6]])
    vals=np.stack([z[:,6:] for z in data],axis=-1)
    print("settings times books",len(books)*4624)
    for den in (n,raw):
        ok=vals*den>=sizes[None,:,None]*need
        print("individual book and setting pairs",den,"each",ok.sum(axis=(0,1)),"both",ok.all(axis=-1).sum())
    shortfall=np.maximum(0,need-vals).sum(axis=-1)
    print("full counts on one book, or within one",int((shortfall==0).sum()),int((shortfall<=1).sum()))
    print("fewest missing before letting a segment start freely",shortfall.min())
    for i,j in np.argwhere(shortfall==shortfall.min())[:8]:
        print("nearest",*divmod(int(i),68),books[j].name,vals[i,j])
    print("pooled minimum shortfall at one setting, raw scale",
          np.maximum(0,np.ceil(need*sizes.sum()/raw).astype(int)-pooled[:,0]).sum(axis=1).min())


if __name__=="__main__":
    main()
