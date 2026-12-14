"""Supply the same physical cuts and independent folded books to the offset scan."""

from plain import rings, corpora, letters
from route import read_book

if __name__=="__main__":
    r = next(rings())
    for h,_ in r[1]:
        print(h or "-")
    for k in (3,4):
        for pair in r[k]:
            for v in pair:
                print(v or "-")
    for book in corpora.texts("latin"):
        print(letters(read_book(book.name)))
