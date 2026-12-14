"""Audit an existing route without refitting. Report spellings outside the objective."""

from hashlib import sha256
from pathlib import Path
import sys

from control import ALL
from records import unpack
from route import BOOK, compact, read_book, replay, sample

OTHER = ("qokeeey","qokeeedy","chey","chedy","cheey","cheedy","daiin","aiin","q","v","x")


def show(what, record, a, mask):
    text, changed = replay(a,mask,record)
    print(what,mask,"units",len(compact(text)),"expanded",changed)
    print("eight",*[text.count(w) for w in ALL])
    print("outside",*[text.count(w) for w in OTHER])


def main():
    records = unpack(Path(sys.argv[1]))
    a = read_book(BOOK)
    groups = sample()
    print("eight",*ALL)
    print("outside",*OTHER)
    print("reference",*[sum(w.count(x)*n for w,n in groups.items()) for x in OTHER])
    for name,record in records.items():
        raw = record.encode()
        print(name,"sha256",sha256(raw).hexdigest())
        for mask in (3,0,1,2,4,7):
            show(name,raw.decode(),a,mask)


if __name__=="__main__":
    main()
