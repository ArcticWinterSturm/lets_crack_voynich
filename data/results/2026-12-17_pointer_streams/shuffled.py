"""Preserve prefix alignment and shuffle whole words within complete lines."""
from aligned import valid,C,SCALE
from inventory import ROOT,Path,SPLIT,PINK,argparse,csv,np,save,read,variant


def prepare(words):
    groups=[]
    with (ROOT.parents[1]/'corpus'/'tokens.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['kind']=='P' and r['place']=='1':
                l=r['page']+'.'+r['locus']
                n=int(r['length'])
                if n>=4 and all((l,i) in words for i in range(1,n+1)):
                    groups.append([[C.get(s,len(C)) for s in SPLIT.findall(words[l,i][1])] for i in range(1,n+1)])
    flat=sum(groups,[])
    lens=np.array(list(map(len,flat)))
    starts=np.repeat(np.arange(len(groups)),list(map(len,groups)))
    values=np.full((len(flat),max(lens)),len(C),dtype=int)
    for i,w in enumerate(flat):
        values[i,:len(w)]=w
    base=np.flatnonzero(starts[3:]==starts[:-3])
    return starts,values,lens,base


def run(out):
    ok,_=valid(PINK)
    words=read('zl')
    rows=[]
    for mode in ['literal','Xch','chX']:
        starts,values,lens,base=prepare(variant(words,mode))
        rng=np.random.default_rng(3582)
        rates=[]
        for i in range(200):
            order=np.arange(len(starts)) if i==0 else np.argsort(starts+rng.random(len(starts)))
            groups=order[base[:,None]+np.arange(4)]
            lengths=lens[groups].min(axis=1)
            offset=np.arange(lengths.max())[None,:]
            j,k=np.where(offset<lengths[:,None])
            code=values[groups[j],k[:,None]]@SCALE
            n=int(ok[code].sum())
            rates.append(n/len(j))
            rows.append(dict(mode=mode,draw=i,total=len(j),ok=n,rate=round(n/len(j),7)))
        print(mode,rows[-200],np.median(rates[1:]),sum(v>=rates[0] for v in rates[1:]))
    save(out/'shuffled.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
