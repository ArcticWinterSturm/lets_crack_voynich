"""Look for complete lines and all word-aligned spans with the frozen keys."""
from verify import KEY,best
from screen import (ROOT,Path,BASE,LINE,prepare,allowed,save,read,variant,Counter,
                    defaultdict,csv,random,product,argparse)


def groups(src,words):
    fname='tokens.tsv' if src=='zl' else 'tokens_it.tsv'
    runs=defaultdict(list)
    with (ROOT.parents[1]/'corpus'/fname).open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['kind']=='P' and r['page'] not in ('f57v','f66r'):
                loc=r['page']+'.'+r['locus']
                pos=int(r['place'])
                runs[loc].append((pos,words.get((loc,pos),(None,None,None))[1]))
    for loc,pairs in runs.items():
        assert [p for p,w in pairs]==list(range(1,len(pairs)+1))
        if all(w is not None for p,w in pairs):
            yield loc,[w for p,w in pairs]


def spans(words,mode,table,d):
    text,edges=prepare(words)
    switches=allowed(text,edges,mode)
    boundaries={j:i for i,j in enumerate(edges)}
    for first,a in enumerate(edges[:-1]):
        todo={a:{-1:0}}
        while todo:
            i=min(todo)
            start=todo.pop(i)
            if i>a and i in boundaries:
                yield first,boundaries[i],min(start.values())
            if i==len(text):
                break
            for arm,choices in enumerate(table):
                cost=min(start.get(arm,1000),start.get(-1,1000),
                         min(start.values())+1 if i in switches else 1000)
                if cost==1000:
                    continue
                for piece in choices:
                    if text[i:i+len(piece)]==piece:
                        v=todo.setdefault(i+len(piece),{})
                        p=(arm+d)%4
                        v[p]=min(v.get(p,1000),cost)
                        break


def run(out):
    stats=[]
    ledger=[]
    close=[]
    for src in ('zl','it'):
        words=read(src)
        for trans in ['literal','Xch','chX']:
            lines=list(groups(src,variant(words,trans)))
            for name,table,d in [('new',KEY,1),('prior',BASE,-1)]:
                if trans!='literal' and name=='prior':
                    continue
                for mode in ('word','any','q'):
                    if trans!='literal' and mode!='word':
                        continue
                    full=Counter()
                    longest=Counter()
                    count=Counter()
                    total=Counter()
                    for loc,row in lines:
                        scope='target' if loc=='f108v.40' else 'near' if loc.startswith('f108v.') else 'other'
                        n=len(row)
                        total[scope]+=1
                        results=list(spans(row,mode,table,d))
                        hit=[c for a,b,c in results if a==0 and b==n]
                        if hit:
                            full[scope]+=1
                        if scope!='other' and trans=='literal' and name=='new':
                            close.append(dict(src=src,loc=loc,mode=mode,n=n,full=hit[0] if hit else '-',
                                              longest=max([b-a for a,b,c in results]+[0]),words=' '.join(row)))
                        for a,b,c in results:
                            width=b-a
                            count[scope,width]+=1
                            longest[scope]=max(longest[scope],width)
                            if width>=5 and trans=='literal':
                                ledger.append(dict(src=src,table=name,mode=mode,loc=loc,first=a+1,last=b,
                                                   length=width,resets=c,text=' '.join(row[a:b])))
                    for scope in ['target','near','other']:
                        stats.append(dict(src=src,reading=trans,table=name,mode=mode,scope=scope,
                                          lines=total[scope],full=full[scope],longest=longest[scope],
                                          spans5=sum(c for (s,k),c in count.items() if s==scope and k>=5),
                                          spans10=sum(c for (s,k),c in count.items() if s==scope and k>=10)))
                    print(src,trans,name,mode,*list(stats[-1].values())[5:],flush=True)
    save(out/'corpus.tsv',stats)
    save(out/'long.tsv',ledger)
    save(out/'near.tsv',close)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
