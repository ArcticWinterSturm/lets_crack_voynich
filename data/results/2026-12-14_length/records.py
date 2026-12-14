"""Pack and unpack three routes as wrapped action digits in a plain text log."""
import sys
from pathlib import Path


def pack(root):
    for name in ("high","plain","narrow2"):
        score,size,state,first,digits = (root/(name+".path")).read_text().split()
        print("route",name,score,size,state,first)
        for i in range(0,len(digits),120):
            print(digits[i:i+120])


def unpack(path):
    records = {}
    for line in path.read_text().splitlines():
        if line.startswith("route "):
            _,name,*head = line.split()
            records[name] = [" ".join(head)+" "]
        else:
            assert line and set(line)<=set("01234567")
            records[name].append(line)
    return {name:"".join(parts)+"\n" for name,parts in records.items()}


if __name__=="__main__":
    pack(Path(sys.argv[1]))
