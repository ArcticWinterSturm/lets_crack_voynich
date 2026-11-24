"""
The centre of a line: which places of the word does a line hold, how does what it holds change from line to line,
and does the sign of the column of f66r / f49v go with it?

Question  (the coordinator's brief of 24 Nov 2026, after neighbour_edit: the next line is nearer than the page's other
          lines, z +6.9; RemoteFox 24 Nov: "ty polozky sloupce 66 jsou docela zajimavy, ptze skoro urcite jsou
          nastaveni kola, takze ti rikaj neco co se nastavuje a kde se sifruje"; 11 Nov: "asi meni nastaveni po
          kazdym radku".) Not the wheel: only what a line holds in the text.
Places    of a word in canon units (PLACES): `start` its first unit; `prefix` the units before its first gallows when
          a gallows stands in its first three units (`o`, `y`, `qo`, nothing ...); `gallows` that gallows; `erun` the
          number of `e` right after it (0 1 2 3+); `chsh` which of `ch` / `sh` it has; `ending` its last unit. A
          place a word does not have (no gallows) is left out for that place.
(1) held  per place: the share of pairs of words of one line with the same value, against the words of a page dealt
          among its places (NULL_DRAWS), against the lines broken elsewhere (the page's words run together and cut
          into its line lengths dealt in another order), and on the text cut after an inner `l` / `al` (I374) against
          its own dealt null. held = (line - null) / (1 - null): the part of the line's agreement the page does not
          give.
(2) centre (a) the word of a line with the least mean edit distance to its other words; (b) per place the line's
          commonest value (its mode). Between lines of a page lag 1, 2, 3, 5 apart: the share of places whose mode
          is the same, and the edit distance of the centre words, against the lines of the page in another order;
          across a paragraph's border against inside a paragraph; which places change when the centre word moves
          by one edit.
(3) column f66r (his reading, `f66r.50` .. `.81`) under two pairings (BY_ORDER, the coordinator's list; geometric,
          sources.f66r.column(): sign line k with `f66r.(49 + k)`, two signs on one line joined), f49v (a sign line
          `f49v.(2k - 1)` with the text line `f49v.2k`): (a) lines of the same sign share more modes than lines of
          different signs; (b) consecutive lines with the same sign make the same change (the same set of places
          whose mode changes), and the step of the sign on the row of seventeen against the size of the change;
          (c) lines with a special sign (169, x, 172, 195) change less. Null: the signs dealt to the lines anew
          (COLUMN_DRAWS); the fraction of draws as high.
(4) control a text whose lines hold one place by a hidden setting that changes by a step: the words of ZL dealt in
          the page, then every line's gallows `k` / `t` (benches by theirs) set to its setting with PLANT_HOLD, the
          setting flipped between lines with PLANT_FLIP; (1) must find `gallows` held and nothing else, (2) the
          gallows mode nearer at lag 1 than at lag 5. The dealt text without the plant must give nothing.
(4b) power the same plant with a hold of POWER_HOLDS, POWER_SEEDS plants each: how many are found by (1) and by (2),
          and the plant's held under the lines broken elsewhere.
(5) show  `f66r.50` .. `.56`: centre word and modes of every line, what changed, the signs beside.
Texts     his four pages (his reading) and ZL by hands and together, paragraph text.
Assumed   by the agent: the places and their cuts, the centre as least mean edit distance, the mode, PLANT_*, the
          row places of the signs (ROW, place 9 for f and p).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_line_centre.py > results/2026-11-24_line_centre/line_centre_run.txt
"""

from __future__ import annotations

import sys
import random
import functools
import itertools
import collections
from dataclasses import dataclass
from dataclasses import replace

import numpy as np

from box import sources

