"""Enumerate joined readings and complete the table while keeping six paths fixed."""

from reset_wheel import ROOT, Path, LETTERS, ALL, START, PATHS, options, match, cuts, solve, save, argparse


def raw(w):
    return {"QO": "qo", "k+2": "ke", "t+2": "te"}.get(w, w)


def joined(path):
    return "".join(map(raw, path))


def readings(table, text):
    def go(s, i, trail):
        if i == len(text):
            yield trail
            return
        for k, el in sorted(table[s].items()):
            p, j, w = el
            if text.startswith(raw(w), i):
                yield from go(j, i + len(raw(w)), trail + [(s, k, el)])

    yield from go(START, 0, [])


def chosen(table, path):
    s = START
    trail = []
    for w in path:
        (k,) = [k for k, e in table[s].items() if e[2] == w]
        el = table[s][k]
        trail.append((s, k, el))
        s = el[1]
    assert s == START
    return trail


def complete_unique(h, table):
    expected = [chosen(table, p) for p in PATHS]
    fixed = {(s, k): el for trail in expected for s, k, el in trail}
    count = 0

    def search(current, banned):
        nonlocal count
        count += 1
        for path, goal in zip(PATHS, expected):
            for trail in readings(current, joined(path)):
                if trail == goal:
                    continue
                # Every competing trail has to lose at least one transition.
                for s, k, el in reversed(trail):
                    if (s, k) in fixed:
                        continue
                    new = banned | {(s, k, el)}
                    row = [
                        [fixed[s, d]] if (s, d) in fixed else [a for a in cell if (s, d, a) not in new]
                        for d, cell in enumerate(options(h, s))
                    ]
                    replacement = match(row, ALL)
                    if replacement:
                        result = search({**current, s: replacement}, new)
                        if result:
                            return result
                return None
        return current

    result = search(table, set())
    print("home", h + 1, "completion attempts", count, "unique on selected gaps", bool(result))
    if result:
        for path, goal in zip(PATHS, expected):
            assert list(readings(result, joined(path))) == [goal]
    return result


def trace(table, letters, h, label, report):
    reverse = {v: k for k, v in letters.items()}
    row = dict(home=h + 1, case=label)
    for text in ["ke"] + list(map(joined, PATHS)):
        candidates = list(readings(table, text))
        words = []
        for trail in candidates:
            word = "".join(reverse[k] for s, k, el in trail)
            s = START
            out = ""
            for c in word:
                _, s, w = table[s][letters[c]]
                out += raw(w)
            assert out == text
            if text.endswith("qo"):
                assert s == START
            words.append(word)
        assert len(words) == len(set(words))
        row[text] = len(words)
        report.append(dict(home=h + 1, case=label, joined=text, n=len(words), readings=" ".join(words) or "-"))
    print(row)


def run(out):
    report = []
    keys = []
    for h in (18, 31):
        for label, words in [("six", None), ("ellad", ("icual", "ellad")), ("entem", ("icual", "entem"))]:
            table, perm = solve(h, PATHS if words is None else PATHS[:2], words)
            trace(table, perm, h, label, report)
            if not words:
                clean = complete_unique(h, table)
                if clean:
                    trace(clean, perm, h, "completed", report)
                    for s, row in clean.items():
                        for k, (p, j, w) in sorted(row.items()):
                            ring = next(r for r in (1, 3, 4) if w in cuts(j if r == 1 else p, r))
                            keys.append(
                                dict(
                                    home=h + 1,
                                    before=s + 1,
                                    input=LETTERS[k],
                                    spoke=p + 1,
                                    ring=ring,
                                    written=raw(w),
                                    after=j + 1,
                                )
                            )
    save(out / "joined.tsv", report)
    if keys:
        save(out / "completed.tsv", keys)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
