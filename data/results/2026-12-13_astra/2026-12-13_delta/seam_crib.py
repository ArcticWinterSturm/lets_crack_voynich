"""Close the two chedy inputs around the distinctive qekaiin on f83r.4."""

from collections import defaultdict

from opposite_local import Discs, Split, cut, fragments, layout


def signature(path):
    return tuple((p - path[0][0]) % 17 for p, w, k in path)


def bridge(reader, parts, inputs):
    # Bit j says that the first chedy began at input j relative to the current
    # ring 3 pointer. Higher 17-bit blocks are separate input shapes.
    width = sum(1 << (17 * b) for b in range(len(inputs)))
    shifts = [(width * ((1 << d) - 1), 17 - d) for d in range(17)]
    states = defaultdict(int)
    starts = reader.run(parts[0], reader.start)
    for s in starts:
        for path, t, a in reader.walk(s, parts[1]):
            states[t] |= 1 << (17 * inputs[signature(path)] + (path[0][0] - a) % 17)
    for word in parts[2:-2]:
        dp = [defaultdict(int) for _ in range(len(word) + 1)]
        dp[0] = states
        for i, c in enumerate(word):
            for s, bits in dp[i].items():
                for w, t, p, a, k in reader.options[s, c]:
                    if not word.startswith(w, i):
                        continue
                    d = a % 17
                    mask, m = shifts[d]
                    dp[i + len(w)][t] |= ((bits & mask) << m) | ((bits & ~mask) >> d)
        states = dp[-1]
    return states, shifts


def close(reader, parts):
    assert parts[1] == parts[-1] == "chedy"
    endings = defaultdict(list)
    inputs = {}
    for s in reader.start:
        for path, t, a in reader.walk(s, parts[-1]):
            shape = signature(path)
            b = inputs.setdefault(shape, len(inputs))
            endings[s].append((shape, 1 << (17 * b + path[0][0] % 17)))
    states, shifts = bridge(reader, parts, inputs)
    free, match = set(), set()
    for s, bits in states.items():
        for path, t, a in reader.walk(s, parts[-2]):
            mask, m = shifts[a % 17]
            carried = ((bits & mask) << m) | ((bits & ~mask) >> (a % 17))
            for z, flag in endings[t]:
                free.add(signature(path))
                if carried & flag:
                    match.add((z, signature(path), (path[0][0] - a - (flag.bit_length() - 1)) % 17))
    return free, match


def main():
    parts = next(row for loc, row in fragments() if loc == "f83r.4")
    print(parts)
    for h in [52, 15, 32, 8] + [h for h in range(68) if h not in (52, 15, 32, 8)]:
        r = Split(layout(Discs.drawn(), cut.UNIT, False), (h, h))
        full = bool(r.run("".join(parts), r.start))
        if not full and h not in (52, 15, 32, 8):
            continue
        for group in [True, False]:
            row = parts if group else parts[:2] + ["".join(parts[2:-2])] + parts[-2:]
            free, match = close(r, row)
            print(h, group, full, len(free), len(match), *([sorted(match)[:6]] if h == 52 else []), flush=True)


if __name__ == "__main__":
    main()
