"""Perturb the arm spacing, relax the order or omit arms pointing into gaps."""
from pointer import (A,ALL,PINK,HIT,NEAR,SIGNS,Q,N,HERE,Index,Path,np,read,save,
                     settings,sites,solve,options,product,argparse,Counter)
import random


def plant():
    rng=random.Random(581)
    for arms in (PINK,ALL):
        for kind,mode in [('near','one'),('near','forward'),('near','free'),('hit','forward'),('skip2','free')]:
            data=[]
            for row,turn in settings(arms,kind,mode).items():
                assert tuple((NEAR if kind=='near' else HIT)[(i+turn)%A] for i in arms)==row
                target=next(i for i,j in enumerate(row) if any('q' in w for w in options(j,mode)))
                blocks=[]
                for i,j in enumerate(row):
                    if j==-1:
                        blocks.append(())
                        continue
                    # Independent generation, using circular slices.
                    pool=[]
                    for d in [1,-1] if mode=='free' else [1]:
                        line=tuple(SIGNS[(j+step*d)%N] for step in range(-2,3))
                        for size in range(1,2 if mode=='one' else 4):
                            for cut in range(size if mode=='free' else 1):
                                w=line[2-cut:2-cut+size]
                                if i!=target or 'q' in w:
                                    pool.append(w)
                    blocks.append(rng.choice(pool))
                if rng.randrange(2):
                    blocks.reverse()
                split=rng.randrange(len(arms))
                seq=sum(blocks[split:]+blocks[:split],())
                for i,s in enumerate(seq):
                    if s=='q':
                        data.append(('-',turn,i,seq[:i][::-1],seq[i+1:]))
            ix=Index(data)
            assert ix.full and solve(ix,arms,kind,mode)[0]==ix.full
            print('plant',len(arms),kind,mode,len(data))


def run(out):
    plant()
    ix=Index(sites(read('zl')))
    rows=[]
    for arms in [PINK,ALL]:
        for order,kind in [('round','skip'+str(n)) for n in range(1,len(arms)+1)]+(
                [('any','near'),('round','near')] if arms==PINK else [('round','near')]):
            mask,n=solve(ix,arms,kind,'free',order)
            rows.append(dict(arms=len(arms),order=order,kind=kind,settings=n,sites=len(ix.sites),hits=mask.bit_count()))
            print(*rows[-1].values())
    save(out/'relax.tsv',rows)
    # Jitter three arms about a right-angled cross. Keep the first arm fixed.
    rng=random.Random(1581)
    trials=[]
    for i in range(200):
        arms=PINK if i==0 else (PINK[0],)+tuple((PINK[0]+900*j+rng.randint(-100,100))%A for j in range(1,4))
        mask,n=solve(ix,arms,'near','free')
        trials.append(dict(draw=i,angles=','.join(map(str,arms)),settings=n,hits=mask.bit_count()))
    save(out/'trials.tsv',trials)
    a=np.array([r['hits'] for r in trials])
    print('observed',a[0],'as high',sum(a[1:]>=a[0]),'of 199, other min median max',
          min(a[1:]),np.median(a[1:]),max(a[1:]))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
