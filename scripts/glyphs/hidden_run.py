"""
Milestone 3 runner: does one EVA glyph hide two letters? Shape split x context, controls and Gothic calibration.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/hidden_run.py [voynich|gothic] [scribes]
"""

from __future__ import annotations

import cv2
import sys
import pickle
import numpy as np
from pathlib import Path
from glyphs.hidden_lib import Item
from glyphs.gates import gate_crops
from glyphs.hidden_lib import purity
from glyphs.crops2 import load_crops2
from glyphs.hidden_lib import cluster
from glyphs.hidden_lib import dual_test
from glyphs.hidden_lib import line_info
from glyphs.hidden_lib import truth_ari
from glyphs.hidden_lib import make_items
from glyphs.hidden_lib import blind_split
from glyphs.hidden_lib import hog_features
from glyphs.hidden_lib import split_report
from glyphs.hidden_lib import context_test
from glyphs.hidden_lib import trim_outliers

OUTPUT_DIR = Path("../images/glyphs")
GOTHIC_CACHE = Path("scans/gothic_results_minims.pkl")
STRICT = {"word_deviation": 0.7, "glyph_band": 0.4}
GLYPHS = ["o", "e", "y", "d", "a", "l", "r", "n", "ch", "k", "t", "s", "i"]
CONTROLS = {"kt": {"k": "kt", "t": "kt"}, "ao": {"a": "ao", "o": "ao"}, "chsh": {"ch": "chsh", "sh": "chsh"}, "ec": {"e": "ec", "c": "ec"}}
MIN_ITEMS = 60
TILES = 22
TILE_ROWS = 80


def fmt(value: float) -> str:
    return "  nan" if value != value else f"{value:5.2f}"


def evaluate(name: str, items: list[Item], truth: bool = False, ks: tuple = (2, 3)) -> dict:
    out = {}
    if len(items) >= MIN_ITEMS:
        before = len(items)
        items = trim_outliers(items)
        print(f"{name}: {before} items, {before - len(items)} trimmed as outlier clusters")

    if len(items) >= MIN_ITEMS:
        dual = dual_test(items)
        out["dual"] = dual
        print(f"{name}: DUAL context->shape (gain nats/crop, z vs shuffled contexts): " + " | ".join(f"{f} {d['gain']:.3f} z={d['z']:.1f} p={d['p']:.3f}" for f, d in dual.items()))

    for k in ks:
        if len(items) < MIN_ITEMS * (k - 1):
            print(f"{name}: k={k} skipped, only {len(items)} items")
            continue

        report = split_report(items, k)
        context = context_test(items, report["labels"])
        out[k] = (report, context)
        shares = "/".join(f"{np.mean(report['labels'] == c):.2f}" for c in range(k))
        extra = ""
        if k == 2:
            extra = f" AUC {fmt(report['auc'])} (gauss-null {fmt(report['auc_null'])}, random split {fmt(report['auc_random'])}) HOG-ARI {fmt(report['hog_ari'])}"

        print(f"{name} k={k} n={report['n']} shares {shares} sil {report['silhouette']:.3f} (null {report['null_mean']:.3f}, max {report['null_max']:.3f}, z {report['z']:.1f}) stab-ARI {fmt(report['stability'])} pageV {report['page_v']:.2f} width {'/'.join(f'{w:.0f}' for w in report['width'])} ink {'/'.join(f'{w:.0f}' for w in report['ink'])}{extra}")
        singles = " ".join(f"{f}={fmt(context[f])}" for f in ("pos", "prev", "next", "pw", "line", "word", "combined"))
        print(f"    context error removed (base err {context['base_error']:.2f}): {singles} | best {context['best']} {fmt(context['best_value'])} (perm-null best {fmt(context['null_best_mean'])}, p {context['p']:.3f})")
        if k == 2:
            print(f"ROW {name} n={report['n']} stab={fmt(report['stability'])} hogARI={fmt(report['hog_ari'])} sil_z={report['z']:.1f} split_ctx_best={context['best']}:{fmt(context['best_value'])}(p={context['p']:.2f}) dual_all_z={dual['all']['z']:.1f} gain={dual['all']['gain']:.3f} dual_feat_z=" + ",".join(f"{f}:{dual[f]['z']:.1f}" for f in ('pos', 'prev', 'next', 'pw', 'line')))

        if truth:
            names = sorted({i.truth for i in items})
            codes = np.array([names.index(i.truth) for i in items])
            hog_split = cluster(hog_features(items), 2)
            print(f"    vs true labels {names}: purity {purity(report['labels'], np.array([i.truth for i in items])):.2f} ARI {truth_ari(report['labels'], codes):.2f} (HOG split ARI {truth_ari(hog_split, codes):.2f})")
            real = context_test(items, codes)
            print(f"    context predicts the TRUE label: " + " ".join(f"{f}={fmt(real[f])}" for f in ("pos", "prev", "next", "pw", "line", "word", "combined")) + f" | best {real['best']} {fmt(real['best_value'])} p {real['p']:.3f}")

    return out


