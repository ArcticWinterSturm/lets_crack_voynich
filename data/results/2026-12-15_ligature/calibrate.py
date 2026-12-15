"""Generate legal connected stretches with known hidden expansions."""
from collections import defaultdict
from functools import lru_cache
import random
import re
from ligature import Paths,selection,RULES,MARK,convert,sites
from join import shifted


class Writer:
    def __init__(self,rng):
        self.rng = rng
        self.table = shifted(13,32)
        self.back = defaultdict(list)
        self.links = defaultdict(list)
        for s,row in self.table.items():
            for e in row:
                self.back[e[1]].append(e)
                self.links[s,e[1]].append(e)
        # Bank of short paths sampled on a legal walk. Each contains the
        # whole hidden form. Retain the state before and after each path.
        self.bank = defaultdict(list)
        pos = 0
        edges = []
        chunks = []
        text = []
        s = 0
        for i in range(160000):
            e = rng.choice(self.table[s])
            s = e[1]
            edges.append(e)
            text.append(e[3])
            chunks.extend([(i,pos)]*len(e[3]))
            pos += len(e[3])
        x = "".join(text)
        self.walk_size = len(x)
        for rule in RULES:
            for m in re.finditer("(?="+rule.replace("X","[ktpf]")+")",x):
                i,base = chunks[m.start()]
                j,_ = chunks[m.start()+len(rule)-1]
                self.bank[rule].append((edges[i:j+1],m.start()-base))

    @lru_cache(maxsize=None)
    def bridges(self,s,t):
        direct = self.links.get((s,t))
        if direct:
            return [(e,) for e in direct]
        return [(e,f) for e in self.table[s] for f in self.links.get((e[1],t),())]

    def make(self,rule,n,count):
        size = n+(len(rule)-3)*count
        rng = self.rng
        for _ in range(1000):
            path,starts = [],[]
            for j in range(count):
                block,k = rng.choice(self.bank[rule])
                if j:
                    choices = self.bridges(path[-1][1],block[0][0])
                    if not choices:
                        break
                    path.extend(rng.choice(choices))
                starts.append(sum(len(e[3]) for e in path)+k)
                path.extend(block)
            slack = size-sum(len(e[3]) for e in path)
            if len(starts)==count and slack>=0:
                break
        else:
            raise RuntimeError((rule,n,count))
        pad = rng.randrange(slack+1)
        before = 0
        while before<pad:
            e = rng.choice(self.back[path[0][0]])
            path.insert(0,e)
            before += len(e[3])
        cut = before-pad
        while sum(len(e[3]) for e in path)<size+cut:
            path.append(rng.choice(self.table[path[-1][1]]))
        assert all(e[1]==f[0] for e,f in zip(path,path[1:]))
        original = "".join(e[3] for e in path)[cut:cut+size]
        residues = [e[2]%17 for e in path for _ in e[3]][cut:cut+size]
        raw = original
        for j in reversed(starts):
            i = j+pad
            raw = raw[:i]+"c"+raw[i+rule.index("X")]+"h"+raw[i+len(rule):]
        assert len(raw)==n and len(MARK.findall(raw))==count
        assert convert(raw,rule).lower()==original
        return raw,residues


if __name__=="__main__":
    rng = random.Random(152200)
    sizes = [(len("".join(p)),len(MARK.findall("".join(p)))) for k,h,l,p,m,t in selection() if t=="B"]
    rng.shuffle(sizes)
    writer = Writer(rng)
    rd = Paths(13,32)
    print("sampled walk",writer.walk_size,"bank",[(rule,len(writer.bank[rule])) for rule in RULES])
    print("100 targets, total length",sum(n for n,k in sizes[:100]),"hidden",sum(k for n,k in sizes[:100]))
    for rule in RULES:
        results = [0]*4
        for n,k in sizes[:100]:
            raw,d = writer.make(rule,n,k)
            true = convert(raw,rule)
            masks = rd.masks(true)
            assert all(m>>d[i]&1 for i,m in zip(sites(true),masks))
            for j,trial in enumerate(RULES):
                results[j] += rd.admits(convert(raw,trial))
        assert results[RULES.index(rule)]==100
        print(rule,results,"unique",results.count(100)==1)
