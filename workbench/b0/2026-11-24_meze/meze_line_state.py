"""
The setting of a line: is `qo` / `y` one setting with the run of `e`, how many states does it have, are the states a
substitution of values, and how does it pass from line to line?

Question  (the coordinator's brief of 24 Nov 2026, after line_centre: a line holds which gallows and the run of `e`,
          the very places where information enters a word, I382, I383; the wheel agent's thought, not measured: a
          free choice that the line also holds is the shape a key of the line gives. RemoteFox 11 Nov: "asi meni
          nastaveni po kazdym radku".)
Line      a vector of counts of its words' values (meze_line_centre places): gallows k t p f (benches with their
          gallows), run of `e` 0 1 2 3+, prefix qo o y - other, ch / sh / both / none.
(1) joint the line's mode of prefix (qo or y) and of the run: their plug-in mutual information over lines against the
          run modes dealt among the lines of the same page (NULL_DRAWS), and against the words dealt in the page
          (the coupling inside a word kept, the line's gone); the same with the gallows mode beside.
(2) states a mixture of K product multinomials over the line vectors (EM, RESTARTS starts), K in KS, fitted on half
          the pages and scored on the other half (log likelihood a line held out); the K that scores best. The same
          on the words dealt in the page (what the pages' differences alone carry) and on planted texts with 2, 4 and
          17 states at holds PLANT_HOLDS (each line's state a Markov chain, staying with PLANT_STAY; a word's gallows,
          run and prefix set to the state's with the hold): a K is read only where the plants come back.
(3) substitution per line the swap k <-> t and the swap of runs 1 <-> 2 that bring its counts nearest (L1) to its
          page's; the words rewritten; the types of words and the share of tokens whose type stands on another line
          of the page, against the swaps chosen from another line of the page and against swaps at random. Control:
          the dealt text whose lines swap k <-> t by a hidden Markov bit must lose types; the dealt text must not.
(4) passage with the K of (2) (at least 2): the states of neighbouring lines, how often a line keeps its state against
          the lines of the page in another order; the first lines of paragraphs (is one state theirs: a reset?); the
          column: the step of the sign on the row of seventeen against the distance of the line vectors (gallows,
          run, prefix as shares, L1) of neighbouring lines, f66r in both pairings and f49v, signs dealt anew; and the
          number of lines an r of 0.35 needs.
(5) show  `f66r.50` .. `.56`: the state of every line, what changed, the lines aligned.
Texts     ZL (all, Currier A, B, hands 1 to 3), paragraph text; his four pages for (1) and (5).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_line_state.py > results/2026-11-24_line_centre/line_state_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import itertools
import collections
from dataclasses import replace

import numpy as np

from box import sources

import meze_line_centre as centre_probe

SEED = 20261124
NULL_DRAWS = 50
KS = (1, 2, 3, 4, 6, 8, 17)
RESTARTS = 4
ROUNDS = 200
PLANT_STATES = (2, 4, 17)
PLANT_HOLDS = (0.3, 0.5)
PLANT_STAY = 0.7
COLUMN_DRAWS = 2000
GALLOWS_OF = {"k": "k", "ckh": "k", "t": "t", "cth": "t", "p": "p", "cph": "p", "f": "f", "cfh": "f"}
BLOCKS = {
    "gallows": ("k", "t", "p", "f"),
    "erun": ("0", "1", "2", "3"),
    "prefix": ("qo", "o", "y", "-", "other"),
    "chsh": ("ch", "sh", "ch+sh", "none"),
}
SIDES = tuple(f"{block}:{value}" for block, values in BLOCKS.items() for value in values)
PREDICTION = """\
Prediction (written before the run):
  (1) the modes of qo / y and of the run share information over the lines beyond the run modes dealt in the page
      (the f66r.51 to .55 pattern), but most of it is the coupling inside a word: beyond the words dealt in the page
      little is left, under 0.02 bits.
  (2) the held-out likelihood picks few states (2 to 4), the dealt text about as many (the pages differ); the
      plants with 2 and 4 states come back at hold 0.5, the plant with 17 does not (too few words a line).
  (3) aligning k / t and the runs lowers the types a little, not more than the swaps of another line.
  (4) a line keeps its state more often than lines in another order; the first lines of paragraphs share no single
      state; the column's r falls under 0.3 with the new distance and stays undecided."""