def tile(mask: np.ndarray, columns: int) -> np.ndarray:
    canvas = np.full((TILE_ROWS, columns), 255, np.uint8)
    width = min(mask.shape[1], columns - 2)
    left = (columns - width) // 2
    canvas[:, left : left + width] = 255 - mask[:, :width] * 255
    canvas[:, 0] = 200
    return canvas


def montage(path: Path, blocks: list[tuple[str, list[Item], np.ndarray]]) -> None:
    rng = np.random.RandomState(0)
    rows = []
    for title, items, labels in blocks:
        columns = 100 if items[0].label in ("ch", "sh") else 56
        for cluster in range(int(labels.max()) + 1):
            members = np.flatnonzero(labels == cluster)
            chosen = members[rng.permutation(len(members))[:TILES]]
            tiles = [tile(items[i].crop.mask, columns) for i in chosen]
            tiles += [np.full((TILE_ROWS, columns), 255, np.uint8)] * (TILES - len(tiles))
            header = np.full((TILE_ROWS, 150), 255, np.uint8)
            cv2.putText(header, title, (2, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.45, 0, 1)
            cv2.putText(header, f"sub {cluster} n={len(members)}", (2, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.45, 0, 1)
            rows.append(np.hstack([header] + tiles))
            rows.append(np.full((6, rows[-1].shape[1]), 128, np.uint8))

    cv2.imwrite(str(path), np.vstack(rows))


def voynich(scribes: str) -> None:
    crops = load_crops2()
    info = line_info(crops)
    gated = gate_crops(crops, **STRICT)
    for scribe in scribes:
        own = make_items([c for c in gated if c.scribe == scribe], info, composites=True)
        print(f"\n##### Voynich scribe {scribe}: {len(own)} items, pages {len({i.page for i in own})}")
        for glyph in GLYPHS:
            members = [i for i in own if i.label == glyph]
            print(f"\n=== glyph {glyph} (scribe {scribe})")
            result = evaluate(f"{glyph}/s{scribe}", members)
            if 2 in result:
                montage(OUTPUT_DIR / f"split_{glyph}_s{scribe}.png", [(f"{glyph} scribe {scribe}", members, result[2][0]["labels"])])

        for control, merge in CONTROLS.items():
            members = [Item(i.crop, merge[i.label], i.truth, i.scribe, i.page, i.context) for i in own if i.label in merge]
            print(f"\n=== CONTROL {control} (scribe {scribe}), true labels merged")
            result = evaluate(f"{control}/s{scribe}", members, truth=True, ks=(2,))
            if 2 in result:
                montage(OUTPUT_DIR / f"split_ctrl_{control}_s{scribe}.png", [(f"{control} scribe {scribe}", members, result[2][0]["labels"])])

        rng = np.random.RandomState(9)
        for glyph in ("o", "e"):
            members = [i for i in own if i.label == glyph]
            halves = rng.permutation(len(members)) % 2
            print(f"\n=== CONTROL random halves of {glyph} (scribe {scribe}): context vs a random split")
            print("    ", {f: round(v, 2) for f, v in context_test(members, halves).items() if isinstance(v, float)})


def voynich_loose() -> None:
    crops = load_crops2()
    info = line_info(crops)
    gated = gate_crops(crops, word_deviation=0.9, glyph_band=0.5)
    for scribes in ("3", "2", "23"):
        own = make_items([c for c in gated if c.scribe in scribes], info)
        print(f"\n##### Voynich loose gate, scribes {scribes}: {len(own)} items")
        for glyph in ("t", "k"):
            members = [i for i in own if i.label == glyph]
            print(f"\n=== glyph {glyph} loose (scribes {scribes})")
            result = evaluate(f"{glyph}/loose/s{scribes}", members)
            if 2 in result:
                montage(OUTPUT_DIR / f"split_{glyph}_loose_s{scribes}.png", [(f"{glyph} loose s{scribes}", members, result[2][0]["labels"])])

        members = [Item(i.crop, "kt", i.truth, i.scribe, i.page, i.context) for i in own if i.label in ("k", "t")]
        print(f"\n=== CONTROL kt loose (scribes {scribes})")
        evaluate(f"kt/loose/s{scribes}", members, truth=True, ks=(2,))


def voynich_wide() -> None:
    crops = load_crops2()
    info = line_info(crops)
    for deviation, band in ((1.5, 0.9), (3.0, 3.0)):
        gated = gate_crops(crops, word_deviation=deviation, glyph_band=band)
        own = make_items([c for c in gated if c.scribe in "23"], info)
        members = [i for i in own if i.label == "t"]
        print(f"\n##### Voynich wide gate {deviation}/{band}, scribes 2+3: {len(own)} items, t {len(members)}")
        result = evaluate(f"t/wide{deviation}/s23", members)
        if 2 in result:
            montage(OUTPUT_DIR / f"split_t_wide{deviation}_s23.png", [(f"t wide {deviation} s23", members, result[2][0]["labels"])])

        rng = np.random.RandomState(0)
        for pair in ("ao", "ec"):
            pool = [i for i in own if i.label in pair]
            for repeat in range(4):
                chosen = [pool[j] for j in rng.permutation(len(pool))[: len(members)]]
                dual = dual_test(chosen)
                print(f"power {pair} n={len(chosen)} (same gate): dual all z={dual['all']['z']:.1f} gain={dual['all']['gain']:.3f}")


def montages() -> None:
    crops = load_crops2()
    info = line_info(crops)
    strict = gate_crops(crops, **STRICT)
    loose = gate_crops(crops, word_deviation=0.9, glyph_band=0.5)
    for glyph in GLYPHS:
        blocks = []
        for scribe in "321":
            source = loose if glyph == "t" else strict
            members = [i for i in make_items([c for c in source if c.scribe == scribe], info, composites=glyph == "ch") if i.label == glyph]
            if len(members) >= MIN_ITEMS:
                members = trim_outliers(members)
                blocks.append((f"{glyph} scribe {scribe}", members, blind_split(members)))

        if blocks:
            montage(OUTPUT_DIR / f"split_{glyph}.png", blocks)
            print(glyph, [(t, len(m)) for t, m, _ in blocks])


def gothic() -> None:
    crops = pickle.loads(GOTHIC_CACHE.read_bytes())["crops"]
    info = line_info(crops)
    gated = [c for c in gate_crops(crops, scribes="G", **STRICT) if c.label != "*"]
    own = make_items(gated, info)
    print(f"\n##### Gothic strict: {len(own)} items, pages {len({i.page for i in own})}")
    for control, merge in {"un": {"u": "un", "n": "un"}, "nm": {"n": "nm", "m": "nm"}, "iu": {"i": "iu", "u": "iu"}, "ce": {"c": "ce", "e": "ce"}, "ao": {"a": "ao", "o": "ao"}}.items():
        members = [Item(i.crop, merge[i.label], i.truth, i.scribe, i.page, i.context) for i in own if i.label in merge]
        print(f"\n=== GOTHIC merged {control}")
        result = evaluate(f"gothic-{control}", members, truth=True, ks=(2,))
        if 2 in result:
            montage(OUTPUT_DIR / f"split_gothic_{control}.png", [(f"gothic {control}", members, result[2][0]["labels"])])

    gothic_singles(own)


def gothic_singles(own: list[Item]) -> None:
    for letter in "eatsonrcdlim":
        members = [i for i in own if i.label == letter]
        print(f"\n=== GOTHIC single letter {letter}")
        evaluate(f"gothic-{letter}", members, ks=(2,))


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "voynich"
    if mode == "gothic":
        gothic()
    elif mode == "montage":
        montages()
    elif mode == "wide":
        voynich_wide()
    elif mode == "loose":
        voynich_loose()
    else:
        voynich(sys.argv[2] if len(sys.argv) > 2 else "32")


if __name__ == "__main__":
    main()
