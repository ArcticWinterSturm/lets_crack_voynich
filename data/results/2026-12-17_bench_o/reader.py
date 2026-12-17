"""Physical targets and deterministic spelling bounds under I575."""
from compare import ROOT,Path,sys,save,Counter,defaultdict,BASE,UNITS,index,panels,argparse
import csv
sys.path.insert(0,str(ROOT.parent/'2026-12-17_bench_contact'))
from contact import ABC,LETTERS,steps,direct,row_for

assert set(UNITS)==set(ABC)
X='ktpf'


def reader(key,h):
    table={}
    with (ROOT.parent/'2026-12-17_bench_contact'/f'key_{key}.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            s=(int(r['start'])-1+h-19)%68
            j=int(r['after'])-1
            p=int(r['spoke'])-1
            assert steps(h-1,0)[0][s][p]==j and LETTERS[p%17]==r['input']
            table[s,r['unit']]=(j,p%17)
    assert len(table)==68*17
    return table


def legal(key,h):
    # Every other row already has a completion. After ch only row 39 matters.
    fixed={'k':(18 if key==1 else 35)-1,'t':36,'p':37,'f':10,'ch':38,'q':52}
    offset=(39-h)%68
    candidates=defaultdict(set)
    for cell in direct(offset,False):
        for p,j,w in cell:
            if w in ('o','e') and j%17 not in {v%17 for v in fixed.values()}:
                if row_for(offset,{**fixed,w:j},False):
                    candidates[w].add(j)
    return candidates


def wheel(out):
    dst=[]
    traces=[]
    for key in (1,2):
        for h in (19,32):
            table=reader(key,h)
            available=legal(key,h)
            for w in ('o','e'):
                assert table[38,w][0] in available[w]
                dst.append(dict(key=key,home=h,unit=w,example=table[38,w][0]+1,
                                possible=' '.join(str(j+1) for j in sorted(available[w])),
                                overlap=' '.join(str(j+1) for j in sorted(available['o']&available['e'])) or '-'))
            for b in ('ch','sh'):
                for x in X:
                    for move in ('o','e'):
                        rows=[]
                        for s in range(68):
                            a,_=table[s,b]
                            j,u=table[a,move]
                            k,v=table[a,x]
                            t,z=table[j,x]
                            end,r=table[t,'ch']
                            assert k==t and end==38 and (u+z-v-(h-1))%17==0
                            rows.append((a,j,v,z,r))
                        def vals(i,letter=False):
                            return ' '.join(LETTERS[v] if letter else str(v+1) for v in sorted(set(r[i] for r in rows)))
                        traces.append(dict(key=key,home=h,previous=b,move=move,x=x,before=vals(0),after=vals(1),
                                           input_before=vals(2,True),input_after=vals(3,True),input_ch=vals(4,True),
                                           changed_position=sum(r[0]!=r[1] for r in rows),
                                           changed_input=sum(r[2]!=r[3] for r in rows)))
    save(out/'destinations.tsv',dst)
    save(out/'traces.tsv',traces)


def conflicts(out):
    bounds=[]
    details=[]
    for panel,words in panels().items():
        g=index(words,BASE)
        for end in ('ch','cho','che'):
            groups=defaultdict(Counter)
            for (p,x,s),rows in g.items():
                if p.endswith(end):
                    for page,locus,loc,m,w in rows:
                        for rule,k in [('X',x),('side_X',(page,x)),('side_X_tail',(page,x,s)),('side_word',(page,p,x,s))]:
                            groups[rule,k][m]+=1
                        details.append(dict(panel=panel,ending=end,loc=loc,word=w,x=x,form=m))
            for rule in ('X','side_X','side_X_tail','side_word'):
                cells=[v for (r,k),v in groups.items() if r==rule]
                bounds.append(dict(panel=panel,ending=end,rule=rule,n=sum(c.total() for c in cells),
                                   benched=sum(c['cXh'] for c in cells),groups=len(cells),
                                   mixed=sum(len(c)>1 for c in cells),errors=sum(min(c['cXh'],c['Xch']) for c in cells)))
    save(out/'bounds.tsv',bounds)
    save(out/'sites.tsv',details)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    out=p.parse_args().out
    wheel(out)
    conflicts(out)
