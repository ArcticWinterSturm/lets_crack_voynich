import re
import corpus

paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
print("== paragraphs whose first word is a tall sign and then d, y or s (the tall sign on top of a line sign)")
for p in paragraphs:
    first = p[0][0]
    if re.match(r"[ptkf][dys]", first.written):
        print(f"  {first.page}.{first.locus:<4} hand {first.hand}  " + " ".join(t.written for t in p[0][:6]))
print("\n== paragraphs whose first line holds, in this order: a word with daiin/dain/dair, a word with ot or ok, a word with [pf]ch or c[pf]h (within the first five words)")
for p in paragraphs:
    words = [t.written for t in p[0][:5]]
    for i, w in enumerate(words[:2]):
        if re.search(r"da+i+[nr]", w):
            rest = words[i + 1 :]
            j = next((k for k, x in enumerate(rest) if re.match(r"q?o[tk]", x)), None)
            if j is not None and any(re.search(r"[pf]ch|c[pf]h", x) for x in rest[j + 1 :]):
                print(f"  {p[0][0].page}.{p[0][0].locus:<4} hand {p[0][0].hand}  " + " ".join(t.written for t in p[0][:7]))
            break
print("\n== lines (any) that begin with dairal / airal / daiin as the first word followed by ot.. (first three words)")
for p in corpus.paragraph_tokens():
    for line in p:
        words = [t.written for t in line]
        if words[0] in ("dairal", "airal") or (words[0] in ("daiin", "pdaiin", "saiin") and len(words) > 1 and re.match(r"q?ot", words[1])):
            print(f"  {line[0].page}.{line[0].locus:<4} hand {line[0].hand} opens={line[0].opens}  " + " ".join(words[:6]))
