import corpus
from lines import GLYPHS
from collections import Counter, defaultdict

paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
for label, first in (("other lines", False), ("first lines", True)):
    c = defaultdict(Counter)
    e = defaultdict(Counter)
    for p in paragraphs:
        for number, line in enumerate(p):
            if (number == 0) != first or len(line) < 8:
                continue
            for index, token in enumerate(line):
                g = GLYPHS.findall(token.written)
                if g[0] in ("ch", "sh"):
                    c[min(index, 9)][g[0]] += 1
                    e[min(len(line) - 1 - index, 9)][g[0]] += 1
    print(f"{label}: share of sh among words that begin with a bench, by place from the start: " + " ".join(f"{c[i]['sh'] / max(1, c[i]['sh'] + c[i]['ch']):.2f}" for i in range(10)) + "  n " + " ".join(str(c[i]['sh'] + c[i]['ch']) for i in range(10)))
    print(f"   from the end: " + " ".join(f"{e[i]['sh'] / max(1, e[i]['sh'] + e[i]['ch']):.2f}" for i in range(10)))
