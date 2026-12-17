"""Can each letter have a different piece? Construct a fixed-length reversible table."""
from turn import (ROOT,PINK,M,N,A,NEAR,HIT,SIGNS,save,argparse,Path,np,random,
                  options,labels,FAMILIES,copies,csv,lru_cache,Counter)


@lru_cache(None)
def pool(j,mode):
    return options(j,mode)


def assign(choices):
    assigned={}
    def add(x,seen):
        for v in choices[x]:
            if v in seen:
                continue
            seen.add(v)
            if v not in assigned or add(assigned[v],seen):
                assigned[v]=x
                return True
        return False
    for x in sorted(range(17),key=lambda j:len(choices[j])):
        add(x,set())
    return assigned


def capacity(g,o,mode):
    # Precompute each copy's alignment relative to the reading pointer.
    fixed=g!='any'
    relative=np.arange(A)[:,None,None]-M[None,:,:]
    contacts=NEAR[relative%A]
    if fixed:
        counts=[]
        for k in range(4):
            pieces=contacts[:,k,:]
            if mode in ('one','two','three'):
                codes=np.array([pool(j,mode)[0] for j in range(N)])
                index=np.unique(codes,axis=0,return_inverse=True)[1].reshape(-1)
                counts.append(1+np.count_nonzero(np.diff(np.sort(index[pieces],axis=1),axis=1),axis=1))
            else:
                counts.append(np.array([len(assign([pool(int(j),mode) for j in row])) for row in pieces]))
        return np.array(counts)
    result=[]
    for row in contacts:
        choices=[set(w for j in v for w in pool(int(j),mode)) for v in row.T]
        result.append(len(assign(choices)))
    return np.array([result])


def roundtrip(h,g,o,mode):
    tables=[]
    out=[]
    for p in range(4):
        inv=assign(labels(h,g,o,p,mode))
        assert len(inv)==17
        table={x:v for v,x in inv.items()}
        tables.append(table)
        for x,v in sorted(table.items()):
            k=next(k for k in copies(g,o,p) if v in pool(int(NEAR[(h+PINK[p]-M[k,x])%A]),mode))
            out.append(dict(h=h,family=g,offset=o,arm=p+1,input=x,copy=k,output=' '.join(v)))
    width=len(tables[0][0])
    rng=random.Random(583)
    plain=list(range(17))*4+[rng.randrange(17) for _ in range(1000)]
    for start in range(4):
        for d in [1,-1]:
            written=[s for j,x in enumerate(plain) for s in tables[(start+d*j)%4][x]]
            decoded=[]
            for j in range(len(plain)):
                z=tuple(written[j*width:(j+1)*width])
                decoded.append(next(x for x,v in tables[(start+d*j)%4].items() if v==z))
            assert decoded==plain
    return out


def run(out):
    rows=[]
    example=[]
    rng=random.Random(2583)
    for mode in ('one','two','three','forward','free'):
        for family in ['fixed','any']:
            rel=capacity(family,0,mode)
            for g,o in FAMILIES:
                if (g=='any')!=(family=='any'):
                    continue
                phases=np.array([np.roll(rel[0 if g=='any' else copies(g,o,p)[0]],-PINK[p])
                                 for p in range(4)])
                for _ in range(6):
                    h=rng.randrange(A)
                    for p in range(4):
                        assert len(assign(labels(h,g,o,p,mode)))==phases[p,h]
                best=phases.min(axis=0)
                rows.append(dict(mode=mode,family=g,offset=o,best=int(best.max()),
                                 full=int((best==17).sum()),first=int(best.argmax())))
                if not example and best.max()==17 and mode in ['one','two','three'] and g!='any':
                    example=roundtrip(int(best.argmax()),g,o,mode)
            group=[r for r in rows if r['mode']==mode and (r['family']=='any')==(family=='any')]
            print(mode,family,max(r['best'] for r in group),sum(r['full'] for r in group),flush=True)
    save(out/'distinguish.tsv',rows)
    if example:
        print('8 x 1068 round trip',example[0])
        save(out/'key.tsv',example)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
