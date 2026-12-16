"""I536 paired windows. Run from data with a separate output directory."""
from collections import defaultdict, Counter
from itertools import chain
from pathlib import Path
from dataclasses import dataclass
import csv
import random
import re
import sys
import numpy as np
from scipy.optimize import linear_sum_assignment

SOURCE = Path("results/2026-12-15_g9control/eva.tsv")
FORMS = ("ckh", "cth", "cph", "cfh")
GALLOWS = set(FORMS) | set("ktpf")
TOK = re.compile("c[ktpf]h|ch|sh|[a-z]")
SWAP = dict(zip("otes", "tose"))
TASKS = ("signs", "order")


def write(path, rows):
    with path.open("w") as file:
        w = csv.DictWriter(file, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


@dataclass
class Site:
    page: str
    panel: int
    line: int
    loc: str
    mark: str
    word: str
    pos: float
    offset: int
    prev: str
    left: tuple
    right: tuple
    cell: tuple


def input_lines(source, name, shuffle=None):
    rows, slots = [], defaultdict(list)
    for r in source:
        if r["page"] in ("f57v", "f66r") or "qokeeody qokeody qokeody qokar" in r["real"]:
            continue
        words = [tuple(TOK.findall(w)) for w in r[name].split()]
        assert " ".join(map("".join, words)) == r[name]
        breaks = set() if r["breaks"] == "-" else set(map(int, r["breaks"].split(",")))
        last = -1
        for end in sorted(breaks | {len(words)-1}):
            assert last < end < len(words)
            for i in range(last+2, end):
                w = words[i]
                cell = (r["page"], r["start"], r["end"], 2*i < len(words), len(w), w[0], w[-1])
                slots[cell].append((words, i))
            rows.append((r, words, last+1, end+1))
            last = end
    changed = 0
    if shuffle is not None:
        rng = random.Random(shuffle)
        for group in slots.values():
            old = [words[i] for words, i in group]
            for (words, i), word in zip(group, rng.sample(old, len(old))):
                assert (words[i][0], words[i][-1], len(words[i])) == (word[0], word[-1], len(word))
                changed += words[i] != word
                words[i] = word
    return rows, changed


def sites(rows):
    for r, words, lo, hi in rows:
        for i in range(lo+1, hi-1):
            w = words[i]
            markers = [(j, c) for j, c in enumerate(w) if c in GALLOWS]
            if len(markers) != 1:
                continue
            j, mark = markers[0]
            before = tuple(chain.from_iterable(words[lo:i]))
            after = tuple(chain.from_iterable(words[i+1:hi]))
            if min(len(before), len(after)) < 7:
                continue
            cell = (r["page"], r["start"], r["end"], 2*i < len(words), len(w))
            prev = before[-1] if before[-1] in ("y", "n") else "other"
            yield Site(r["page"], int(r["odd"]), int(r["line"]), f'{r["page"]}.{r["line"]}.{i+1}',
                       mark, "".join(w), (i+.5)/len(words), j, prev, before[-7:-1], after[1:7], cell)


def match(events, contrast=False):
    cells = defaultdict(lambda: ([], []))
    for e in events:
        if contrast:
            if e.mark in FORMS[:2]:
                cells[e.cell][int(e.mark == "cth")].append(e)
        else:
            c = e.mark[1] if e.mark in FORMS else e.mark
            cells[e.cell+(c,)][int(e.mark == c)].append(e)
    pairs = []
    for a, b in cells.values():
        if not a or not b:
            continue
        costs = np.array([[abs(x.pos-y.pos) + abs(x.offset-y.offset) + (x.prev != y.prev)
                           if x.line != y.line else 1e8 for y in b] for x in a])
        ix, iy = linear_sum_assignment(costs)
        for i, j in zip(ix, iy):
            if costs[i, j] < 1e8:
                pairs.append((a[i], b[j]))
    assert len({e.loc for pair in pairs for e in pair}) == 2*len(pairs)
    return sorted(pairs, key=lambda p: p[0].loc)


def vector(window, task):
    if task == "signs":
        return Counter(window)
    out = Counter()
    for a, b in zip(window, window[1:]):
        if a != b:
            out[min(a,b)+":"+max(a,b)] += 1 if a < b else -1
    return out


def evaluate(pairs, task, seed, change=False):
    pages = [sorted({a.page for a, _ in pairs if a.panel == z}) for z in (0, 1)]
    num = [sum(a.panel == z for a, _ in pairs) for z in (0, 1)]
    answer = dict(task=task, even=num[0], odd=num[1], pages0=len(pages[0]), pages1=len(pages[1]),
                  enough=int(min(num) >= 30 and min(map(len, pages)) >= 5))
    if not min(num):
        return dict(**answer, dot="NA", p="NA", hit=0, even_peak="-", odd_peak="-")
    rng = np.random.default_rng(seed)
    sums = defaultdict(Counter)
    for a, b in pairs:
        assert a.page == b.page and a.panel == b.panel
        right = a.right
        if change and rng.random() < .5:
            right = tuple(SWAP.get(c, c) for c in right) if task == "signs" else right[::-1]
        v = sums[a.page]
        v.update(vector(right, task))
        v.subtract(vector(a.left, task))
        v.subtract(vector(b.right, task))
        v.update(vector(b.left, task))
    keys = sorted(set().union(*(s.keys() for s in sums.values())))
    mats = [np.array([[sums[p][k] for k in keys] for p in panel], dtype=np.int64) for panel in pages]
    cross = mats[0] @ mats[1].T
    actual = int(cross.sum())
    signs = [2*rng.integers(2, size=(1999, len(panel)))-1 for panel in pages]
    draws = ((signs[0] @ cross) * signs[1]).sum(axis=1)
    p = (1+int(np.sum(draws >= actual))) / 2000
    divisor = 6 if task == "signs" else 5
    def peak(z):
        f = mats[z].sum(axis=0) / (num[z]*divisor)
        return ",".join(f"{keys[i]}={f[i]:+.4f}" for i in np.argsort(-abs(f))[:5])
    return dict(**answer, dot=actual/(num[0]*num[1]*divisor**2), p=p,
                hit=int(actual > 0 and p <= .025), even_peak=peak(0), odd_peak=peak(1))


def calibration(pairs, root):
    rows = []
    for i in range(16):
        rng = random.Random(536000+i)
        reverse = {p: rng.randrange(2) for p in sorted({a.page for a,b in pairs})}
        pseudo = [(b, a) if reverse[a.page] else (a,b) for a,b in pairs]
        for task in TASKS:
            for change in (False, True):
                rows.append(dict(rep=i, switch=int(change),
                                 **evaluate(pseudo, task, 536100+i, change)))
    write(root / "calibration.tsv", rows)
    for task in TASKS:
        no, yes = [sum(r["hit"] for r in rows if r["task"] == task and r["switch"] == k)
                   for k in (0,1)]
        print(task, "switch", yes, "no switch", no, "of 16, gate", yes >= 12 and no <= 2)


def main(root, group):
    with SOURCE.open() as f:
        source = list(csv.DictReader(f, delimiter="\t"))
    events = list(sites(input_lines(source, "real")[0]))
    pairs = match(events)
    if group == "calibration":
        calibration(pairs, root)
        return
    assert group == "panel" and (root/"calibration.tsv").exists()
    results, examples = [], []
    def score(name, subset, changed=0, save=False):
        for task in TASKS:
            result = evaluate(subset, task, 536200)
            results.append(dict(name=name, moved=changed, **result))
            if save:
                print(name, task, *result.values())
        if save and name in ("real", "ckh-cth"):
            for a,b in subset:
                row = dict(name=name, panel=a.panel, page=a.page)
                for k, s in (("x", a), ("y", b)):
                    for field in ("loc", "mark", "word", "prev", "offset", "pos", "left", "right"):
                        v = getattr(s, field)
                        row[k+"_"+field] = " ".join(v) if isinstance(v, tuple) else v
                examples.append(row)
    score("real", pairs, save=True)
    for m in FORMS:
        score(m, [(a,b) for a,b in pairs if a.mark == m], save=True)
    score("ckh-cth", match(events, True), save=True)
    for i in range(16):
        lines, moved = input_lines(source, "real", 536300+i)
        score("shuffle"+str(i), match(sites(lines)), moved)
    for name in source[0]:
        if name.startswith(("b0_", "b5_")):
            score(name, match(sites(input_lines(source, name)[0])))
    write(root/"pairs.tsv", examples)
    write(root/"scores.tsv", results)
    print("eligible", Counter(s.mark for s in events))
    for task in TASKS:
        for label in ("shuffle", "b0_", "b5_"):
            subset = [r for r in results if r["name"].startswith(label) and r["task"] == task]
            print(task, label, len(subset), "enough", sum(r["enough"] for r in subset),
                  "clean", sum(r["enough"] and not r["hit"] for r in subset))


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