Line = centre_probe.Line


def main() -> None:
    rng = random.Random(SEED)
    print(sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(sources.read_pages()))))
    print(f"line_state: line vector {', '.join(BLOCKS)}; null draws {NULL_DRAWS}; K {KS}; seed {SEED}")
    print(PREDICTION, flush=True)
    zl = centre_probe.lines_of("zl", None, None)
    language = {page.name: page.language for page in sources.pages("zl")}
    texts = {
        "ZL all": zl,
        "ZL A": [l for l in zl if language.get(l.page) == "A"],
        "ZL B": [l for l in zl if language.get(l.page) == "B"],
    }
    for hand in ("1", "2", "3"):
        texts[f"ZL hand {hand}"] = centre_probe.lines_of("zl", None, hand)
    his = centre_probe.lines_of("remotefox", sources.read_pages(), None)

    print("\n(1) one setting: modes of the prefix (qo / y) and of the run over lines")
    for name in ("ZL all", "ZL A", "ZL B", "ZL hand 1", "ZL hand 2", "ZL hand 3"):
        print(describe_joint(name, texts[name], rng), flush=True)
    print(describe_joint("his four pages", his, rng), flush=True)

    print("\n(2) how many states: held-out log likelihood a line, best K marked")
    dealt = centre_probe.dealt_in_pages(zl, rng)
    for name, lines in texts.items():
        print(describe_states(name, lines, rng), flush=True)
    print(describe_states("ZL all, words dealt in the page", dealt, rng), flush=True)
    for states in PLANT_STATES:
        for hold in PLANT_HOLDS:
            planted = planted_states(dealt, states, hold, rng)
            print(describe_states(f"plant {states} states, hold {hold}", planted, rng), flush=True)

    print("\n(3) substitution: lines aligned to their page by k <-> t and runs 1 <-> 2")
    print(describe_alignment("ZL all", zl, rng), flush=True)
    print(describe_alignment("ZL all, words dealt in the page", dealt, rng), flush=True)
    print(
        describe_alignment("control: dealt, lines swap k <-> t by a hidden bit", swapped_lines(dealt, rng), rng),
        flush=True,
    )

    print("\n(4) passage between lines")
    best = max(2, best_k(zl, rng))
    print(describe_passage("ZL all", zl, best, rng), flush=True)
    print(describe_passage("ZL all, words dealt in the page", dealt, best, rng), flush=True)
    print(describe_column(rng))

    print("\n(5) f66r.50 to .56")
    print(describe_show(zl, best, rng))


def vector(line: Line) -> np.ndarray:
    out = np.zeros(len(SIDES))
    for word in line.words:
        for block in BLOCKS:
            raw = centre_probe.value(word, block)
            if raw is None:
                continue
            if block == "gallows":
                raw = GALLOWS_OF[raw]
            if block == "prefix" and raw not in BLOCKS["prefix"]:
                raw = "other"
            if block == "chsh":
                raw = raw if raw in BLOCKS["chsh"] else "none"
            out[SIDES.index(f"{block}:{raw}")] += 1
    return out


def mode_of(line: Line, block: str) -> str | None:
    v = vector(line)
    sides = [k for k, s in enumerate(SIDES) if s.startswith(block + ":")]
    if v[sides].sum() == 0:
        return None
    return SIDES[sides[int(np.argmax(v[sides]))]].split(":")[1]


