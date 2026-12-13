"""Find the first incompatible context while varying the last reading on f86v3."""

from collections import Counter
from functools import lru_cache

from cross_read import extension, tree
from extend import ANCHORS, parse
from generalize import spec
from latin_probe import spell
from lex import LINES, Lexicon, Mirror, fragments, joint, vocab
from next_latin import constrained


def solve(key, lex):
    rule = spec(key, 2 if key == 35272 else 10)
    r = Mirror(False, lambda d: int(rule[d]))
    s = dict(fragments())
    s[LINES[2]] = s[LINES[2]][:5] + ["saiin", "al"]
    words = ANCHORS + ("qotaiin",)
    base = s["f86v3.3"][:6]
    groups = {
        name: tree(constrained(r, seq))
        for name, seq in [("prefix", base), ("ytas", base + ["ytas", "am"]), ("ytar", base + ["ytar", "am"])]
    }

    @lru_cache(None)
    def contexts(l, anchors):
        return tree(parse(r, s[l], dict(anchors)))

    def fits(root, m):
        return bool(root and extension(lex, root, m, 20))

    def together(roots, m):
        if not roots:
            return (), m
        node = roots[0]
        if not node:
            return together(roots[1:], m)
        for w, child in node.items():
            for new in lex.search((w,), m):
                hit = together([child, *roots[1:]], new)
                if hit:
                    path, table = hit
                    return (w, *path), table
        return None

    @lru_cache(None)
    def projections(anchors):
        line = s[LINES[0]]
        options = parse(r, line, dict(anchors))
        labels = [w for w in line if w not in words]
        assert labels == ["daiin", "sheeal", "otedy"]
        tests = {label: tree({(v[i],) for v in options}) for i, label in enumerate(labels)}
        tests.update({"skip " + label: tree({v[:i] + v[i + 1 :] for v in options}) for i, label in enumerate(labels)})
        tests["join first two"] = tree(parse(r, ["daiinsheeal"] + line[2:], dict(anchors)))
        tests["split sheeal"] = tree({(a, b[:i], b[i:], c) for a, b, c in options for i in range(1, len(b))})
        return tests

    @lru_cache(None)
    def fifth(a):
        states = {(state, ()) for state in r.history}
        for word in s["f77r.29"]:
            required = a if word == "qokeedy" else None
            states = {
                (t, path if required else (*path, tuple(d % 17 for d in steps)))
                for state, path in states
                for t, steps in r.walk(state, word, required)
            }
        return tree({path for _, path in states})

    stats = Counter()
    for q in sorted(joint(r, s)):
        if q[0] == q[2]:
            continue
        targets = dict(zip(words, q))
        roots = {}
        for m in lex.search(q + ((13, 14, 7),), {}):
            stats["anchors"] += 1
            if not roots:
                roots = {l: contexts(l, tuple((w, targets[w]) for w in words if w in s[l])) for l in LINES}
            for name, g in groups.items():
                stats[name] += int(fits(g, m))
            probes = projections(tuple((w, targets[w]) for w in words if w in s[LINES[0]]))
            for name, g in probes.items():
                stats[name] += int(fits(g, m))
            ok = []
            for l, root in roots.items():
                if fits(root, m):
                    stats[l] += 1
                    ok.append(l)
            stats[tuple(ok)] += 1
            if LINES[1] not in ok or LINES[2] not in ok:
                continue
            for change in ["skip sheeal", "split sheeal", "join first two", "skip otedy", "skip daiin"]:
                if not fits(probes[change], m):
                    continue
                stages = [probes[change], roots[LINES[1]], roots[LINES[2]]]
                if together(stages, m):
                    stats["three " + change] += 1
                    for name, g in groups.items():
                        if fits(g, m) and (res := together(stages + [g], m)):
                            stats["all " + name + " " + change] += 1
                            if name != "prefix":
                                extra = fifth(q[0])
                                if fits(extra, m) and together([*stages, g, extra], m):
                                    stats["five " + name] += 1
                                seq, table = res
                                d, ot = seq[:2]
                                unknown = roots[LINES[0]][d]
                                missing = sorted(
                                    {
                                        "".join(spell((table[i],)) if i in table else "?" for i in b)
                                        for b in unknown
                                        if ot in unknown[b]
                                    }
                                )
                                print(
                                    key,
                                    name,
                                    change,
                                    [spell(tuple(table[i] for i in w)) for w in q + seq],
                                    missing[:6],
                                    flush=True,
                                )
    print(key, stats, flush=True)


if __name__ == "__main__":
    lex = Lexicon(vocab(), 1)
    for k in (3272, 3528, 35272):
        solve(k, lex)
