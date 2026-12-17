"""Read complete gapless strips with the I555 wheel and conditional actions."""

import argparse
import csv
import random
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from pathlib import Path

from commands import FLAGS, N, WHEEL, combined, corpus, parts, save, steps
from dial import ALL
from stream import strips
from box.plaintext.latin17 import LETTERS17
from bruteforcers.short_programs.instructions import is_instruction

KEY = "oeyda"
ROOT = Path(__file__).parent
ACTIONS = ("quarter", "jump", "outer", "r3", "r4", "other", "reverse", "literal", "substitute", "wildcard")
CODES = {"v": 0, "@169;": 1, "@170;": 2, "@171;": 3, "@1171;": 3, "@172;": 4}


def marks(hit, numbered):
    if hit:
        return next((CODES[x] for x in hit.signs if is_instruction(x) and (x != "v" or not numbered)), None)


@lru_cache(None)
def single(r, i):
    return tuple(sorted({w for w, _ in parts(r, i)}))


@lru_cache(None)
def reverse(r, j, p):
    return tuple(sorted({b + a for a, x in parts(1, j) for b, y in parts(r, p) if x + y <= 1}))


def flags(rotation, numbered=False):
    return {(k + rotation) % 17: i for i, k in enumerate(FLAGS) if i or not numbered}


@lru_cache(None)
def contacts(trigger, rotation):
    numbered = trigger.endswith("4")
    active = flags(rotation, numbered)
    table = []
    for p in range(N):
        for j in range(N):
            a = WHEEL.on_spoke(j)[1]
            for r in (3, 4):
                b = WHEEL.on_spoke(p)[r]
                left = right = None
                if trigger.startswith("input"):
                    code = active.get(p % 17)
                else:
                    if not (a and b):
                        continue
                    left, right = marks(a, numbered), marks(b, numbered)
                    code = left if left is not None else right
                table.append((p, j, r, code, left is not None, right is not None))
    return table


def edges(trigger, rotation, op, h=18, offsets=None):
    """Emit (origin, destination, possible pieces). #0 .. #4 are key slots."""
    active = flags(rotation, trigger.endswith("4"))
    jumps = [next((j + d) % N for d in range(1, 18) if (j + d) % 17 in active) for j in range(N)]
    prior = steps(h, 0)[1]
    quarter = steps(h, 17)[0]
    turns = {m: steps(h, m)[0] for m in set((offsets or {}).values())}
    for p, j, r, code, left, right in contacts(trigger, rotation):
        s = prior[j][p]
        if code is None or op == "plain":
            words = combined(r, j, p)
        elif op == "fit":
            j = turns[offsets[p % 17]][s][p]
            words = combined(r, j, p)
        elif op in ("quarter", "marked", "jump"):
            if op == "jump":
                j = jumps[j]
            elif op == "quarter" or left:
                j = quarter[s][p]
            if op == "marked" and right:
                p = (p + 17) % N
            words = combined(r, j, p)
        elif op == "outer":
            words = single(1, j)
        elif op in ("r3", "r4"):
            words = single(int(op[1]), p)
        elif op == "other":
            words = combined(7 - r, j, p)
        elif op == "reverse":
            words = reverse(r, j, p)
        elif op == "literal":
            words = (LETTERS17[p % 17],)
        elif op == "substitute":
            words = (f"#{code}",)
        elif op == "wildcard":
            words = ("*",)
        else:
            raise ValueError(op)
        if words:
            yield s, j, words


def sample():
    original = ["".join(t["word"] for t in seq) for seq in strips(corpus("zl"))]
    assert len(original) == 4946
    rng = random.Random(558)
    shuffled = []
    for w in original:
        chars = list(w)
        rng.shuffle(chars)
        shuffled.append("".join(chars))
    subset = random.Random(1558).sample(range(len(original)), 400)
    return original, shuffled, subset


def index(texts):
    """Only keep edges with a spelling occurring somewhere in the evaluation set."""
    options = set("".join(texts)) - {"v"}
    for j in range(N):
        for r in (1, 3, 4):
            options.update(single(r, j))
        for p in range(N):
            for r in (3, 4):
                options.update(combined(r, j, p))
                options.update(reverse(r, j, p))
    lengths = sorted(set(map(len, options)))
    ids = {}
    rows = []
    for text in texts:
        row = []
        for i in range(len(text)):
            found = []
            for n in lengths:
                if i + n > len(text):
                    break
                word = text[i : i + n]
                if word in options:
                    found.append((i + n, ids.setdefault(word, len(ids))))
            row.append(found)
        rows.append(row)
    for w in [f"#{k}" for k in range(5)] + ["*"]:
        ids[w] = len(ids)
    return ids, rows


