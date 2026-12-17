"""Enumerate legally simultaneous o and e contacts and test input equality."""
from reader import ROOT,X,Counter,Path,csv,argparse,save,legal,row_for,reader
from contact import ABC,contact,steps
from itertools import product
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching


def choices(key,h):
    targets={'k':18 if key==1 else 35,'t':37,'p':38,'f':11,'ch':39,'q':53}
    ok=legal(key,h)
    vm=steps(h-1,0)[0][38]
    symbols=('o','e')
    opts={w:{j for p,j in enumerate(vm) if w in contact(p,j,False)} for w in symbols}
    for o,e in product(sorted(opts['o']),sorted(opts['e'])):
        fixed={w:j-1 for w,j in targets.items()}
        fixed.update(o=o,e=e)
        # Compare an independent matrix on the VM2 row to the forced-row solver.
        m=np.zeros((17,17),dtype=np.int8)
        for p,j in enumerate(vm):
            allowed={*contact(p,j,False)}
            if j in (10,37):
                allowed.add({10:'f',37:'p'}[j])
            for w in allowed:
                if w in ABC and fixed.get(w,j)==j:
                    m[p%17,ABC.index(w)]=1
        check=min(maximum_bipartite_matching(csr_matrix(m)))>=0
        row=None
        if o in ok['o'] and e in ok['e'] and len({j%17 for j in fixed.values()})==len(fixed):
            row=row_for((39-h)%68,fixed,False)
        assert bool(row)==check
        if not check:
            continue
        doubles=set()
        inv=reader(key,h)
        for ending,j in [('ch',38),('cho',o),('che',e)]:
            for x in X:
                t=targets[x]-1
                first=(t-j+h-1)%17
                second=(38-t+h-1)%17
                # Only row 39 changes. Its forced X and ch choices remain fixed.
                assert inv[j,x]==(t,first) and inv[t,'ch']==(38,second)
                assert (first==second)==((j+38-2*t)%17==0)
                if first==second:
                    doubles.add((ending,x))
        yield o+1,e+1,tuple(sorted(doubles))


def run(out):
    configs=[]
    counts=Counter()
    with (out/'sites.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            counts[r['panel'],r['ending'],r['x'],r['form']]+=1
    patterns=Counter()
    for key,h in product((1,2),(19,32)):
        rows=list(choices(key,h))
        p=Counter(pattern for o,e,pattern in rows)
        print(key,h,len(rows),p)
        for o,e,pattern in rows:
            patterns[pattern]+=1
            configs.append(dict(key=key,home=h,o=o,e=e,doubles=' '.join(a+'-'+b for a,b in pattern) or '-'))
    save(out/'configs.tsv',configs)
    detail=[]
    results=[]
    for panel in sorted(set(a[0] for a in counts)):
        sites=list(product(('ch','cho','che'),X))
        def cost(pattern):
            return sum(counts[panel,g,x,'cXh' if (g,x) in pattern else 'Xch'] for g,x in sites)
        for g,x in sites:
            detail.append(dict(panel=panel,ending=g,x=x,merged=counts[panel,g,x,'cXh'],
                               separate=counts[panel,g,x,'Xch'],doubled=sum(n for p,n in patterns.items() if (g,x) in p)))
        for p,n in patterns.items():
            results.append(dict(panel=panel,doubled=' '.join(a+'-'+b for a,b in p) or '-',choices=n,
                                total=cost([])+cost(sites),always_merged=cost([]),always_separate=cost(sites),
                                split_double=cost(p),merge_double=cost([])+cost(sites)-cost(p),
                                unrestricted=sum(min(counts[panel,g,x,'cXh'],counts[panel,g,x,'Xch']) for g,x in sites)))
    save(out/'by_shape.tsv',detail)
    save(out/'errors.tsv',results)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
