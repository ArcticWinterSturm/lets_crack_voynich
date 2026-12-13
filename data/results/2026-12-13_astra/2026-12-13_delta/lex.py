"""One Latin alphabet for A=qokeedy, B=qokedy, C=qokeey and the two bridges."""

from collections import Counter

from latin_probe import Lexicon, spell, vocab
from mirror import LINES, Mirror, Q, fragments


def options(r, words):
    dp = {((0, 0), ())}
    for w in words:
        new = set()
        for state, known in dp:
            for t, steps in r.walk(state, w, dict(known).get(w)):
                save = dict(known)
                if w.startswith("q"):
                    save[w] = tuple(d % 17 for d in steps)
                new.add((t, tuple(sorted(save.items()))))
        dp = new
    return [dict(k) for k in {z for t, z in dp}]


def joint(r, rows):
    a, b, c = Q
    one, two, three = [options(r, rows[l]) for l in LINES]
    possible = set()
    for x in one:
        for y in two:
            if x[a] != y[a]:
                continue
            for z in three:
                if x[a] == z[a] and x[c] == z[c]:
                    possible.add((x[a], y[b], x[c], x["qotey"], z["qotedy"], x["qotaiin"]))
    return possible


def main():
    rows = dict(fragments())
    rows[LINES[2]] = rows[LINES[2]][:5] + ["saiin", "al"]
    c = vocab()
    lex = Lexicon(c, 1)
    for runs in [True, False]:
        keys = joint(Mirror(runs), rows)
        print(runs, len(keys), flush=True)
        for width in range(3, 7):
            known = Counter()
            for group in {k[:width] for k in keys}:
                for m in lex.search(group, {}):
                    ws = tuple(tuple(m[i] for i in w) for w in group)
                    known[tuple(map(spell, ws))] = min(c[w] for w in ws)
            unequal = [(x, n) for x, n in known.most_common() if x[0] != x[2]]
            print(width, len(known), len(unequal), known.most_common(2), unequal[:2], flush=True)


if __name__ == "__main__":
    main()