def compile_graph(ids, links):
    groups = [{} for _ in ids]
    for s, j, words in links:
        b = 1 << s
        for word in words:
            i = ids.get(word)
            if i is not None:
                g = groups[i]
                g[j] = g.get(j, 0) | b
    graph = []
    for g in groups:
        ends = defaultdict(int)
        for j, origins in g.items():
            ends[origins] |= 1 << j
        graph.append((sum(ends.values()), tuple(ends.items())))
    return graph


def key_graph(ids, graph, key):
    result = graph.copy()
    # Ordinary edges always emit two nonempty pieces. These command
    # graphs have no other way of emitting one character.
    for k, c in enumerate(key):
        if c in ids:
            assert not graph[ids[c]][0]
            result[ids[c]] = graph[ids[f"#{k}"]]
    return result


def match(graph, rows):
    @lru_cache(32768)
    def advance(i, state):
        dest = 0
        for origins, ends in graph[i][1]:
            if state & origins:
                dest |= ends
        return dest

    def accept(row):
        states = [ALL] + [0] * len(row)
        far = 0
        for i, words in enumerate(row):
            if i > far:
                return False
            state = states[i]
            if state:
                for end, k in words:
                    full = graph[k][0]
                    if full:
                        dest = full if state == ALL else advance(k, state)
                        if dest:
                            states[end] |= dest
                            if end > far:
                                far = end
        return bool(states[-1])

    return [accept(row) for row in rows]


def run(out, stage, small):
    original, shuffle, subset = sample()
    if small:
        original, shuffle = ([L[i] for i in subset] for L in (original, shuffle))
        subset = list(range(len(original)))
    size = len(original)
    ids, rows = index(original + shuffle)
    results = []

    def evaluate(trigger, rotation, op, h=18, offsets=None, grid=False):
        graph = compile_graph(ids, edges(trigger, rotation, op, h, offsets))
        if op == "wildcard":
            for c, i in ids.items():
                if len(c) == 1:
                    graph[i] = graph[ids["*"]]
        for perm in (permutations(KEY) if grid else [KEY]):
            key = "".join(perm)
            raw = match(key_graph(ids, graph, key) if op == "substitute" else graph, rows)
            real, null = raw[:size], raw[size:]
            if op == "plain":
                base[h] = real
            gained = sum(a and not b for a, b in zip(real, base[h]))
            lost = sum(b and not a for a, b in zip(real, base[h]))
            results.append(
                dict(
                    home=h + 1,
                    trigger=trigger,
                    rotation=rotation,
                    action=op,
                    key=key if op == "substitute" else "-",
                    n=size,
                    real=sum(real),
                    shuffle=sum(null),
                    gained=gained,
                    lost=lost,
                    real400=sum(real[i] for i in subset),
                    shuffle400=sum(null[i] for i in subset),
                )
            )
            if op == "other" and trigger.startswith("input"):
                assert real == base[h]
        if not rotation:
            print(trigger, op, results[-1]["real"], results[-1]["shuffle"], flush=True)

    base = {}
    if stage == "transfer":
        evaluate("input5", 0, "plain", 31)
        with (out / "rotations.tsv").open() as f:
            for row in csv.DictReader(f, delimiter="\t"):
                if row["home"] != "32" or not row["rotation"].isdigit():
                    continue
                rot = int(row["rotation"])
                choice = Counter(row["assignments"].split()).most_common(1)[0][0]
                offsets = dict(zip(flags(rot), map(int, choice.split("/"))))
                evaluate("input5", rot, "fit", 31, offsets)
    else:
        evaluate("input5", 0, "plain")
        if stage == "uniform":
            for trigger in ("input5", "output5", "input4", "output4"):
                for op in ACTIONS + (("marked",) if trigger.startswith("output") else ()):
                    evaluate(trigger, 0, op)
        elif stage == "rotated":
            for rot in range(17):
                for op in ACTIONS:
                    evaluate("input5", rot, op)
                print("finished", rot, flush=True)
        elif stage == "keys":
            for trigger in ("input5", "output5"):
                evaluate(trigger, 0, "substitute", grid=True)
    save(out / (stage + ("_small" if small else "") + ".tsv"), results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["transfer", "uniform", "rotated", "keys"])
    parser.add_argument("--out", type=Path, default=ROOT)
    parser.add_argument("--small", action="store_true")
    args = parser.parse_args()
    run(args.out, args.stage, args.small)
