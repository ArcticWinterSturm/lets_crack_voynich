"""Post hoc repair. Shorten identical output pairs if the first sign alone identifies the slot."""
from gaps import ROOT,SPLIT,test,Path,argparse,read,variant,samples,decode,contains,key,reach,save,csv
from recipe import embedded,collapse
from scan import LEFT,X,RIGHT
from schedule import scheduled,domain
from fixed import solutions


def run(out):
    start=tuple('daiin')+LEFT+X*3+RIGHT
    data={s:samples(variant(read(s),'Xch')) for s in ['zl','it']}
    report=[]
    for h in (1314,2264):
        old=embedded(h)
        new=collapse(old)
        diffs=[(p+1,i+1,x,y) for p in range(4) for i,(x,y) in enumerate(zip(old[p],new[p])) if x!=y]
        print(h,diffs)
        for tag,table in [('base',old),('collapse',new)]:
            v=[[tuple(SPLIT.findall(w)) for w in row] for row in table]
            test(v)
            t=[dict.fromkeys(row,1) for row in v]
            print(h,tag,'six',decode(v,1,-1,start),'next q',contains(v,-1,start+('q',)))
            for src,groups in data.items():
                scores={}
                for (fold,kind),hist in groups.items():
                    scores[fold+'_'+kind]=sum(n for w,n in hist.items() if reach(t,-1,w))
                print(src,scores)
                report.append(dict(h=h,rule=tag,src=src,**scores))
            if h==1314 and tag=='collapse':
                assert diffs==[(4,5,'ii','i')]
                assert len(decode(v,1,-1,start))==22
                assert not contains(v,-1,start+('q',))
    save(out/'double.tsv',report)
    t0,t1=[[dict.fromkeys([tuple(SPLIT.findall(w)) for w in row],1) for row in table]
           for table in (embedded(1314),collapse(embedded(1314)))]
    delta=[]
    for src,groups in data.items():
        for fold in ['odd','even']:
            hist=groups[fold,'word']
            for text,n in hist.items():
                a,b=[bool(reach(t,-1,text)) for t in (t0,t1)]
                if a!=b:
                    delta.append(dict(src=src,fold=fold,word=''.join(text),change=n if b else -n))
            print(src,fold,'gain and loss',*[sum(r['change'] for r in delta if r['src']==src and r['fold']==fold and r['change']*sign>0) for sign in [1,-1]])
    save(out/'delta.tsv',delta)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
