"""Descriptive within-side checks after inspecting the spelling classifier."""
from collections import defaultdict
from order import ROOT,Path,csv,re,np,argparse,UNITS,C,N,save,BEN,X,segment,sources,Counter

PAT = re.compile(r'(?=(ch|sh|o)(c([ktpf])h|([ktpf])ch))')


def rows():
    def clean(t):
        return not t.uncertain and '?' not in t.written
    alt={line[0].locus:line for line in sources.lines('it',kind='P')}
    for line in sources.lines('zl',kind='P'):
        other=alt.get(line[0].locus,[])
        for i,t in enumerate(line):
            if t.page in ('f57v','f66r') or not clean(t):
                continue
            loc=t.locus+'.'+str(i+1)
            agree=int(i<len(other) and clean(other[i]) and other[i].written==t.written)
            try:
                ws=segment(UNITS,t.written)
            except ValueError:
                ws=[]
            raw=[(m.start()+len(m[1]),m[1],m[3] or m[4],int(m[3] is not None)) for m in PAT.finditer(t.written)]
            local=[]
            for j in range(1,len(ws)):
                if ws[j] in BEN:
                    x=ws[j][1]
                    merged=1
                elif ws[j] in X and j+1<len(ws) and ws[j+1]=='ch':
                    x=ws[j]
                    merged=0
                else:
                    continue
                left=ws[j-1]
                pos=len(''.join(ws[:j]))
                if left in ('ch','sh','o'):
                    local.append((pos,left,x,merged))
                right=ws[j+2-merged] if j+2-merged<len(ws) else '$'
                yield dict(loc=loc,page=t.page,language=t.language or '-',word=t.written,index=pos+1,
                           agreement=agree,readable=1,x=x,left=left,right=right,merged=merged)
            if ws:
                assert local==raw,(local,raw,t.written)
            else:
                for pos,left,x,merged in raw:
                    yield dict(loc=loc,page=t.page,language=t.language or '-',word=t.written,index=pos+1,
                               agreement=agree,readable=0,x=x,left=left,right='?',merged=merged)


def pairs(panel,data):
    groups=defaultdict(lambda:np.zeros((2,2),dtype=int))
    for r in data:
        if r['left'] in ('ch','sh','o'):
            groups[r['page'],r['x'],r['right']][int(r['left']=='o'),r['merged']]+=1
    diffs=Counter()
    n=plus=minus=total=0
    for (page,x,right),m in groups.items():
        a,b=m[0]
        c,d=m[1]
        if (a+b)*(c+d)==0:
            continue
        n+=1
        total+=(a+b)*(c+d)
        plus+=b*c
        minus+=a*d
        folio=re.match('f[0-9]+',page)[0] if page!='fRos' else page
        diffs[folio]+=b*c-a*d
    vals=np.array(list(diffs.values()))
    rng=np.random.default_rng(57604)
    flipped=rng.choice([-1,1],(9999,len(vals)))@vals
    return dict(panel=panel,groups=n,folios=len(vals),pairs=total,expected_direction=plus,reverse=minus,
                positive=int(sum(vals>0)),negative=int(sum(vals<0)),flips=int(sum(flipped>=sum(vals))))


def run(out):
    data=list(rows())
    save(out/'contexts.tsv',data)
    clean=[r for r in data if r['readable']]
    seen=set()
    distinct=[]
    for r in clean:
        k=(r['page'],r['word'])
        if k not in seen:
            distinct.append(r)
            seen.add(k)
    panels={'all':clean,'agreement':[r for r in clean if r['agreement']], 'distinct':distinct,
            'A':[r for r in clean if r['language']=='A'],'B':[r for r in clean if r['language']=='B']}
    save(out/'within.tsv',[pairs(panel,v) for panel,v in panels.items()])
    stats=[]
    for panel,v in list(panels.items())+[('raw',data)]:
        for x in ('all',*X):
            sub=[r for r in v if x=='all' or x==r['x']]
            for left in (['ch','sh','o','ch+sh'] if panel=='raw' else ['ch','sh','o','ch+sh','e','other']):
                use=[r for r in sub if (r['left'] in ['ch','sh'] if left=='ch+sh' else
                     r['left'] not in ['ch','sh','o','e'] if left=='other' else r['left']==left)]
                m=sum(r['merged'] for r in use)
                stats.append(dict(panel=panel,x=x,left=left,n=len(use),merged=m,literal=len(use)-m,
                                  rate=round(m/len(use),6) if use else '-'))
    save(out/'rates.tsv',stats)
    for k in ('ch','sh','o','e'):
        print(k,Counter(r['word'] for r in clean if r['left']==k).most_common(5))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
