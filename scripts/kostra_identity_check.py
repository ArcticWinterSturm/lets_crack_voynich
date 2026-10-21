"""
Why does floor 2, measure v3, single out k 0 (the wheel does not turn) of k4c23signs2signrnearest and k4c34...
(d -0.33 to -0.39 against null wheels -0.05 to 0.00)? Hypothesis to test: at k 0 the device is nearly the identity
(a sign of ring 4 writes the same sign of the row under it), so the unwound text is nearly the manuscript itself and
carries its own seam (I90), which the shuffled words break.

Measure   kostra_unwind's v3 on the same text: d = bits per cut letter on the manuscript minus the same on its words
          shuffled across all lines (texts_v3, bits_cut: every page at the setting that cuts the most of its words,
          ties by EM), turn vword, step 0, the five SEAMS_PLAIN. Printed per seam:
            wheel      the true device, as the run (reproduces the run's d);
            in-page    the true device, the reference words shuffled only inside every page (the page's words kept):
                       what is left of d when only the place of a word inside its page moves;
            common     the true device, every page at one common setting (all 59 tried; the setting cutting the
                       most words shown, and the range): d without the free setting per page;
            identity   a device without settings, every glyph unit its own item (one piece per unit): the
                       hypothesis's device, on the manuscript and on a shuffled copy (the noise floor).
          --copies N: the wheel's d on N shuffled copies of the text (each against its own shuffle).
          Also the device's table: per setting how many ring 4 items with one sign write that same sign, and how
          many distinct pieces the 35 items write; the full table at setting 0.
Null      the identity on a shuffled copy of the manuscript (texts_v3 with text shuffled); the run's null wheels
          are not repeated.
Control   the wheel row must reproduce the run's d (data/lamac_kostra_p2v3_k4c23signs2signrnearest_g2-4_B_s8_nul25_*_run.txt).
          From the code, before measuring: under seamnone at k 0 a word parses the same wherever it stands on its
          page, so in-page and common give d = 0 exactly and the identity d = 0 exactly.
Merges    kostra's alphabet (units, sh as a bench, open order), pf and rs as is, q kept, form B (--form), 40 pages
          by stride as the run.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_identity_check.py > kostra_identity_check_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import fingerprints as fp  # noqa: E402
import canon_alphabet as ca  # noqa: E402
import kostra_unwind as unwind  # noqa: E402

IN_PAGE_SEED = 1013
COPY_SEED = 2000


class IdentityDevice:
    """A device without settings: every glyph unit of the alphabet is its own item and writes itself."""

    def __init__(self, sk: kostra.Skeleton, alphabet: list[str]):
        self.sk = sk
        self.alphabet = alphabet
        self.n_settings = 1
        self.n_items = len(alphabet)
        self.longest = 1
        self.by_piece = [kostra.index_readings([((g,),) for g in alphabet])]
        self.silent = [()]


def alphabet_of(pages: list[kostra.Page]) -> list[str]:
    """Every glyph unit of every reading of every word of the pages."""
    return sorted({g for page in pages for line in page.lines for w in line for a in fp.alternatives(w) for g in a})


def shuffled_in_pages(pages: list[kostra.Page], rng: random.Random) -> list[kostra.Page]:
    """The words of every page shuffled across its own lines; pages, paragraphs and line lengths kept."""
    out = []
    for page in pages:
        out.extend(unwind.shuffled_pages([page], rng))
    return out


def bits_of(unwounds: list[kostra.Unwound], n_items: int) -> tuple[float, int]:
    """bits_cut's bits per cut letter over the given unwound pages, and the words cut."""
    sets = kostra.letter_sets([line for u in unwounds for line in u.lines])
    letters = sum(sets.values())
    if not letters:
        return math.nan, 0
    p = kostra.item_em(sets, n_items, unwind.EM_FINAL_ITERS)
    return -kostra.set_loglik(sets, p) / letters, sum(u.parsed for u in unwounds)


def aligned_bits(unwinder: kostra.Unwinder, pages: list[kostra.Page]) -> tuple[float, int, list[int], list[list[kostra.Unwound]]]:
    """bits_cut on the pages, the words cut, the page settings chosen and every page unwound at every setting."""
    bits, cut, _ = unwind.bits_cut(unwinder, pages)
    chosen, per_setting = unwinder.aligned
    return bits, cut, list(chosen), per_setting


def common_settings(text: list[list[kostra.Unwound]], ref: list[list[kostra.Unwound]], n_items: int) -> list[tuple[int, float, int, float]]:
    """Per common setting s: (s, d with every page of both texts at s, words of the text cut, bits of the text)."""
    out = []
    for s in range(len(text[0])):
        bits, cut = bits_of([row[s] for row in text], n_items)
        bits_ref, _ = bits_of([row[s] for row in ref], n_items)
        out.append((s, bits - bits_ref, cut, bits))
    return out


def device_table(device: kostra.Device) -> None:
    w = device.wheel
    singles = [i for i in range(device.n_items) if len(w.glyphs[4][i]) == 1]
    own = [sum(1 for i in singles if device.tables[s][i] == tuple(w.glyphs[4][i])) for s in range(device.n_settings)]
    distinct = [len({p for p in t if p is not None}) for t in device.tables]
    print(f"   ring 4 items {device.n_items} ({len(singles)} of one sign), settings {device.n_settings}")
    print(f"   one-sign items writing their own sign: {min(own)}..{max(own)} of {len(singles)} per setting (setting 0: {own[0]})")
    print(f"   distinct pieces written by the {device.n_items} items: {min(distinct)}..{max(distinct)} per setting")
    shown = " ".join(f"{''.join(w.glyphs[4][i])}>{''.join(device.tables[0][i] or ('-',))}" for i in range(device.n_items))
    print(f"   setting 0, item>piece: {printable(shown)}")