SEED = 20261124
NULL_DRAWS = 50
COLUMN_DRAWS = 2000
PLANT_HOLD = 0.8
POWER_HOLDS = (0.1, 0.2, 0.3, 0.5, 0.8)
POWER_SEEDS = 10
POWER_NULLS = 10
PLANT_FLIP = 0.3
LAGS = (1, 2, 3, 5)
PLACES = ("start", "prefix", "gallows", "erun", "chsh", "ending")
GALLOWS = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
SPECIAL = {"@169;", "x", "@172;", "@195;"}
ROW = {
    "o": 1,
    "l": 2,
    "d": 3,
    "r": 4,
    "v": 5,
    "x": 6,
    "k": 7,
    "m": 8,
    "f": 9,
    "p": 9,
    "@169;": 10,
    "t": 11,
    "@170;": 13,
    "@171;": 14,
    "y": 15,
    "e": 16,
    "@172;": 17,
}
BY_ORDER = "y o s sh y d o f @169; x air d sh y f f y d s f e @172; x t @195; l r t o x p d".split()
BARE = {"k": "k", "t": "t", "ckh": "k", "cth": "t"}
SHOWN = ("f66r.50", "f66r.51", "f66r.52", "f66r.53", "f66r.54", "f66r.55", "f66r.56")

Units = tuple[str, ...]


@dataclass(frozen=True)
class Line:
    words: tuple[Units, ...]
    page: str
    paragraph: int
    first_of_paragraph: bool
    locus: str


def main() -> None:
    rng = random.Random(SEED)
    print(sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(sources.read_pages()))))
    print(f"line_centre: places {', '.join(PLACES)}; null draws {NULL_DRAWS}, column draws {COLUMN_DRAWS}; seed {SEED}")
    texts = {"his four pages": lines_of("remotefox", sources.read_pages(), None)}
    for hand in ("1", "2", "3"):
        texts[f"ZL hand {hand}"] = lines_of("zl", None, hand)
    texts["ZL all"] = lines_of("zl", None, None)

    print("\n(1) which places a line holds: share of same-valued pairs in a line; held = (line - null) / (1 - null)")
    for name, lines in texts.items():
        print(describe_held(name, lines, rng), flush=True)
    print(describe_held("ZL all, cut after l", cut_after_l(texts["ZL all"]), rng, broken=False), flush=True)

    print("\n(2) how the centre changes from line to line")
    for name in ("his four pages", "ZL hand 1", "ZL hand 2", "ZL hand 3", "ZL all"):
        print(describe_change(name, texts[name], rng), flush=True)

    print("\n(4) control")
    dealt = dealt_in_pages(texts["ZL all"], rng)
    planted = planted_text(dealt, rng)
    print(describe_held("dealt ZL with the plant (gallows held)", planted, rng, broken=False), flush=True)
    print(describe_change("dealt ZL with the plant", planted, rng), flush=True)
    print(describe_held("dealt ZL, no plant", dealt, rng, broken=False), flush=True)
    print(describe_change("dealt ZL, no plant", dealt, rng), flush=True)

    print(describe_power(texts["ZL all"], rng), flush=True)

    print("\n(3) the column")
    for name, pairs in column_pairings().items():
        print(describe_column(name, pairs, rng), flush=True)

    print("\n(5) f66r.50 to .56")
    print(describe_show())


def lines_of(reading: str, pages: tuple[str, ...] | None, hand: str | None, kind: str = "P") -> list[Line]:
    out = []
    for page in sources.pages(reading, hands=hand, kind=kind, only=frozenset(pages) if pages else None):
        for k, paragraph in enumerate(page.paragraphs):
            for i, line in enumerate(paragraph):
                words = tuple(w for w in (tuple(word.readings(1)[0]) for word in line) if w)
                if words:
                    out.append(Line(words, page.name, k, i == 0, line[0].locus))
    return out


def value(word: Units, place: str) -> str | None:
    """A word's value at a place (module, Places)."""
    if place == "start":
        return word[0]
    if place == "ending":
        return word[-1]
    if place == "chsh":
        return "+".join(u for u in ("ch", "sh") if u in word) or "none"
    at = next((k for k, u in enumerate(word[:3]) if u in GALLOWS), None)
    if at is None:
        return None
    if place == "prefix":
        return "".join(word[:at]) or "-"
    if place == "gallows":
        return word[at]
    run = 0
    while at + 1 + run < len(word) and word[at + 1 + run] == "e":
        run += 1
    return str(min(run, 3))


