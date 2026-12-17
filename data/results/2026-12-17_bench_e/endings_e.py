"""Exploratory match on the whole visible prefix through the gallows."""
from paths_e import Path,ROOT,panels,defaultdict,save,np,argparse
from echo import tokens
import re


def compare(words,sample,unique):
    rows=[]
    seen=set()
    by=defaultdict(list)
    for (loc,pos),(page,w,_) in words.items():
        f=page if page=='fRos' else re.match(r'f\d+',page)[0]
        if unique and (w,f) in seen:
            continue
        seen.add((w,f))
        t=tokens(w,'split')
        for i,x in enumerate(t):
            if x not in 'kt':
                continue
            j=i+1
            while j<len(t) and t[j]=='e':
                j+=1
            if j<len(t) and 1<=j-i-1<=3:
                by[tuple(t[:i+1]),j-i-1].append((f,len(t)-j,t[j],loc,pos,w))
    for (key,n),examples in list(by.items()):
        if n!=3:
            continue
        for f,remaining,y,loc,pos,w in examples:
            values={}
            for count in (1,2,3):
                pool=[(r,v) for g,r,v,*_ in by[key,count] if g!=f] if count!=3 else [(remaining,y)]
                if not pool:
                    break
                values['n'+str(count)]=len(pool)
                values['last'+str(count)]=sum(r==1 for r,v in pool)/len(pool)
                values['y'+str(count)]=sum(v=='y' for r,v in pool)/len(pool)
                values['remaining'+str(count)]=sum(r for r,v in pool)/len(pool)
            else:
                rows.append(dict(sample=sample,unique=int(unique),folio=f,loc=f'{loc}.{pos}',
                                 word=w,prefix=''.join(key),**values))
    print(sample,unique,len(rows),len({r['folio'] for r in rows}),len({r['prefix'] for r in rows}))
    for lab in ['last','y','remaining']:
        print(lab,*[round(float(np.mean([r[lab+str(i)] for r in rows])),5) for i in [1,2,3]])
    return rows


def run(out):
    p=panels()
    rows=[]
    for sample in ['agreement','zl','it']:
        for unique in [False,True]:
            rows.extend(compare(p[sample],sample,unique))
    save(out/'endings.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
