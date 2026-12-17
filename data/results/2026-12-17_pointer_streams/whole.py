"""Can integer turns use every whole group of four signs in the inventory?"""
from inventory import (PINK,SIGNS,ROOT,OLD,Path,board,np,Counter,linprog,save,csv,
                       argparse,read,variant,inventory,runs)
from scipy.optimize import milp,LinearConstraint,Bounds


def matrix(arms,letters):
    rows={}
    for row in board(arms,'near'):
        s=tuple(SIGNS[i] for i in row)
        rows.setdefault(tuple(s.count(c) for c in letters),s)
    return np.array(list(rows)).T,list(rows.values())


def run(out):
    letters=sorted(set(SIGNS))
    trials=[]
    proofs=[]
    for src in ['zl','it']:
        words=read(src)
        for trans in ['literal','Xch']:
            h=inventory(runs(variant(words,trans)))
            counts=np.array([h[v,] for v in letters])
            mat,ticks=matrix(PINK,letters)
            n=int(counts.sum())//4
            res=milp(np.ones(len(ticks)),integrality=1,bounds=Bounds(0,np.inf),
                constraints=[LinearConstraint(mat,ub=counts),
                             LinearConstraint(np.ones((1,len(ticks))),n,n)],
                options={'time_limit':5})
            assert res.x is not None
            x=np.rint(res.x).astype(int)
            assert x.sum()==n and min(counts-mat@x)>=0
            print(src,trans,n,'turns',int(counts.sum()),'available',int(sum(x>0)),'combinations',
                  {k:int(v) for k,v in zip(letters,counts-mat@x) if v},flush=True)
            for s,k in zip(ticks,x):
                if k:
                    proofs.append(dict(src=src,reading=trans,signs=' '.join(s),count=k))
            if (src,trans)==('zl','literal'):
                with (OLD/'trials.tsv').open() as f:
                    for row in csv.DictReader(f,delimiter='\t'):
                        arms=tuple(map(int,row['angles'].split(',')))
                        m,_=matrix(arms,letters)
                        r=linprog(-np.ones(m.shape[1])*4,A_ub=m,b_ub=counts,method='highs')
                        assert r.success
                        trials.append(dict(draw=row['draw'],angles=row['angles'],shortfall=round(max(0,float(counts.sum()+r.fun)),4)))
                print('other full relaxations',sum(t['shortfall']==0 for t in trials[1:]),'of 199')
    save(out/'proof.tsv',proofs)
    save(out/'spacing.tsv',trials)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
