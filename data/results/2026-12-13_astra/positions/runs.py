from analysis.lavice import neighbour_wheel_steps as m
from itertools import permutations
from math import isclose, factorial
from collections import Counter

def counts(adj):
    n=len(adj)
    pairs=sum(i+1 in a for i,a in enumerate(adj))
    runs=[i for i in range(n-3) if all(j+1 in adj[j] for j in range(i,i+3))]
    paths=sum((len(a)-1)*(len(adj[j])-1)-len(a & adj[j]) for a in adj for j in a)
    return Counter(pair=pairs,windows=len(runs),expected=paths/(n*(n-1)*(n-2)) if n>=4 else 0),runs

def check(adj):
    n=len(adj)
    total=sum(all(p[i+1] in adj[p[i]] for i in range(3)) for p in permutations(range(n),4))
    assert isclose(counts(adj)[0]['expected'],total*(n-3)*factorial(n-4)/factorial(n))

def study(doc):
    total=Counter()
    checks=0
    for line,loc,words in zip(doc.lines,doc.loci,doc.written):
        n=len(line)
        total.update(pairs=max(0,n-1),windows=max(0,n-3))
        edges=[(i,j,m.pair_distance(line[i],line[j])[0]) for i in range(n) for j in range(i)]
        for kind in ['strict','inclusive','qok']:
            adj=[set() for _ in line]
            for i,j,dist in edges:
                if kind=='qok':
                    yes=all(line[k][0][:3]==('q','o','k') for k in (i,j))
                else:
                    yes=int(kind=='strict')<=dist<=2
                if yes:
                    adj[i].add(j)
                    adj[j].add(i)
            stats,runs=counts(adj)
            if 4<=n<=7 and checks<60:
                check(adj)
                checks+=1
            total.update({kind+'_'+k:v for k,v in stats.items()})
            if runs and (loc.startswith('f66r.') or kind=='qok'):
                for i in runs:print(kind,loc,*words[i:i+4])
    assert total['strict_pair']==len(m.neighbouring(doc)[2])
    print(doc.name,checks,{k:round(v,3) for k,v in total.items()})
sources=m.sources.Sources()
for doc in m.manuscript_docs(sources)[0].values():study(doc)
study(m.doc_of_text('all',sources.pages(),None))

from itertools import groupby
sources=m.sources.Sources()
doc=m.doc_of_text('parts',sources.pages(),None)
doc.lines=[]
doc.loci=[]
doc.written=[]
for line in sources.pages().lines():
    for part,it in groupby(line,key=lambda w:w.part):
        segment=list(it)
        doc.lines.append([w.readings() for w in segment])
        doc.loci.append(segment[0].locus)
        doc.written.append([w.written for w in segment])
study(doc)
