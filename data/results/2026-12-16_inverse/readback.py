"""Audit exact letter recovery on the original eight I533 controls with known keys."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from export import b, layout

ABC = b.latin17.LETTERS17


def codebook(extra):
    tracks = {}
    for ring, (shift, order) in extra["truth"].items():
        cells = [(i, u, j) for i, word in enumerate(order)
                 for u in [b.units(word)] for j in range(len(u))]
        tracks[ring] = [cells[((2 * ((ray - shift) % 68) + 1) * len(cells)) // 136]
                        for ray in range(68)]
    for phase in range(8):
        inner = 3 + phase // 4
        for letter, key_position in enumerate(extra["key"]):
            ray = key_position + 17 * (phase % 4)
            i, u, a = tracks[1][ray]
            j, v, z = tracks[inner][ray]
            left = "".join(u[:a+1])
            right = "".join(v[z:])
            yield (phase, letter), (left + right,
                                    f"{ABC[letter]} ray {ray}, outer {i} {left}, ring {inner} item {j} {right}")


def check_groups(table):
    # Test all possible inputs, with starting phase supplied and group length hidden.
    # Per start, retain the first collision both overall and at a fixed group length.
    for phase in range(8):
        seen = {}
        first = {}
        collisions = distinct = 0
        for n in (2, 3, 4):
            for letters in product(range(17), repeat=n):
                w = "".join(table[(phase+j) % 8, x][0] for j, x in enumerate(letters))
                if w in seen:
                    collisions += 1
                    prev = seen[w]
                    kind = "equal" if len(prev) == n else "different"
                    first.setdefault(kind, (w, prev, letters))
                else:
                    distinct += 1
                seen[w] = letters
        assert distinct + collisions == sum(17**n for n in (2, 3, 4))
        print(" start", phase, "outputs", distinct, "excess inputs", collisions)
        for kind, (word, a, c) in first.items():
            def show(xs):
                return ("".join(ABC[x] for x in xs) + " -> " +
                        "+".join(table[(phase+j) % 8, x][0] for j, x in enumerate(xs)))
            print(" ", kind, "length", show(a), "and", show(c), "give", word)



def check_stream(table):
    """Compare two candidate readings. Keep only the unmatched tail and both phases."""
    code = [[table[g, c][0] for c in range(17)] for g in range(8)]
    for start in range(8):
        # The two readings agree until the first distinct letter at this phase.
        todo = [((start+1) % 8, (start+1) % 8, y[len(x):])
                for x in code[start] for y in code[start] if x != y and y.startswith(x)]
        for x in code[start]:
            for y in code[start]:
                if x != y and y.startswith(x):
                    print(" prefix", x, y, "tail", y[len(x):])
        initial = len(todo)
        seen = set()
        collision = False
        while todo:
            a, b, tail = todo.pop()  # a is the next phase of the shorter output
            if (a, b, tail) in seen:
                continue
            seen.add((a, b, tail))
            for w in code[a]:
                if w == tail:
                    collision = True
                elif tail.startswith(w):
                    todo.append(((a+1) % 8, b, tail[len(w):]))
                elif w.startswith(tail):
                    todo.append((b, (a+1) % 8, w[len(tail):]))
        print(" first difference", start, "prefix pairs", initial,
              "residual states", len(seen), "equal finite outputs", collision)



def read_stream(text, table):
    """Count complete parses up to two, retaining one witness. Phase zero at start."""
    ways = [dict() for _ in range(len(text)+1)]
    ways[0][0] = (1, None)
    for i, current in enumerate(ways):
        for phase, (n, _) in current.items():
            for letter in range(17):
                word = table[phase, letter][0]
                if text.startswith(word, i):
                    targets = ways[i+len(word)]
                    g = (phase+1) % 8
                    m = targets.get(g, (0, None))[0]
                    targets[g] = (min(2, n+m), (i, phase, letter))
    assert sum(n for n, _ in ways[-1].values()) == 1
    i, phase = len(text), next(iter(ways[-1]))
    recovered = []
    while i:
        i, phase, letter = ways[i][phase][1]
        recovered.append(letter)
    return recovered[::-1]


def run():
    latin = b.latin17.fold(Path("period/latin_bacon_secretum_secretorum.txt").read_text().lower())
    split, _, _ = layout()
    counts = Counter((i % 8, latin[i]) for i in range(len(split)))
    assert len(counts) == 8 * 17
    for name, _, panels, extra in b.inputs(Path("."), "plant"):
        table = dict(codebook(extra))
        assert set(table) == set(counts)
        it = [iter(p) for p in panels]
        assert all(next(it[s]) == table[i % 8, latin[i]][0] for i, s in enumerate(split))
        assert all(not list(part) for part in it)
        by = defaultdict(list)
        for key, (word, path) in table.items():
            by[key[0], word].append((path, counts[key]))
        ambiguous = {k: v for k, v in by.items() if len(v) > 1}
        print(name, "distinct phase/output pairs", len(by), "of", len(table), "ambiguous tokens",
              sum(n for rows in ambiguous.values() for _, n in rows), "of", len(split))
        for (phase, word), rows in ambiguous.items():
            print(" phase", phase, word, " | ".join(f"{p} ({n})" for p, n in rows))
        if not ambiguous:
            check_groups(table)
            check_stream(table)
            parts = [iter(p) for p in panels]
            text = "".join(next(parts[side]) for side in split)
            recovered = read_stream(text, table)
            assert recovered == list(latin[:len(split)])
            print(" unique full reading", len(text), "EVA characters to", len(recovered), "Latin17 letters")


if __name__ == "__main__":
    run()
