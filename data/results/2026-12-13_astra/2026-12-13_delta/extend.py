"""Hold five Q readings fixed and require all neighbouring words to share that key."""

from collections import Counter

from lex import LINES, Lexicon, Mirror, Q, fragments, joint, spell, vocab

ANCHORS = Q + ("qotey", "qotedy")


def parse(r, words, anchors):
    dp = {((0, 0), ())}
    for w in words:
        nex = set()
        for state, path in dp:
            for t, steps in r.walk(state, w, anchors.get(w)):
                more = () if w in anchors else (tuple(d % 17 for d in steps),)
                nex.add((t, path + more))
        dp = nex
    return {path for state, path in dp}


def main(stream=None):
    c = vocab()
    lex = Lexicon(c, 1)
    rows = dict(fragments())
    rows[LINES[2]] = rows[LINES[2]][:5] + ["saiin", "al"]
    r = Mirror()
    qs = {x[:5] for x in joint(r, rows) if x[0] != x[2]}
    result = Counter()
    for q in sorted(qs):
        solutions = list(lex.search(q, {}))
        if not solutions:
            continue
        print("anchor keys", q, flush=True)
        contexts = [parse(r, rows[l], dict(zip(ANCHORS, q))) for l in LINES]
        print("paths", list(map(len, contexts)), flush=True)
        for mapping in solutions:

            def read(seq, m):
                return tuple(spell(tuple(m[i] for i in x)) for x in seq)

            anchor = read(q, mapping)
            metrics = []
            for options in contexts:
                hit = next((read(p, m) for p in sorted(options) for m in lex.search(p, mapping)), None)
                metrics.append(hit)
            print("match", anchor, metrics, flush=True)
            if all(metrics):
                found = []
                for ldy in contexts[1]:
                    for m1 in lex.search(ldy, mapping):
                        for end in contexts[2]:
                            for m2 in lex.search(end, m1):
                                for p in contexts[0]:
                                    for m3 in lex.search(p, m2):
                                        found.append(read(ldy + end + p, m3))
                                        if stream:
                                            print(
                                                "".join(chr(65 + m3[i]) if i in m3 else "-" for i in range(17)),
                                                *anchor,
                                                *found[-1],
                                                file=stream,
                                            )
                result[anchor] += len(found)
                if found:
                    print("full", len(found), found[:2], flush=True)
            else:
                for l, ctx, hit in zip(LINES, contexts, metrics):
                    if hit:
                        continue
                    other = [w for w in rows[l] if w not in ANCHORS]
                    ok = [any(next(lex.search((p[i],), mapping), None) for p in ctx) for i in range(len(other))]
                    print("missing", l, [w for w, valid in zip(other, ok) if not valid], flush=True)
    print(result)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as stream:
            main(stream)
    else:
        main()
