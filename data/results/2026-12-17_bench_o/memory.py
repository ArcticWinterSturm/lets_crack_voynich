"""Hold o fixed. Compare earlier signs and feasible contacts after q and ch."""
from compare import ROOT,Path,defaultdict,Counter,np,re,product,save,BASE,panels,index,argparse
from reader import direct,row_for,reader


def physics(out):
    dst=[]
    for key in (1,2):
        reset={'k':(18 if key==1 else 35)-1,'t':36,'p':37,'f':10,'ch':38,'q':52}
        for h in (19,32):
            table=reader(key,h)
            for w in ('o','e'):
                reach=[]
                for s in range(68):
                    offset=(s+1-h)%68
                    opts={j for cell in direct(offset,False) for p,j,unit in cell if unit==w}
                    ok={j for j in opts if j%17 not in {v%17 for v in reset.values()}
                        and row_for(offset,{**reset,w:j},False)}
                    assert table[s,w][0] in ok
                    reach.append(ok)
                def show(vals):
                    return ' '.join(str(v+1) for v in sorted(vals)) or '-'
                q,ch=reach[52],reach[38]
                dst.append(dict(key=key,home=h,unit=w,after_q=show(q),after_ch=show(ch),
                                common=show(q&ch),all_starts=show(set.intersection(*reach)),
                                equal_position=len(q&ch),equal_input=sum(a%17==b%17 for a,b in product(q,ch)),
                                pairs=len(q)*len(ch),example_q=table[52,w][0]+1,example_ch=table[38,w][0]+1))
    save(out/'reach.tsv',dst)


def spelling(out):
    stats,ledger=[],[]
    for name,panel in panels().items():
        g=defaultdict(list)
        for (p,x,s),rows in index(panel,BASE).items():
            if p in ('o','qo','cho','sho'):
                for r in rows:
                    g[r[0],x,s,p].append(r)
        for base,new in [('o','cho'),('o','sho'),('o','cho+sho'),('qo','cho'),('qo','cho+sho'),('o','qo')]:
            cells=[]
            folios=Counter()
            for (page,x,s,p),a in g.items():
                if p!=base:
                    continue
                b=[r for token in new.split('+') for r in g.get((page,x,s,token),[])]
                if not b:
                    continue
                m=sum(r[3]=='cXh' for r in a)
                n=sum(r[3]=='cXh' for r in b)
                plus=(len(a)-m)*n
                minus=m*(len(b)-n)
                cells.append([len(a),len(b),m,n,plus,minus,len(a)*len(b),int(plus>minus),int(plus<minus)])
                f=re.match('f[0-9]+',page)[0] if page!='fRos' else page
                folios[f]+=plus-minus
                if '+' not in new:
                    for r,t in product(a,b):
                        ledger.append(dict(sample=name,base=base,new=new,page=page,x=x,suffix=s or '$',
                                           first=r[2],word=r[4],second=t[2],word2=t[4],
                                           delta=int(t[3]=='cXh')-int(r[3]=='cXh')))
            la,lb,m,n,plus,minus,pairs,up,down=map(sum,zip(*cells)) if cells else (0,)*9
            vals=np.array(list(folios.values()),dtype=int)
            null=np.random.default_rng(578).choice([-1,1],(9999,len(vals)))@vals
            stats.append(dict(sample=name,base=base,new=new,groups=len(cells),n1=la,n2=lb,merged1=m,merged2=n,
                              forward=plus,reverse=minus,tie=pairs-plus-minus,more=up,less=down,
                              folios=len(vals),positive=sum(vals>0),negative=sum(vals<0),
                              two_tail=int(sum(abs(null)>=abs(sum(vals))))))
    save(out/'memory.tsv',stats)
    save(out/'memory_pairs.tsv',ledger)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    out=p.parse_args().out
    physics(out)
    spelling(out)
