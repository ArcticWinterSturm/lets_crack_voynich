"""Sensitivity of the three witnesses to a drawing boundary and one adjacent e."""
from ast import literal_eval
from itertools import product
from pathlib import Path
import re
from chains import chains
from audit_chains import accepts

here = Path(__file__).resolve().parent
f8,f21,f111 = names = ("f8v.14.2","f21r.9.1","f111v.8.1")
informative = [line.split()[0] for line in (here/"audit_chains_run.txt").read_text().splitlines()
               if " separate " in line]
assert len(informative)==7 and set(names)<=set(informative)
table = {r[0]:r[3:] for r in chains() if r[0] in informative}
assert all(set(seq)<={0,1} for seq,_ in table.values())


def feasible(key,parts):
    return {p for p in product(range(4),repeat=2)
            if accepts(parts,[p[i] for i in table[key][0]])}


def report(name,tag,parts):
    local = feasible(name,parts)
    combined = local.intersection(*(feasible(k,table[k][1]) for k in names if k!=name))
    print(name,tag,"locally",len(local),"joint",sorted(combined))


for name in names:
    letters,parts = table[name]
    print(name,letters,parts)
    report(name,"unchanged",parts)
    for i in range(1,len(parts)):
        alt = parts.copy()
        alt[i] = alt[i][1:] if alt[i].startswith("e") else "e"+alt[i]
        report(name,f"toggle_e_after_{i}",alt)

line = next(v for v in Path("ZL3b-n.txt").read_text().splitlines() if v.startswith("<f8v.14,"))
before,after = line.split()[1].split("<->")
assert after.startswith("shol.kol.char.") and before=="shor.okol.lokaiin"
assert table[f8][1][0]=="kolchar"
for tag,start in [("after_stem","shol"),("through_stem",before.replace(".","")+"shol")]:
    parts = table[f8][1].copy()
    parts[0] = start+parts[0]
    report(f8,tag,parts)

for line in (here/"chains_run.txt").read_text().splitlines():
    m = re.match(r"^(hand|within) conditional survivors (\[.*\]) null",line)
    if m:
        hist = dict(literal_eval(m[2]))
        assert sum(hist.values())==999
        print(m[1],"at most two",sum(n for v,n in hist.items() if v<=2),
              "nonempty",999-hist.get(0,0))

owner = next(v for v in Path("../remotefox/cteni/f49v.txt").read_text().splitlines()
             if v.startswith("f49v.6\t"))
assert owner.split("\t")[1].split()==["chotchy","chcthy","cthy","koddy"]
local = {name:parts.copy() for name,(_,parts) in table.items()}
assert local["f49v.6.1"]==["chotchych","y","eykoddy"]
local["f49v.6.1"][2]="ykoddy"
for key in [None,*names]:
    compatible = set(product(range(4),repeat=2))
    for name,p in local.items():
        parts = p.copy()
        if name==key:
            assert table[key][0][0]==1 and parts[1].startswith("ey")
            parts[1] = parts[1][1:]
        compatible &= feasible(name,parts)
    print("seven with local f49v.6, drop first e after cth on",key,
          "all",sorted(compatible),"distinct",sorted((a,b) for a,b in compatible if a!=b))