def same_share(lines: list[Line], place: str) -> float:
    same = total = 0
    for line in lines:
        values = [v for v in (value(w, place) for w in line.words) if v is not None]
        counts = collections.Counter(values)
        n = len(values)
        same += sum(c * (c - 1) for c in counts.values())
        total += n * (n - 1)
    return same / max(1, total)


def describe_held(name: str, lines: list[Line], rng: random.Random, broken: bool = True) -> str:
    dealt = [dealt_in_pages(lines, rng) for _ in range(NULL_DRAWS)]
    cut = [broken_elsewhere(lines, rng) for _ in range(NULL_DRAWS // 5)] if broken else []
    rows = [f"  {name}: {sum(len(l.words) for l in lines)} words, {len(lines)} lines"]
    for place in PLACES:
        observed = same_share(lines, place)
        null = np.array([same_share(d, place) for d in dealt])
        held = (observed - null.mean()) / (1 - null.mean())
        row = f"    {place:8s} line {observed:.4f}, page {null.mean():.4f} +- {null.std():.4f} (z {(observed - null.mean()) / (null.std() or 1e-9):+6.1f}), held {held:+.4f}"
        if cut:
            elsewhere = np.array([same_share(c, place) for c in cut])
            row += f"; lines broken elsewhere {elsewhere.mean():.4f} (held {(elsewhere.mean() - null.mean()) / (1 - null.mean()):+.4f})"
        rows.append(row)
    return "\n".join(rows)


@functools.cache
def modes(line: Line) -> dict[str, str | None]:
    out = {}
    for place in PLACES:
        values = [v for v in (value(w, place) for w in line.words) if v is not None]
        out[place] = collections.Counter(values).most_common(1)[0][0] if values else None
    return out


@functools.cache
def centre(line: Line) -> Units:
    if len(line.words) == 1:
        return line.words[0]
    return min(line.words, key=lambda w: sum(distance(w, o) for o in line.words if o is not w))


def distance(a: Units, b: Units) -> int:
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for j, y in enumerate(b, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (x != y)))
        previous = current
    return previous[-1]


def by_page(lines: list[Line]) -> dict[str, list[Line]]:
    out: dict[str, list[Line]] = collections.defaultdict(list)
    for line in lines:
        out[line.page].append(line)
    return out


def lag_stats(pages: dict[str, list[Line]], lag: int) -> tuple[np.ndarray, float, int]:
    """Per place the share of line pairs `lag` apart in a page with the same mode; the mean centre distance; pairs."""
    same = np.zeros(len(PLACES))
    seen = np.zeros(len(PLACES))
    dist, pairs = 0, 0
    for lines in pages.values():
        found = [(modes(l), centre(l)) for l in lines]
        for (ma, ca), (mb, cb) in zip(found, found[lag:]):
            for k, place in enumerate(PLACES):
                if ma[place] is not None and mb[place] is not None:
                    seen[k] += 1
                    same[k] += ma[place] == mb[place]
            dist += distance(ca, cb)
            pairs += 1
    return same / np.maximum(1, seen), dist / max(1, pairs), pairs


def describe_change(name: str, lines: list[Line], rng: random.Random) -> str:
    pages = by_page(lines)
    rows = [
        f"  {name}: share of places with the same mode, lines lag apart ("
        + " ".join(PLACES)
        + "); mean edit distance of the centre words"
    ]
    nulls = []
    for _ in range(NULL_DRAWS // 5):
        mixed = {p: rng.sample(ls, len(ls)) for p, ls in pages.items()}
        nulls.append(lag_stats(mixed, 1)[:2])
    null_same = np.mean([n[0] for n in nulls], axis=0)
    null_dist = np.array([n[1] for n in nulls])
    for lag in LAGS:
        same, dist, pairs = lag_stats(pages, lag)
        rows.append(
            f"    lag {lag}: " + " ".join(f"{x:.3f}" for x in same) + f" | centre distance {dist:.2f} ({pairs} pairs)"
        )
    rows.append(
        "    lines of the page in another order: "
        + " ".join(f"{x:.3f}" for x in null_same)
        + f" | centre distance {null_dist.mean():.2f} +- {null_dist.std():.2f}"
    )
    border, inside = paragraph_split(pages)
    rows.append(
        "    lag 1 across a paragraph's border: "
        + " ".join(f"{x:.3f}" for x in border[0])
        + f" | {border[1]:.2f} ({border[2]}); inside a paragraph: "
        + " ".join(f"{x:.3f}" for x in inside[0])
        + f" | {inside[1]:.2f} ({inside[2]})"
    )
    rows.append("    one-edit moves of the centre word, by the place that changes: " + one_edit_places(pages))
    return "\n".join(rows)


def paragraph_split(pages: dict[str, list[Line]]) -> tuple[tuple, tuple]:
    out = []
    for crossing in (True, False):
        same = np.zeros(len(PLACES))
        seen = np.zeros(len(PLACES))
        dist = pairs = 0
        for lines in pages.values():
            for a, b in itertools.pairwise(lines):
                if (a.paragraph != b.paragraph) != crossing:
                    continue
                ma, mb = modes(a), modes(b)
                for k, place in enumerate(PLACES):
                    if ma[place] is not None and mb[place] is not None:
                        seen[k] += 1
                        same[k] += ma[place] == mb[place]
                dist += distance(centre(a), centre(b))
                pairs += 1
        out.append((same / np.maximum(1, seen), dist / max(1, pairs), pairs))
    return out[0], out[1]


def one_edit_places(pages: dict[str, list[Line]]) -> str:
    changed: collections.Counter = collections.Counter()
    total = 0
    for lines in pages.values():
        for a, b in itertools.pairwise(lines):
            ca, cb = centre(a), centre(b)
            if distance(ca, cb) != 1:
                continue
            total += 1
            for place in PLACES:
                if value(ca, place) != value(cb, place):
                    changed[place] += 1
    return f"{total} moves; " + " ".join(f"{p} {changed[p]}" for p in PLACES)


def dealt_in_pages(lines: list[Line], rng: random.Random) -> list[Line]:
    out = []
    for page_lines in by_page(lines).values():
        words = [w for l in page_lines for w in l.words]
        rng.shuffle(words)
        at = 0
        for l in page_lines:
            out.append(replace(l, words=tuple(words[at : at + len(l.words)])))
            at += len(l.words)
    return out


def broken_elsewhere(lines: list[Line], rng: random.Random) -> list[Line]:
    out = []
    for page_lines in by_page(lines).values():
        words = [w for l in page_lines for w in l.words]
        sizes = [len(l.words) for l in page_lines]
        rng.shuffle(sizes)
        at = 0
        for l, size in zip(page_lines, sizes):
            out.append(replace(l, words=tuple(words[at : at + size])))
            at += size
    return out


def cut_after_l(lines: list[Line]) -> list[Line]:
    out = []
    for line in lines:
        words = []
        for word in line.words:
            start = 0
            for at, unit in enumerate(word[:-1]):
                if unit in ("l", "al"):
                    words.append(word[start : at + 1])
                    start = at + 1
            words.append(word[start:])
        out.append(replace(line, words=tuple(words)))
    return out


def describe_power(lines: list[Line], rng: random.Random) -> str:
    """
    The power of (1) and (2) on planted texts: for every hold, POWER_SEEDS plants on ZL dealt in the page; (1) found
    when the gallows' z >= 3 and no other place is held more; (2) found when the gallows' mode at lag 1 is the same more
    often than in the lines of the page in another order by z >= 3. And the plant's held under the lines broken
    elsewhere (a setting held by the line goes; one held by a stretch of text stays).
    """
    out = ["  power (ZL all dealt in the page, the gallows planted; found of planted):"]
    k = PLACES.index("gallows")
    for hold in POWER_HOLDS:
        held_found = drift_found = 0
        helds, elsewhere = [], []
        for _ in range(POWER_SEEDS):
            text = planted_text(dealt_in_pages(lines, rng), rng, hold)
            nulls = [dealt_in_pages(text, rng) for _ in range(POWER_NULLS)]
            values = {}
            for place in PLACES:
                observed = same_share(text, place)
                null = np.array([same_share(n, place) for n in nulls])
                values[place] = (
                    (observed - null.mean()) / (1 - null.mean()),
                    (observed - null.mean()) / (null.std() or 1e-9),
                )
            helds.append(values["gallows"][0])
            if values["gallows"][1] >= 3 and max(values, key=lambda p: values[p][0]) == "gallows":
                held_found += 1
            pages = by_page(text)
            lag = mode_same(pages, 1)[k]
            mixed = np.array(
                [mode_same({p: rng.sample(ls, len(ls)) for p, ls in pages.items()}, 1)[k] for _ in range(POWER_NULLS)]
            )
            drift_found += (lag - mixed.mean()) / (mixed.std() or 1e-9) >= 3
            cut = broken_elsewhere(text, rng)
            elsewhere.append(
                (same_share(cut, "gallows") - same_share(nulls[0], "gallows")) / (1 - same_share(nulls[0], "gallows"))
            )
        out.append(
            f"    hold {hold:.1f}: (1) {held_found} of {POWER_SEEDS}, (2) {drift_found} of {POWER_SEEDS}; gallows held {np.mean(helds):+.4f}"
            f" ({min(helds):+.4f} to {max(helds):+.4f}), under the lines broken elsewhere {np.mean(elsewhere):+.4f}"
        )
    return "\n".join(out)


def mode_same(pages: dict[str, list[Line]], lag: int) -> np.ndarray:
    same = np.zeros(len(PLACES))
    seen = np.zeros(len(PLACES))
    for lines in pages.values():
        found = [modes(l) for l in lines]
        for ma, mb in zip(found, found[lag:]):
            for k, place in enumerate(PLACES):
                if ma[place] is not None and mb[place] is not None:
                    seen[k] += 1
                    same[k] += ma[place] == mb[place]
    return same / np.maximum(1, seen)


def planted_text(lines: list[Line], rng: random.Random, hold: float = PLANT_HOLD) -> list[Line]:
    """Every line's gallows k / t set to a hidden setting with `hold`, flipped between lines with PLANT_FLIP."""
    swap = {"k": "t", "t": "k", "ckh": "cth", "cth": "ckh"}
    out = []
    for page_lines in by_page(lines).values():
        setting = rng.choice(("k", "t"))
        for l in page_lines:
            if rng.random() < PLANT_FLIP:
                setting = "t" if setting == "k" else "k"
            words = []
            for word in l.words:
                at = next((k for k, u in enumerate(word[:3]) if u in GALLOWS), None)
                unit = word[at] if at is not None else None
                if unit in swap and rng.random() < hold and BARE[unit] != setting:
                    word = word[:at] + (swap[unit],) + word[at + 1 :]
                words.append(word)
            out.append(replace(l, words=tuple(words)))
    return out


def column_pairings() -> dict[str, list[tuple[str, Line]]]:
    """(sign, line) of f66r under two pairings and of f49v."""
    f66r = {l.locus: l for l in lines_of("remotefox", ("f66r",), None)}
    ordered = sorted(f66r, key=lambda locus: int(locus.split(".")[1]))
    by_order = [(sign, f66r[locus]) for sign, locus in zip(BY_ORDER, ordered)]
    geometric_signs: dict[int, list[str]] = collections.defaultdict(list)
    for sign in sources.f66r.column():
        if sign.kind == "sign":
            geometric_signs[sign.line].append(sign.table)
    geometric = [
        (" ".join(signs), f66r[f"f66r.{49 + k}"])
        for k, signs in sorted(geometric_signs.items())
        if f"f66r.{49 + k}" in f66r
    ]
    f49v = {l.locus: l for l in lines_of("remotefox", ("f49v",), None)}
    labels = [l for l in lines_of("remotefox", ("f49v",), None, kind="L") if len(l.words) == 1]
    f49v_pairs = []
    for label in labels:
        number = int(label.locus.split(".")[1])
        text = f49v.get(f"f49v.{number + 1}")
        if text is not None:
            f49v_pairs.append(("".join(label.words[0]), text))
    return {"f66r by order": by_order, "f66r geometric": geometric, "f49v": f49v_pairs}


def describe_column(name: str, pairs: list[tuple[str, Line]], rng: random.Random) -> str:
    signs = [s for s, _ in pairs]
    lines = [l for _, l in pairs]
    found = [modes(l) for l in lines]
    centres = [centre(l) for l in lines]
    changes = [None] + [frozenset(p for p in PLACES if a[p] != b[p]) for a, b in itertools.pairwise(found)]
    sizes = [None] + [distance(a, b) for a, b in itertools.pairwise(centres)]

    def absolute(labels: list[str]) -> float:
        same, other = [], []
        for i, j in itertools.combinations(range(len(lines)), 2):
            share = np.mean(
                [found[i][p] == found[j][p] for p in PLACES if found[i][p] is not None and found[j][p] is not None]
                or [0.0]
            )
            (same if labels[i] == labels[j] else other).append(share)
        return float(np.mean(same) - np.mean(other)) if same and other else float("nan")

    def change(labels: list[str]) -> float:
        same, other = [], []
        for i, j in itertools.combinations(range(1, len(lines)), 2):
            (same if labels[i] == labels[j] else other).append(changes[i] == changes[j])
        return float(np.mean(same) - np.mean(other)) if same and other else float("nan")

    def special(labels: list[str]) -> float:
        marked = [sizes[i] for i in range(1, len(lines)) if any(s in SPECIAL for s in labels[i].split())]
        rest = [sizes[i] for i in range(1, len(lines)) if not any(s in SPECIAL for s in labels[i].split())]
        return float(np.mean(marked) - np.mean(rest)) if marked and rest else float("nan")

    def step(labels: list[str]) -> float:
        xs, ys = [], []
        for i in range(1, len(lines)):
            a, b = labels[i - 1].split()[0], labels[i].split()[0]
            if a in ROW and b in ROW:
                xs.append(min((ROW[b] - ROW[a]) % 17, (ROW[a] - ROW[b]) % 17))
                ys.append(sizes[i])
        return float(np.corrcoef(xs, ys)[0, 1]) if len(xs) > 3 and np.std(xs) and np.std(ys) else float("nan")

    rows = [f"  {name}: {len(pairs)} lines: " + ", ".join(f"{l.locus} {s}" for s, l in pairs)]
    for label, measure in (
        ("(a) same sign, more modes shared", absolute),
        ("(b) same sign, the same change", change),
        ("(b) row step against centre distance (r)", step),
        ("(c) special sign, centre distance minus the rest", special),
    ):
        observed = measure(signs)
        draws = np.array([measure(rng.sample(signs, len(signs))) for _ in range(COLUMN_DRAWS)])
        draws = draws[np.isfinite(draws)]
        if not np.isfinite(observed) or not len(draws):
            rows.append(f"    {label}: not defined")
            continue
        high = (draws >= observed).mean()
        rows.append(
            f"    {label}: {observed:+.3f}; signs dealt anew {draws.mean():+.3f} +- {draws.std():.3f}, as high or higher {high:.3f}, as low or lower {(draws <= observed).mean():.3f}"
        )
    return "\n".join(rows)


def describe_show() -> str:
    pairs = column_pairings()
    order = {l.locus: s for s, l in pairs["f66r by order"]}
    geometric = {l.locus: s for s, l in pairs["f66r geometric"]}
    lines = {l.locus: l for l in lines_of("remotefox", ("f66r",), None)}
    out, before = [], None
    for locus in SHOWN:
        line = lines[locus]
        m = modes(line)
        changed = (
            ""
            if before is None
            else " changed: " + (" ".join(f"{p} {before[p]}>{m[p]}" for p in PLACES if before[p] != m[p]) or "nothing")
        )
        out.append(
            f"  {locus} [{order.get(locus, '-')} / {geometric.get(locus, '-')}] centre {''.join(centre(line))}; "
            + " ".join(f"{p}={m[p]}" for p in PLACES)
            + changed
        )
        out.append("      " + " ".join("".join(w) for w in line.words))
        before = m
    return "\n".join(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
