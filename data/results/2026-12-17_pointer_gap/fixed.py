"""Find a single length per arm and slot by backtracking on the whole flank."""
from scan import ROOT,Path,X,LEFT,RIGHT,save,argparse,product
from gaps import SIGNS,Counter,decode,key,test,write,csv,details,raw_cells,N,contains,SPLIT
from envelope import flexible


def domain(rule,g,o,h):
    result=[]
    for p in range(4):
        starts,_=raw_cells(details(h,g,o,p),rule)
        tri=[tuple(SIGNS[(j+a)%N] for a in range(3)) for j in starts]
        c=Counter(w[:n] for w in tri for n in (1,2,3))
        choices=[[w[:n] for n in (1,2,3) if c[w[:n]]==1] for w in tri]
        assert all(choices)
        result.append(choices)
    return result


def solutions(dom,d,text):
    # Choose the code once at the first use of (arm, slot).
    choices={}
    path=[]
    def visit(i,p):
        if i==len(text):
            yield dict(choices),tuple(path)
            return
        for x,pool in enumerate(dom[p]):
            slot=(p,x)
            fixed=slot in choices
            for w in ([choices[slot]] if fixed else pool):
                for left in (range(len(w)) if i==0 else (0,)):
                    n=min(len(w)-left,len(text)-i)
                    if text[i:i+n]!=w[left:left+n]:
                        continue
                    choices[slot]=w
                    path.append((p,x,w,left,n))
                    yield from visit(i+n,(p+d)%4)
                    path.pop()
                    if not fixed:
                        del choices[slot]
    for p in range(4):
        yield from visit(0,p)


def complete(dom,given):
    return [[given.get((p,x),pool[0]) for x,pool in enumerate(row)] for p,row in enumerate(dom)]


def run(out):
    rows=[]
    full=LEFT+X*3+RIGHT
    by=Counter()
    with (out/'possible.tsv').open() as f:
        for record in csv.DictReader(f,delimiter='\t'):
            rule,g=record['start'],record['g']
            o,d,h=[int(record[k]) for k in ('o','d','h')]
            dom=domain(rule,g,o,h)
            for tag,text in [('triple',X*3),('left',LEFT+X*3),('right5',X*3+RIGHT),('both5',full)]:
                if int(record['interior' if tag=='triple' else tag])==0:
                    continue
                it=solutions(dom,d,text)
                first=next(it,None)
                if first is None:
                    continue
                by[rule,tag]+=1
                if tag!='both5':
                    continue
                for given,path in [first,*it]:
                    t=complete(dom,given)
                    assert contains(t,d,text)
                    pieces=[w for p,x,w,left,n in path]
                    seq=write(t,path[0][0],d,[x for p,x,w,left,n in path])
                    assert seq[path[0][3]:][:len(text)]==text
                    assert decode(t,path[0][0],d,seq)==[x for p,x,w,left,n in path]
                    rows.append(dict(start=rule,g=g,o=o,d=d,h=h,first=path[0][0]+1,
                         skip=path[0][3],tail=len(seq)-len(text)-path[0][3],
                         slots=' '.join(str(x+1) for p,x,w,left,n in path),
                         pieces=' '.join(''.join(w) for w in pieces),
                         extensions=sum(w!=dom[p][x][0] for (p,x),w in given.items())))
    print(by)
    print('solutions',len(rows))
    if rows:
        rows.sort(key=lambda r:(r['extensions'],r['skip']+r['tail']))
        save(out/'fixed.tsv',rows)
        for r in rows[:2]:
            print(r)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
