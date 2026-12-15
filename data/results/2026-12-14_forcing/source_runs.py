"""Reconstruct I497 runs with their original group boundaries for permutation."""
import re
from pathlib import Path
from inputs import deck, stretches
from plain import letters
from route import corpora, read_book


def groups():
    pages=set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p=re.match(r"^<(f\w+)>\s*<!",line)
        if p:
            pages.add(p[1])
        entry=re.match(r"^<(f\d+\w*)\.(\d+)[^>]*>\s+(.+)$",line)
        if not entry or entry[1] not in pages or entry[1]=="f57v":
            continue
        chunk=[]
        k=0
        for word in re.split("[.,]",entry[3].strip())+[""]:
            if re.fullmatch("[a-z]+",word):
                chunk.append(word)
            elif chunk:
                k+=1
                yield f"{entry[1]}.{entry[2]}.{k}",chunk
                chunk=[]


if __name__=="__main__":
    deck()
    books=corpora.texts("latin")
    assert len(books)==25
    print(len(books))
    for book in books:
        print(letters(read_book(book.name)))
    rows=list(groups())
    assert [(k,"".join(parts)) for k,parts in rows]==list(stretches())
    for name,parts in rows:
        print(name,len(parts),*parts)
