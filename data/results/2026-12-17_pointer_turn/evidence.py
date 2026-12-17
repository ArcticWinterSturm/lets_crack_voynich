"""Frozen selections on both transcriptions, tracking the cause of adjacent e marks."""
from turn import (ROOT,PINK,M,A,SIGNS,save,argparse,Path,np,random,labels,csv,Counter,
                  defaultdict,samples,read,variant,reach,code,SPLIT,re)
from instant import instant


def winners():
    found=[]
    for f in ['turn','instant']:
        with (ROOT/(f+'.tsv')).open() as stream:
            rows=list(csv.DictReader(stream,delimiter='\t'))
        group=defaultdict(list)
        for r in rows:
            g='static' if int(r['advance'])==0 and r['family']!='any' else r['family']
            if f=='instant':
                g='instant'
            group[g,r['pieces']].append(r)
        for (g,m),candidates in group.items():
            r=max(candidates,key=lambda r:(int(r['odd_run']),int(r['odd_word'])))
            found.append((g,m,r['family'],int(r['copy']),int(r['home']),int(r['advance']),int(r['even_run'])))
    return found


def table(g,o,h,mode):
    result=[]
    for p in range(4):
        t=defaultdict(set)
        for x,group in enumerate(labels(h,g,o,p,'forward' if mode=='mixed' else mode)):
            for w in group:
                t[w].add(x)
        if mode=='mixed':
            t={w:v for w,v in t.items() if len(v)==1}
        result.append(t)
    return result


def active(t,d):
    return [dict.fromkeys(v,1) for v in t]


def paths(t,d,text,first,stop):
    # State includes previous input only at a cut inside the marked run.
    dp=[set() for _ in range(len(text)+1)]
    dp[0]={(p,-1,False,False) for p in (range(4) if d else (0,))}
    for j in range(len(text)):
        for p,prior,cut,same in dp[j]:
            for end in range(j+1,min(len(text),j+3)+1):
                letters=t[p].get(text[j:end],())
                if not letters:
                    continue
                internal=first<j<stop
                if first<end<stop or internal:
                    for x in letters:
                        dp[end].add(((p+d)%4,x if first<end<stop else -1,cut or internal,
                                     same or (internal and x==prior)))
                else:
                    dp[end].add(((p+d)%4,-1,cut,same))
    return {(cut,same) for p,x,cut,same in dp[-1]}


def instances(words):
    sites=Counter()
    for (loc,pos),(page,w,_) in words.items():
        m=re.match('f([0-9]+)',page)
        if not m or int(m[1])%2:
            continue
        seq=tuple(SPLIT.findall(w))
        for i,s in enumerate(seq):
            if s not in ('k','t'):
                continue
            j=i+1
            while j<len(seq) and seq[j]=='e':
                j+=1
            if j-i in (3,4):
                sites[seq,i+1,j]+=1
    return sites


def run(out):
    toy=[{('k',):{0},('e',):{1}}]*4
    assert paths(toy,1,tuple('keee'),1,4)=={(True,True)}
    alt=[{('k',):{0},('e',):{p+1}} for p in range(4)]
    assert paths(alt,1,tuple('keee'),1,4)=={(True,False)}
    assert paths([{tuple('kee'):{0}}]*4,1,tuple('kee'),1,3)=={(False,False)}
    rows=[]
    runs=[]
    for src in ['zl','it']:
        words=read(src)
        for trans in ['Xch','literal','chX']:
            selected=variant(words,trans)
            data=samples(selected)
            tests=instances(selected)
            for tag,m,g,o,h,d,expected in winners():
                t=table(g,o,h,m)
                a=active(t,d)
                counts=data['even','run']
                success=sum(n for x,n in counts.items() if reach(a,d,x))
                upper=sum(n for x,n in counts.items() if all(s in SIGNS for s in x))
                assert success<=upper
                if src=='zl' and trans=='Xch':
                    assert success==expected
                rows.append(dict(source=src,trans=trans,model=tag,pieces=m,g=g,offset=o,h=h,d=d,
                                 total=counts.total(),alphabet=upper,admitted=success))
                stats={2:Counter(),3:Counter()}
                for (seq,i,j),n in tests.items():
                    r=paths(t,d,seq,i,j)
                    assert bool(r)==bool(reach(a,d,seq))
                    stats[j-i].update(dict(total=n,accepted=n*bool(r),one_possible=n*((False,False) in r),
                        split_required=n*(bool(r) and (False,False) not in r),
                        repeat_possible=n*((True,True) in r),repeat_required=n*(r=={(True,True)})))
                for size,c in stats.items():
                    runs.append(dict(source=src,trans=trans,model=tag,pieces=m,n=size,**c))
                    if (src,trans)==('zl','Xch'):
                        print(tag,m,size,success,*c.values(),flush=True)
    save(out/'evidence.tsv',rows)
    save(out/'repetition.tsv',runs)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
