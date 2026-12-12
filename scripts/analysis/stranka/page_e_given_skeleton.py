"""
Setting or the page's vocabulary: does the page tell the number of e at the gallows beyond the word the e sit in?

gallows_e_setting (8ef06b16): the number of e in the core is a property of the page (1.05 / 1.13 / 1.12 over the
hand null, holding over pairs of different words), not of the line. A setting changes the core of the same word from
page to page; a page vocabulary picks other words. Asked by the controller after the review of voynich-24: take the
e out of every word and ask whether the page still tells how many there were.

Words    the words with a high sign of hands 1, 2, 3 (the core of lamac_ramstav.core_span, as gallows_e_setting);
         the word without e: the core reduced to its high and other units, the frames unchanged (qo[kee]dy and
         qo[ke]dy -> qo[k]dy). A bench with k t p f gives both its e to the core in any order, so it reduces to its
         sign; e of an sh bench outside the core stay in the frame (the MDL order of the type decides).
Measure  I(number of e in the core; page | word without e) in bits over the tokens (plug-in, the number of e capped
         at 4), only words without e with at least 2 numbers of e and at least 2 pages in the hand. Normed: the
         excess over the null divided by H(number of e | word without e) of the same tokens.
Null     the pages permuted among the tokens of every word without e (keeps the vocabulary of every page and the
         numbers of every word without e), NULL_DRAWS draws; excess = real - null mean, z.
Side     the share of the words without e (types) with >= 2 numbers and >= 2 pages and the tokens they carry;
         k/t as a negative control inside the manuscript: I(k or t; page | word with its first high unit blanked),
         tokens with k or t only (I96: k/t goes with the place in the line, not the page).
         Added by the agent: agreement across words, the page's mean shift of the number of e (e - the mean of its
         word without e) in one random half of the words without e against the other half, Pearson over the pages
         with >= MIN_HALF tokens in both halves, mean of HALVINGS halvings; the same null. A page setting shifts all
         words of the page alike; a page vocabulary of whole types (qo[kee]dy a word of one page's topic, qo[ke]dy of
         another's) does not. Added after the test run: the cross-word correlation (see the changes of the tool).
Checks   Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (plant W:
         seam start by rule phi 0.5, local errors) on the lines and pages of hand 2; in a share of the words with a
         high sign the e of the core set (gallows_e_setting.set_core_e) (ii) per page, (iii) per word, (iv) per
         paragraph, shares SHARES; the base. The base's cores have almost no e (the random substitution gives e to a
         rare letter), so the variation is planted.
What is merged   the words with the same word without e; the numbers of e from 4 up.
Reading  box.sources under the battery's transcription and alphabet (his readings where he made them, ZL elsewhere,
         by default), box.language.word_order.manuscript_hands (MDL reading per type, first 10 000 tokens a hand).
         Draws: one random stream per unit (a hand and variable, a Latin text; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/page_e_given_skeleton.py [--transcription zl] [--alphabet rs_hook] > page_e_given_skeleton_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
import cipher_units as cu
import core_vocabulary as cv
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from box.control import streams
from box.language import word_order
from box.control.information import as_numbers
from box.control.information import conditional_mi
from analysis.stranka import gallows_e_setting as ges
from box.control.information import conditional_entropy
from analysis.stranka import page_colour_core_echo as pce
from box.control.information import cross_word_correlation

COST = "heavy"
SEED = 2612
NULL_DRAWS = 20
HALVINGS = 10
MIN_HALF = 3
SHARES = (0.5, 0.2)
SCOPES = ("page", "word", "paragraph")
ROMAN = {"page": "ii", "word": "iii", "paragraph": "iv"}
CORE_CAP = ges.CORE_CAP
HIGH = pce.HIGH
EXAMPLE_WORDS = 4
MIN_EXAMPLE_TOKENS = 3
VARIABLES = ("e", "k/t")
PERIOD = Path("period")
PREDICTION = """\
Prediction (written before the run; gallows_e_setting's numbers known, nothing of this measure):
  voynich-24   hands 2 and 3 above the null (z >= 3) but a fraction of plant (ii); hand 1 weak or none; k/t given the
               word lower on the page than the number of e. None in every hand -> the number of e is vocabulary.
  mine         hands 2 and 3 z >= 3, normed excess 0.01 to 0.05 (10 to 40 % of plant (ii) at 0.5); hand 1 z under 3
               or just above; k/t normed excess below the number of e's in every hand; agreement across words
               positive in hands 2 and 3 (r 0.1 to 0.3, z >= 3), so a setting rather than a vocabulary of types.
               Words without e with >= 2 numbers: about a quarter of the types, more than half the tokens.
Checks (pass rules, fixed before the run; medians over the Latin texts, variable e):
  K1 (ii) per page 0.5: z >= 3.   K2 (iii) per word 0.5 (negative): z < 2.   K3 (iv) per paragraph 0.5: z >= 3.
  K4 agreement across words: (ii) 0.5 z >= 3, (iii) 0.5 z < 2.
  Done wrong when K2 gives an excess or K1 none.
Verdict rules (fixed before the run, only on passed checks), per hand, variable e:
  z >= 3: the page tells the number of e beyond the word (setting, or a vocabulary of whole types; the agreement
  across words tells which: z >= 3 a setting of the page); z < 3: no page beyond the word. None in every hand: the
  number of e is the page's vocabulary."""
TOOL_CHANGES = """\
Changes of the tool after looking at the manuscript (one test run, every 12th Latin text):
  1. The agreement of the halves has little power in hands 2 and 3 (r 0.49 / 0.58, z 2.3 / 2.1: few pages with
     >= 3 tokens in both halves, the null's sd about 0.2). Added beside it (the rule of the header stays on the
     halves): the cross-word correlation, the mean product of the shifts (value - its word's mean) of two tokens of
     the same page with different words without e, over the mean square shift, on every token; the same null. It
     asks the same question (do different words of a page shift alike?) with all pairs."""


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; per hand I(e; page | word without e) over its null and the agreement, the checks."""
    found = analyse(setting)
    rows = found["hands"]
    numbers = []
    for h in cu.HANDS:
        r = rows[f"hand {h}"]
        numbers += [
            result.Number(f"normed {h}", r.normed, "", f"I(počet e; stránka | slovo bez e) nad nulou / H, ruka {h}"),
            result.Number(f"z {h}", r.z, "", f"z nad nulou, ruka {h}"),
            result.Number(f"cross {h}", r.cross, "", f"korelace posunu napříč slovy stránky, ruka {h}"),
            result.Number(f"cross z {h}", r.cross_z, "", f"z korelace napříč slovy, ruka {h}"),
        ]
    page = [rows[f"hand {h}"].z >= 3 for h in cu.HANDS]
    verdict = result.HOLDS if all(page) else result.PARTLY if any(page) else result.NO
    said = lambda key: " / ".join(result.czech(getattr(rows[f"hand {h}"], key)) for h in cu.HANDS)  # noqa: E731
    return result.Result(
        name="page_e_given_skeleton",
        title="Počet e na stránce mimo slovo",
        question="Říká stránka počet e u šibenice i mimo slovo, ve kterém e sedí (nastavení, ne slovník)?",
        sentence=f"I(počet e; stránka | slovo bez e) nad nulou, normované, ruce 1 / 2 / 3 {said('normed')} (z {said('z')}); posun různých slov stránky spolu {said('cross')} (z {said('cross_z')}).",
        numbers=tuple(numbers),
        null="stránky permutované mezi tokeny každého slova bez e (20 losů)",
        check=result.Check(found["passed"], "latina s e nastaveným po stránce / odstavci musí dát přebytek, po slově ne: " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in found["checks"].items()) + ".", bounds=found["bounds"]),
        verdict=verdict if found["passed"] else result.CHECK_FAILED,
        facts=(),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky; jen slova s vysokým znakem",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride)


def analyse(setting: sources.Sources, stride: int = 1) -> dict:
    """The whole run as the printout shows it; returns the rows of e per hand and the checks."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", word_order.SIZE, "tokens each\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = word_order.manuscript_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    print("\n" + "=" * 110 + f"\nMANUSCRIPT: I(variable; page | word without it), null: pages permuted inside every word without it ({NULL_DRAWS} draws)")
    print_header()
    results = {}
    for variable in VARIABLES:
        for name, text in hands.items():
            tokens = tokens_of(text, variable)
            results[(variable, name)] = measure(tokens, streams.rng(SEED, variable, name))
            print_row(f"{name}, {variable}", results[(variable, name)])
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nEXAMPLES in the wheel alphabet: the same word without e on the page with the most e and the page with the fewest")
    for name, text in hands.items():
        print_examples(name, tokens_of(text, "e"))

    paths = sorted(PERIOD.glob("latin_*.txt"))[::stride]
    pooled_lines = [line for h in hands.values() for line in h.lines]
    pooled = cv.Lines("hands 1-3", pooled_lines, [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = word_order.BookWords.of(pooled, streams.rng(SEED, "book"))
    shape = hands["hand 2"]
    numbers = [ges.count_core_e(w) for line in pooled_lines for w in line if ges.has_high(w)]
    print("\n" + "=" * 110 + f"\nCHECKS: Latin, {len(paths)} texts, shape of hand 2, e in the core set per page / word / paragraph in a share {SHARES} of the words with a high sign; variable e")
    rows: dict[str, list[Result]] = {}
    for k, path in enumerate(paths, 1):
        rng = streams.rng(SEED, path.stem)
        base, _, _ = pce.base_text(path, seam, units, book, shape, rng)
        texts = {"0 base": base}
        for share in SHARES:
            for scope in SCOPES:
                texts[f"({ROMAN[scope]}) {scope} {share}"] = ges.set_core_e(base, scope, share, numbers, rng)
        for candidate, text in texts.items():
            rows.setdefault(candidate, []).append(measure(tokens_of(text, "e"), rng))
        print(f"  {k}/{len(paths)} {path.stem}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
    print("  median [min max] over the texts")
    print(f"  {'candidate':18}" + "".join(f"{k:>24}" for k in CONTROL_KEYS))
    for candidate, results_of in rows.items():
        print(f"  {candidate:18}" + "".join(f"{word_order.cell([getattr(r, k) for r in results_of]):>24}" for k in CONTROL_KEYS))
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS AND VERDICT")
    med = lambda c, key: float(np.nanmedian([getattr(r, key) for r in rows[c]]))  # noqa: E731
    top = SHARES[0]
    k1 = med(f"(ii) page {top}", "z") >= 3
    k2 = med(f"(iii) word {top}", "z") < 2
    k3 = med(f"(iv) paragraph {top}", "z") >= 3
    k4 = med(f"(ii) page {top}", "agree_z") >= 3 and med(f"(iii) word {top}", "agree_z") < 2
    print(f"  K1 (ii) per page: z {med(f'(ii) page {top}', 'z'):+.1f}  -> {verdict_word(k1)}")
    print(f"  K2 (iii) per word: z {med(f'(iii) word {top}', 'z'):+.1f}  -> {verdict_word(k2)}")
    print(f"  K3 (iv) per paragraph: z {med(f'(iv) paragraph {top}', 'z'):+.1f}  -> {verdict_word(k3)}")
    print(f"  K4 agreement across words: (ii) z {med(f'(ii) page {top}', 'agree_z'):+.1f}, (iii) z {med(f'(iii) word {top}', 'agree_z'):+.1f}  -> {verdict_word(k4)}")
    print(f"  (added after the test run, no rule) cross-word correlation: (ii) {med(f'(ii) page {top}', 'cross'):+.4f} z {med(f'(ii) page {top}', 'cross_z'):+.1f}, (iii) {med(f'(iii) word {top}', 'cross'):+.4f} z {med(f'(iii) word {top}', 'cross_z'):+.1f}, (iv) {med(f'(iv) paragraph {top}', 'cross'):+.4f} z {med(f'(iv) paragraph {top}', 'cross_z'):+.1f}")
    checks = k1 and k2 and k3
    texts = lambda c, key: [getattr(r, key) for r in rows[c]]  # noqa: E731
    bounds = (
        result.bound("K1", texts(f"(ii) page {top}", "z"), ">= 3", label="K1 po stránce, z", z=True),
        result.bound("K2", texts(f"(iii) word {top}", "z"), "< 2", label="K2 po slově, z", z=True),
        result.bound("K3", texts(f"(iv) paragraph {top}", "z"), ">= 3", label="K3 po odstavci, z", z=True),
    )
    plant = med(f"(ii) page {top}", "normed")
    for name in hands:
        r, kt = results[("e", name)], results[("k/t", name)]
        page = r.z >= 3
        if page:
            kind = "a setting of the page" if r.agree_z >= 3 else "a vocabulary of whole types or a setting (the agreement across words does not tell)"
            verdict = f"the page tells the number of e beyond the word: {kind}"
        else:
            verdict = "no page beyond the word"
        print(f"  {name}: excess {r.excess:+.4f} bits (z {r.z:+.1f}), normed {r.normed:.4f} = {r.normed / plant:.2f} of plant (ii) {top}; agreement r {r.agree:+.3f} (z {r.agree_z:+.1f}), cross-word {r.cross:+.4f} (z {r.cross_z:+.1f}); k/t normed {kt.normed:.4f} (z {kt.z:+.1f}), cross-word {kt.cross:+.4f} (z {kt.cross_z:+.1f})  -> {verdict}{'' if checks else '  (checks failed: no verdict)'}")
    if checks and not any(results[("e", n)].z >= 3 for n in hands):
        print("  no hand above the null: the number of e is the page's vocabulary")
    print(f"\n[done in {time.time() - started:.0f} s]")
    return {
        "hands": {name: results[("e", name)] for name in hands},
        "checks": {"K1": k1, "K2": k2, "K3": k3},
        "passed": checks,
        "bounds": bounds,
        "banner": banner,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test)")
    return parser.parse_args()


def verdict_word(ok: bool) -> str:
    return "pass" if ok else "FAIL"


def tokens_of(text: word_order.Written, variable: str) -> list[Token]:
    """The words with a high sign: page, the word without the variable, the variable (number of e, or k / t)."""
    out = []
    for line, page in zip(text.lines, text.pages):
        for w in line:
            if not ges.has_high(w):
                continue

            front, core, back = pce.split_of(w, "ramstav")
            if variable == "e":
                out.append(Token(page, front + tuple(u for u in core if u != "e") + back, min(core.count("e"), CORE_CAP), w))
                continue

            at = next(i for i, u in enumerate(core) if u in HIGH)
            if core[at] in ("k", "t"):
                out.append(Token(page, front + core[:at] + ("·",) + core[at + 1 :] + back, core[at], w))
    return out


def measure(tokens: list[Token], rng: random.Random) -> Result:
    by_word: dict[cu.Units, list[Token]] = {}
    for t in tokens:
        by_word.setdefault(t.skeleton, []).append(t)
    kept = {s: ts for s, ts in by_word.items() if len({t.value for t in ts}) >= 2 and len({t.page for t in ts}) >= 2}
    n_kept = sum(len(ts) for ts in kept.values())
    groups = [([t.value for t in ts], [t.page for t in ts]) for ts in kept.values()]
    real = conditional_mi(groups)
    real_agree = agreement(groups, rng)
    real_cross = cross_word_correlation(groups, [t.page for ts in kept.values() for t in ts])
    nulls, agrees, crosses = [], [], []
    nrng = np.random.default_rng(rng.randrange(2**32))
    for _ in range(NULL_DRAWS):
        shuffled = [(values, list(nrng.permutation(pages))) for values, pages in groups]
        nulls.append(conditional_mi(shuffled))
        agrees.append(agreement(shuffled, rng))
        crosses.append(cross_word_correlation(shuffled, None))
    mean, sd = float(np.mean(nulls)), float(np.std(nulls, ddof=1)) if len(nulls) > 1 else math.nan
    amean, asd = float(np.nanmean(agrees)), float(np.nanstd(agrees, ddof=1))
    cmean, csd = float(np.nanmean(crosses)), float(np.nanstd(crosses, ddof=1))
    h = conditional_entropy(groups)
    excess = real - mean
    return Result(
        types=len(by_word),
        kept_types=len(kept),
        tokens=len(tokens),
        kept_tokens=n_kept,
        h=h,
        real=real,
        null=mean,
        sd=sd,
        excess=excess,
        z=excess / sd if sd else math.nan,
        normed=excess / h if h else math.nan,
        agree=real_agree,
        agree_null=amean,
        agree_z=(real_agree - amean) / asd if asd else math.nan,
        cross=real_cross,
        cross_null=cmean,
        cross_z=(real_cross - cmean) / csd if csd else math.nan,
    )


def agreement(groups: list[tuple[list, list]], rng: random.Random) -> float:
    """Pearson over pages of the mean shift (value - its word's mean) in two random halves of the words, mean of HALVINGS."""
    shifts = []
    for values, pages in groups:
        x = as_numbers(values)
        shifts.append((x - x.mean(), pages))
    rs = []
    for _ in range(HALVINGS):
        half = [rng.random() < 0.5 for _ in shifts]
        sums = [Counter(), Counter()]
        counts = [Counter(), Counter()]
        for (x, pages), h in zip(shifts, half):
            for v, p in zip(x, pages):
                sums[h][p] += v
                counts[h][p] += 1
        common = [p for p in counts[0] if counts[0][p] >= MIN_HALF and counts[1][p] >= MIN_HALF]
        if len(common) < 3:
            continue

        a = [sums[0][p] / counts[0][p] for p in common]
        b = [sums[1][p] / counts[1][p] for p in common]
        rs.append(float(np.corrcoef(a, b)[0, 1]))
    return float(np.mean(rs)) if rs else math.nan


def print_header() -> None:
    print(f"  {'text':16}{'types':>7}{'kept':>6}{'share':>7}{'tokens':>8}{'kept':>6}{'share':>7}{'H|word':>8}{'I real':>8}{'null':>8}{'sd':>8}{'excess':>9}{'z':>7}{'normed':>8}{'agree r':>9}{'null':>7}{'z':>7}{'cross r':>9}{'null':>8}{'z':>7}")


def print_row(label: str, r: Result) -> None:
    print(
        f"  {label:16}{r.types:>7}{r.kept_types:>6}{r.kept_types / r.types:>7.3f}{r.tokens:>8}{r.kept_tokens:>6}{r.kept_tokens / r.tokens:>7.3f}{r.h:>8.3f}{r.real:>8.4f}{r.null:>8.4f}{r.sd:>8.4f}{r.excess:>+9.4f}{r.z:>+7.1f}{r.normed:>8.4f}{r.agree:>+9.3f}{r.agree_null:>+7.3f}{r.agree_z:>+7.1f}{r.cross:>+9.4f}{r.cross_null:>+8.4f}{r.cross_z:>+7.1f}"
    )


def print_examples(name: str, tokens: list[Token]) -> None:
    by_word: dict[cu.Units, list[Token]] = {}
    for t in tokens:
        by_word.setdefault(t.skeleton, []).append(t)
    print(f"\n  {name}")
    shown_words = 0
    for skeleton, ts in sorted(by_word.items(), key=lambda x: -len(x[1])):
        on_page: dict[str, list[Token]] = {}
        for t in ts:
            on_page.setdefault(t.page, []).append(t)
        pages = {p: v for p, v in on_page.items() if len(v) >= MIN_EXAMPLE_TOKENS}
        if len(pages) < 2 or len({t.value for t in ts}) < 2:
            continue

        mean = {p: float(np.mean([t.value for t in v])) for p, v in pages.items()}
        high, low = max(mean, key=mean.get), min(mean, key=mean.get)
        if mean[high] == mean[low]:
            continue

        overall = Counter(t.value for t in ts)
        print(f"    {shown(skeleton):14} {len(ts):>4} tokens, e " + " ".join(f"{v}:{c}" for v, c in sorted(overall.items())) + f"; {len(pages)} pages with >= {MIN_EXAMPLE_TOKENS}")
        for p in (high, low):
            words = Counter(t.word for t in pages[p])
            print(f"      {p:7} mean e {mean[p]:.2f}: " + "  ".join(f"{shown(w)} x{c}" for w, c in words.most_common()))
        shown_words += 1
        if shown_words >= EXAMPLE_WORDS:
            break


def shown(w: cu.Units) -> str:
    front, core, back = pce.split_of(w, "ramstav")
    return f"{cu.show(front)}[{cu.show(core)}]{cu.show(back)}" if core else cu.show(w)


CONTROL_KEYS = ("kept_tokens", "excess", "z", "normed", "agree", "agree_z", "cross", "cross_z")


@dataclass(frozen=True)
class Token:
    page: str
    skeleton: cu.Units
    value: object
    word: cu.Units


@dataclass(frozen=True)
class Result:
    types: int
    kept_types: int
    tokens: int
    kept_tokens: int
    h: float
    real: float
    null: float
    sd: float
    excess: float
    z: float
    normed: float
    agree: float
    agree_null: float
    agree_z: float
    cross: float
    cross_null: float
    cross_z: float


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
