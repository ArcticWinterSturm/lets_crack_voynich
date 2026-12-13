"""Look for alphabet permutations shared by several folded Latin dictionary words."""

from collections import Counter, defaultdict

from box.plaintext.latin17 import LETTERS17, fold
from box.sources import corpora
from words17 import groups, signature


def vocab():
    return Counter(
        tuple(fold(x)) for line in corpora.words("latin", tokenizer="model") for x in line if 0 < len(x) <= 10
    )


def spell(x):
    return "".join(LETTERS17[i] for i in x)


class Lexicon:
    def __init__(self, c, min_count):
        self.by = defaultdict(list)
        self.index = defaultdict(int)
        for word, n in c.most_common():
            if n < min_count:
                break
            sig = signature(word)
            j = len(self.by[sig])
            self.by[sig].append(word)
            for i, ch in enumerate(word):
                self.index[sig, i, ch] |= 1 << j
        self.all = {sig: (1 << len(lst)) - 1 for sig, lst in self.by.items()}

    def options(self, q, mapping):
        s = signature(q)
        mask = self.all.get(s, 0)
        for i, k in enumerate(q):
            if k in mapping:
                mask &= self.index.get((s, i, mapping[k]), 0)
                if not mask:
                    break
        return s, mask

    def search(self, queries, mapping):
        if not queries:
            yield mapping
            return
        cand = None
        for q in queries:
            s, m = self.options(q, mapping)
            if not m:
                return
            row = (m.bit_count(), q, s, m)
            if cand is None or row < cand:
                cand = row
        _, q, s, m = cand
        left = tuple(v for v in queries if v != q)
        while m:
            w = self.by[s][(m & -m).bit_length() - 1]
            m &= m - 1
            nxt = mapping | dict(zip(q, w))
            if len(set(nxt.values())) == len(nxt):
                yield from self.search(left, nxt)


def main():
    c = vocab()
    print("latin", sum(c.values()), len(c), flush=True)
    mid, aligned = groups()
    print("patterns", len(mid), len(aligned), flush=True)
    for threshold in (3, 1):
        lex = Lexicon(c, threshold)
        success = Counter()
        total = Counter()
        example = None
        for q in sorted(mid):
            for m in lex.search(q, {}):
                success[q] += 1
                w = tuple(tuple(m[x] for x in a) for a in q)
                score = min(c[x] for x in w)
                total[score] += 1
                if not example or score > example[0]:
                    example = (score, list(map(spell, w)))
        print(threshold, len(success), sum(success.values()), example, flush=True)


if __name__ == "__main__":
    main()
