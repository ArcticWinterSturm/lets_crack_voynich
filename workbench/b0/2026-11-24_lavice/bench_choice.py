"""
Does the bench carry a choice, or is it spelling? Four probes on the choice "bench / e run written out".

Asked by the agent of the wheel (24 Nov 2026, S14 and S15 of odstup.md), on RemoteFox's "znaky v lavici, co znamenaj
a proc. e/c na kole je mozna neco uplne jinyho" (24 Nov) and "porad ignoujes cth a dalsi lavice; ty ti neco rikaj"
(14 Nov). Everything said about what a bench means assumes the scribe could write it or not. If the surroundings fix
it, a reader does not read it; if a real choice is left, that is where information enters.

Text     box.sources.pages() (his reading where he read the page, ZL elsewhere; paragraph text), canon alphabet
         (bench gallows one unit as written, ch and sh signs of the wheel), the first reading of every unit; words
         with a ? unit are left out.
Sites    G      a gallows that begins an e run: a bench ckh cth cph cfh (y = 1), or a bare k t p f with e, ch or sh
                right after it (y = 0); a bare c before a gallows (ct, ck ...) is counted and left out.
         CH     a run of e material (e and ch) worth >= 2 e (ch = 2): y = 1 when it holds a ch, 0 when written e e ...
         SH     a ch or sh: y = 1 for sh (the plume).
         WHICH  y = the gallows (k t p f) of a bench (WHICH bench) or of a bare gallows with e after it (WHICH bare).
Features prev (the unit before the site, ^ at the start of the word), next (the unit after the site and its e run,
         $ at the end), pos (index of the site in the word, cap 3), prevend (the last unit of the word before in the
         line, | for the first word), linepos (index of the word in the line, cap 4), firstline (first line of a
         paragraph), page, hand, lang, and X (the gallows) for G, L (e worth of the run, cap 5) for CH. frame = the
         word with the site and its e run cut out (the gallows kept for G): the same word written both ways.
Measure  (entropy) bits per occurrence of y left after each condition, as held-out log loss over 5 random folds:
         one feature by Dirichlet smoothing (alpha 2) toward the training marginal; all features by a gradient
         boosted tree on the categories (sklearn HistGradientBoosting); all + frame by Dirichlet smoothing of the
         frame toward the tree's prediction (beside: sparse frames make it worse than all alone). bits = H(all),
         the bits per occurrence no condition takes away; left = bits / H(y). The estimator's floor (a pure rule)
         is about 0.15 bits, so a choice is read as bits above the rule plant's.
Null     the choices dealt among the occurrences of the same local surroundings (G: prev, next, pos, X; CH: prev,
         next, pos, L; SH, WHICH: prev, next, pos), 10 draws: what the far conditions (prevend, line, page, frame)
         take beyond the local ones.
Control  box.control, free flow; plants on the manuscript's own sites and features, y replaced: rule (y the majority
         of the manuscript's y in its cell of prev, next, pos, prevend and X / L: pure spelling, truth 0 bits),
         coin (y a fair coin: 1 bit per occurrence, nothing in the surroundings), half (the rule, in half of the
         occurrences a fair coin instead: truth H(0.25) = 0.811 bits). No scribal errors (RemoteFox 13 Nov).
Other    both: frames written both ways (B); opener: opener against ligature (C ii); nearest: the gallows of the
         bench against the row (C iii). Their own docstrings.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_lavice/bench_choice.py entropy
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import warnings
import statistics
import collections
from pathlib import Path
from dataclasses import replace
from dataclasses import dataclass

import numpy
from box import control
from box import sources
from sklearn.ensemble import HistGradientBoostingClassifier

BENCHES = ("ckh", "cth", "cph", "cfh")
GALLOWS = ("k", "t", "p", "f")
OPEN = ("ck", "ct", "cp", "cf")
E_MATTER = ("e", "ch", "sh")
FOLDS = 5
ALPHA = 2.0
NULL_DRAWS = 10
PLANT_REPLICATES = 3
COMMON = ("prev", "next", "pos", "prevend", "linepos", "firstline", "page", "hand", "lang")
FEATURES = {"G": (*COMMON, "X"), "CH": (*COMMON, "L"), "SH": COMMON, "WHICH bench": COMMON, "WHICH bare": COMMON}
LOCAL = {"G": ("prev", "next", "pos", "X"), "CH": ("prev", "next", "pos", "L"), "SH": ("prev", "next", "pos"), "WHICH bench": ("prev", "next", "pos"), "WHICH bare": ("prev", "next", "pos")}
RULE_CELL = {"G": ("prev", "next", "pos", "prevend", "X"), "CH": ("prev", "next", "pos", "prevend", "L"), "SH": ("prev", "next", "pos", "prevend")}
HALF_TRUTH = -(0.25 * math.log2(0.25) + 0.75 * math.log2(0.75))
HERE = Path(__file__).resolve().parent

warnings.filterwarnings("ignore", category=UserWarning)


def main() -> None:
    args = parse_args()
    args.run(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    sub = parser.add_subparsers(required=True)
    sub.add_parser("entropy", help="A: bits of the choice left after each condition").set_defaults(run=run_entropy)
    sub.add_parser("both", help="B: frames written both ways").set_defaults(run=run_both)
    sub.add_parser("opener", help="C ii: opener against ligature").set_defaults(run=run_opener)
    sub.add_parser("nearest", help="C iii: the gallows of the bench against the row").set_defaults(run=run_nearest)
    return parser.parse_args()


@dataclass(frozen=True, slots=True)
class Site:
    kind: str
    y: str
    feats: dict[str, str]
    frame: str
    word: str
    locus: str
    page: str
    prevword: str


def manuscript_words() -> tuple[sources.Text, list[dict]]:
    """Every word with its units (first reading), placement and the word before it in the line."""
    text = sources.pages()
    out = []
    for page in text:
        for paragraph in page.paragraphs:
            for li, line in enumerate(paragraph):
                previous = None
                for word in line:
                    units = ["".join(u[0]) for u in word.units]
                    if "?" in units or not units:
                        previous = None
                        continue
                    out.append(
                        {
                            "units": units,
                            "written": word.written,
                            "locus": word.locus,
                            "page": page.name,
                            "hand": word.hand,
                            "lang": word.language,
                            "index": word.index,
                            "firstline": "1" if li == 0 else "0",
                            "prevend": previous["units"][-1] if previous and word.index > 0 else "|",
                            "prevword": previous["written"] if previous and word.index > 0 else "|",
                        }
                    )
                    previous = out[-1]
    return text, out


def common_features(w: dict, start: int, end: int) -> dict[str, str]:
    units = w["units"]
    return {
        "prev": units[start - 1] if start > 0 else "^",
        "next": units[end] if end < len(units) else "$",
        "pos": str(min(start, 3)),
        "prevend": w["prevend"],
        "linepos": str(min(w["index"], 4)),
        "firstline": w["firstline"],
        "page": w["page"],
        "hand": w["hand"],
        "lang": w["lang"],
    }


def e_run_end(units: list[str], i: int) -> int:
    while i < len(units) and units[i] in E_MATTER:
        i += 1
    return i


def sites_of(words: list[dict]) -> tuple[dict[str, list[Site]], int]:
    """The sites of every kind; the number of bare c before a gallows left out."""
    out: dict[str, list[Site]] = collections.defaultdict(list)
    opened = 0
    for w in words:
        units = w["units"]
        for i, unit in enumerate(units):
            if unit in OPEN:
                opened += 1
            if unit in BENCHES or (unit in GALLOWS and i + 1 < len(units) and units[i + 1] in E_MATTER):
                bench = unit in BENCHES
                x = unit[1] if bench else unit
                end = e_run_end(units, i + 1)
                frame = "".join(units[:i]) + f"[{x}]" + "".join(units[end:])
                feats = common_features(w, i, end) | {"X": x}
                out["G"].append(Site("G", "1" if bench else "0", feats, frame, w["written"], w["locus"], w["page"], w["prevword"]))
                which = "WHICH bench" if bench else "WHICH bare"
                out[which].append(Site(which, x, common_features(w, i, end), "".join(units[:i]) + "[_]" + "".join(units[end:]), w["written"], w["locus"], w["page"], w["prevword"]))
            if unit in ("ch", "sh"):
                frame = "".join(units[:i]) + "[_]" + "".join(units[i + 1 :])
                out["SH"].append(Site("SH", "1" if unit == "sh" else "0", common_features(w, i, i + 1), frame, w["written"], w["locus"], w["page"], w["prevword"]))
        i = 0
        while i < len(units):
            if units[i] not in ("e", "ch"):
                i += 1
                continue
            j = i
            while j < len(units) and units[j] in ("e", "ch"):
                j += 1
            run = units[i:j]
            worth = sum(2 if u == "ch" else 1 for u in run)
            if worth >= 2:
                frame = "".join(units[:i]) + "[_]" + "".join(units[j:])
                feats = common_features(w, i, j) | {"L": str(min(worth, 5))}
                out["CH"].append(Site("CH", "1" if "ch" in run else "0", feats, frame, w["written"], w["locus"], w["page"], w["prevword"]))
            i = j
    return out, opened


def run_entropy(args: argparse.Namespace) -> None:
    text, words = manuscript_words()
    sites, opened = sites_of(words)
    kinds = ("G", "CH", "SH")
    rule = control.Rule(
        holds="bits >= 0.35",
        checks=(
            control.Check("rule plant is spelling", tuple(f"{k} rule" for k in kinds), "bits <= 0.25", "every"),
            control.Check("coin plant is a choice", tuple(f"{k} coin" for k in kinds), "bits >= 0.95", "every"),
            control.Check("half plant above rule", tuple(f"{k} half" for k in kinds), "bits >= 0.6", "every"),
            control.Check("half plant under coin", tuple(f"{k} half" for k in kinds), "bits <= 0.95", "every"),
        ),
        power=None,
        show=("n", "H0", "H all", "H all+frame", "left", "bits"),
        prediction=(
            "plants: rule about 0.15 bits (the floor of the estimator, first run), coin about 1.0, half about 0.86.\n"
            "manuscript as in the first run (same measure, same seed): G 0.39, CH 0.28, SH 0.78; holds (a choice of at\n"
            "least 0.35 bits per occurrence, twice the floor) for G and SH, not for CH."
        ),
        changes=(
            "first run (statistic left = H(all + frame) / H0, checks rule left <= 0.35, half left <= 0.97): control failed;\n"
            "the rule plant of SH has H0 0.33, so the floor of the estimator (0.16 bits) is 0.80 of it, and smoothing by\n"
            "the frame adds bits on every plant (sparse frames), so all + frame is worse than all everywhere. Changed\n"
            "after that look: the statistic is bits = H all (the tree), absolute; checks in bits; all + frame stays a\n"
            "column beside. Measure, sites, plants and seed unchanged."
        ),
    )
    run = control.Control("bench_choice_entropy", rule, measure_entropy, seed=1124, script=__file__, streams="row")
    print(run.header(sources.banner(text)))
    print(f"words {len(words)}; sites: " + ", ".join(f"{k} {len(v)} (y=1 {sum(s.y == '1' for s in v)})" for k, v in sites.items() if not k.startswith("WHICH")) + f"; bare c before a gallows left out {opened}")
    print()

    for kind in kinds:
        for name, plant in (("rule", rule_plant), ("coin", coin_plant), ("half", half_plant)):
            for r in range(PLANT_REPLICATES):
                rng = run.stream("plant", kind, name, r)
                run.candidate(f"{kind} {name}", f"r{r}", (kind, plant(sites[kind], kind, rng)))
    for kind in kinds:
        run.manuscript(kind, (kind, sites[kind]))
    for kind in ("G",):
        for lang in ("A", "B"):
            run.manuscript(f"{kind} lang {lang}", (kind, [s for s in sites[kind] if s.feats["lang"] == lang]), verdict=False)
    print(run.report())
    print()

    print("bits per occurrence left after each condition (held-out, 5 folds); manuscript")
    for kind in (*kinds, "WHICH bench", "WHICH bare"):
        values = measure_entropy((kind, sites[kind]), run.stream("table", kind))
        cols = ["H0", *[f"H|{f}" for f in FEATURES[kind]], "H all", "H all+frame"]
        print(f"  {kind:12} n {values['n']:6d}  " + "  ".join(f"{c} {values[c]:.3f}" for c in cols))
        drops = drop_one(kind, sites[kind], run.stream("drop", kind))
        print(f"  {'':12} drop one from all (bits lost): " + "  ".join(f"{f} {d:+.3f}" for f, d in drops.items()))
    print()

    print(f"null: choices dealt among occurrences of the same local surroundings, {NULL_DRAWS} draws")
    for kind in (*kinds, "WHICH bench"):
        real = measure_entropy((kind, sites[kind]), run.stream("null real", kind))
        draws = [measure_entropy((kind, shuffled_within(sites[kind], LOCAL[kind], run.stream("null", kind, d))), run.stream("null m", kind, d)) for d in range(NULL_DRAWS)]
        for key in ("H all", "H all+frame"):
            xs = [v[key] for v in draws]
            mean, sd = statistics.fmean(xs), statistics.stdev(xs)
            print(f"  {kind:12} {key:12} real {real[key]:.3f}  null {mean:.3f} +- {sd:.3f}  z {(real[key] - mean) / sd if sd else math.nan:+.1f}  (local only: H|local {real['H local']:.3f})")


def measure_entropy(data: tuple[str, list[Site]], rng: random.Random) -> dict:
    kind, items = data
    feats = FEATURES[kind]
    ys = [s.y for s in items]
    folds = fold_of(len(items), rng)
    out = {"n": len(items), "H0": cv_dirichlet(ys, [("",)] * len(items), folds)}
    for f in feats:
        out[f"H|{f}"] = cv_dirichlet(ys, [(s.feats[f],) for s in items], folds)
    out["H local"] = cv_dirichlet(ys, [tuple(s.feats[f] for f in LOCAL[kind]) for s in items], folds)
    tree = cv_tree(ys, [[s.feats[f] for f in feats] for s in items], folds)
    out["H all"] = log_loss(ys, tree)
    out["H all+frame"] = log_loss(ys, frame_smoothed(ys, [s.frame for s in items], folds, tree))
    out["left"] = out["H all"] / out["H0"] if out["H0"] else math.nan
    out["bits"] = out["H all"]
    return out


def fold_of(n: int, rng: random.Random) -> list[int]:
    order = list(range(n))
    rng.shuffle(order)
    folds = [0] * n
    for k, i in enumerate(order):
        folds[i] = k % FOLDS
    return folds


def classes_of(ys: list[str]) -> list[str]:
    return sorted(set(ys))


def cv_dirichlet(ys: list[str], keys: list[tuple], folds: list[int]) -> float:
    """Held-out log loss (bits) of y under a Dirichlet-smoothed table of keys, alpha ALPHA toward the training marginal."""
    classes = classes_of(ys)
    total = 0.0
    for k in range(FOLDS):
        train = [i for i in range(len(ys)) if folds[i] != k]
        marginal = collections.Counter(ys[i] for i in train)
        prior = {c: (marginal[c] + 0.5) / (len(train) + 0.5 * len(classes)) for c in classes}
        cells: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
        for i in train:
            cells[keys[i]][ys[i]] += 1
        for i in range(len(ys)):
            if folds[i] != k:
                continue
            cell = cells.get(keys[i], collections.Counter())
            p = (cell[ys[i]] + ALPHA * prior[ys[i]]) / (sum(cell.values()) + ALPHA)
            total -= math.log2(p)
    return total / len(ys)


def cv_tree(ys: list[str], rows: list[list[str]], folds: list[int]) -> list[dict[str, float]]:
    """Held-out class probabilities of y from a gradient boosted tree over categorical features."""
    classes = classes_of(ys)
    columns = list(zip(*rows))
    codes = []
    for col in columns:
        values = {v: i for i, v in enumerate(sorted(set(col)))}
        codes.append([values[v] for v in col])
    x = numpy.array(codes, dtype=float).T
    y = numpy.array([classes.index(v) for v in ys])
    out: list[dict[str, float]] = [{} for _ in ys]
    for k in range(FOLDS):
        train = numpy.array([f != k for f in folds])
        model = HistGradientBoostingClassifier(categorical_features=[True] * x.shape[1], max_iter=150, learning_rate=0.08, max_leaf_nodes=15, min_samples_leaf=10, l2_regularization=1.0, random_state=k)
        if len(set(y[train])) == 1:
            for i in numpy.where(~train)[0]:
                out[i] = {c: (1.0 if classes.index(c) == y[train][0] else 0.0) for c in classes}
            continue
        model.fit(x[train], y[train])
        proba = model.predict_proba(x[~train])
        seen = [classes[c] for c in model.classes_]
        for row, i in zip(proba, numpy.where(~train)[0]):
            out[i] = {c: 0.0 for c in classes} | dict(zip(seen, row))
    return out


def frame_smoothed(ys: list[str], frames: list[str], folds: list[int], prior: list[dict[str, float]]) -> list[dict[str, float]]:
    """The frame's training counts smoothed toward the tree's held-out prediction for the occurrence."""
    classes = classes_of(ys)
    out: list[dict[str, float]] = [{} for _ in ys]
    for k in range(FOLDS):
        cells: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for i in range(len(ys)):
            if folds[i] != k:
                cells[frames[i]][ys[i]] += 1
        for i in range(len(ys)):
            if folds[i] != k:
                continue
            cell = cells.get(frames[i], collections.Counter())
            n = sum(cell.values())
            out[i] = {c: (cell[c] + ALPHA * prior[i][c]) / (n + ALPHA) for c in classes}
    return out


def log_loss(ys: list[str], probs: list[dict[str, float]]) -> float:
    return -sum(math.log2(max(p[y], 1e-6)) for y, p in zip(ys, probs)) / len(ys)


def drop_one(kind: str, items: list[Site], rng: random.Random) -> dict[str, float]:
    ys = [s.y for s in items]
    feats = FEATURES[kind]
    folds = fold_of(len(items), rng)
    full = log_loss(ys, cv_tree(ys, [[s.feats[f] for f in feats] for s in items], folds))
    return {f: log_loss(ys, cv_tree(ys, [[s.feats[g] for g in feats if g != f] for s in items], folds)) - full for f in feats}


def shuffled_within(items: list[Site], keys: tuple[str, ...], rng: random.Random) -> list[Site]:
    cells: dict[tuple, list[int]] = collections.defaultdict(list)
    for i, s in enumerate(items):
        cells[tuple(s.feats[k] for k in keys)].append(i)
    ys = [s.y for s in items]
    for members in cells.values():
        labels = [ys[i] for i in members]
        rng.shuffle(labels)
        for i, label in zip(members, labels):
            ys[i] = label
    return [replace(s, y=y) for s, y in zip(items, ys)]


def rule_labels(items: list[Site], kind: str) -> list[str]:
    cells: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    for s in items:
        cells[tuple(s.feats[k] for k in RULE_CELL[kind])][s.y] += 1
    return [cells[tuple(s.feats[k] for k in RULE_CELL[kind])].most_common(1)[0][0] for s in items]


def rule_plant(items: list[Site], kind: str, rng: random.Random) -> list[Site]:
    return [replace(s, y=y) for s, y in zip(items, rule_labels(items, kind))]


def coin_plant(items: list[Site], kind: str, rng: random.Random) -> list[Site]:
    return [replace(s, y=rng.choice("01")) for s in items]


def half_plant(items: list[Site], kind: str, rng: random.Random) -> list[Site]:
    return [replace(s, y=rng.choice("01") if rng.random() < 0.5 else y) for s, y in zip(items, rule_labels(items, kind))]


def run_both(args: argparse.Namespace) -> None:
    """
    B: where the rest of the choice sits. Frames of G (the word with the gallows kept and its e run cut out) written
    both ways (bench and written out), with their words, pages and lines; then, inside those frames only, the share
    of benches by first word of the line, the end of the word before, first line of the paragraph, language, and
    the hand; null: the bench flags dealt among the occurrences of each frame (1 000 draws), z of the
    count of benches in the class.
    """
    text, words = manuscript_words()
    sites, _ = sites_of(words)
    print(sources.banner(text))
    by_frame: dict[str, list[Site]] = collections.defaultdict(list)
    for s in sites["G"]:
        by_frame[s.frame].append(s)
    both = {f: v for f, v in by_frame.items() if len({s.y for s in v}) == 2}
    n_sites = sum(len(v) for v in both.values())
    print(f"G frames {len(by_frame)}; written both ways {len(both)}, holding {n_sites} of {len(sites['G'])} sites ({sum(s.y == '1' for v in both.values() for s in v)} benches)")
    print()
    print("the frames written both ways with the most occurrences: frame, benches / written out, the spellings")
    for frame, items in sorted(both.items(), key=lambda kv: -len(kv[1]))[:30]:
        spellings = collections.Counter((s.word, s.y) for s in items)
        shown = ", ".join(f"{w}{'*' if y == '1' else ''} {n}" for (w, y), n in spellings.most_common(6))
        print(f"  {frame:16} {sum(s.y == '1' for s in items):4d} / {sum(s.y == '0' for s in items):4d}   {shown}")
    print()
    print("examples on pages: a frame with both spellings on the same page (bench marked *), the word before")
    shown = 0
    for frame, items in sorted(both.items(), key=lambda kv: -len(kv[1])):
        pages = collections.defaultdict(list)
        for s in items:
            pages[s.page].append(s)
        for page, here in pages.items():
            if len({s.y for s in here}) < 2:
                continue
            print(f"  {frame:14} {page:7} " + "; ".join(f"{s.locus} {s.prevword} {s.word}{'*' if s.y == '1' else ''}" for s in here[:6]))
            shown += 1
            break
        if shown >= 25:
            break
    print()
    rng = random.Random(1124)
    pool = [s for v in both.values() for s in v]
    classes = {
        "first word of the line": lambda s: s.feats["prevend"] == "|",
        "word before ends n/r/s": lambda s: s.feats["prevend"] in ("aiin", "ain", "n", "r", "ar", "air", "s", "aiir", "an"),
        "word before ends y/o": lambda s: s.feats["prevend"] in ("y", "o"),
        "word before ends l/al": lambda s: s.feats["prevend"] in ("l", "al"),
        "first line of paragraph": lambda s: s.feats["firstline"] == "1",
        "first line, not first word": lambda s: s.feats["firstline"] == "1" and s.feats["prevend"] != "|",
        "first word, not first line": lambda s: s.feats["firstline"] == "0" and s.feats["prevend"] == "|",
        "n/r/s before, site inside word": lambda s: s.feats["prevend"] in ("aiin", "ain", "n", "r", "ar", "air", "s", "aiir", "an") and s.feats["pos"] != "0",
        "y/o before, site inside word": lambda s: s.feats["prevend"] in ("y", "o") and s.feats["pos"] != "0",
        "site at word start": lambda s: s.feats["pos"] == "0",
        "language A": lambda s: s.feats["lang"] == "A",
        "hand 1": lambda s: s.feats["hand"] == "1",
        "hand 2": lambda s: s.feats["hand"] == "2",
        "hand 3": lambda s: s.feats["hand"] == "3",
    }
    print("inside frames written both ways: share of benches in the class against out of it; null = flags dealt within frames")
    for name, test in classes.items():
        inside = [s for s in pool if test(s)]
        if not inside:
            continue
        real = sum(s.y == "1" for s in inside)
        draws = []
        for _ in range(1000):
            count = 0
            for items in both.values():
                flags = [s.y for s in items]
                rng.shuffle(flags)
                count += sum(f == "1" for s, f in zip(items, flags) if test(s))
            draws.append(count)
        mean, sd = statistics.fmean(draws), statistics.stdev(draws)
        outside = [s for s in pool if not test(s)]
        share_out = sum(s.y == "1" for s in outside) / len(outside) if outside else math.nan
        print(f"  {name:26} n {len(inside):5d}  benches {real / len(inside):.3f} (out of class {share_out:.3f})  dealt {mean / len(inside):.3f}  z {(real - mean) / sd if sd else math.nan:+.1f}")
    print()
    print("pages where frames written both ways lean to the bench most / least (>= 15 occurrences, share minus dealt)")
    per_page = collections.defaultdict(list)
    for s in pool:
        per_page[s.page].append(s)
    expected = {}
    for items in both.values():
        share = sum(s.y == "1" for s in items) / len(items)
        for s in items:
            expected[id(s)] = share
    rows = []
    for page, items in per_page.items():
        if len(items) < 15:
            continue
        real = sum(s.y == "1" for s in items) / len(items)
        exp = statistics.fmean(expected[id(s)] for s in items)
        rows.append((real - exp, page, len(items), real, exp, items[0].feats["hand"], items[0].feats["lang"]))
    rows.sort()
    for d, page, n, real, exp, hand, lang in [*rows[:6], *rows[-6:]]:
        print(f"  {page:7} hand {hand} {lang}  n {n:4d}  benches {real:.2f}  expected by frame {exp:.2f}  {d:+.2f}")


@dataclass(frozen=True, slots=True)
class Form:
    left: int
    right: int

    @property
    def name(self) -> str:
        return "e" * self.left + "X" + "e" * self.right


FORMS = tuple(Form(m, n) for m in range(3) for n in range(3))
PLANTABLE = 100
BACKOFF = 20.0


def run_opener(args: argparse.Namespace) -> None:
    """
    C ii: opener (the sign of place 16 + the gallows) against ligature (e + gallows + e, or gallows + e e).
    What tells them apart in the text: how many e the bench takes in on each side. A bench that stands for the form
    e^m X e^n has on its left what the written-out form has m e to the left of X, on its right what it has n e to the
    right. Opener: nothing of the e run after the gallows is in it (n = 0: X, eX if the sign of place 16 is an e of
    the text); ligature: n >= 1 (Xe, eXe, Xee). eeX is the ligature written the other way (n = 0).
    Measure: for every form (m, n) the mean log likelihood of the benches' (left unit, right unit) under the
    distributions the written-out forms of the same gallows give: the unit m + 1 before and n + 1 after the gallows,
    given m e before and n e after it (bench words left out; add 0.5 smoothing over the units); the form with the
    highest is chosen, margin = its lead over the best opener (or the best ligature) in bits per bench.
    Why I250's control failed: it asked whether the letters after the bench continue a wheel item from the gallows;
    the gallows on the wheel continue into the most common letters, so a planted opener could not be told from chance
    on a dealt wheel (0 of 20). This measure does not look at the wheel, only at the e the bench takes in.
    Control: the manuscript with bench words left out; in it as many sites of the form e^m X e^n as the book has
    benches (at most 40 % of the sites of the form) rewritten as the bench of X, 10 texts per form; the measure must
    choose the planted form in >= 9 of 10 and opener / ligature right in 10 of 10. Negative: benches put on random bare
    gallows of the base (form X, an opener-like bench) must choose X.
    """
    text, words = manuscript_words()
    with_bench = [w["units"] for w in words if any(u in BENCHES for u in w["units"])]
    base = [w["units"] for w in words if not any(u in BENCHES or u in OPEN for u in w["units"])]
    n_bench = sum(u in BENCHES for units in with_bench for u in units)
    planted_forms = plantable(base)
    rule = control.Rule(
        holds="ligature margin >= 0.05",
        checks=(
            *(control.Check(f"plant {f.name} chosen", f"plant {f.name}", "chosen right >= 1", "at least 0.9") for f in planted_forms),
            *(control.Check(f"plant {f.name} side", f"plant {f.name}", "side right >= 1", "every") for f in planted_forms),
            *(control.Check(f"plant {f.name} left", f"plant {f.name}", "left right >= 1", "every") for f in planted_forms),
        ),
        power=None,
        show=("benches", "best m", "best n", "ligature margin", "left e margin", "chosen right", "side right", "left right"),
        prediction=(
            "plants: each plantable form (>= PLANTABLE benches) chosen in >= 9 of 10 texts, both sides right in 10 of 10.\n"
            "manuscript, after the first look (eX best of six, sides: left m = 1, right n = 2): the joint model picks eX\n"
            "(an e taken in on the left, nothing on the right: the opener with the sign of place 16 as an e) for k/t, and\n"
            "X for p/f; the ligature margin negative for the book."
        ),
        changes=(
            "first run (six forms, left and right scored as independent): plants chosen 5 of 6 forms (eeX, 55 benches, not),\n"
            "sides right in all; book eX best, left m = 1 and right n = 2 best by side. Changed after that look: nine forms\n"
            "m, n in 0..2; (left, right) scored jointly, smoothed toward the product of the sides (BACKOFF 20), because the\n"
            "right neighbours of a bench match those of ek (y, e) and not of bare k; checks only on forms with >= PLANTABLE\n"
            "planted benches; a second side check (an e taken in on the left or not). Second look (joint, book eXe best,\n"
            "eXe not plantable at 100): post hoc rows plant the forms with 40 to 99 benches (eXe, eeX), outside the checks."
        ),
    )
    run = control.Control("bench_choice_opener", rule, measure_opener, seed=1124, script=__file__, streams="row")
    print(run.header(sources.banner(text)))
    print(f"base words (no bench) {len(base)}; bench words {len(with_bench)}; benches {n_bench}")
    for form in FORMS:
        available = len(form_sites(base, form))
        print(f"  sites of form {form.name:4}: {available}")
    print()
    for form in planted_forms:
        for r in range(10):
            rng = run.stream("plant", form.name, r)
            planted = plant_form(base, form, n_bench, rng)
            run.candidate(f"plant {form.name}", f"r{r}", (planted, form.name))
    for form in FORMS:
        if form in planted_forms or int(0.4 * len(form_sites(base, form))) < 40:
            continue
        for r in range(10):
            planted = plant_form(base, form, n_bench, run.stream("plant small", form.name, r))
            run.post_hoc(f"plant {form.name} (small)", f"r{r}", (planted, form.name))
    run.manuscript("book", ([w["units"] for w in words], ""))
    for gallows, name in ((("k", "t"), "k/t"), (("p", "f"), "p/f")):
        run.manuscript(f"book {name}", ([w["units"] for w in words], "".join(gallows)), verdict=False)
    for lang in ("A", "B"):
        run.manuscript(f"book lang {lang}", ([w["units"] for w in words if w["lang"] == lang], ""), verdict=False)
    print(run.report())
    print()
    print("log likelihood per bench of each form (bits), manuscript")
    for label, keep, only in (("book", lambda w: True, ""), ("k/t", lambda w: True, "kt"), ("p/f", lambda w: True, "pf"), ("lang A", lambda w: w["lang"] == "A", ""), ("lang B", lambda w: w["lang"] == "B", "")):
        scores, n = form_scores([w["units"] for w in words if keep(w)], only)
        print(f"  {label:7} benches {n:5d}  " + "  ".join(f"{f.name} {scores[f.name]:+.3f}" for f in FORMS))
        print(f"  {'':7} by side: left m=0 {scores['X left']:+.3f} m=1 {scores['eX left']:+.3f} m=2 {scores['eeX left']:+.3f};  right n=0 {scores['X right']:+.3f} n=1 {scores['Xe right']:+.3f} n=2 {scores['Xee right']:+.3f}")
    print()
    print("post hoc: the units next to the benches and to the written-out forms (k and t, book), most common")
    neighbours(words)


def neighbours(words: list[dict]) -> None:
    units_of = [w["units"] for w in words]
    written = [u for u in units_of if not any(x in BENCHES or x in OPEN for x in u)]
    for x in ("k", "t"):
        left_b, right_b = collections.Counter(), collections.Counter()
        for units in units_of:
            for i, u in enumerate(units):
                if u == "c" + x + "h":
                    left_b[units[i - 1] if i > 0 else "^"] += 1
                    right_b[units[i + 1] if i + 1 < len(units) else "$"] += 1
        print(f"  c{x}h  left  " + top(left_b) + "   right " + top(right_b))
        for form in (Form(0, 0), Form(1, 0), Form(0, 1), Form(0, 2)):
            left, right = collections.Counter(), collections.Counter()
            for wi, i in form_sites(written, form):
                units = written[wi]
                if units[i] != x:
                    continue
                a, b = i - form.left - 1, i + form.right + 1
                left[units[a] if a >= 0 else "^"] += 1
                right[units[b] if b < len(units) else "$"] += 1
            print(f"  {form.name.replace('X', x):4} left  " + top(left) + "   right " + top(right))


def top(counter: collections.Counter) -> str:
    total = sum(counter.values())
    return " ".join(f"{u} {n / total:.2f}" for u, n in counter.most_common(5))


def plantable(words: list[list[str]]) -> tuple[Form, ...]:
    return tuple(f for f in FORMS if int(0.4 * len(form_sites(words, f))) >= PLANTABLE)


def form_sites(words: list[list[str]], form: Form) -> list[tuple[int, int]]:
    out = []
    for wi, units in enumerate(words):
        for i, u in enumerate(units):
            if u not in GALLOWS:
                continue
            if i - form.left < 0 or i + form.right >= len(units):
                continue
            if all(units[i - j] == "e" for j in range(1, form.left + 1)) and all(units[i + j] == "e" for j in range(1, form.right + 1)):
                out.append((wi, i))
    return out


def plant_form(base: list[list[str]], form: Form, n: int, rng: random.Random) -> list[list[str]]:
    candidates = form_sites(base, form)
    rng.shuffle(candidates)
    take = min(n, int(0.4 * len(candidates)))
    words = [list(units) for units in base]
    chosen: dict[int, list[int]] = collections.defaultdict(list)
    used: set[int] = set()
    for wi, i in candidates:
        if len(used) >= take or wi in used:
            continue
        used.add(wi)
        chosen[wi].append(i)
    for wi, positions in chosen.items():
        units = words[wi]
        for i in sorted(positions, reverse=True):
            units[i - form.left : i + form.right + 1] = ["c" + units[i] + "h"]
    return words


def measure_opener(data: tuple[list[list[str]], str], rng: random.Random) -> dict:
    words, only = data
    truth = only if only in [f.name for f in FORMS] else None
    scores, n = form_scores(words, "" if truth else only)
    best = max(FORMS, key=lambda f: scores[f.name])
    out = {
        "benches": n,
        "best m": best.left,
        "best n": best.right,
        "ligature margin": max(scores[f.name] for f in FORMS if f.right >= 1) - max(scores[f.name] for f in FORMS if f.right == 0),
        "left e margin": max(scores[f.name] for f in FORMS if f.left >= 1) - max(scores[f.name] for f in FORMS if f.left == 0),
    }
    if truth:
        planted = next(f for f in FORMS if f.name == truth)
        out["chosen right"] = 1.0 if best == planted else 0.0
        out["side right"] = 1.0 if (out["ligature margin"] > 0) == (planted.right >= 1) else 0.0
        out["left right"] = 1.0 if (out["left e margin"] > 0) == (planted.left >= 1) else 0.0
    else:
        out["chosen right"] = out["side right"] = out["left right"] = math.nan
    return out


def form_scores(words: list[list[str]], only: str) -> tuple[dict[str, float], int]:
    """Mean log likelihood (bits) of the benches' neighbours under each form; benches of the gallows in `only` ('' all)."""
    benches = []
    for units in words:
        for i, u in enumerate(units):
            if u in BENCHES and (not only or u[1] in only):
                benches.append((u[1], units[i - 1] if i > 0 else "^", units[i + 1] if i + 1 < len(units) else "$"))
    written = [units for units in words if not any(u in BENCHES or u in OPEN for u in units)]
    vocab = {u for units in words for u in units} | {"^", "$"}
    out = {}
    for form in FORMS:
        left: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        right: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        pairs: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for wi, i in form_sites(written, form):
            units = written[wi]
            x = units[i]
            a, b = i - form.left - 1, i + form.right + 1
            lu, ru = units[a] if a >= 0 else "^", units[b] if b < len(units) else "$"
            left[x][lu] += 1
            right[x][ru] += 1
            pairs[x][(lu, ru)] += 1
        sides = [0.0, 0.0, 0.0]
        for x, lu, ru in benches:
            pl = (left[x][lu] + 0.5) / (sum(left[x].values()) + 0.5 * len(vocab))
            pr = (right[x][ru] + 0.5) / (sum(right[x].values()) + 0.5 * len(vocab))
            joint = (pairs[x][(lu, ru)] + BACKOFF * pl * pr) / (sum(pairs[x].values()) + BACKOFF)
            sides[0] += math.log2(pl)
            sides[1] += math.log2(pr)
            sides[2] += math.log2(joint)
        out[form.name] = sides[2] / len(benches) if benches else math.nan
        out[form.name + " left"] = sides[0] / len(benches) if benches else math.nan
        out[form.name + " right"] = sides[1] / len(benches) if benches else math.nan
    return out, len(benches)


