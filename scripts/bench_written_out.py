"""
Bench or written-out e: why are the same e drawn once as a bench (ckhy) and elsewhere written out (keey, kedy)?

Asked by the controller (26 Oct, after Fable's "Lavice: prechod proti vstreba e", vlna 2): a high sign in a bench
behaves like a high sign with e after it (row signs only after both: ckh 90 %, k+e 83 %, k+ee 92 %, bare k without e
22 %), so the bench is most likely only the form of the e run at a high sign. What is left: is the choice bench /
written out a property of the page when the word and its continuation are held (the bench is the scribe's or the
setting's form of the e run), or does it go by the continuation (bench before y, written out before dy: spelling,
and the bench is closed)?

Words    box.sources.pages(hands=h) for hands 1, 2, 3 (his reading where he read the page, ZL elsewhere), paragraph
         text, the main written EVA form of every word (his {a|b} beyond the first not read); words with ? left out.
Forms    every high sign of bench_neighbours.occurrences() (the shared definition: c K h a bench, a bare k t p f
         otherwise) that is either in a bench or bare with an e glyph right after it. Number of e = the e glyphs
         right after the sign, + 2 for a bench (canon: a bench is e + K + e). Continuation = what follows the e run to
         the end of the word; its class y / dy / other. Prefix = the word before the sign. A bare sign with ch after
         it (kchy; under the canon ch = ee, but ch against ee goes with the page by itself, T1 26 Oct) and a bare sign
         without e after it are left out. The word = (prefix, sign, number of e, continuation): ckhy and keey are
         one word (e k e y, k e e y: the same letters in the canon), qockhy and qokeey another; kedy (one e) has no
         bench form.
Measure  the machine of T1(b) (bench_shape_page.measure, I202's plug-in conditional MI and page null):
         (a)  I(bench; page | word) over the words with both forms on >= 2 pages; null: the pages permuted among the
              tokens of every word (in the hand). Registered beside it on the same rows: (a') the cross-word
              correlation of the page (I202: two tokens of one page and different words lean the same way), its
              z against the same null; the MI of T1b' had no power at these token counts.
         (b)  I(bench; continuation class | prefix, sign, number of e, page); null: the continuation classes permuted
              among the tokens of every (word without its continuation, page). The page sits in the key because a
              page binding leaks into a hand-wide (b) through the pages' vocabulary; (b-hand), the same without the
              page in the key (the brief's "permutation in the hand"), is registered on its own to show it.
Control  box.control, free flow. The base text: in each hand the bench flags dealt among the forms of every
         (prefix, sign, number of e), so nothing is left of page or continuation. Plants on it: "page s" (every page
         draws a preferred form uniformly; a token in share s takes it where it is not the dominant form of its
         (prefix, sign, number of e): the minority plant of bench_shape_page), "cont s" (in share s a token takes the
         bench before y and the written-out form before dy or anything else, where its (prefix, sign, number of e)
         has both), s = 0.2 and 0.4; then 4 % scribal slips (a token takes a form of its (prefix, sign, number of e)
         at random). "0 dealt" = the base with slips. The measure must tell them apart: (a) finds "page" and not
         "cont", (b) finds "cont" and not "page". REPLICATES texts per hand.
What is merged   bench orders (a bench is one glyph); p with f and k with t NOT merged (the sign is in the key);
         numbers of e as they stand (no cap); every reading of r / s alike (EVA forms, rs_hook changes nothing).
Beside   (no control) I(bench; sign-only key) for the brief's literal (b) "| high sign", and I(bench; prefix | sign,
         number of e, continuation, page): the descriptive counts showed the prefix sorting the forms (ch / sh /
         nothing before the sign -> bench, qo / o / y -> written out).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bench_written_out.py > bench_written_out_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import bench_neighbours as bn
import bench_shape_page as bsp

from box import control
from box import sources
from collections import Counter
from dataclasses import dataclass, replace

SEED = 26102611
HANDS = ("1", "2", "3")
REPLICATES = 4
STRENGTHS = (0.2, 0.4)
ERRORS = 0.04
CLASSES = ("y", "dy", "other")
EXAMPLES = 6
PREDICTION = """\
Seen before the run (descriptive only, no measure, no null): per hand forms 1801 / 2237 / 2565 (benches 995 / 523 /
  402); words with both forms on >= 2 pages 51 / 31 / 37 on 616 / 629 / 708 tokens; the prefix sorts the forms
  (ckhy 26 against keey 21 in hand 1; chckhy 72 against chkeey 4 and qockhy 1 against qokeey 98 in hand 2).
