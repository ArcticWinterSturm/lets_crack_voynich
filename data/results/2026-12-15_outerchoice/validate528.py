"""Post hoc independent verification of the exceptional R row."""
from pathlib import Path
import sys
from witness528 import panel,solver,read
from report528 import code

def main(root):
    key="f105r.20.1"
    x=next(x for name,f,h,x,y in panel() if name==key)
    row=next(r for r in read(root/'paths.tsv') if r['key']==key and r['panel']=='real')
    assert int(row['R'],16)==0
    for i in range(256):
        assert not solver('R',code(i))(x),i
    print(key,"confirmed zero of 256 R rules. Q rules",int(row["Q"],16).bit_count())
    for rule,file in (("2110","f105r.tsv"),("1212","alternating.tsv")):
        print("Rule",rule)
        trace=solver("Q",rule)(x,True)
        with (root/file).open('w') as out:
            print("start stop state_in state_out previous destination quadrant outer29 emission visible".replace(" ","\t"),file=out)
            for step in trace:
                print(*step,sep="\t",file=out)
                if step[7]!='-':
                    print(key,rule,"special",step)
        assert "".join(z[-1] for z in trace)==x



if __name__=="__main__":
    main(Path(sys.argv[1]))
