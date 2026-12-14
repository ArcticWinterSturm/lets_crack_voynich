"""Use identical physical cuts with two controls of the folded Latin input."""
import numpy as np
from plain import rings, corpora, letters
from route import read_book

def samples():
    order = "adourgnmfstblcehi"
    mapping = [order.index(c) for c in "abcdefghilmnorstu"]
    assert sorted(mapping)==list(range(17))
    rng = np.random.default_rng(140640)
    books=[read_book(book.name) for book in corpora.texts("latin")]
    for seq in books:
        yield seq
    for seq in books:
        yield list(rng.permutation(seq))
    for seq in books:
        yield [mapping[c] for c in seq]

if __name__=="__main__":
    r = next(rings())
    for h,_ in r[1]:
        print(h or "-")
    for k in (3,4):
        for pair in r[k]:
            for v in pair:
                print(v or "-")
    for seq in samples():
        print(letters(seq))
