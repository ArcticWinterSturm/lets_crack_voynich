"""Supply the wheel, fixed samples and post hoc central positions."""
from plain import rings
from ligature import selection,convert,sites,RULES


if __name__=="__main__":
    r = next(rings())
    for h,_ in r[1]:
        print(h or "-")
    for ring in (3,4):
        for pair in r[ring]:
            for v in pair:
                print(v or "-")
    data = {k:("".join(p),m) for k,h,l,p,m,tag in selection() if tag=="B"}
    print(len(data),16)
    for col in (0,1):
        for rule in RULES:
            for values in data.values():
                print(convert(values[col],rule).lower())
    for key,index in (("f31v.6.1",1),("f87r.2.1",4),("f31v.6.1",2),("f31v.6.1",3)):
        for rule in RULES:
            x = convert(data[key][0],rule).lower()
            print(x,sites(x)[index])
