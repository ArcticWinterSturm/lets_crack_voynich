"""Test whether adding qo can preserve the input in a two-pointer f57v model."""

from collections import Counter, defaultdict
from itertools import product
from typing import NamedTuple

from box.sources import manuscript
from box.wheel.two_discs import LETTERS, PLACES, Discs

State = tuple[int, int]


class Step(NamedTuple):
    ring: int
    place: int
    output: str
    after: State

    @property
    def letter(self):
        return self.place % LETTERS


class Trace(NamedTuple):
    start: State
    steps: tuple[Step, ...]

    @property
    def text(self):
        return bytes(s.letter for s in self.steps)


def distance(i, j):
    return min((i - j) % PLACES, (j - i) % PLACES)


def vocabulary():
    words = Counter()
    for page in manuscript.pages():
        for line in page.lines():
            for word in line:
                units = word.readings()[0]
                if units and "?" not in units and not word.uncertain:
                    words["".join(units)] += 1
    return words


class Machine:
    """The farther pointer moves. Either ring can be used on a tie."""

    def __init__(self, device):
        self.pieces = defaultdict(list)
        for ring in (3, 4):
            for pointer in range(PLACES):
                standing = device.standing(pointer, f"v{ring}")
                for p in range(PLACES):
                    spoke = standing.on_spoke(p)
                    outer, inner = spoke[1], spoke[ring]
                    left = outer.piece("head.row") if outer else ""
                    kind = "tail.row" if outer else "head.row"
                    right = inner.piece(kind) if inner else ""
                    chunk = left + right
                    if chunk and "@" not in chunk:
                        self.pieces[ring, pointer, chunk[0]].append((p, chunk))

    def moves(self, state, rest):
        for ring, pointer in enumerate(state, 3):
            other = state[4 - ring]
            for p, chunk in self.pieces.get((ring, pointer, rest[0]), ()):
                if rest.startswith(chunk) and distance(p, pointer) >= distance(p, other):
                    after = (p, other) if ring == 3 else (other, p)
                    yield Step(ring, p, chunk, after)

    def traces(self, x, *, independent=False):
        """Enumerate complete paths from every allowed pointer setting."""

        def walk(start, state, offset, steps):
            if offset == len(x):
                yield Trace(start, steps)
                return
            for s in self.moves(state, x[offset:]):
                yield from walk(start, s.after, offset + len(s.output), steps + (s,))

        starts = product(range(PLACES), repeat=2) if independent else ((j, j) for j in range(PLACES))
        for start in starts:
            yield from walk(start, start, 0, ())


def compare(short, long):
    def share(key):
        return not set(map(key, short)).isdisjoint(map(key, long))

    return {
        "both": bool(short and long),
        "start": share(lambda t: t.start),
        "input": share(lambda t: t.text),
        "input_start": share(lambda t: (t.text, t.start)),
        "input_end": share(lambda t: (t.text, t.steps[-1].after)),
        "input_both": share(lambda t: (t.text, t.start, t.steps[-1].after)),
    }


def tie_choices(trace):
    """Fixed ring preferences that would allow this entire trace."""
    mask = 3
    state = trace.start
    for step in trace.steps:
        a, b = state
        if distance(a, step.place) == distance(b, step.place):
            mask &= 1 << (step.ring - 3)
        state = step.after
    return mask


def witness(left, right):
    """Shortest common input ending at the same two pointers, if any."""

    def index(traces):
        return {(t.text, t.steps[-1].after): t for t in traces}

    a, b = index(left), index(right)
    shared = a.keys() & b.keys()
    if shared:
        key = min(shared, key=lambda k: (len(k[0]), k))
        return a[key], b[key]


def describe(t):
    return (
        str(t.start)
        + " "
        + " ".join(f"r{s.ring}/{s.place}={s.output}" for s in t.steps)
        + " -> "
        + str(t.steps[-1].after)
    )


def main():
    words = vocabulary()
    pairs = sorted(x for x in words if "qo" + x in words)
    print("Occurrences, strings, pairs", sum(words.values()), len(words), len(pairs))
    m = Machine(Discs.drawn())
    totals = defaultdict(Counter)
    examples = defaultdict(list)
    for x in pairs:
        left = list(m.traces(x))
        right = list(m.traces("qo" + x))
        results = compare(left, right)
        totals["either"].update(results)
        for k, flag in results.items():
            if flag:
                examples[k].append(x)
        fixed = Counter()
        for ring in (3, 4):
            bit = 1 << (ring - 3)
            a = [t for t in left if tie_choices(t) & bit]
            b = [t for t in right if tie_choices(t) & bit]
            res = compare(a, b)
            totals[str(ring)].update(res)
            fixed |= Counter(res)
        totals["same fixed preference"].update(fixed)
        if fixed["input_end"]:
            examples["fixed_end"].append(x)
        if x in ("keey", "keedy", "kol", "kalchedy", "kchdy", "kody", "os"):
            print(x, words[x], words["qo" + x], "paths", len(left), len(right))
            pair = witness(left, right)
            if pair:
                print("Input", list(pair[0].text))
                for t in pair:
                    print(describe(t))
    for k, count in totals.items():
        print(k, dict(count))
    for k in ("input_end", "input_both", "fixed_end"):
        print(k, *examples[k])
    for x in ("keey", "keedy", "kol", "kalchedy"):
        a = list(m.traces(x, independent=True))
        b = list(m.traces("qo" + x, independent=True))
        print("Independent", x, len(a), len(b), compare(a, b))


if __name__ == "__main__":
    main()
