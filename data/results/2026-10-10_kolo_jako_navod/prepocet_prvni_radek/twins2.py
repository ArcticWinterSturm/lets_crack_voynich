"""
Twins of the p-words and f-words of first lines (first word left out), the twin looked for only among the
words inside other lines (not first lines, not first words): the definition of the report, counted again.
"""

import corpus
from base import glyphs
from collections import Counter

marked = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
inside = Counter(t.written for p in marked for line in p[1:] for t in line[1:])
anywhere = Counter(t.written for p in marked for line in p for t in line)
for name, pool in (("twin among words inside other lines", inside), ("twin anywhere in the text of paragraphs", anywhere)):
    for sign in "pf":
        words = k_more = t_more = none = 0
        for p in marked:
            for token in p[0][1:]:
                found = list(glyphs(token.written))
                places = [i for i, g in enumerate(found) if g in "pf"]
                if len(places) != 1 or found[places[0]] != sign:
                    continue
                i = places[0]
                with_k, with_t = pool["".join(found[:i] + ["k"] + found[i + 1:])], pool["".join(found[:i] + ["t"] + found[i + 1:])]
                words += 1
                k_more += with_k > with_t
                t_more += with_t > with_k
                none += with_k + with_t == 0
        print(f"{name}: {sign}-words {words}: k twin commoner {k_more}, t twin commoner {t_more}, no twin {none}")
openers = Counter((glyphs(p[0][0].written) + ("",))[0] for p in marked)
print("paragraphs opened by f among those opened by p or f:", openers["f"], "of", openers["f"] + openers["p"])
