"""Finite path tests. The first destination is free. The last edge can overrun."""
from collections import defaultdict
from functools import lru_cache

ALL=(1<<68)-1
GRAPHS=(65535,4426,6210)


def okprefix(z,text):
    return z.startswith(text) or text.startswith(z)


class Reader:
    def __init__(self,g):
        self.by=defaultdict(list)
        self.starts=defaultdict(set)
        self.q=set()
        self.graphs={}
        for m in GRAPHS:
            self.graphs[m]=[sum(((1<<17)-1)<<(17*j) for j in range(4) if (m>>(4*i+j))&1) for i in range(4)]
        for s,row in g.items():
            for _,t,d,z,_ in row:
                assert z and "q" not in z[1:]
                self.by[s,z[0]].append((t,d,z))
                if z[0]=="q":
                    self.q.add((t,z))
                for i,c in enumerate(z):
                    self.starts[c].add((t,z[i:]))
        self.q=sorted(self.q)
        for c in self.starts:
            self.starts[c]=sorted(self.starts[c])

    @lru_cache(maxsize=100000)
    def suffix(self,m,s,text):
        # Bit x says the incoming absolute position x admits the suffix.
        result=0
        for t,d,z in self.by[s,text[0]]:
            if not okprefix(z,text):
                continue
            after=ALL if len(z)>=len(text) else self.suffix(m,t,text[len(z):])
            if not after:
                continue
            if m==65535:
                return ALL
            prev=(after>>d)|((after<<(68-d))&ALL)
            for i,allowed in enumerate(self.graphs[m]):
                x=prev&(((1<<17)-1)<<(17*i))
                if x:
                    nxt=((x<<d)&ALL)|(x>>(68-d))
                    nxt&=allowed
                    result|=(nxt>>d)|((nxt<<(68-d))&ALL)
            if result==ALL:
                break
        return result

    @lru_cache(maxsize=50000)
    def fits(self,text,m=65535):
        assert text
        for t,z in (self.q if text[0]=="q" else self.starts[text[0]]):
            if okprefix(z,text) and (len(z)>=len(text) or self.suffix(m,t,text[len(z):])):
                return True
        return False