def mutual_information(pairs: list[tuple[str, str]]) -> float:
    joint = collections.Counter(pairs)
    left = collections.Counter(a for a, _ in pairs)
    right = collections.Counter(b for _, b in pairs)
    n = len(pairs) or 1
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def describe_joint(name: str, lines: list[Line], rng: random.Random) -> str:
    def pairs_of(text: list[Line], second: str) -> list[tuple[Line, str, str]]:
        out = []
        for line in text:
            prefix, other = mode_of(line, "prefix"), mode_of(line, second)
            if prefix in ("qo", "y") and other is not None:
                out.append((line, prefix, other))
        return out

    rows = [f"  {name}:"]
    for second in ("erun", "gallows"):
        found = pairs_of(lines, second)
        observed = mutual_information([(a, b) for _, a, b in found])
        by_page = collections.defaultdict(list)
        for at, (line, _, _) in enumerate(found):
            by_page[line.page].append(at)
        dealt = []
        for _ in range(NULL_DRAWS):
            seconds = [b for _, _, b in found]
            for members in by_page.values():
                values = [seconds[at] for at in members]
                rng.shuffle(values)
                for at, v in zip(members, values):
                    seconds[at] = v
            dealt.append(mutual_information([(a, b) for (_, a, _), b in zip(found, seconds)]))
        words = [
            mutual_information([(a, b) for _, a, b in pairs_of(centre_probe.dealt_in_pages(lines, rng), second)])
            for _ in range(NULL_DRAWS // 5)
        ]
        table = collections.Counter((a, b) for _, a, b in found)
        cells = " ".join(f"{a}/{b} {n}" for (a, b), n in sorted(table.items()))
        rows.append(
            f"    qo-y x {second}: {len(found)} lines, MI {observed:.4f} bits; {second} modes dealt among the page's lines {np.mean(dealt):.4f} +- {np.std(dealt):.4f}"
            f" (beyond {observed - np.mean(dealt):+.4f}, z {(observed - np.mean(dealt)) / (np.std(dealt) or 1e-9):+.1f}); words dealt in the page {np.mean(words):.4f}"
            f" (beyond {observed - np.mean(words):+.4f}); lines {cells}"
        )
    return "\n".join(rows)


def fit(counts: np.ndarray, k: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray, float]:
    """EM for a mixture of product multinomials over BLOCKS: weights [k], log theta [k, sides], train log likelihood."""
    blocks = [np.array([i for i, s in enumerate(SIDES) if s.startswith(b + ":")]) for b in BLOCKS]
    best = (None, None, -np.inf)
    for _ in range(RESTARTS):
        theta = rng.dirichlet(np.ones(len(SIDES)), k)
        for idx in blocks:
            theta[:, idx] /= theta[:, idx].sum(1, keepdims=True)
        weights = np.full(k, 1 / k)
        previous = -np.inf
        for _ in range(ROUNDS):
            logp = counts @ np.log(theta).T + np.log(weights)
            top = logp.max(1, keepdims=True)
            post = np.exp(logp - top)
            total = float((top[:, 0] + np.log(post.sum(1))).sum())
            post /= post.sum(1, keepdims=True)
            weights = post.mean(0) + 1e-9
            weights /= weights.sum()
            theta = post.T @ counts + 0.1
            for idx in blocks:
                theta[:, idx] /= theta[:, idx].sum(1, keepdims=True)
            if total - previous < 1e-6 * abs(total):
                break
            previous = total
        if total > best[2]:
            best = (np.log(weights), np.log(theta), total)
    return best


def held_out(counts: np.ndarray, weights: np.ndarray, theta: np.ndarray) -> float:
    logp = counts @ theta.T + weights
    top = logp.max(1, keepdims=True)
    return float((top[:, 0] + np.log(np.exp(logp - top).sum(1))).mean())


def split(lines: list[Line]) -> tuple[np.ndarray, np.ndarray]:
    pages = sorted({l.page for l in lines})
    train = {p for i, p in enumerate(pages) if i % 2 == 0}
    a = np.array([vector(l) for l in lines if l.page in train])
    b = np.array([vector(l) for l in lines if l.page not in train])
    return a[a.sum(1) > 0], b[b.sum(1) > 0]


def scores(lines: list[Line], rng: random.Random) -> dict[int, float]:
    train, test = split(lines)
    np_rng = np.random.default_rng(rng.randrange(2**32))
    return {k: held_out(test, *fit(train, k, np_rng)[:2]) for k in KS}


def best_k(lines: list[Line], rng: random.Random) -> int:
    found = scores(lines, rng)
    return max(found, key=found.get)


def describe_states(name: str, lines: list[Line], rng: random.Random) -> str:
    found = scores(lines, rng)
    best = max(found, key=found.get)
    return (
        f"  {name:42s} "
        + " ".join(f"K{k} {v:.4f}{'*' if k == best else ' '}" for k, v in found.items())
        + f"  best K {best}"
    )


def planted_states(lines: list[Line], states: int, hold: float, rng: random.Random) -> list[Line]:
    """Every line a hidden state (Markov in the page); a word's gallows, run and prefix set to the state's with `hold`."""
    combos = list(itertools.product(("k", "t", "p", "f"), (0, 1, 2, 3), ("qo", "y")))
    rng.shuffle(combos)
    chosen = combos[:states]
    out = []
    for page_lines in centre_probe.by_page(lines).values():
        state = rng.randrange(states)
        for line in page_lines:
            if rng.random() > PLANT_STAY:
                state = rng.randrange(states)
            words = tuple(set_word(w, chosen[state], hold, rng) for w in line.words)
            out.append(replace(line, words=words))
    return out


def set_word(word: tuple[str, ...], combo: tuple, hold: float, rng: random.Random) -> tuple[str, ...]:
    at = next((k for k, u in enumerate(word[:3]) if u in GALLOWS_OF), None)
    if at is None or rng.random() > hold:
        return word
    gallows, run, prefix = combo
    unit = word[at]
    bench = unit.startswith("c") and len(unit) == 3
    new_gallows = f"c{gallows}h" if bench else gallows
    rest = list(word[at + 1 :])
    while rest and rest[0] == "e":
        rest.pop(0)
    head = ("q", "o") if prefix == "qo" else ("y",)
    return head + (new_gallows,) + ("e",) * run + tuple(rest)


def swapped_lines(lines: list[Line], rng: random.Random) -> list[Line]:
    """Every line a hidden bit (Markov in the page, staying with PLANT_STAY); a line with the bit has k <-> t swapped."""
    out = []
    for page_lines in centre_probe.by_page(lines).values():
        bit = rng.random() < 0.5
        for line in page_lines:
            if rng.random() > PLANT_STAY:
                bit = not bit
            out.append(replace(line, words=tuple(swap_word(w, bit, False) for w in line.words)))
    return out


def swap_word(word: tuple[str, ...], gallows_swap: bool, run_swap: bool) -> tuple[str, ...]:
    swap = {"k": "t", "t": "k", "ckh": "cth", "cth": "ckh"}
    at = next((k for k, u in enumerate(word[:3]) if u in GALLOWS_OF), None)
    if at is None:
        return word
    out = list(word)
    if gallows_swap and out[at] in swap:
        out[at] = swap[out[at]]
    if run_swap:
        run = 0
        while at + 1 + run < len(out) and out[at + 1 + run] == "e":
            run += 1
        if run in (1, 2):
            new = 3 - run
            out = out[: at + 1] + ["e"] * new + out[at + 1 + run :]
    return tuple(out)


def swap_choice(line_vector: np.ndarray, page_vector: np.ndarray) -> tuple[bool, bool]:
    """The swaps (k <-> t, runs 1 <-> 2) that bring a line's shares nearest its page's (L1)."""
    k, t = SIDES.index("gallows:k"), SIDES.index("gallows:t")
    one, two = SIDES.index("erun:1"), SIDES.index("erun:2")
    best, chosen = np.inf, (False, False)
    for g, r in itertools.product((False, True), repeat=2):
        v = line_vector.copy()
        if g:
            v[[k, t]] = v[[t, k]]
        if r:
            v[[one, two]] = v[[two, one]]
        d = 0.0
        for block in ("gallows", "erun"):
            idx = [i for i, s in enumerate(SIDES) if s.startswith(block + ":")]
            a, b = v[idx], page_vector[idx]
            if a.sum() and b.sum():
                d += np.abs(a / a.sum() - b / b.sum()).sum()
        if d < best - 1e-12:
            best, chosen = d, (g, r)
    return chosen


def aligned(lines: list[Line], how: str, rng: random.Random) -> list[Line]:
    out = []
    for page_lines in centre_probe.by_page(lines).values():
        page_vector = sum(vector(l) for l in page_lines)
        vectors = [vector(l) for l in page_lines]
        for at, line in enumerate(page_lines):
            if how == "own":
                g, r = swap_choice(vectors[at], page_vector)
            elif how == "other":
                g, r = swap_choice(vectors[rng.randrange(len(page_lines))], page_vector)
            else:
                g, r = rng.random() < 0.5, rng.random() < 0.5
            out.append(replace(line, words=tuple(swap_word(w, g, r) for w in line.words)))
    return out


def types_and_repeats(lines: list[Line]) -> tuple[int, float]:
    types = len({w for l in lines for w in l.words})
    repeated = total = 0
    for page_lines in centre_probe.by_page(lines).values():
        on_lines = collections.defaultdict(set)
        for at, l in enumerate(page_lines):
            for w in l.words:
                on_lines[w].add(at)
        for at, l in enumerate(page_lines):
            for w in l.words:
                total += 1
                repeated += len(on_lines[w] - {at}) > 0
    return types, repeated / max(1, total)


def describe_alignment(name: str, lines: list[Line], rng: random.Random) -> str:
    before = types_and_repeats(lines)
    own = types_and_repeats(aligned(lines, "own", rng))
    other = np.array([types_and_repeats(aligned(lines, "other", rng)) for _ in range(10)])
    random_ = np.array([types_and_repeats(aligned(lines, "random", rng)) for _ in range(10)])
    return (
        f"  {name}: types {before[0]} -> aligned {own[0]} ({own[0] - before[0]:+d}); the swaps of another line {other[:, 0].mean():.0f} +- {other[:, 0].std():.0f};"
        f" swaps at random {random_[:, 0].mean():.0f} +- {random_[:, 0].std():.0f} | repeats {before[1]:.4f} -> {own[1]:.4f}; another line {other[:, 1].mean():.4f}; random {random_[:, 1].mean():.4f}"
    )


def states_of(lines: list[Line], k: int, rng: random.Random) -> list[int]:
    counts = np.array([vector(l) for l in lines])
    weights, theta, _ = fit(counts[counts.sum(1) > 0], k, np.random.default_rng(rng.randrange(2**32)))
    logp = counts @ theta.T + weights
    return [int(x) for x in logp.argmax(1)]


def describe_passage(name: str, lines: list[Line], k: int, rng: random.Random) -> str:
    states = states_of(lines, k, rng)
    at_of = {id(l): s for l, s in zip(lines, states)}
    pages = centre_probe.by_page(lines)

    def keep(page_lists: dict[str, list[Line]]) -> float:
        same = total = 0
        for ls in page_lists.values():
            for a, b in itertools.pairwise(ls):
                total += 1
                same += at_of[id(a)] == at_of[id(b)]
        return same / max(1, total)

    observed = keep(pages)
    mixed = np.array([keep({p: rng.sample(ls, len(ls)) for p, ls in pages.items()}) for _ in range(NULL_DRAWS // 2)])
    matrix = np.zeros((k, k), dtype=int)
    for ls in pages.values():
        for a, b in itertools.pairwise(ls):
            matrix[at_of[id(a)], at_of[id(b)]] += 1
    firsts = collections.Counter(at_of[id(l)] for l in lines if l.first_of_paragraph)
    every = collections.Counter(states)
    top_first = max(firsts.values()) / max(1, sum(firsts.values()))
    top_every = max(every.values()) / max(1, sum(every.values()))
    return "\n".join(
        [
            f"  {name}, K {k}: a line keeps its state {observed:.3f}, lines of the page in another order {mixed.mean():.3f} +- {mixed.std():.3f} (z {(observed - mixed.mean()) / (mixed.std() or 1e-9):+.1f})",
            "    transitions (row: state of the line before): "
            + " | ".join(" ".join(str(x) for x in row) for row in matrix),
            f"    states of the first lines of paragraphs ({sum(firsts.values())}): "
            + " ".join(f"{s}:{n}" for s, n in sorted(firsts.items()))
            + f"; the commonest {top_first:.3f} against {top_every:.3f} over all lines",
        ]
    )


def shares(line: Line) -> np.ndarray:
    v = vector(line)
    out = []
    for block in ("gallows", "erun", "prefix"):
        idx = [i for i, s in enumerate(SIDES) if s.startswith(block + ":")]
        a = v[idx]
        out.append(a / a.sum() if a.sum() else np.full(len(idx), 1 / len(idx)))
    return np.concatenate(out)


def describe_column(rng: random.Random) -> str:
    rows = [
        "  the column: the step of the sign on the row against the L1 distance of neighbouring lines' shares (gallows, run, prefix)"
    ]
    for name, pairs in centre_probe.column_pairings().items():
        signs = [s.split()[0] if s else "" for s, _ in pairs]
        vectors = [shares(l) for _, l in pairs]

        def r_of(labels: list[str]) -> float:
            xs, ys = [], []
            for i in range(1, len(labels)):
                a, b = labels[i - 1], labels[i]
                if a in centre_probe.ROW and b in centre_probe.ROW:
                    step = (centre_probe.ROW[b] - centre_probe.ROW[a]) % 17
                    xs.append(min(step, 17 - step))
                    ys.append(float(np.abs(vectors[i] - vectors[i - 1]).sum()))
            return float(np.corrcoef(xs, ys)[0, 1]) if len(xs) > 3 and np.std(xs) and np.std(ys) else float("nan")

        observed = r_of(signs)
        draws = np.array([r_of(rng.sample(signs, len(signs))) for _ in range(COLUMN_DRAWS)])
        draws = draws[np.isfinite(draws)]
        rows.append(
            f"    {name}: r {observed:+.3f}; signs dealt anew {draws.mean():+.3f} +- {draws.std():.3f}, as high or higher {(draws >= observed).mean():.3f}"
        )
    for level, z in (("p 0.05 two-sided", 1.96), ("p 0.01 two-sided", 2.576), ("80 % power at p 0.05", 1.96 + 0.8416)):
        rows.append(
            f"    lines an r of 0.35 needs for {level}: {math.ceil((z / math.atanh(0.35)) ** 2 + 3)} (pairs of neighbouring lines with both signs on the row)"
        )
    return "\n".join(rows)


def describe_show(zl: list[Line], k: int, rng: random.Random) -> str:
    f66r = centre_probe.lines_of("remotefox", ("f66r",), None)
    states = states_of(zl + f66r, k, rng)[len(zl) :]
    order = {l.locus: s for s, l in centre_probe.column_pairings()["f66r by order"]}
    page_vector = sum(vector(l) for l in f66r)
    out, before = [], None
    for line, state in zip(f66r, states):
        if line.locus not in centre_probe.SHOWN:
            continue
        v = vector(line)
        told = " ".join(f"{s.split(':')[1]}{int(n)}" for s, n in zip(SIDES, v) if n and not s.startswith("chsh"))
        g, r = swap_choice(v, page_vector)
        aligned_words = " ".join("".join(swap_word(w, g, r)) for w in line.words)
        change = "" if before is None else f" (state {before}>{state})"
        out.append(
            f"  {line.locus} [{order.get(line.locus, '-')}] state {state}{change}; counts {told}; aligned by swap k-t {g}, runs 1-2 {r}"
        )
        out.append("      " + " ".join("".join(w) for w in line.words))
        out.append("    = " + aligned_words)
        before = state
    return "\n".join(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
