"""Which equality patterns survive the additional assumption of exact word boundaries?"""

from collections import Counter
from functools import lru_cache

from decode import Discs, Split, cut, emit, key, layout, paths
from split import fragments


@lru_cache(maxsize=20000)
def signature(seq):
    ids = {}
    return tuple(ids.setdefault(x, len(ids)) for x in seq)


def word_keys(trial, parts, words):
    j = 0
    out = []
    for word in words:
        length = 0
        start = j
        while length < len(word):
            length += len(parts[j])
            j += 1
        if length != len(word):
            return None
        out.append(key(trial[start:j]))
    return tuple(out)


def groups():
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    words = next(s for l, s in fragments() if l == "f108v.40")
    allmid = set()
    aligned = set()
    for trial in paths(r, None):
        _, parts = emit(r, (0, 0, 0), trial)
        mid = word_keys(trial, parts, ["".join(words[:2]), *words[2:8], "".join(words[8:])])
        assert mid and mid[1] == mid[2] == mid[3] and mid[5] == mid[6]
        allmid.add((mid[1], mid[4], mid[5]))
        full = word_keys(trial, parts, words)
        if full:
            aligned.add(full)
    return allmid, aligned


if __name__ == "__main__":
    mid, aligned = groups()
    print("distinct middle triples, full", len(mid), len(aligned))
    print("keys", Counter(a for a, b, c in mid).most_common(10))
    print("patterns", Counter(signature(a) for a, b, c in mid))
