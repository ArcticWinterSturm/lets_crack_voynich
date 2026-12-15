"""Audit the link between clipped characters, score memory and move identities."""
from pathlib import Path
from collections import defaultdict,deque
import math
import sys
import numpy as np
from model import Memory,targets
from plain import rings
from join import shifted
from reference import panels
from check_budget import load,moment,excludes

r = next(rings())
g = shifted(15,52)
forms = {w for w in targets() if w.endswith("tee")}
m = Memory(forms)
prefixes = {w[:i] for w in forms for i in range(4)}


def suffix(x):
    return max((z for z in prefixes if x.endswith(z)),key=len)


def audit():
    # Keep raw prefixes of the pattern language (no minimized states).
    # Construct every possible starting clip on a first edge.
    seen = set()
    for s,edges in g.items():
        check = set()
        for d in range(68):
            gap,i = divmod(s,2)
            for k in (0,1):
                slot = (d+(i-k)*gap)%68
                head = r[1][(d-(15,52)[i])%68][0]
                string = head+r[k+3][slot][bool(head)]
                if i==0 and k==1 and head and slot==11:
                    string += "e"
                if string and "@" not in string:
                    to = ((gap+slot*(2*k-1))%68)*2+k
                    check.add((to,d,string))
        assert len(edges)==len(check) and check=={(t,d,w) for _,t,d,w,_ in edges}
        for _,t,d,w,_ in edges:
            for j in range(len(w)):
                assert not any(w[i:i+4] in forms for i in range(j,len(w)-3))
                seen.add((t,suffix(w[j:])))
    todo = deque(seen)
    count = hits = 0
    while todo:
        s,p = todo.popleft()
        rep = m.rep[m.state(p)]
        for _,t,d,w,_ in g[s]:
            text = p+w
            h = [j for j in range(3,len(text)) if text[j-3:j+1] in forms]
            assert bool(h)==(rep in m.hit and w=="e")
            if h:
                assert len(h)==1 and w=="e" and d==11 and s%2==t%2==1
                hits += 1
            q = suffix(text)
            assert m.state(q)==m.state(rep+w)
            if (t,q) not in seen:
                seen.add((t,q))
                todo.append((t,q))
            count += 1
    print("verified states",len(seen),"transitions",count,"trigger edges",hits)


if __name__=="__main__":
    audit()
    root = Path(sys.argv[1])
    data = load(root)
    lengths = [len("".join(p)) for rows in panels().values() for _,_,p in rows]
    M = moment(data,lengths)
    # Independent lower and upper integer checks on the final comparison.
    assert excludes(573,26108,M) and not excludes(573,26109,M)
    print("two-step log moment %.9f"%math.fsum(math.log(int(data[n,2])/10**12) for n in lengths))
    print("boundary 26108 / 26109 verified by integer comparison")
