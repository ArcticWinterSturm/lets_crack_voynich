import corpus
from base import paragraphs
from collections import Counter

for unreadable in (True, False):
    for rare in (True, False):
        found = paragraphs(unreadable, rare)
        lines = [line for p in found for line in p]
        print(f"unreadable kept {unreadable}, rare kept {rare}: paragraphs {len(found)}, lines {len(lines)}, words {sum(len(l.words) for l in lines)}, first lines words {sum(len(l.words) for l in lines if l.first)}")
tokens = corpus.paragraph_tokens()
print("language of paragraphs", Counter(p[0][0].language for p in tokens).most_common())
print("hands of paragraphs", Counter(p[0][0].hand for p in tokens).most_common())
print("opening mark", Counter((p[0][0].mark, p[0][0].opens) for p in tokens).most_common())
print("first token place of first line", Counter(p[0][0].place for p in tokens).most_common(5))
shown = [p for p in tokens if p[0][0].noise != "-"]
print("paragraphs whose first word is noise:", len(shown), [(p[0][0].page, p[0][0].locus, p[0][0].written, p[0][0].noise) for p in shown])
