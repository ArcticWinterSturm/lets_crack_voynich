from box.sources import manuscript
from collections import Counter
import numpy as np
rng=np.random.default_rng(349)
pages=manuscript.pages()
for clean in [False,True]:
    group={}
    for p in pages:
        ls=p.lines()
        item=[]
        for i,line in enumerate(ls):
            for j,w in enumerate(line):
                a=w.readings()
                if clean and (len(a)!=1 or w.uncertain or w.before==',' or j+1<len(line) and line[j+1].before==','):continue
                x=a[0]
                q=x[:1]==('q',)
                x=x[int(q):]
                if x[:2] in [('o','k'),('o','t')]:
                    item.append((i,int(q),x[1],x[2:],w.written))
        v=np.zeros((3,4,2))
        for idx,(i,q,k,t,w) in enumerate(item):
            for j,r,l,u,z in item[:idx]:
                if t==u:continue
                row=q+r
                gap=min(i-j,3)
                v[row,gap]+=int(k==l),1
        if p.name=='f66r':
            if not clean:
                for i,line in enumerate(ls):
                    s=[w for j,q,k,t,w in item if i==j]
                    if len(s)>1:print(line[0].locus,*s)
            continue
        group[p.name]=p.hand,v
    for hand in ['all','1','2','3']:
        a=np.array([v for h,v in group.values() if hand=='all' or hand==h])
        b=a.sum(axis=0)
        print(clean,hand,'same vs 1,2,3+')
        for r in ([0,1,2] if hand=='all' else [1]):
            valid=a[:,r,0,1]*a[:,r,1,1]>0
            c=a[valid,r]
            num=c[:,0,0]*c[:,1,1]-c[:,0,1]*c[:,1,0]
            den=c[:,0,1]*c[:,1,1]
            weight=c[:,0,1]+c[:,1,1]
            ix=rng.integers(0,len(c),(4000,len(c)))
            delta=(num/weight)[ix].sum(1)/(den/weight)[ix].sum(1)
            print(r,len(c),b[r].astype(int).tolist(),(b[r,:,0]/b[r,:,1]).round(3),np.quantile(delta,[.025,.5,.975]).round(3))
