"""Fit one code per contact on complete isolated words. Allow one exception."""
from collections import Counter
from functools import lru_cache
import re
import warnings
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
from cost import HERE,Path,domain,prepare,save,read,np,argparse
from corpus_reset import groups

DOM=domain('pair','follow',2,175)
POOLS=[pool for row in DOM for pool in row]
Q=34
assert [''.join(w) for w in POOLS[Q]]==['q','qo','qok']


def label(j):
    return str(j//17+1)+'.'+str(j%17+1)


@lru_cache(None)
def paths(word):
    text,_=prepare([word])
    def walk(t,p):
        if not t:
            yield ()
            return
        for x,pool in enumerate(DOM[p]):
            for k,w in enumerate(pool):
                if t[:len(w)]==w:
                    for tail in walk(t[len(w):],(p-1)%4):
                        yield ((17*p+x,k),)+tail
    return tuple(path for p in range(4) for path in walk(text,p))


def show(path):
    return ' '.join(label(j)+'='+''.join(POOLS[j][k]) for j,k in path)


@lru_cache(None)
def data(src):
    sets=[Counter(),Counter()]
    for loc,words in groups(src,read(src)):
        if not loc.startswith(('fRos.','f108v.')):
            sets[int(re.match(r'f(\d+)',loc)[1])%2].update(words)
    return sets


def accepted(path,code,free=None):
    for i,(j,k) in enumerate(path):
        if j==free:
            continue
        required=code[j]
        if j==Q and free=='trim':
            # Next output at pointer 2 is fixed. Stop before its first sign.
            head=None
            if i+1<len(path):
                x,_=path[i+1]
                assert x//17==1
                head=POOLS[x][code[x]][0]
            required={'o':0,'k':1}.get(head,2)
        if k!=required:
            return False
    return True


def fit(counts,allow,exclude=None):
    # Binary length selectors, optional binary exception selectors, then
    # continuous path credits. A word can earn at most one unit of credit.
    c=[]
    rows=[]
    cols=[]
    vals=[]
    lower=[]
    upper=[]
    def add(cost=0):
        c.append(cost)
        return len(c)-1
    def constrain(terms,lo,hi):
        for j,v in terms:
            rows.append(len(lower))
            cols.append(j)
            vals.append(v)
        lower.append(lo)
        upper.append(hi)
    x=[[add() for w in pool] for pool in POOLS]
    for row in x:
        constrain([(i,1) for i in row],1,1)
    exc=[add() for pool in POOLS]
    constrain([(i,1) for i in exc],0,int(allow))
    if exclude is not None:
        constrain([(exc[exclude],1)],0,0)
    nbin=len(c)
    for word,n in sorted(counts.items()):
        options=[]
        for path in paths(word):
            z=add(-n)
            options.append((z,1))
            for j,k in sorted(set(path)):
                if len(x[j])>1:
                    constrain([(z,1),(x[j][k],-1),(exc[j],-1)],-np.inf,0)
        if options:
            constrain(options,0,1)
    a=coo_matrix((vals,(rows,cols)),shape=(len(lower),len(c))).tocsc()
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='Unrecognized options detected.*threads')
        opt=milp(c,integrality=np.arange(len(c))<nbin,bounds=Bounds(0,1),
                 constraints=LinearConstraint(a,lower,upper),
                 options={'mip_rel_gap':0.0,'threads':1,'time_limit':45})
    assert opt.success,opt.message
    code=[int(opt.x[row].argmax()) for row in x]
    free=next((j for j,i in enumerate(exc) if opt.x[i]>.5),None)
    score=sum(n for w,n in counts.items() if any(accepted(p,code,free) for p in paths(w)))
    assert abs(opt.fun+score)<1e-4
    print('optimum',allow,score,label(free) if free is not None else '-',flush=True)
    return code,free


def run(out):
    odd=data('zl')[1]
    shortest=[0]*68
    simple=shortest.copy()
    simple[17]=1 # qo
    simple[26]=1 # ka
    records=[]
    for j in range(68):
        gain=sum(n for w,n in odd.items() if any(accepted(p,shortest,j) for p in paths(w))
                 and not any(accepted(p,shortest) for p in paths(w)))
        records.append(dict(contact=label(j),gain=gain))
    print('single exception over shortest',sorted(records,key=lambda r:-r['gain'])[:5],flush=True)
    save(out/'gains.tsv',records)
    fixed=fit(odd,False)
    loose=fit(odd,True)
    cases={'short':(shortest,None),'fixed':fixed,'one':loose,
           'manual':(simple,None),'trim':(simple,'trim'),'freeQ':(simple,Q)}
    codes=[]
    results=[]
    for name,(code,free) in cases.items():
        for j,k in enumerate(code):
            codes.append(dict(model=name,contact=label(j),copy=''.join(POOLS[j][k]),
                              exception=int(j==free or (j==Q and free=='trim'))))
        for src in ('zl','it'):
            for f,counts in enumerate(data(src)):
                ok=unique=with_start=q=0
                for w,n in counts.items():
                    good=[p for p in paths(w) if accepted(p,code,free)]
                    if good:
                        ok+=n
                        unique+=n*(len(good)==1)
                        with_start+=n*(1 in Counter(p[0][0]//17 for p in good).values())
                        q+=n*w.startswith('q')
                row=dict(model=name,src=src,fold='odd' if f else 'even',total=counts.total(),
                         ok=ok,unique=unique,some_start_unique=with_start,
                         qtotal=sum(n for w,n in counts.items() if w.startswith('q')),q=q)
                results.append(row)
                if src=='zl':
                    print(*row.values(),flush=True)
    save(out/'contacts.tsv',codes)
    save(out/'words.tsv',results)
    examples=[]
    for w in 'qokain qokaiin qokeedy qokeey qokedy qokey qotey qotedy qotaiin daiin aiin chedy shedy'.split():
        for p in paths(w) or [()]:
            examples.append(dict(word=w,path=show(p),**{name:int(bool(p) and accepted(p,*case))
                                 for name,case in cases.items()}))
    save(out/'paths.tsv',examples)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
