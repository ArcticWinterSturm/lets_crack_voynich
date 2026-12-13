"""Where does the shared input survive both observed neighbours?"""

from collections import Counter, defaultdict

from both import copies
from same_word import relative
from split import Discs, Split, cut, fragments, layout

TARGET = (0, 15, 8, 9, 6, 7)
TRAIN = {"f108v.40", "f75r.38", "f77r.42"}


def main():
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    q = "qokeedy"
    choices = defaultdict(set)
    triples = {relative(z) for s, t, z in copies(r.walk, q, r.start, 3)}
    for s in r.start:
        for path, t, a in r.walk(s, q):
            choices[relative([path])].add((s, t))
    print("shapes", len(choices), "triple", len(triples))
    cases = [
        (l, a, b)
        for l, words in fragments()
        if l not in TRAIN
        for a, w, b in zip(words, words[1:], words[2:])
        if w == q
    ]
    support = Counter()
    left = {a: r.run(a, r.start) for l, a, b in cases}
    right = {b: {s for s in r.start if r.run(b, [s])} for l, a, b in cases}
    eligible = 0
    failed = []
    shared = set(choices)
    for l, a, b in cases:
        possible = {k for k, pairs in choices.items() if any(s in left[a] and t in right[b] for s, t in pairs)}
        if not possible:
            continue
        support.update(possible)
        shared &= possible
        eligible += 1
        if TARGET not in possible:
            failed.append((l, a, b))
    print("total eligible shared", len(cases), eligible, len(shared))
    for k in sorted(triples):
        print(k, support[k], len(choices[k]))
    print("top", support.most_common(4))
    print("failures", failed[:7])
    print("repeated neighbours", Counter((a, b) for _, a, b in failed).most_common(5))


if __name__ == "__main__":
    main()
