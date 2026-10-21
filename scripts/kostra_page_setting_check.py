"""
Floor 2, measure v3, k 0, seamnone, form B: the true wheel k4c23signs2signrnearest gives d -0.392, its null wheels
about -0.05, with the same 59 settings each. Which of two explanations holds?
  (a) freedom: the 59 substitution tables of the true wheel differ more among themselves than those of the null
      wheels, so the free setting per page has more real choice and fits noise;
  (b) pages: the tables of the true wheel really fit single pages (a page has its own turn).

Measure   1 diversity per device: distinct tables of the 59, mean pairwise distance of two tables (share of the
            items writing a different piece), distinct pieces per setting; and on the manuscript the mean number of
            settings tied at a page's best coverage (the choice the hard EM of kostra.align_by_coverage gets).
          2 held-out halves: every page split into two halves, alternately by words inside every line (A the 1st,
            3rd ... word, B the 2nd, 4th ...; seamnone at k 0 parses a word the same wherever it stands). Each half
            is aligned alone as the run aligns a text (kostra_unwind.bits_cut: coverage, ties by hard EM). Bits per
            cut letter of B (EM over B's letters) at: B@A the page settings chosen on A; B@B chosen on B itself;
            B@perm A's settings handed to other pages (PERMS permutations, mean: the same settings without the
            page); B@common the one setting best on all of A. transfer = B@perm - B@A (> 0: a page's setting
            chosen on half its words also fits its other half). The same with A and B swapped; agree = share of
            pages whose A and B settings coincide, against chance from the two histograms.
          3 neighbours: on the whole manuscript, the share of neighbouring pages (in page order) at the same
            setting, against the same over PERMS shuffles of the page order (p one-sided).
Null      the null wheels of the run (kostra.shuffled_device, seeds 1..NULLS), and the shuffled text of the run
          (kostra_unwind.texts_v3: the words shuffled across all lines and pages) for every device.
Control   (b) needs transfer of the true wheel on the manuscript above every null wheel's and above its own on the
          shuffled text, where no page has anything of its own. The predictions are printed before measuring.
Merges    kostra's alphabet (units, sh as a bench, open order), pf and rs as is, q kept, the 40 pages by stride of
          the run (kostra_unwind.pages_of).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_page_setting_check.py > kostra_page_setting_check_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import itertools
import statistics
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import kostra_unwind as unwind  # noqa: E402

NULLS = 5
PERMS = 200
PERM_SEED = 4242


def device_skeleton(cut: str = "23", form: str = "B") -> kostra.Skeleton:
    return kostra.Skeleton(ring=4, cut=cut, family="signs", out=2, emit="sign", turn="vword", step=0, reach="nearest", group="2-4", form=form, q="keep")


def diversity(device: kostra.Device) -> dict:
    """Distinct tables, mean pairwise distance of two settings' tables, distinct pieces per setting."""
    tables = device.tables
    distances = [sum(a != b for a, b in zip(s, t)) / len(s) for s, t in itertools.combinations(tables, 2)]
    pieces = [len({p for p in t if p is not None}) for t in tables]
    return {"distinct": len({tuple(t) for t in tables}), "distance": statistics.fmean(distances), "pieces": statistics.fmean(pieces), "pieces_lo": min(pieces), "pieces_hi": max(pieces)}


def halves(pages: list[kostra.Page]) -> tuple[list[kostra.Page], list[kostra.Page]]:
    """Every page's words alternately into A and B inside every line; a page stays (maybe empty) in both."""
    out = ([], [])
    for page in pages:
        for half, start in zip(out, (0, 1)):
            paragraphs = [[line[start::2] for line in paragraph if line[start::2]] for paragraph in page.paragraphs]
            half.append(kostra.Page(page.name, [p for p in paragraphs if p], page.hand))
    return out


def aligned(unwinder: kostra.Unwinder, pages: list[kostra.Page]) -> tuple[list[int], list[list[kostra.Unwound]]]:
    unwinder.unwind_aligned(pages)
    chosen, per_setting = unwinder.aligned
    return list(chosen), per_setting


def ties(per_setting: list[list[kostra.Unwound]]) -> float:
    """Mean number of settings tied at a page's most words cut."""
    return statistics.fmean(sum(u.parsed == max(v.parsed for v in row) for u in row) for row in per_setting)


def bits_at(per_setting: list[list[kostra.Unwound]], settings: list[int], n_items: int) -> float:
    """bits_cut's bits per cut letter with every page at the given setting (EM over these letters only)."""
    sets = kostra.letter_sets([line for row, s in zip(per_setting, settings) for line in row[s].lines])
    letters = sum(sets.values())
    if not letters:
        return math.nan
    p = kostra.item_em(sets, n_items, unwind.EM_FINAL_ITERS)
    return -kostra.set_loglik(sets, p) / letters


def top(settings: list[int]) -> str:
    """The page settings chosen, the commonest first (setting x pages)."""
    return " ".join(f"{k}x{n}" for k, n in Counter(settings).most_common(6))