Mine (the agent's, before the run):
  (a) MI: the page plant 0.2 under z 3 (T1b' had z 0.34 at 0.2 on similar counts), so K1 fails; 0.4 near 3.
  (a') cross: the plants found; hands 2 and 3 z >= 3, hand 1 under.
  (b) continuation | word and page: z < 3 in at least two hands (inside one word on one page little is left).
  (b-hand): the page plant leaks in (its K2 fails), and the manuscript z >= 3 in hands 2 and 3.
  Reading: page, not continuation; the prefix (beside) carries most of the choice.
Rules (fixed before the run; box.control per measure, per hand by "holds"):
  (a)  holds z >= 3; K1 "page 0.2" and K1 0.4 "page 0.4" median z >= 3; K2 "0 dealt", "cont 0.2", "cont 0.4"
       z >= 3 in at most 0.1 of their texts; power 0.5 x the median excess of "page 0.2".
  (a') the same on cross_z; power on the z scale (0.5 x the median cross_z of "page 0.2", sd 1).
  (b)  holds z >= 3; K1 "cont 0.2", "cont 0.4" median z >= 3; K2 "0 dealt", "page 0.2", "page 0.4" z >= 3 in at
       most 0.1; power 0.5 x the median excess of "cont 0.2".
  (b-hand) as (b) without the page in the key.
  Page reading: (a) or (a') with its checks passed holds in >= 2 hands. Continuation reading: (b) with its checks
  passed holds in >= 2 hands. Winner: the one that holds alone; "both"; "neither" when both have passed checks and
  neither holds; otherwise undecided. The word of the question ("the choice goes with the page"): "holds" if the
  page reading holds, "no" if (a) or (a') says no in >= 2 hands with passed checks, "weak" if they pass but have
  no power, "undecided" if every page check failed."""


@dataclass(frozen=True)
class Form:
    page: str
    word: str
    prefix: str
    sign: str
    n_e: int
    rest: str
    bench: int

    @property
    def cls(self) -> str:
        return self.rest if self.rest in ("y", "dy") else "other"

    @property
    def stem(self) -> tuple[str, str, int]:
        return self.prefix, self.sign, self.n_e


def forms_of(written: str, page: str) -> list[Form]:
    """The bench and written-out forms of the high signs of one word (bench_neighbours.occurrences)."""
    out = []
    for o in bn.occurrences([written])[0]:
        if not o.benched and not o.after.startswith("e"):
            continue
        run = len(o.after) - len(o.after.lstrip("e"))
        prefix = written[: len(written) - len(o.after) - (3 if o.benched else 1)]
        out.append(Form(page, written, prefix, o.sign, run + (2 if o.benched else 0), o.after[run:], int(o.benched)))
    return out


def hand_forms(text) -> tuple[list[Form], int, int]:
    """(forms, words with ? left out, bare signs with ch after them left out)."""
    forms, skipped, with_ch = [], 0, 0
    for page in text:
        for w in page.words():
            if "?" in w.written:
                skipped += 1
                continue
            forms += forms_of(w.written, page.name)
            with_ch += sum(1 for o in bn.occurrences([w.written])[0] if not o.benched and o.after.startswith("ch"))
    return forms, skipped, with_ch


def tokens_a(forms: list[Form]) -> list[bsp.Token]:
    return [bsp.Token(f.page, (*f.stem, f.rest), f.bench, False) for f in forms]


def tokens_b(forms: list[Form]) -> list[bsp.Token]:
    return [bsp.Token(f.cls, (*f.stem, f.page), f.bench, False) for f in forms]


def tokens_b_hand(forms: list[Form]) -> list[bsp.Token]:
    return [bsp.Token(f.cls, f.stem, f.bench, False) for f in forms]


def tokens_sign(forms: list[Form]) -> list[bsp.Token]:
    return [bsp.Token(f.cls, f.sign, f.bench, False) for f in forms]


def tokens_prefix(forms: list[Form]) -> list[bsp.Token]:
    return [bsp.Token(f.prefix, (f.sign, f.n_e, f.rest, f.page), f.bench, False) for f in forms]


def measure(tokens: list[bsp.Token], rng: random.Random) -> dict:
    """bench_shape_page.measure (I(value; page field | key), page field permuted inside every key), with sd 1 for z-scale power."""
    return {**bsp.measure(tokens, rng), "one": 1.0}


def stem_tokens(forms: list[Form]) -> list[bsp.Token]:
    return [bsp.Token(f.page, f.stem, f.bench, False) for f in forms]


def with_values(forms: list[Form], tokens: list[bsp.Token]) -> list[Form]:
    return [replace(f, bench=t.value) for f, t in zip(forms, tokens)]


def dealt(forms: list[Form], rng: random.Random) -> list[Form]:
    """The bench flags dealt among the forms of every (prefix, sign, number of e): no page, no continuation left."""
    return with_values(forms, bsp.deal(stem_tokens(forms), rng))


def page_plant(forms: list[Form], share: float, rng: random.Random) -> list[Form]:
    return with_values(forms, bsp.page_plant(stem_tokens(forms), share, rng, True))


def cont_plant(forms: list[Form], share: float, rng: random.Random) -> list[Form]:
    """In `share` of the forms whose (prefix, sign, number of e) has both: the bench before y, written out otherwise."""
    both = {key for key, values in bsp.options(stem_tokens(forms)).items() if len(values) == 2}
    return [replace(f, bench=int(f.cls == "y")) if f.stem in both and rng.random() < share else f for f in forms]


def slips(forms: list[Form], rng: random.Random) -> list[Form]:
    tokens = stem_tokens(forms)
    allowed = bsp.options(tokens)
    return [replace(f, bench=rng.choice(allowed[f.stem])) if rng.random() < ERRORS else f for f in forms]


def rule(stat: str, plant: str, other: str, prediction: str, z_power: bool = False) -> control.Rule:
    holds = f"{stat} >= 3"
    return control.Rule(
        holds=holds,
        checks=(
            control.Check("K1", f"{plant} 0.2", holds),
            control.Check("K1 0.4", f"{plant} 0.4", holds),
            control.Check("K2", ("0 dealt", f"{other} 0.2", f"{other} 0.4"), holds, "at most 0.1"),
        ),
        power=control.Power(effect=stat, sd="one", reference=f"{plant} 0.2", share=0.5) if z_power else control.Power(effect="excess", sd="sd", reference=f"{plant} 0.2", share=0.5),
        show=("tokens", "kept", "excess", "z", "normed", "cross", "cross_z"),
        prediction=prediction,
    )


def main() -> None:
    texts = {f"hand {h}": sources.pages(hands=h) for h in HANDS}
    runs = {
        "a": control.Control("bench_written_out (a) bench | word against the page, MI", rule("z", "page", "cont", PREDICTION), measure, SEED, None, __file__),
        "a'": control.Control("bench_written_out (a') the same, cross-word correlation of the page", rule("cross_z", "page", "cont", "see (a)", z_power=True), measure, SEED + 1, None, __file__),
        "b": control.Control("bench_written_out (b) bench | word without continuation, page against the continuation", rule("z", "cont", "page", "see (a)"), measure, SEED + 2, None, __file__),
        "b-hand": control.Control("bench_written_out (b-hand) the same without the page in the key", rule("z", "cont", "page", "see (a)"), measure, SEED + 3, None, __file__),
    }
    print(runs["a"].header(sources.banner(*texts.values())))
    for key in ("a'", "b", "b-hand"):
        print(runs[key].header())

    hands = {name: hand_forms(text) for name, text in texts.items()}
    print("\n" + "=" * 110 + "\nTHE FORMS IN THE MANUSCRIPT (high signs in a bench or bare with e after them)")
    for name, (forms, skipped, with_ch) in hands.items():
        describe(name, forms, skipped, with_ch)

    to = {"a": tokens_a, "a'": tokens_a, "b": tokens_b, "b-hand": tokens_b_hand}
    for name, (forms, _, _) in hands.items():
        for key, run in runs.items():
            run.manuscript(name, to[key](forms))
        runs["b-hand"].manuscript(f"{name} sign only", tokens_sign(forms), verdict=False)
        runs["b"].manuscript(f"{name} prefix", tokens_prefix(forms), verdict=False)
        print(f"  manuscript {name} [{time.time() - runs['a'].started:.0f} s]", file=sys.stderr, flush=True)

    rng = runs["a"].rng
    for name, (forms, _, _) in hands.items():
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            base = dealt(forms, rng)
            candidates = {"0 dealt": slips(base, rng)}
            for s in STRENGTHS:
                candidates[f"page {s}"] = slips(page_plant(base, s, rng), rng)
                candidates[f"cont {s}"] = slips(cont_plant(base, s, rng), rng)
            for label, planted in candidates.items():
                for key, run in runs.items():
                    run.candidate(label, text, to[key](planted))
            print(f"  controls {text} [{time.time() - runs['a'].started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nEXAMPLES: words with both forms, the page with the most benches against the page with the fewest")
    for name, (forms, _, _) in hands.items():
        examples(name, forms)
    print("\n" + "=" * 110 + "\nREADING (the rule of the header)")
    for line in reading(verdicts):
        print("  " + line)


def describe(name: str, forms: list[Form], skipped: int, with_ch: int) -> None:
    benches = sum(f.bench for f in forms)
    by_word: dict[tuple, list[Form]] = {}
    for f in forms:
        by_word.setdefault((*f.stem, f.rest), []).append(f)
    both = {k: v for k, v in by_word.items() if len({f.bench for f in v}) == 2 and len({f.page for f in v}) >= 2}
    print(f"\n  {name}: {len(forms)} forms ({benches} benches, {len(forms) - benches} written out) on {len({f.page for f in forms})} pages; {skipped} words with ? and {with_ch} bare signs with ch after them left out")
    print(f"    words with both forms on >= 2 pages: {len(both)}, tokens {sum(len(v) for v in both.values())}")
    print("    the brief's pairs (bench / written out, pages):")
    for sign in "kt":
        for prefix in ("", "qo", "o", "ch", "sh"):
            fs = by_word.get((prefix, sign, 2, "y"), [])
            if fs:
                b = sum(f.bench for f in fs)
                print(f"      {prefix}c{sign}hy / {prefix}{sign}eey: {b} / {len(fs) - b}, {len({f.page for f in fs})} pages")
    print("    share of benches by the continuation class (forms with >= 2 e, where a bench is possible):")
    for cls in CLASSES:
        fs = [f for f in forms if f.n_e >= 2 and f.cls == cls]
        if fs:
            print(f"      {cls:6} {sum(f.bench for f in fs) / len(fs):.2f} of {len(fs)}")
    print("    share of benches by the prefix (>= 2 e, the commonest prefixes):")
    prefixes = Counter(f.prefix for f in forms if f.n_e >= 2)
    for prefix, n in prefixes.most_common(8):
        b = sum(f.bench for f in forms if f.n_e >= 2 and f.prefix == prefix)
        print(f"      {prefix or '(none)':8} {b / n:.2f} of {n}")


def examples(name: str, forms: list[Form]) -> None:
    by_word: dict[tuple, list[Form]] = {}
    for f in forms:
        by_word.setdefault((*f.stem, f.rest), []).append(f)
    print(f"\n  {name}")
    shown = 0
    for key, fs in sorted(by_word.items(), key=lambda kv: -len(kv[1])):
        pages: dict[str, list[Form]] = {}
        for f in fs:
            pages.setdefault(f.page, []).append(f)
        pages = {p: v for p, v in pages.items() if len(v) >= 2}
        if len(pages) < 2 or len({f.bench for f in fs}) < 2:
            continue
        share = {p: sum(f.bench for f in v) / len(v) for p, v in pages.items()}
        hi, lo = max(share, key=share.get), min(share, key=share.get)
        if share[hi] == share[lo]:
            continue
        print(f"    {key}: {len(fs)} tokens, {len(pages)} pages with >= 2")
        for p in (hi, lo):
            print(f"      {p:7} bench {share[p]:.2f}: " + "  ".join(f"{w} x{k}" for w, k in Counter(f.word for f in pages[p]).most_common()))
        shown += 1
        if shown >= EXAMPLES:
            break


def reading(verdicts: dict) -> list[str]:
    def holds_in(key: str) -> int:
        return sum(u.word == "holds" for u in verdicts[key].units)

    def no_in(key: str) -> int:
        return sum(u.word == "no" for u in verdicts[key].units)

    page_ok = [k for k in ("a", "a'") if not verdicts[k].failed]
    page = any(holds_in(k) >= 2 for k in page_ok)
    cont_ok = not verdicts["b"].failed
    cont = cont_ok and holds_in("b") >= 2
    out = [f"({k}): {verdicts[k].word}" + (f" (checks failed: {', '.join(verdicts[k].failed)})" if verdicts[k].failed else "") + "; hands " + " / ".join(u.word for u in verdicts[k].units) for k in verdicts]
    if page and cont:
        winner = "both"
    elif page:
        winner = "page" if cont_ok else "page (continuation under resolution)"
    elif cont and page_ok:
        winner = "continuation"
    elif cont:
        winner = "continuation (page under resolution)"
    elif page_ok and cont_ok:
        winner = "neither"
    else:
        winner = "undecided (a check failed)"
    if page:
        word = "holds"
    elif not page_ok:
        word = "undecided"
    elif any(no_in(k) >= 2 for k in page_ok):
        word = "no"
    else:
        word = "weak"
    out += [f"page reading: {'holds' if page else 'not shown'}; continuation reading: {'holds' if cont else 'not shown' if cont_ok else 'under resolution'}", f"WINNER: {winner}", f"THE CHOICE GOES WITH THE PAGE: {word}"]
    return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
