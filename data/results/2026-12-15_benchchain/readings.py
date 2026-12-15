"""Sensitivity of the three-stretch argument to transcriptions of its witnesses."""
from itertools import product
from pathlib import Path
from audit_chains import accepts
from chains import chains


if __name__=="__main__":
    table = {r[0]:r[3:] for r in chains()}
    f8 = "f8v.14.2"
    f21 = "f21r.9.1"
    f49 = "f49v.6.1"
    f111 = "f111v.8.1"
    local = Path("../remotefox/cteni/f49v.txt").read_text().splitlines()
    actual = next(r.split("\t")[1] for r in local if r.startswith("f49v.6\t"))
    assert actual.split()==["chotchy","chcthy","cthy","koddy"]
    assert table[f49][1]==["chotchych","y","eykoddy"]
    assert table[f111][1][1].count("okaiinol")==1
    allowed = {}
    for key in (f8,f21,f49,f111):
        letters,parts = table[key]
        options = {"ZL":parts}
        if key==f49:
            options["local_IT"] = [*parts[:2],"ykoddy"]
        if key==f111:
            options["RF"] = [s.replace("okaiinol","okaiinal") for s in parts]
        for tag,x in options.items():
            support = {p for p in product(range(4),repeat=2) if accepts(x,[p[i] for i in letters])}
            allowed[key,tag] = support
            print(key,tag,"kt"," ".join(str(a)+str(b) for a,b in sorted(support)))
    for a,b in product(("ZL","local_IT","omit"),("ZL","RF")):
        result = allowed[f8,"ZL"] & allowed[f21,"ZL"] & allowed[f111,b]
        if a!="omit":
            result &= allowed[f49,a]
        print("f49v",a,"f111v",b,"intersection",sorted(result))