def printable(text: str) -> str:
    """Numbered signs back as @N; (they are kept as one private use character)."""
    return "".join(f"@{ord(c) - ca.PRIVATE_USE};" if ord(c) >= ca.PRIVATE_USE else c for c in text)


def top(settings: list[int]) -> str:
    """The page settings chosen, the commonest first (setting x pages)."""
    return " ".join(f"{k}x{n}" for k, n in Counter(settings).most_common(6))


def fmt(x: float) -> str:
    return f"{x:+.3f}" if math.isfinite(x) else "nan"


def run_seam(sk: kostra.Skeleton, pages: list[kostra.Page], copies: int = 0) -> None:
    text, ref = unwind.texts_v3(pages)
    in_page = shuffled_in_pages(text, random.Random(IN_PAGE_SEED))
    words = sum(len(line) for page in text for line in page.lines)

    device = kostra.Device(sk)
    unwinder = kostra.Unwinder(device, sk, align="coverage")
    bits, cut, chosen, per_text = aligned_bits(unwinder, text)
    bits_ref, cut_ref, chosen_ref, per_ref = aligned_bits(unwinder, ref)
    bits_in, cut_in, _, _ = aligned_bits(unwinder, in_page)
    print(f"   {sk.seam_name:<14} wheel     d {fmt(bits - bits_ref)} (bits {fmt(bits)} - shuffled {fmt(bits_ref)}), cut {cut} / {cut_ref} of {words}; {len(set(chosen))} distinct page settings of {len(chosen)}", flush=True)
    print(f"   {sk.seam_name:<14} in-page   d {fmt(bits - bits_in)} (in-page shuffled bits {fmt(bits_in)}, cut {cut_in})", flush=True)

    common = common_settings(per_text, per_ref, device.n_items)
    best = max(common, key=lambda x: x[2])
    ds = [d for _, d, _, _ in common if math.isfinite(d)]
    bs = [b for _, _, _, b in common if math.isfinite(b)]
    print(f"   {sk.seam_name:<14} common    d {fmt(best[1])} at setting {best[0]} (cut {best[2]}); over the 59 settings {fmt(min(ds))}..{fmt(max(ds))}", flush=True)
    print(
        f"   {sk.seam_name:<14} alignment text bits at one common setting {fmt(min(bs))}..{fmt(max(bs))}; pages at settings: text {top(chosen)}, shuffled {top(chosen_ref)}",
        flush=True,
    )

    copy_d = []
    for seed in range(copies):
        copy = unwind.shuffled_pages(text, random.Random(COPY_SEED + seed))
        b_copy, _, _ = unwind.bits_cut(unwinder, copy)
        b_copy_ref, _, _ = unwind.bits_cut(unwinder, unwind.shuffled_pages(copy, random.Random(unwind.V3_SHUFFLE_SEED)))
        copy_d.append(b_copy - b_copy_ref)
    if copy_d:
        print(f"   {sk.seam_name:<14} copies    wheel d on {copies} shuffled copies: {' '.join(fmt(x) for x in copy_d)}", flush=True)

    shuffled_copy, shuffled_ref = unwind.texts_v3(pages, "shuffled")
    identity = IdentityDevice(sk, alphabet_of(text))
    ident = kostra.Unwinder(identity, sk, align="coverage")
    b, c, _ = unwind.bits_cut(ident, text)
    b_ref, c_ref, _ = unwind.bits_cut(ident, ref)
    b_copy, c_copy, _ = unwind.bits_cut(ident, shuffled_copy)
    b_copy_ref, _, _ = unwind.bits_cut(ident, shuffled_ref)
    print(
        f"   {sk.seam_name:<14} identity  d {fmt(b - b_ref)} (bits {fmt(b)} - shuffled {fmt(b_ref)}), cut {c} / {c_ref}; on a shuffled copy d {fmt(b_copy - b_copy_ref)} (cut {c_copy})",
        flush=True,
    )


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--form", choices=tuple(kostra.FORMS), default="B")
    p.add_argument("--cut", choices=tuple(kostra.CUTS), default="23")
    p.add_argument("--seams", nargs="+", default=list(unwind.SEAMS_PLAIN))
    p.add_argument("--pages", type=int, default=unwind.MANUSCRIPT_PAGES)
    p.add_argument("--copies", type=int, default=0, help="also the wheel's d on this many shuffled copies of the text (the noise floor of d)")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    base = kostra.Skeleton(ring=4, cut=args.cut, family="signs", out=2, emit="sign", turn="vword", step=0, reach="nearest", group="2-4", form=args.form, q="keep")
    print(f"== identity check, floor 2 measure v3 at k 0: device {base.device_name}, vword, group 2-4, form {base.form}, q keep, pf rs asis, {args.pages} pages", flush=True)
    print("prediction (hypothesis: at k 0 the device is nearly the identity and d is the manuscript's own seam): identity d about -0.3 to -0.4, wheel in-page d near the wheel d", flush=True)
    print("prediction (from the code): under seamnone in-page, common and identity give d = 0 exactly; a d at seamnone can come only from the free setting per page", flush=True)
    print("\n== the device's table", flush=True)
    device_table(kostra.Device(base))

    print("\n== d per seam", flush=True)
    variants = {replace(base, seam=s, seam_mode=m, seam_prob=pr).seam_name: (s, m, pr) for s, m, pr in kostra.seam_variants()}
    for name in args.seams:
        seam, mode, prob = variants[name]
        sk = replace(base, seam=seam, seam_mode=mode, seam_prob=prob)
        run_seam(sk, unwind.pages_of(sk, args.pages), args.copies)


if __name__ == "__main__":
    main()
