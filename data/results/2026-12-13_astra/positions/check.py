from experiment import dataset,fit,prepare,read,verify,control,message
from readback import shuffled
import numpy as np
plain=message()
for hand in '123':
    v,rows,tags,words,total=dataset(hand,'tall')
    seq,wanted,key=control(v,rows,np.random.default_rng(900+int(hand)),plain[100000:],.05)
    tr=[r for r,(p,l) in zip(seq,tags) if not p%2]
    te=[r for r,(p,l) in zip(seq,tags) if p%2]
    info=[t for t in tags if t[0]%2]
    target=np.concatenate([t for t,(p,l) in zip(wanted,tags) if p%2])
    got=fit(prepare(v,tr))
    score,y=read(*prepare(v,te),got)
    assert got==key
    pos=v@got[:4]%17
    assert np.array_equal(verify([pos[r] for r in te],[got[-1]]*len(te)),y)
    print(hand,got,round(np.mean(y==target),4),round(score,4))
    for mode in ['seam','line','anchor']:
        q=shuffled(te,info,words,v,got,mode)
        print(mode,q)
        assert score>q[-1]