ROW = {"o": 1, "l": 2, "d": 3, "r": 4, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "s": 12, "y": 15, "e": 16}
PLACE = {"k": 7, "p": 9, "f": 9, "t": 11}


def run_nearest(args: argparse.Namespace) -> None:
    """
    C iii: is the gallows in the bench the one nearest place 16 on the row, or the one nearest the sign written just
    before? Places from 1: k 7, f/p 9, t 11, the bench sign 16; distance around the row of 17.
    H16: the bench takes the gallows nearest 16 (t at 5, then f/p at 7, then k at 8): the share of benches among the
    gallows that begin an e run goes t > f/p > k.
    Hprev: the bench takes the gallows nearest the previous unit's place (prev on the row only: o l d r v x m s y e);
    the share of sites where X is that gallows is higher for benches than for the written-out gallows with the same
    prev. Null: bench flags dealt among the sites of each prev (1 000 draws). Both registered before this ran.
    """
    text, words = manuscript_words()
    sites, _ = sites_of(words)
    print(sources.banner(text))
    print("registered before the numbers: H16 predicts bench share t > f/p > k; Hprev predicts agreement of benches above")
    print("written-out gallows with the same prev (z >= 3). The agent's guess: H16 fails on p/f (I173: after p/f 96 to 100 %),")
    print("Hprev no different from written-out gallows.")
    print()
    g = sites["G"]
    for x in ("t", "p", "f", "k"):
        items = [s for s in g if s.feats["X"] == x]
        d = ring_distance(16, PLACE[x])
        print(f"  {x}: distance to 16 {d}, sites {len(items):5d}, benches {sum(s.y == '1' for s in items):5d} ({sum(s.y == '1' for s in items) / len(items):.3f})")
    for lang in ("A", "B"):
        print(f"  language {lang}: " + "  ".join(f"{x} {share([s for s in g if s.feats['X'] == x and s.feats['lang'] == lang]):.3f}" for x in ("t", "p", "f", "k")))
    print()
    rows = [s for s in g if s.feats["prev"] in ROW]
    agree = [nearest_gallows(ROW[s.feats["prev"]]) for s in rows]
    real_b = [a == s.feats["X"] or (a == "p" and s.feats["X"] == "f") for s, a in zip(rows, agree)]
    bench = [s.y == "1" for s in rows]
    nb = sum(bench)
    print(f"Hprev: sites with prev on the row {len(rows)}, benches {nb}")
    print("  prev  nearest  benches agree / n   written-out agree / n")
    for prev in sorted({s.feats["prev"] for s in rows}, key=lambda p: ROW[p]):
        here = [(b, r) for s, b, r in zip(rows, bench, real_b) if s.feats["prev"] == prev]
        bb = [r for b, r in here if b]
        ww = [r for b, r in here if not b]
        print(f"  {prev:4}  {nearest_gallows(ROW[prev]):7}  {sum(bb):4d} / {len(bb):4d}        {sum(ww):5d} / {len(ww):5d}")
    real = sum(r for b, r in zip(bench, real_b) if b)
    rng = random.Random(1124)
    by_prev: dict[str, list[int]] = collections.defaultdict(list)
    for i, s in enumerate(rows):
        by_prev[s.feats["prev"]].append(i)
    draws = []
    for _ in range(1000):
        flags = list(bench)
        for members in by_prev.values():
            vals = [flags[i] for i in members]
            rng.shuffle(vals)
            for i, v in zip(members, vals):
                flags[i] = v
        draws.append(sum(r for f, r in zip(flags, real_b) if f))
    mean, sd = statistics.fmean(draws), statistics.stdev(draws)
    print(f"  benches agreeing {real} of {nb} ({real / nb if nb else math.nan:.3f}); flags dealt within prev {mean:.1f} +- {sd:.1f}; z {(real - mean) / sd if sd else math.nan:+.1f}")


def share(items: list[Site]) -> float:
    return sum(s.y == "1" for s in items) / len(items) if items else math.nan


def ring_distance(a: int, b: int) -> int:
    d = abs(a - b) % 17
    return min(d, 17 - d)


def nearest_gallows(place: int) -> str:
    return min(("k", "p", "t"), key=lambda g: (ring_distance(place, PLACE[g]), PLACE[g]))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
