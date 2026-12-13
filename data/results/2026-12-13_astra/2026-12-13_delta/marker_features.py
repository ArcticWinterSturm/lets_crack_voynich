"""Find out what two separated groups of words in a line share at the surface."""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from flow_data import corpus
from marker_cross import eligible, selected


def features(x):
    units=re.findall(r'ch|sh|.',x)
    c=Counter()
    for n in (1,2,3):
        for i in range(len(units)-n+1):c[''.join(units[i:i+n])]+=1
    return c,len(units)


def row_data(directory):
    labels=[s.split() for s in (directory/'labels').read_text().splitlines()]
    words={l:row for l,first,row in corpus() if first}
    left,right=zip(*(eligible(words[z[0]]) for z in labels))
    lengths=[len(words[z[0]]) for z in labels]
    rows=[line.split()[-1] for line in (directory/'regions').read_text().splitlines() if line.startswith('0 ')]
    return labels,left,right,lengths,rows


def summary(labels,left,right,lengths,rows):
    data=[features(x) for x in rows]
    cnt=Counter()
    for i,(c,_) in enumerate(data):
        if labels[i//2][1]=='0':cnt.update(c.keys())
    names=np.array(sorted(x for x,n in cnt.items() if n>=100))
    matrix=np.array([[c[x]/l for x in names] for c,l in data]).reshape(len(labels),2,-1)
    left_matrix=matrix[:,0]
    right_matrix=matrix[:,1]
    result=defaultdict(lambda:defaultdict(lambda:np.zeros(len(names))))
    counts=Counter()
    for all_pairs,disjoint in selected(labels,left,right):
        for name,options in [('all',all_pairs),('clean',disjoint),('length',[x for x in disjoint if lengths[x[0]]==lengths[x[1]]])]:
            if not options:continue
            i,j=np.array(options).T
            page=labels[i[0]][0].split('.')[0]
            key=(name,labels[i[0]][1])
            score=(left_matrix[i]-left_matrix[j])*(right_matrix[i]-right_matrix[j])
            result[key][page]+=score.mean(axis=0)
            counts[key]+=len(i)
    print('candidates',len(names),'pairs',counts)
    signals={}
    for key,pages in result.items():
        a=np.array(list(pages.values()))
        signals[key]=a.sum(axis=0)/np.maximum(np.sqrt((a**2).sum(axis=0)),1e-12)
    for name in ['clean','length','all']:
        train=signals[name,'0']
        test=signals[name,'1']
        print(name,'discovery then other fold')
        for idx in np.argsort(-train)[:10]:print(names[idx],round(train[idx],3),round(test[idx],3))
    print('individual units, clean and length matched')
    for i,n in enumerate(names):
        if len(n)==1 or n in ('ch','sh'):
            print(n,*[round(signals[g,f][i],3) for g in ['clean','length'] for f in ['0','1']])


if __name__=='__main__':summary(*row_data(Path(sys.argv[1])))
