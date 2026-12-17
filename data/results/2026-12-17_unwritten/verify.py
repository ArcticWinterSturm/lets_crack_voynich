"""Cross-check the bitset implementation against the original reader and sparse path replay."""

from collections import defaultdict
from continuous import ACTIONS, KEY, compile_graph, edges, index, key_graph, match, sample
from stream import PathReader


def replay(text, by_state):
    reachable = [set() for _ in range(len(text) + 1)]
    reachable[0].update(range(68))
    for i, c in enumerate(text):
        for s in reachable[i]:
            for word, j in by_state[s, c]:
                if text.startswith(word, i):
                    reachable[i + len(word)].add(j)
    return bool(reachable[-1])


def main():
    real, null, _ = sample()
    ids, rows = index(real)
    reader = PathReader(False, "free")
    for h in (18, 31):
        answers = match(compile_graph(ids, edges("input5", 0, "plain", h)), rows)
        ref = [bool("v" not in text and reader.homes(text, 1 << h)) for text in real]
        assert answers == ref
        print("I555 home", h + 1, "matched", len(real), "accepted", sum(ref))
    test = [w[:12] for group in (real, null) for w in group[::421]] + ["v", "ii", "qokeedy", "daiin"]
    ids, rows = index(test)
    wanted = {x[i:j] for x in test for i in range(len(x)) for j in range(i + 1, len(x) + 1)}
    checks = 0
    for trigger in ("input5", "output5", "input4", "output4"):
        for op in ACTIONS + (("marked",) if trigger.startswith("output") else ()):
            graph = compile_graph(ids, edges(trigger, 0, op))
            if op == "substitute":
                graph = key_graph(ids, graph, KEY)
            if op == "wildcard":
                for c, k in ids.items():
                    if len(c) == 1:
                        graph[k] = graph[ids["*"]]
            by_state = defaultdict(set)
            for s, j, words in edges(trigger, 0, op):
                for w in words:
                    if w[0] == "#":
                        w = KEY[int(w[1])]
                    if w == "*":
                        for c in set("".join(test)) - {"v"}:
                            by_state[s, c].add((c, j))
                    elif w in wanted:
                        by_state[s, w[0]].add((w, j))
            assert match(graph, rows) == [replay(t, by_state) for t in test], (trigger, op)
            checks += len(test)
    print("path checks", checks)


if __name__ == "__main__":
    main()
