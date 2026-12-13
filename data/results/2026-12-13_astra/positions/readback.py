from experiment import dataset,fit,prepare,read,verify,ABC,cost
from collections import defaultdict
import numpy as np

def shuffled(rows,tags,words,v,key,mode,observed=None):
    groups=defaultdict(list)
    flat=np.concatenate(rows)
    cells=[]
    for i,((page,locus),line) in enumerate(zip(tags,rows)):
        for w in line:
            x=words[w]
            cells.append({'line':(i,), 'seam':(page,x[0],x[-1]),'anchor':(page,v[w,0])}[mode])
    for i,cell in enumerate(cells):
        groups[cell].append(i)
    rng=np.random.default_rng(543)
    n=200
    positions=v@key[:4]%17
    mat=np.tile(positions[flat],(n,1))
    for ix in groups.values():
        if len(ix)>1:
            mat[:,ix]=rng.permuted(mat[:,ix],axis=1)
    keep=np.ones(len(flat)-1,dtype=bool)
    keep[np.cumsum(list(map(len,rows)))[:-1]-1]=False
    y=(np.diff(mat,axis=1)[:,keep]+key[-1])%17
    s=prepare(v,rows)[1]
    b=np.where(s,17,np.roll(y,1,axis=1))
    a=np.where(s,17,np.roll(b,1,axis=1))
    values=cost[a,b,y].mean(axis=1)
    if observed is not None:print("strictly above",mode,int((values>observed).sum()))
    return np.quantile(values,[0,.5,1]).round(4)

def run(hand):
    v,rows,tags,words,total=dataset(hand,'tall')
    tr=[r for r,(p,l) in zip(rows,tags) if not p%2]
    te=[r for r,(p,l) in zip(rows,tags) if p%2]
    info=[t for t in tags if t[0]%2]
    key=fit(prepare(v,tr))
    score,y=read(*prepare(v,te),key)
    pos=v@key[:4]%17
    assert np.array_equal(verify([pos[r] for r in te],[key[-1]]*len(te)),y)
    print(hand,key,'train',round(read(*prepare(v,tr),key)[0],4),'held',round(score,4),len(y),'letters',np.bincount(y,minlength=17))
    for mode in ['seam','line','anchor']:
        print(mode,shuffled(te,info,words,v,key,mode,score))
    print(' '.join(''.join(ABC[i] for i in seq) for seq in np.split(y,np.cumsum([len(r)-1 for r in te])[:-1])[:10]),flush=True)
    for demo in ['f66r.54','f75r.38']:
        from data_astra import get_lines
        from experiment import vector
        for _,locus,line in get_lines('5' if demo=='f66r.54' else '2'):
            if locus!=demo:continue
            u=np.array([vector(x,'tall') for name,x in line])
            z=u@key[:4]%17
            print(demo,hand,z,''.join(ABC[i] for i in verify([z],[key[-1]])))
if __name__=='__main__':
    for hand in '123':
        run(hand)
