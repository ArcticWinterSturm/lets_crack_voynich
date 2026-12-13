import ctypes as ct
import sys
import numpy as np
from data_astra import ROOT,ABC,build,lat,plant,steps,message
from delta_vm import verify
fit=ct.CDLL(str(ROOT/'search.so')).fit
I=ct.c_int
P=np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')
fit.argtypes=[I,I,P,P,np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS'),P,I,I]
fit.restype=ct.c_double
un,bi,tri=lat()
cost=np.zeros((18,18,17))
cost[:17,:17]=tri
cost[17,:17]=bi
cost[17,17]=un
def matrix(data):
    x=np.ascontiguousarray(np.vstack(data),dtype=np.int32)
    starts=np.zeros(len(x),dtype=np.int32)
    starts[np.cumsum([0]+[len(a) for a in data[:-1]])]=1
    return x,starts

def search(data,tries,seed):
    x,s=matrix(data)
    key=np.zeros(x.shape[1],dtype=np.int32)
    score=fit(*x.shape,x,s,cost,key,tries,seed)
    assert abs(score-eval_key(data,key)[0]*len(x))<0.01
    return key

def eval_key(data,key):
    x,s=matrix(data)
    y=x@key%17
    b=np.where(s,17,np.roll(y,1))
    a=np.where(s,17,np.roll(b,1))
    return cost[a,b,y].mean(),y

def run(hand,seed,err,tries):
    units,rows,info,words=build(hand)
    raw=message()
    train=np.array([i%2==0 for i,l in info])
    rows,wanted,key=plant(units,rows,raw[seed*321:],np.random.default_rng(seed),err)
    data=steps(units,rows)
    trainset=[a for i,a in enumerate(data) if train[i]]
    test=[a for i,a in enumerate(data) if not train[i]]
    target=np.concatenate([a for i,a in enumerate(wanted) if not train[i]])
    found=search(trainset,tries,seed)
    val,pred=eval_key(test,found)
    ref,oracle=eval_key(test,key)
    print(hand,seed,err,'oracle',round(ref,3),round(np.mean(oracle==target),3),'found',round(val,3),round(np.mean(pred==target),3),''.join(ABC[x] for x in pred[:60]),flush=True)
    pos=units@found[:-1]%17
    cases=[pos[line] for i,line in enumerate(rows) if not train[i]]
    assert np.array_equal(verify(cases,[found[-1]]*len(cases)),pred)
if __name__=='__main__':
    for err in (0,.05):
        for seed in range(3):
            run('2',seed,err,int(sys.argv[1]))
