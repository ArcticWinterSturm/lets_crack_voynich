"""Supply the unmodified slot readings and the two nested observations."""
import sys
from inputs import stretches
from plain import rings

if __name__=="__main__":
    r=next(rings())
    for h,_ in r[1]:
        print(h or "-")
    for k in (3,4):
        for pair in r[k]:
            for v in pair:
                print(v or "-")
    x=dict(stretches())["f111r.17.1"]
    assert x[32:50]=="keeycheykalchekeed" and len(x)==65
    if sys.argv[1:]==["swap"]:
        assert x[36:43]=="cheykal"
        x=x[:36]+"kalchey"+x[43:]
    else:
        assert len(sys.argv)==1
    print(x)
