"""How far can any fixed instantaneous reading extend into the actual line?"""
from fixed import ROOT,Path,LEFT,X,RIGHT,solutions,domain,csv,save,argparse,SPLIT
from gaps import read


def run(out):
    target=LEFT+X*3+RIGHT
    for src in ('zl','it'):
        words=read(src)
        w=[v[1] for (loc,pos),v in words.items() if loc=='f108v.40']
        assert w==['daiin','sheeal','qokeedy','qokeedy','qokeedy','qotey','qokeey','qokeey','otedy','qotaiin']
    left=tuple(w[0])
    right=tuple(''.join(w[6:]))
    with (out/'fixed.tsv').open() as f:
        members=sorted({(r['start'],r['g'],int(r['o']),int(r['d']),int(r['h'])) for r in csv.DictReader(f,delimiter='\t')})
    rows=[]
    for rule,g,o,d,h in members:
        dom=domain(rule,g,o,h)
        for j in range(len(left)+1):
            t=left[len(left)-j:]+target
            best=None
            for n in range(len(right)+1):
                sol=next(solutions(dom,d,t+right[:n]),None)
                if sol is None:
                    break
                best=(n,sol)
            if best is None:
                break
            n,(_,path)=best
            rows.append(dict(rule=rule,g=g,o=o,d=d,h=h,left=j,right=n,total=j+n,
                  sequence=''.join(t+right[:n]),skip=path[0][3],tail=len(path[-1][2])-sum(path[-1][3:]),
                  slots=' '.join(str(x+1) for p,x,v,skip,k in path),
                  pieces=' '.join(''.join(v) for p,x,v,skip,k in path)))
    save(out/'extensions.tsv',rows)
    for j in range(6):
        group=[r for r in rows if r['left']==j]
        print(j,len(group),max((r['right'] for r in group),default='-'))
    for r in rows:
        if r['total']==max(z['total'] for z in rows):
            print(r)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