def transfer(per_from: list[list[kostra.Unwound]], chosen_from: list[int], per_to: list[list[kostra.Unwound]], chosen_to: list[int], n_items: int, rng: random.Random) -> dict:
    """Bits of the `to` half at its own settings, at those of the `from` half, permuted, and at one common setting."""
    n_settings = len(per_to[0])
    common = min(range(n_settings), key=lambda s: bits_at(per_from, [s] * len(per_from), n_items))
    perm = []
    for _ in range(PERMS):
        order = list(chosen_from)
        rng.shuffle(order)
        perm.append(bits_at(per_to, order, n_items))
    held = bits_at(per_to, chosen_from, n_items)
    return {
        "held": held,
        "own": bits_at(per_to, chosen_to, n_items),
        "perm": statistics.fmean(perm),
        "common": bits_at(per_to, [common] * len(per_to), n_items),
        "transfer": statistics.fmean(perm) - held,
    }


def agreement(a: list[int], b: list[int]) -> tuple[float, float]:
    """Share of pages at the same setting in both halves, and its chance from the two histograms."""
    n = len(a)
    ca, cb = Counter(a), Counter(b)
    return sum(x == y for x, y in zip(a, b)) / n, sum(ca[s] * cb[s] for s in ca) / n / n


def neighbours(chosen: list[int], rng: random.Random) -> tuple[float, float, float]:
    """Share of neighbouring pages at the same setting, its mean over shuffles of the page order, p (one-sided)."""

    def same(order: list[int]) -> float:
        return sum(x == y for x, y in zip(order, order[1:])) / max(1, len(order) - 1)

    real = same(chosen)
    shuffled = []
    for _ in range(PERMS):
        order = list(chosen)
        rng.shuffle(order)
        shuffled.append(same(order))
    return real, statistics.fmean(shuffled), (1 + sum(x >= real for x in shuffled)) / (1 + PERMS)


def fmt(x: float) -> str:
    return f"{x:.3f}" if math.isfinite(x) else "nan"


def run_device(name: str, device: kostra.Device, sk: kostra.Skeleton, text: list[kostra.Page], ref: list[kostra.Page]) -> None:
    div = diversity(device)
    unwinder = kostra.Unwinder(device, sk, align="coverage")
    chosen, per_text = aligned(unwinder, text)
    print(
        f"   {name:<7} 1 tables {div['distinct']} distinct of {device.n_settings}, distance {fmt(div['distance'])}, pieces per setting {div['pieces']:.1f} ({div['pieces_lo']}..{div['pieces_hi']}); settings tied per page {ties(per_text):.1f}",
        flush=True,
    )
    real, mean, p = neighbours(chosen, random.Random(PERM_SEED))
    print(f"   {name:<7} 3 neighbouring pages at the same setting {fmt(real)} (shuffled order {fmt(mean)}, p {p:.3f}); settings {top(chosen)}", flush=True)
    for label, pages in (("manuscript", text), ("shuffled", ref)):
        a, b = halves(pages)
        chosen_a, per_a = aligned(unwinder, a)
        chosen_b, per_b = aligned(unwinder, b)
        rng = random.Random(PERM_SEED)
        ba = transfer(per_a, chosen_a, per_b, chosen_b, device.n_items, rng)
        ab = transfer(per_b, chosen_b, per_a, chosen_a, device.n_items, rng)
        agree, chance = agreement(chosen_a, chosen_b)
        for tag, r in (("B@A", ba), ("A@B", ab)):
            print(
                f"   {name:<7} 2 {label:<10} {tag} {fmt(r['held'])}  own {fmt(r['own'])}  perm {fmt(r['perm'])}  common {fmt(r['common'])}  transfer {r['transfer']:+.3f}",
                flush=True,
            )
        print(f"   {name:<7} 2 {label:<10} agree {fmt(agree)} (chance {fmt(chance)})", flush=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--form", choices=tuple(kostra.FORMS), default="B")
    p.add_argument("--cut", choices=tuple(kostra.CUTS), default="23")
    p.add_argument("--nulls", type=int, default=NULLS)
    p.add_argument("--pages", type=int, default=unwind.MANUSCRIPT_PAGES)
    return p.parse_args()


def main() -> None:
    args = parse_args()
    sk = device_skeleton(args.cut, args.form)
    print(f"== page settings, floor 2 measure v3 at k 0: device {sk.device_name}, vword, seamnone, group 2-4, form {sk.form}, q keep, pf rs asis, {args.pages} pages; null wheels seeds 1..{args.nulls}", flush=True)
    print("prediction (a) freedom: 1 the true wheel's tables more diverse than the nulls' (more distinct, larger distance, more ties); 2 its transfer near 0, not above the nulls'", flush=True)
    print("prediction (b) pages: 2 the true wheel's transfer on the manuscript > 0 and above every null's and above its own on the shuffled text; agree above chance; 3 neighbours above shuffled order", flush=True)
    print("split: alternately by words inside every line (A = 1st, 3rd ... word; B = 2nd, 4th ...)", flush=True)

    text, ref = unwind.texts_v3(unwind.pages_of(sk, args.pages))
    print("\n== per device (1 diversity, 3 neighbours on the manuscript, 2 held-out halves; bits per cut letter)", flush=True)
    run_device("wheel", kostra.Device(sk), sk, text, ref)
    for seed in range(1, args.nulls + 1):
        run_device(f"null{seed}", kostra.shuffled_device(sk, seed), sk, text, ref)


if __name__ == "__main__":
    main()
