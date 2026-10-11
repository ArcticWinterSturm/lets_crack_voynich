import corpus
import label_pages
from collections import Counter

tokens = corpus.tokens()
print("tokens", len(tokens))
print("kinds", Counter(t.kind for t in tokens).most_common())
print("marks", Counter(t.mark for t in tokens).most_common(12))
print("noise", Counter(t.noise for t in tokens).most_common(8))
print("letter", Counter(t.letter for t in tokens).most_common(12))
pars = corpus.paragraph_tokens()
print("paragraphs", len(pars), "lines", sum(len(p) for p in pars), "tokens", sum(len(l) for p in pars for l in p))
print("example tokens", [(t.page, t.locus, t.kind, t.mark, t.hand, t.place, t.length, t.opens, t.closes, t.before, t.after, t.written, t.noise, t.letter, t.stem) for t in pars[0][0][:4]])
raw = corpus.paragraphs()
print("paragraphs raw", len(raw), sum(len(p) for p in raw), sum(len(l) for p in raw for l in p))
pages = label_pages.read()
print("pages", len(pages))
kinds = Counter(line.kind for page in pages.values() for line in page.lines)
print(kinds.most_common())
f57v = pages["f57v"]
for line in f57v.lines:
    print(line.locus, line.kind, " ".join("".join(w) for w in line.words))
