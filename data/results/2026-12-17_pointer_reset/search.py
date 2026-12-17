"""Find a common code for the whole line and minimize pointer changes."""
from screen import (ROOT,Path,BASE,LINE,USED,prepare,allowed,domain,complete,save,argparse,
                    csv,Counter,defaultdict,product,random,flexible,FULL)
from gaps import test,write


def paths(dom,d,text,reset,fixed=None,start=None,budget=100):
    n=len(text)
    options=[[[] for p in range(4)] for i in text]
    for i in range(n):
        for p,row in enumerate(dom):
            for x,group in enumerate(row):
                for w in group:
                    if text[i:i+len(w)]==w:
                        options[i][p].append((p,x,w))
    # Minimum further cost if repeated visits could use different lengths.
    inf=1000
    lower=[[inf]*4 for _ in text]+[[0]*4]
    for i in range(n-1,-1,-1):
        for p,row in enumerate(options[i]):
            for _,x,w in row:
                lower[i][p]=min(lower[i][p],lower[i+len(w)][(p+d)%4])
        if i in reset:
            via=1+min(lower[i])
            lower[i]=[min(c,via) for c in lower[i]]
    given=dict(fixed or {})
    path=[]
    best=(budget+1,0)
    result=None
    def visit(i,p,cost,changed):
        nonlocal best,result
        if (cost+lower[i][p],changed)>=best:
            return
        if i==n:
            best=cost,changed
            result=best,tuple(path),dict(given)
            return
        for arm in ([p]+[j for j in range(4) if j!=p] if i in reset else [p]):
            extra=int(p!=arm)
            if cost+extra>best[0]:
                continue
            for _,x,w in options[i][arm]:
                s=(arm,x)
                old=given.get(s)
                if old is not None and old!=w:
                    continue
                add=int(old is None and w!=BASE[arm][x])
                given[s]=w
                path.append((i,arm,x,w,extra))
                visit(i+len(w),(arm+d)%4,cost+extra,changed+add)
                path.pop()
                if old is None:
                    del given[s]
    for p in range(4) if start is None else [start]:
        visit(0,p,0,0)
    return result


def verify(t,d,text,path):
    test(t)
    buf=()
    prev=None
    for i,p,x,w,jump in path:
        assert i==len(buf) and (prev is None or jump==int(prev!=p))
        assert w==t[p][x]
        buf+=w
        prev=(p+d)%4
    assert buf==text


def report(result,given0,dom,d,text,edges):
    if not result:
        return None
    (cost,changes),path,given=result
    t=complete(dom,given)
    verify(t,d,text,path)
    return dict(cost=cost,edits=changes if given0 is not None else "-",first=path[0][1]+1,
               resets=' '.join(str(i) for i,p,x,w,r in path if r) or '-',
               boundary=sum(i in edges for i,p,x,w,r in path if r),
               arms=''.join(str(p+1) for i,p,x,w,r in path),
               slots=' '.join(str(x+1) for i,p,x,w,r in path),
               pieces=' '.join(''.join(w) for i,p,x,w,r in path))


def relax_budget(table,d,text,budget):
    # dp[i][k][p] contains marks reachable with at most k jumps.
    dp=[[[0]*4 for _ in range(budget+1)] for i in range(len(text)+1)]
    dp[0]=[[FULL]*4 for k in range(budget+1)]
    for i in range(len(text)):
        for k in range(budget+1):
            jump=0
            if k:
                for bits in dp[i][k-1]:
                    jump|=bits
            for p,b in enumerate(dp[i][k]):
                if not (b|jump):
                    continue
                for n in range(1,min(3,len(text)-i)+1):
                    dp[i+n][k][(p+d)%4]|=(b|jump)&table[p].get(text[i:i+n],0)
    return [a|b|c|z for a,b,c,z in dp[-1]]


def run(out):
    text,edges=prepare(LINE)
    rows=[]
    relaxation={}
    totals=Counter()
    for r in csv.DictReader((out/'hits.tsv').open(),delimiter='\t'):
        rule,g,o,d,h,mode=r['start'],r['g'],int(r['o']),int(r['d']),int(r['h']),r['mode']
        if mode=='any':
            id_=(rule,g,o,d)
            if id_ not in relaxation:
                relaxation[id_]=relax_budget(flexible(rule,g,o)[1],d,text,3)
            for k,mask in enumerate(relaxation[id_]):
                totals[k]+=int(mask>>h&1)
            if not (relaxation[id_][-1]>>h&1):
                continue
        dom=domain(rule,g,o,h)
        sol=paths(dom,d,text,allowed(text,edges,mode),budget=3 if mode=="any" else 10)
        if mode!='any':
            print(rule,g,o,d,h,mode,report(sol,None,dom,d,text,edges),flush=True)
        if sol:
            verify(complete(dom,sol[2]),d,text,sol[1])
            rows.append(dict(rule=rule,g=g,o=o,d=d,h=h,mode=mode,cost=sol[0][0],
                             resets=' '.join(str(i) for i,p,x,w,j in sol[1] if j),
                             pieces=' '.join(''.join(w) for i,p,x,w,j in sol[1])))
    print("relaxed at most",totals)
    print(Counter((r['mode'],r['cost']) for r in rows))
    if rows:
        save(out/'consistent.tsv',rows)
        for r in sorted(rows,key=lambda r:r['cost'])[:3]:
            print(r)
    dom=domain('pair','fixed',1,1314)
    prior={s:BASE[s[0]][s[1]] for s in USED}
    for mode in ('q','word','any'):
        for n in (8,10):
            t=text[:edges[n]]
            sol=paths(dom,-1,t,allowed(t,edges[:n+1],mode),prior,1)
            print('keepsix',mode,n,report(sol,prior,dom,-1,t,edges))
            if sol:
                print([(p+1,x+1,''.join(BASE[p][x]),''.join(w)) for (p,x),w in sol[2].items() if BASE[p][x]!=w])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
