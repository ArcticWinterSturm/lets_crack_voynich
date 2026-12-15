"""Enumerate the actual source for each forced start, then filter offsets."""
from collections import Counter,defaultdict
import numpy as np
from laws import devices,derive,unique
from join import shifted


def origins(r):
    # Every singleton starts a new move. Determine the possible preceding
    # ring from all ways to end its three-character prefix at a boundary.
    u = unique(derive(r))
    heads = {w for w,_ in r[1]}
    emit = defaultdict(set)
    endings = defaultdict(set)
    for h in heads:
        for last in range(2):
            for k in range(2):
                for slot,v in enumerate(r[k+3]):
                    w = h+v[int(bool(h))]
                    if not last and k and slot==11 and h:
                        w += "e"
                    if w and "@" not in w:
                        emit[last,w[0]].add((last,k,slot,h,w))
                        endings[last,k].add(w)
    paths = [[{""},{""}]]
    for n in range(1,4):
        z = [set(),set()]
        for (last,k),words in endings.items():
            for w in words:
                if len(w)>=n:
                    z[k].add(w[-n:])
                else:
                    z[k].update(prefix+w for prefix in paths[n-len(w)][last])
        paths.append(z)
    observed = Counter()
    for w,d in u.items():
        choices = set().union(*(emit[last,w[-1]] for last in (0,1) if w[:-1] in paths[3][last]))
        assert len(choices)==1,(w,choices)
        last,k,slot,h,v = choices.pop()
        assert k==last and d==slot%17
        observed[d,last+3,k+3,slot,h,v] += 1
    return observed


def possible(r,slots):
    return [b for b in range(68) if all(not r[1][(j-b)%68][0] for j in slots)]


if __name__=="__main__":
    r,control = devices()
    for name,device in (("drawn",r),("deal",control)):
        print(name,"origins",sorted(origins(device).items()))
        print("empty",sum(not h for h,_ in device[1]))
        for slots in ((4,),(11,),(12,),(11,12),(4,11,12)):
            print("slots",slots,possible(device,slots))
    assert set(origins(r))=={(d,4,4,d,"",c) for d,c in [(4,"m"),(11,"e"),(12,"f")]}
    # Enumerate 68 fixed b directly. For a 4-to-4 move the first offset
    # never enters. Check all possible incoming gaps.
    for b in range(68):
        table = shifted(13,b)
        for d,c in ((4,"m"),(11,"e"),(12,"f")):
            trusted = b in possible(r,[d])
            for s in range(1,136,2):
                actual = any(v==d and w==c and t%2 for _,t,v,w,_ in table[s])
                assert trusted==actual
    print("checked every b and gap")
    rng = np.random.default_rng(152400)
    draws = np.zeros((9999,68),bool)
    idx = np.argsort(rng.random(draws.shape),axis=1)[:,:18]
    np.put_along_axis(draws,idx,True,axis=1)
    for slots in ((11,12),(4,11,12)):
        counts = np.logical_and.reduce([np.roll(draws,-j,axis=1) for j in slots]).sum(1)
        n = len(possible(r,slots))
        print("slots",slots,"actual",n,"mean %.5f"%counts.mean(),"at most actual",sum(counts<=n),
              "of 9999","zero",sum(counts==0),"one",sum(counts==1))
