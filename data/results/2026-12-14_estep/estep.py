"""Find necessary input differences in local windows of unmodified UNIT output."""

import re
from bisect import bisect_right
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from mechanism import edges
from plain import corpora, latin17, rings, targets

HERE = Path(__file__).parent
ABC = latin17.LETTERS17
KEY = 17 + 11


def graph():
    table = defaultdict(dict)
    for s, t, p, r, w in edges():
        d = (p - (s // 2 if s % 2 else 0)) % 68
        assert t % 2 == r - 3
        table[s, d % 17][2 * (d // 17) + r - 3] = (t, d, w)
    out = defaultdict(list)
    for (s, x), choices in table.items():
        masks = Counter()
        for start in range(8):
            digit = start
            while digit not in choices:
                digit = (digit + 1) % 8
            masks[digit] |= 1 << start
        for digit, (t, d, w) in choices.items():
            out[s].append((s, t, d, w, masks[digit]))
    assert len(table) == 136 * 17
    return out


def paths(g, pattern):
    """Match a contiguous substring. Both ends can cut through a move."""
    def follow(state, rest, path):
        if not rest:
            yield path
            return
        for edge in g[state]:
            w = edge[3]
            if rest.startswith(w) or w.startswith(rest):
                yield from follow(edge[1], rest[len(w):], path + (edge,))

    for arcs in g.values():
        for edge in arcs:
            w = edge[3]
            for i, c in enumerate(w):
                if c == pattern[0] and (pattern.startswith(w[i:]) or w[i:].startswith(pattern)):
                    yield from follow(edge[1], pattern[len(w)-i:], (edge,))


def compatible(path):
    masks = [255] * 34
    for s, t, d, w, mask in path:
        k = 17 * (s % 2) + d % 17
        masks[k] &= mask
        if not masks[k]:
            return None
    return masks


def verify(slots, path):
    """Replay with two absolute pointers and an arbitrary nonzero origin."""
    s = path[0][0]
    pos = [29, (29 + s // 2) % 68]
    last = s % 2
    for s, t, d, w, _ in path:
        assert s == 2 * ((pos[1] - pos[0]) % 68) + last
        prev = pos[last]
        p = (prev + d) % 68
        head = slots[1][(p - prev - (13, 32)[last]) % 68][0]
        last = t % 2
        assert w == head + slots[3 + last][(p - pos[last]) % 68][int(bool(head))]
        pos[last] = p
        assert t == 2 * ((pos[1] - pos[0]) % 68) + last


def original():
    pages = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+)>\s*<!", line)
        if p:
            pages.add(p[1])
        entry = re.match(r"^<(f\d+\w*)\.(\d+)[^>]*>\s+(.+)$", line)
        if entry and entry[1] in pages and entry[1] != "f57v":
            for w in re.split("[.,]", entry[3].strip()):
                if re.fullmatch("[a-z]+", w):
                    yield entry[1] + "." + entry[2], w


def audit():
    raw = list(original())
    cleaned = [w for _, _, _, words in targets() for w in words]
    for name, words in (("literal", [w for _, w in raw]), ("cleaned", cleaned)):
        print(name, "groups", len(words))
        for c in "tokd":
            print(c, sorted(Counter(len(e) for w in words for e in re.findall(c + "(ee+)", w)).items()))
        print("t/o forced steps, adjacent pairs of steps, triples",
              [sum(max(0, len(e) - k) for w in words for e in re.findall("[to](ee+)", w)) for k in (1, 2, 3)])
    print("literal four", [(ref, w) for ref, w in raw if "eeee" in w])
    print("marked", [w for line in Path("ZL3b-n.txt").read_text().splitlines()
                     if line.startswith("<f86v3.11,") for w in line.split()[-1].split(".") if "tee{" in w])
    return Counter(w for _, w in raw)


def delta(path):
    return tuple(edge[2] % 17 for edge in path[1:])


def fits():
    for prefix in ("", "core_"):
        for split in (0, 1):
            row = (HERE.parent / "2026-12-14_clear" / f"{prefix}fit{split}_run.txt").read_text().splitlines()[0].split()
            assert row[:4] == [str(split), "0", "0", "0"]
            yield [1 << int(digit) for digit in row[4]]


def local():
    g = graph()
    slots = next(rings())
    all_edges = [a for arcs in g.values() for a in arcs]
    solo = [a for a in all_edges if a[3].startswith("e")]
    assert all(w == "e" and t % 2 for s, t, d, w, m in solo)
    assert all(d == 11 for s, t, d, w, m in solo if s % 2)
    print("edges, spellings, initial e, from ring 4", len(all_edges), len(set(a[3] for a in all_edges)),
          len(solo), sum(a[0] % 2 for a in solo))
    print("internal ee", sorted(set(a[3] for a in all_edges if "ee" in a[3])))
    print("te/oe endings", sorted(set((w, 3 + t % 2) for s, t, d, w, m in all_edges if w.endswith(("te", "oe")))))
    fixed = list(fits())
    print("I484 key for last 4 and difference 11", [f[KEY].bit_length() - 1 for f in fixed])
    counts = audit()
    queries = {}
    print("pattern, group count, all paths, policy paths, possible key digits, I484 paths by fit, minimum changed digits")
    for x in "tee oee kee dee teee oeee keee teeee oeeee oteey oteedy qoteey qoteedy cheey sheey oeeees qoeeeety yqoeeeety qoeeeetys yqoeeeetys".split():
        n = ok = union = 0
        hits = [0] * len(fixed)
        changes = [35] * len(fixed)
        possible = defaultdict(set)
        witness = None
        for path in paths(g, x):
            n += 1
            verify(slots, path)
            if re.fullmatch("[to]ee+", x):
                assert len(path) >= len(x) - 1
                for s, t, d, w, m in path[-(len(x)-2):]:
                    assert s % 2 and t % 2 and w == "e" and d == 11
            if x == "keee":
                assert path[-1][2:4] == (11, "e")
            masks = compatible(path)
            if x == "kee" and path[-1][2] != 11 and masks and len(path) == 2 and not witness:
                witness = path
            if "oeeee" in x or x == "teee":
                # Locate the move containing the first e. The adjacent 11s may
                # start earlier by coincidence, so retain the precise alignment.
                text = "".join(a[3] for a in path)
                start = text.index(x) + x.index("e")
                assert text.count(x) == 1
                anchor = 0
                while start >= len(path[anchor][3]):
                    start -= len(path[anchor][3])
                    anchor += 1
                m = 2 if x == "teee" else 3
                assert delta(path)[anchor:anchor+m] == (11,) * m
                item = (anchor, bytes(delta(path)))
                possible["free"].add(item)
            if masks:
                ok += 1
                union |= masks[KEY]
                if possible:
                    possible["table"].add(item)
                for i, fit in enumerate(fixed):
                    cost = sum(not (a & b) for a, b in zip(masks, fit))
                    hits[i] += int(cost == 0)
                    changes[i] = min(changes[i], cost)
        print(x, counts[x], n, ok, "".join(str(i) for i in range(8) if union & (1 << i)) or "-", hits, changes)
        if x == "kee":
            assert witness
            print("kee witness (state, end, step, output, mask)", witness)
        if possible:
            queries[x] = possible
    return queries


def index(queries):
    lookups = {}
    for x, modes in queries.items():
        for name, sequences in modes.items():
            idx = defaultdict(set)
            for off, key in sequences:
                idx[off, len(key)].add(key)
            lookups[x, name] = idx
    return lookups


def matches(idx, differences, where):
    # Return one shortest compatible input window per aligned run.
    found = {}
    for off, n in sorted(idx, key=lambda k: (k[1], k[0])):
        for j in where:
            p = j - off
            if p >= 0 and j not in found and differences[p:p+n] in idx[off, n]:
                found[j] = (p, n)
    return found


def books(queries):
    lookups = index(queries)
    words = Counter()
    coverage = Counter()
    hits = defaultdict(Counter)
    length = 0
    four = Counter()
    data = []
    for book in corpora.texts("latin"):
        raw = bytearray()
        boundaries, tokens = [], []
        for line in corpora.words("latin", tokenizer="model", only=book.name):
            for word in line:
                codes = latin17.fold(word)
                if codes:
                    boundaries.append(len(raw))
                    tokens.append(word)
                    raw.extend(codes)
        length += len(raw)
        a = np.frombuffer(raw, dtype=np.int8)
        data.append(a)
        differences = ((a[1:] - a[:-1]) % 17).tobytes()
        where = [m.start() for m in re.finditer(rb"(?=\x0b\x0b)", differences)]
        triples = [p for p in where if differences[p + 2:p + 3] == b"\x0b"]
        four.update(raw[p] for p in triples)
        for key, idx in lookups.items():
            found = matches(idx, differences, where if key[0] == "teee" else triples)
            words[key] += len(found)
            coverage[key] += bool(found)
            hits[key].update("".join(ABC[i] for i in raw[p:p+n+1]) for p, n in found.values())
            if key == ("qoeeeety", "free"):
                for j, (p, n) in found.items():
                    start = bisect_right(boundaries, p) - 1
                    end = bisect_right(boundaries, p+n)
                    print("site", book.name, j, "".join(ABC[i] for i in raw[p:p+n+1]), tokens[start:end])
    print("books, letters, order", len(data), length, ABC)
    print("four letters", [("".join(ABC[(a + 11 * k) % 17] for k in range(4)), four[a]) for a in range(17)])
    print("window, mode, delta patterns with alignment, run anchors, books, top folded fragments")
    for key in sorted(lookups):
        print(*key, len(queries[key[0]][key[1]]), words[key], coverage[key], hits[key].most_common(5))
    assert sum(four.values()) == words["oeeee", "free"]
    return data, lookups, words


def orders(data, lookups, reference):
    # Join only for the vectorized difference calculation. A sentinel at
    # every book seam blocks all windows that would cross the boundary.
    raw = np.concatenate(data)
    seams = np.cumsum([len(a) for a in data[:-1]]) - 1
    rng = np.random.default_rng(140624)
    keys = [key for key in sorted(lookups) if "qoeeee" in key[0]]
    results = defaultdict(list)
    for k in range(200):
        perm = np.arange(17, dtype=np.int8) if not k else rng.permutation(17).astype(np.int8)
        text = perm[raw]
        d = text[1:] - text[:-1]
        d += (d < 0).astype(np.int8) * 17
        d[seams] = -1
        eq = d == 11
        triples = np.flatnonzero(eq[:-2] & eq[1:-1] & eq[2:]).tolist()
        encoded = d.tobytes()
        for key in keys:
            n = len(matches(lookups[key], encoded, triples))
            if k:
                results[key].append(n)
            else:
                assert reference[key] == n
    print("order check, 199 random permutations, observed, median, zero, at least observed, max")
    for key in keys:
        v = results[key]
        print(*key, reference[key], int(np.median(v)), v.count(0), sum(n >= reference[key] for n in v), max(v))


if __name__ == "__main__":
    orders(*books(local()))
