import corpus
from collections import Counter

rows = corpus.tokens()
print(len(rows))
print(Counter(t.kind for t in rows))
print(Counter(t.hand for t in rows if t.kind == "P"))
for t in rows:
    if t.page == "f66r" and t.locus in ("50", "51", "f66r.50", "f66r.51"):
        print(t)
        break
shown = 0
for t in rows:
    if t.page == "f66r":
        print(t.page, t.locus, t.kind, t.mark, t.hand, t.place, t.length, t.opens, t.closes, t.written, t.noise, t.letter, t.stem, "|", t.bucket, "|", t.bucket_stem)
        shown += 1
        if shown > 60:
            break
