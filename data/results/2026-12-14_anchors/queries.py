"""Supply the fixed 16-run panel, positive controls and optional custom queries."""
from pathlib import Path
import sys
import re
from atlas import panel
from inputs import deck, stretches, read_atlas, plants
from controls import samples
from plain import letters

if __name__=="__main__":
    deck()
    print(75)
    for book in samples():
        print(letters(book))
    if len(sys.argv)>2:
        for i,word in enumerate(sys.argv[2:]):
            x=word.replace(".","").replace(",","")
            if not re.fullmatch("[a-z]{6,}",x):
                raise ValueError("use at least six unmarked characters")
            print("query"+str(i),x,-1,-1)
    else:
        text=dict(stretches())
        atlas=dict(read_atlas(sys.argv[1]))
        for name,start,walk in plants():
            print(name,"".join(e[3] for e in walk),0,start)
        for k in panel(text,atlas):
            print(k,text[k],-1,-1)
