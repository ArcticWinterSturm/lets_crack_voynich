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

Prefix mode (--prefix; the controller's brief after I218, the beside row made a registered test): is the binding of
the form to the prefix real over page, sign, number of e and continuation, and is it the pen (the bench goes on from
a prefix that ends in a bench stroke, ee / sh / che) or the cipher (the prefix is a state)?
Classes  fixed before the run. The prefix class: the word start (no prefix), the ee family (exactly ch, sh, che, she),
         exactly qo, o, y, l, and other. The pen's split by the prefix's last stroke: "bench stroke" when the prefix
         without its trailing e ends in h (ch, sh, a bench) or the prefix ends in ee; "other stroke" for every other
         non-empty prefix (qo, o, y, l, d, cho ...); the word start is in neither. Inside a group a prefix is its own
         class (the cipher's state), prefixes with under RARE forms in the hand pooled into "rare".
Measure  bench_shape_page.measure with the prefix in the page field and the cell (sign, number of e, continuation,
         page) as the key: (P) I(bench; prefix class | cell); (B) I(bench; stroke group | cell); (W bench), (W other)
         I(bench; prefix | cell) inside each group. Null: the forms permuted inside the cells of the hand (= the
         prefixes permuted inside every key), the same code for every row.
Control  box.control, free flow. The base text: in each hand the bench flags dealt inside every cell (nothing of the
         prefix left). Plants on it, s = 0.2 and 0.4, where the (sign, number of e, continuation) of the hand has the
         form: "prefix s" (every prefix draws a preferred form; redrawn until both forms are preferred inside each
         group among its prefixes with >= RARE forms), "pen s" (bench after a bench stroke, written out after any
         other stroke), "page s" (every page draws a preferred form; it must not get into any measure, the page is in
         the cell); then 4 % slips (a token takes a form of its (sign, number of e, continuation) at random).
         "0 dealt" = the base with slips. (P), (W): K1 "prefix", K2 "0 dealt" and "page" (and "pen" for (W): the pen
         plant is flat inside a group). (B): K1 "pen", K2 "0 dealt" and "page".
Beside   (W other) without the prefixes holding h (cho, sho ... out): is anything left inside the other-stroke group
         beyond an earlier bench stroke.
Rerun (--prefix --rerun; the one rerun the controller allowed after the first --prefix run failed K1): plants at 0.6
         and 0.8; (W) keyed by (sign, number of e, continuation) without the page, the page plant kept as K2; a third
         reading, the bench carried by a bench stroke ANYWHERE in the prefix: the prefix split into {word start, bench
         stroke at the end, a bench stroke earlier (h or ee in the prefix: cho, sho, cheo ...), no bench stroke}, its
         plant "any s", (B any) stroke anywhere against none, (E) end against earlier, (W any) / (W none) the prefix
         inside each of its groups. The rule and the reading are in RERUN_PREDICTION.
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription; the written EVA form, so
          the alphabet profile does not reach it); every row, its null and the plants of every text from their own
          stream (box.control streams="row"; before, one stream through the rows in their order). The battery runs the
          main measure and the prefix rerun; --prefix alone stays on the command line.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_written_out.py > bench_written_out_run.txt
          then: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_written_out.py --prefix >> bench_written_out_run.txt
          then: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_written_out.py --prefix --rerun >> bench_written_out_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
from box.control import page_value
from analysis.lavice import bench_neighbours as bn
from analysis.lavice import bench_shape_page as bsp

from box import result
from box import control
from box import sources
from collections import Counter
from dataclasses import dataclass, replace

COST = "heavy"
ALPHABET_AWARE = False
SEED = 26102611
BATTERY_CHANGES = __doc__.split("Changes   ")[1].split("\n\nRun from")[0]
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
EE_FAMILY = ("ch", "sh", "che", "she")
GROUPS = ("bench stroke", "other stroke")
PEN = {"bench stroke": 1, "other stroke": 0}
RARE = 10
PREFIX_PREDICTION = """\
Seen before the run (descriptive only, forms with >= 2 e, no measure, no null): benches after the word start 0.91 /
  0.50 / 0.28 of 717 / 131 / 202; after a bench stroke 0.88 / 0.96 / 0.95 of 139 / 403 / 261; after another stroke
  0.44 / 0.09 / 0.08 of 501 / 783 / 1294. Inside the other-stroke group cho 0.76 of 55, sho 0.83 of 24 (hand 1),
  cho 0.69 of 26 (hand 3) against o 0.24 / 0.12 / 0.05 and qo 0.41 / 0.05 / 0.05.
Mine (the agent's, before the run):
  (P) holds in hands 2 and 3; hand 1 near z 3 (the beside row of I218 on exact prefixes had z 2.4).
  (B) holds in hands 2 and 3.
  (W bench) weak: nearly every form after a bench stroke is a bench, nothing left to vary; its K1 may fail.
  (W other) holds in hands 1 and 3 (cho / sho against o / qo), hand 2 weak; the beside row without h under z 3.
  Reading by the rule: cipher, but carried by a bench stroke earlier in the prefix (cho, sho), so the pen's boundary
  at the last stroke would be too narrow rather than wrong.
Rules (fixed before the run; box.control per measure, per hand by "holds"):
  (P) holds z >= 3; K1 "prefix 0.2", K1 0.4 "prefix 0.4" median z >= 3; K2 "0 dealt", "page 0.2", "page 0.4" z >= 3
      in at most 0.1 of their texts; power 0.5 x the median excess of "prefix 0.2".
  (B) as (P) with "pen" for "prefix".
  (W bench), (W other) as (P), K2 also "pen 0.2", "pen 0.4".
  The binding (the question's first half): "holds" if (P) with its checks passed holds in >= 2 hands; "no" if it
  says no in >= 2 hands with passed checks; "weak" if passed otherwise; "undecided" if its checks failed.
  Cipher: (W bench) or (W other) with its checks passed holds in >= 2 hands. Pen: (B) with passed checks holds in
  >= 2 hands, both (W) pass their checks and each says "no" (with power) in >= 2 hands. Otherwise undecided."""
RERUN_STRENGTHS = (0.6, 0.8)
PLACES = ("start", "end", "earlier", "none")
ANY = {"stroke": 1, "no stroke": 0}
RERUN_CHANGES = (
    "change after a look: the plants weak against the effect in the manuscript (the first --prefix run, registered "
    "2026-10-26T14:35:52Z: K1 failed at 0.2 / 0.4, manuscript z far above every plant); strengths 0.6 / 0.8; (W) "
    "without the page in the key, the page plant kept as K2; the stroke-anywhere reading added (the controller, 26 Oct)"
)
RERUN_PREDICTION = """\
Seen before the run: the first --prefix run (P z 4.92 / 20.73 / 27.40; B z -0.56 / 44.3 / 49.1; W bench -1.0 / 0.02 /
  3.04; W other 1.77 / 0.57 / 2.50 with the page in the key; K1 failed everywhere at 0.2, K2 clean). Descriptive
  (>= 2 e, benches): word start 0.91 / 0.50 / 0.28 of 717 / 131 / 202; bench stroke at the end of the prefix 0.88 /
  0.96 / 0.95 of 139 / 403 / 261; a bench stroke earlier in the prefix (cho, sho, cheo ...) 0.81 / 0.50 / 0.49 of
  123 / 26 / 83; no bench stroke 0.32 / 0.08 / 0.05 of 378 / 757 / 1211.
Mine (the agent's, before the run):
  (P) holds in all three hands, K1 now passes.
  (B) last stroke: holds in hands 2 and 3, hand 1 weak (94 tokens kept). (B any) holds in all three.
  (E) end against earlier: hand 1 no (0.88 against 0.81), hands 2 and 3 holds or near (0.96 against 0.50).
  (W bench) weak (nothing varies). (W other) holds in hands 1 and 3 without the page (cho / sho against o / qo).
  (W any) holds in hand 3 (ch against cho). (W none) under z 3.
  Reading by the rule: undecided (neither pen reading clean: the earlier stroke sits between the two), the binding
  itself holds.
Rules (fixed before the run; box.control per measure, per hand by "holds"; K1 / K1 0.8 median z >= 3, K2 z >= 3 in
  at most 0.1 of its texts, power 0.5 x the median excess of the K1 plant at 0.6):
  (P) prefix class | cell with the page; K1 "prefix", K2 "0 dealt", "page".
  (B) last-stroke group (end against other stroke) | cell; K1 "pen", K2 "0 dealt", "page".
  (B any) a bench stroke anywhere in the prefix against none | cell; K1 "any", K2 "0 dealt", "page".
  (E) end against earlier (the prefixes with a bench stroke) | cell; K1 "pen", K2 "0 dealt", "page", "any".
  (W bench), (W other) the prefix inside each last-stroke group | (sign, number of e, continuation), no page;
      K1 "prefix", K2 "0 dealt", "page", "pen".
  (W any), (W none) the prefix inside the stroke-anywhere groups | (sign, number of e, continuation), no page;
      K1 "prefix", K2 "0 dealt", "page", "any".
  The binding: (P) as in the first run. Pen, last stroke: (B) and (E) hold in >= 2 hands, (W bench) and (W other)
  each say "no" in >= 2 hands. Pen, stroke anywhere: (B any) holds in >= 2 hands, (E), (W any) and (W none) each say
  "no" in >= 2 hands. Cipher: (W bench) or (W other) holds in >= 2 hands, and (W any) or (W none) holds in >= 2 hands.
  Every measure named in a reading must have passed its checks; otherwise undecided."""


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


def tokens_a(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(f.page, (*f.stem, f.rest), f.bench, False) for f in forms]


def tokens_b(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(f.cls, (*f.stem, f.page), f.bench, False) for f in forms]


def tokens_b_hand(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(f.cls, f.stem, f.bench, False) for f in forms]


def tokens_sign(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(f.cls, f.sign, f.bench, False) for f in forms]


def tokens_prefix(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(f.prefix, (f.sign, f.n_e, f.rest, f.page), f.bench, False) for f in forms]


def measure(tokens: list[page_value.Token], rng: random.Random) -> dict:
    """bench_shape_page.measure (I(value; page field | key), page field permuted inside every key), with sd 1 for z-scale power."""
    return {**bsp.measure(tokens, rng), "one": 1.0}


def stem_tokens(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(f.page, f.stem, f.bench, False) for f in forms]


def with_values(forms: list[Form], tokens: list[page_value.Token]) -> list[Form]:
    return [replace(f, bench=t.value) for f, t in zip(forms, tokens)]


def dealt(forms: list[Form], rng: random.Random) -> list[Form]:
    """The bench flags dealt among the forms of every (prefix, sign, number of e): no page, no continuation left."""
    return with_values(forms, page_value.deal(stem_tokens(forms), rng))


def page_plant(forms: list[Form], share: float, rng: random.Random) -> list[Form]:
    return with_values(forms, page_value.page_plant(stem_tokens(forms), share, rng, True))


def cont_plant(forms: list[Form], share: float, rng: random.Random) -> list[Form]:
    """In `share` of the forms whose (prefix, sign, number of e) has both: the bench before y, written out otherwise."""
    both = {key for key, values in page_value.options(stem_tokens(forms)).items() if len(values) == 2}
    return [replace(f, bench=int(f.cls == "y")) if f.stem in both and rng.random() < share else f for f in forms]


def slips(forms: list[Form], rng: random.Random) -> list[Form]:
    tokens = stem_tokens(forms)
    allowed = page_value.options(tokens)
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
        changes=BATTERY_CHANGES,
    )


def main() -> None:
    measure_page(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: the page and the continuation (a, a', b, b-hand) and the prefix rerun (P, B any); the verdict of (a')."""
    page_runs, page_verdicts, banner = measure_page(setting)
    prefix_runs, prefix_verdicts, _ = measure_prefix(setting)
    shown = (
        (page_runs, "a", "z", "MI podoby se stránkou při slovu"),
        (page_runs, "a'", "cross_z", "korelace stránky"),
        (page_runs, "b-hand", "z", "pokračování bez stránky"),
        (prefix_runs, "P", "z", "předpona"),
        (prefix_runs, "B any", "z", "lavicový tah kdekoli v předponě"),
    )
    numbers = []
    for runs_of, key, stat, label in shown:
        for h in HANDS:
            numbers.append(result.Number(f"{key} {stat} {h}", result.row_value(runs_of[key], f"hand {h}", stat), "", f"z, {label}, ruka {h}"))

    def zs(runs_of: dict, key: str, stat: str) -> str:
        return " / ".join(result.czech(result.row_value(runs_of[key], f"hand {h}", stat)) for h in HANDS)

    checks = {f"{key}": not v.failed for key, v in page_verdicts.items()} | {f"prefix {key}": not v.failed for key, v in prefix_verdicts.items()}
    passed = [key for key, ok in checks.items() if ok]
    plant_z = result.row_value(page_runs["a'"], "page 0.2", "cross_z")
    return result.Result(
        name="bench_written_out",
        title="Lavice, nebo rozepsané `e`",
        question="Volí se lavice proti rozepsanému `e` u téhož slova po stránkách (konfigurace kola), podle pokračování, nebo podle předpony?",
        sentence=f"Korelace stránky (podoba téhož slova se posouvá spolu s jinými slovy stránky) z {zs(page_runs, "a'", 'cross_z')} (ruce 1 / 2 / 3); MI podoby se stránkou při slovu z {zs(page_runs, 'a', 'z')}; pokračování bez stránky z {zs(page_runs, 'b-hand', 'z')}; předpona z {zs(prefix_runs, 'P', 'z')}, lavicový tah kdekoli v předponě z {zs(prefix_runs, 'B any', 'z')}.",
        numbers=tuple(numbers),
        null="hodnoty lavice ano / ne rozdané mezi tokeny téhož slova (buňky)",
        check=result.Check(not page_verdicts["a'"].failed, f"u korelace stránky (a') zasazená stránka 0,2 a 0,4 musí vyjít, pokračování a rozdané ne (medián z stránky 0,2 {result.czech(plant_z)}); kontroly prošly u {', '.join(passed) or 'žádné'} z {len(checks)} registrací" + (", u (a') prošla." if not page_verdicts["a'"].failed else ", u (a') neprošla."), (result.Number("a' page 0.2 cross_z", plant_z, "", "z zasazené stránky 0,2 (a')"), result.Number("checks passed", len(passed), "", "registrací s prošlou kontrolou")), bounds=result.control_bounds(page_runs["a'"], "a'")),
        verdict=result.from_control("control failed" if page_verdicts["a'"].failed else page_verdicts["a'"].word),
        facts=("I218",),
        reads="zapsané EVA hlavní podoby slova, vysoký znak v lavici nebo holý s `e` za ním (profil abecedy se neuplatní), text odstavců po rukou, slova s ? vynechaná",
        banner=banner,
    )


def measure_page(setting: sources.Sources) -> tuple[dict, dict, str]:
    texts = {f"hand {h}": setting.pages(hands=h) for h in HANDS}
    made = {"alphabet": setting.alphabet, "streams": "row"}
    runs = {
        "a": control.Control("bench_written_out (a) bench | word against the page, MI", rule("z", "page", "cont", PREDICTION), measure, SEED, None, __file__, **made),
        "a'": control.Control("bench_written_out (a') the same, cross-word correlation of the page", rule("cross_z", "page", "cont", "see (a)", z_power=True), measure, SEED + 1, None, __file__, **made),
        "b": control.Control("bench_written_out (b) bench | word without continuation, page against the continuation", rule("z", "cont", "page", "see (a)"), measure, SEED + 2, None, __file__, **made),
        "b-hand": control.Control("bench_written_out (b-hand) the same without the page in the key", rule("z", "cont", "page", "see (a)"), measure, SEED + 3, None, __file__, **made),
    }
    banner = sources.banner(*texts.values())
    print(runs["a"].header(banner))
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

    for name, (forms, _, _) in hands.items():
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            rng = runs["a"].stream("controls", text)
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
    return runs, verdicts, banner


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


def prefix_main() -> None:
    texts = {f"hand {h}": sources.pages(hands=h) for h in HANDS}
    within_k2 = ("0 dealt", "page 0.2", "page 0.4", "pen 0.2", "pen 0.4")
    runs = {
        "P": control.Control("bench_written_out --prefix (P) bench against the prefix class | cell", prefix_rule("prefix", ("0 dealt", "page 0.2", "page 0.4"), PREFIX_PREDICTION), measure, SEED + 10, None, __file__),
        "B": control.Control("bench_written_out --prefix (B) bench against the pen's stroke group | cell", prefix_rule("pen", ("0 dealt", "page 0.2", "page 0.4"), "see (P)"), measure, SEED + 11, None, __file__),
        "W bench": control.Control("bench_written_out --prefix (W bench) bench against the prefix inside the bench-stroke group | cell", prefix_rule("prefix", within_k2, "see (P)"), measure, SEED + 12, None, __file__),
        "W other": control.Control("bench_written_out --prefix (W other) bench against the prefix inside the other-stroke group | cell", prefix_rule("prefix", within_k2, "see (P)"), measure, SEED + 13, None, __file__),
    }
    print("\n" + "#" * 110 + "\nPREFIX MODE (--prefix): the binding of the form to the prefix, pen against cipher\n" + "#" * 110)
    print(runs["P"].header(sources.banner(*texts.values())))
    for key in ("B", "W bench", "W other"):
        print(runs[key].header())

    hands = {name: hand_forms(text)[0] for name, text in texts.items()}
    fine = {name: fine_classes(forms) for name, forms in hands.items()}
    print("\n" + "=" * 110 + "\nTHE PREFIXES IN THE MANUSCRIPT (forms with >= 2 e: count, share of benches)")
    for name, forms in hands.items():
        describe_prefixes(name, forms, fine[name])

    to = {
        "P": lambda forms, classes: tokens_prefix_class(forms),
        "B": lambda forms, classes: tokens_between(forms),
        "W bench": lambda forms, classes: tokens_within(forms, "bench stroke", classes),
        "W other": lambda forms, classes: tokens_within(forms, "other stroke", classes),
    }
    for name, forms in hands.items():
        for key, run in runs.items():
            run.manuscript(name, to[key](forms, fine[name]))
        runs["W other"].manuscript(f"{name} without h", tokens_within(forms, "other stroke", fine[name], without_h=True), verdict=False)
        print(f"  manuscript {name} [{time.time() - runs['P'].started:.0f} s]", file=sys.stderr, flush=True)

    rng = runs["P"].rng
    for name, forms in hands.items():
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            base = dealt_in_cells(forms, rng)
            pages = {p: rng.randrange(2) for p in sorted({f.page for f in forms})}
            prefixes = prefix_preferences(forms, rng)
            candidates = {"0 dealt": slips_in_hand(base, rng)}
            for s in STRENGTHS:
                candidates[f"page {s}"] = slips_in_hand(preference_plant(base, lambda f: f.page, pages, s, rng), rng)
                candidates[f"prefix {s}"] = slips_in_hand(preference_plant(base, lambda f: f.prefix, prefixes, s, rng), rng)
                candidates[f"pen {s}"] = slips_in_hand(preference_plant(base, lambda f: stroke_group(f.prefix), PEN, s, rng), rng)
            for label, planted in candidates.items():
                for key, run in runs.items():
                    run.candidate(label, text, to[key](planted, fine[name]))
            print(f"  controls {text} [{time.time() - runs['P'].started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nREADING (the rule of the header)")
    for line in prefix_reading(verdicts):
        print("  " + line)



def rerun_main() -> None:
    measure_prefix(sources.using())


def measure_prefix(setting: sources.Sources) -> tuple[dict, dict, str]:
    """The prefix rerun (--prefix --rerun)."""
    texts = {f"hand {h}": setting.pages(hands=h) for h in HANDS}
    cell_k2 = ("0 dealt", *(f"page {s}" for s in RERUN_STRENGTHS))
    pen_k2 = (*cell_k2, *(f"pen {s}" for s in RERUN_STRENGTHS))
    any_k2 = (*cell_k2, *(f"any {s}" for s in RERUN_STRENGTHS))
    measures = {
        "P": ("bench against the prefix class | cell", "prefix", cell_k2),
        "B": ("bench against the last-stroke group | cell", "pen", cell_k2),
        "B any": ("bench against a bench stroke anywhere in the prefix | cell", "any", cell_k2),
        "E": ("bench stroke at the end against earlier in the prefix | cell", "pen", any_k2),
        "W bench": ("the prefix inside the bench-stroke-at-the-end group | sign, number of e, continuation", "prefix", pen_k2),
        "W other": ("the prefix inside the other-last-stroke group | sign, number of e, continuation", "prefix", pen_k2),
        "W any": ("the prefix inside the bench-stroke-anywhere group | sign, number of e, continuation", "prefix", any_k2),
        "W none": ("the prefix inside the no-bench-stroke group | sign, number of e, continuation", "prefix", any_k2),
    }
    runs = {
        key: control.Control(
            f"bench_written_out --prefix --rerun ({key}) {title}",
            prefix_rule(plant, k2, RERUN_PREDICTION if key == "P" else "see (P)", RERUN_STRENGTHS, RERUN_CHANGES),
            measure,
            SEED + 20 + k,
            None,
            __file__,
            alphabet=setting.alphabet,
            streams="row",
        )
        for k, (key, (title, plant, k2)) in enumerate(measures.items())
    }
    print("\n" + "#" * 110 + "\nPREFIX RERUN (--prefix --rerun): plants 0.6 / 0.8, (W) without the page, the stroke-anywhere reading\n" + "#" * 110)
    banner = sources.banner(*texts.values())
    print(runs["P"].header(banner))
    for key in list(runs)[1:]:
        print(runs[key].header())

    hands = {name: hand_forms(text)[0] for name, text in texts.items()}
    fine = {name: fine_classes(forms) for name, forms in hands.items()}
    print("\n" + "=" * 110 + "\nWHERE THE BENCH STROKE STANDS IN THE PREFIX (forms with >= 2 e: count, share of benches)")
    for name, forms in hands.items():
        describe_places(name, forms, fine[name])

    for name, forms in hands.items():
        for key, run in runs.items():
            run.manuscript(name, rerun_tokens(key, forms, fine[name]))
        print(f"  manuscript {name} [{time.time() - runs['P'].started:.0f} s]", file=sys.stderr, flush=True)

    for name, forms in hands.items():
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            rng = runs["P"].stream("controls", text)
            base = dealt_in_cells(forms, rng)
            pages = {p: rng.randrange(2) for p in sorted({f.page for f in forms})}
            prefixes = prefix_preferences(forms, rng, (stroke_group, any_group))
            candidates = {"0 dealt": slips_in_hand(base, rng)}
            for s in RERUN_STRENGTHS:
                candidates[f"page {s}"] = slips_in_hand(preference_plant(base, lambda f: f.page, pages, s, rng), rng)
                candidates[f"prefix {s}"] = slips_in_hand(preference_plant(base, lambda f: f.prefix, prefixes, s, rng), rng)
                candidates[f"pen {s}"] = slips_in_hand(preference_plant(base, lambda f: stroke_group(f.prefix), PEN, s, rng), rng)
                candidates[f"any {s}"] = slips_in_hand(preference_plant(base, lambda f: any_group(f.prefix), ANY, s, rng), rng)
            for label, planted in candidates.items():
                for key, run in runs.items():
                    run.candidate(label, text, rerun_tokens(key, planted, fine[name]))
            print(f"  controls {text} [{time.time() - runs['P'].started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nREADING (the rule of the header)")
    for line in rerun_reading(verdicts):
        print("  " + line)
    return runs, verdicts, banner


def stroke_place(prefix: str) -> str:
    """Where the prefix has a bench stroke: start (no prefix), end (its last stroke), earlier, or none."""
    if not prefix:
        return "start"
    if stroke_group(prefix) == "bench stroke":
        return "end"
    if "h" in prefix or "ee" in prefix:
        return "earlier"
    return "none"


def any_group(prefix: str) -> str | None:
    """The stroke-anywhere split: a bench stroke anywhere in the prefix, or none; None at the word start."""
    place = stroke_place(prefix)
    if place == "start":
        return None
    return "stroke" if place in ("end", "earlier") else "no stroke"


def word_of(f: Form) -> tuple[str, int, str]:
    return f.sign, f.n_e, f.rest


def rerun_tokens(key: str, forms: list[Form], classes: dict[str, str]) -> list[page_value.Token]:
    if key == "P":
        return tokens_prefix_class(forms)
    if key == "B":
        return tokens_between(forms)
    if key == "B any":
        return [page_value.Token(any_group(f.prefix), cell(f), f.bench, False) for f in forms if f.prefix]
    if key == "E":
        return [page_value.Token(stroke_place(f.prefix), cell(f), f.bench, False) for f in forms if stroke_place(f.prefix) in ("end", "earlier")]
    group_of, group = {"W bench": (stroke_group, "bench stroke"), "W other": (stroke_group, "other stroke"), "W any": (any_group, "stroke"), "W none": (any_group, "no stroke")}[key]
    return [page_value.Token(classes[f.prefix], word_of(f), f.bench, False) for f in forms if group_of(f.prefix) == group]


def describe_places(name: str, forms: list[Form], classes: dict[str, str]) -> None:
    two = [f for f in forms if f.n_e >= 2]

    def share(fs: list[Form]) -> str:
        return f"{len(fs)} {sum(f.bench for f in fs) / len(fs):.2f}" if fs else "0"

    print(f"\n  {name}: " + "; ".join(f"{place} {share([f for f in two if stroke_place(f.prefix) == place])}" for place in PLACES))
    earlier = [f for f in two if stroke_place(f.prefix) == "earlier"]
    counts = Counter(classes[f.prefix] for f in earlier)
    print("    earlier: " + "; ".join(f"{c} {share([f for f in earlier if classes[f.prefix] == c])}" for c, _ in counts.most_common(8)))


def rerun_reading(verdicts: dict) -> list[str]:
    def at_least_two(key: str, word: str) -> bool:
        return not verdicts[key].failed and sum(u.word == word for u in verdicts[key].units) >= 2

    last = at_least_two("B", "holds") and at_least_two("E", "holds") and at_least_two("W bench", "no") and at_least_two("W other", "no")
    anywhere = at_least_two("B any", "holds") and all(at_least_two(k, "no") for k in ("E", "W any", "W none"))
    cipher = (at_least_two("W bench", "holds") or at_least_two("W other", "holds")) and (at_least_two("W any", "holds") or at_least_two("W none", "holds"))
    winner = "cipher" if cipher else "pen, last stroke" if last else "pen, stroke anywhere" if anywhere else "undecided"
    return verdict_lines(verdicts) + [f"THE FORM IS BOUND TO THE PREFIX: {binding_word(verdicts)}", f"PEN OR CIPHER: {winner}"]


def prefix_rule(plant: str, k2: tuple[str, ...], prediction: str, strengths: tuple[float, float] = STRENGTHS, changes: str = "none") -> control.Rule:
    holds = "z >= 3"
    weak, strong = strengths
    return control.Rule(
        holds=holds,
        checks=(
            control.Check("K1", f"{plant} {weak}", holds),
            control.Check(f"K1 {strong}", f"{plant} {strong}", holds),
            control.Check("K2", k2, holds, "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference=f"{plant} {weak}", share=0.5),
        show=("tokens", "kept", "excess", "z", "normed"),
        prediction=prediction,
        changes=f"{changes}\n{BATTERY_CHANGES}",
    )


def prefix_class(prefix: str) -> str:
    if not prefix:
        return "start"
    if prefix in EE_FAMILY:
        return "ee"
    if prefix in ("qo", "o", "y", "l"):
        return prefix
    return "other"


def stroke_group(prefix: str) -> str | None:
    """The pen's split by the prefix's last stroke; None at the word start."""
    if not prefix:
        return None
    if prefix.rstrip("e").endswith("h") or prefix.endswith("ee"):
        return "bench stroke"
    return "other stroke"


def fine_classes(forms: list[Form]) -> dict[str, str]:
    """Every prefix of the hand as its own class, under RARE forms pooled into the rare class of its group."""
    counts = Counter(f.prefix for f in forms)
    return {p: p if n >= RARE else f"rare ({stroke_group(p)})" for p, n in counts.items()}


def cell(f: Form) -> tuple[str, int, str, str]:
    return f.sign, f.n_e, f.rest, f.page


def tokens_prefix_class(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(prefix_class(f.prefix), cell(f), f.bench, False) for f in forms]


def tokens_between(forms: list[Form]) -> list[page_value.Token]:
    return [page_value.Token(stroke_group(f.prefix), cell(f), f.bench, False) for f in forms if f.prefix]


def tokens_within(forms: list[Form], group: str, classes: dict[str, str], without_h: bool = False) -> list[page_value.Token]:
    inside = [f for f in forms if stroke_group(f.prefix) == group and not (without_h and "h" in f.prefix)]
    return [page_value.Token(classes[f.prefix], cell(f), f.bench, False) for f in inside]


def dealt_in_cells(forms: list[Form], rng: random.Random) -> list[Form]:
    """The bench flags permuted inside every cell (sign, number of e, continuation, page): nothing of the prefix left."""
    return with_values(forms, page_value.deal([page_value.Token(f.page, cell(f), f.bench, False) for f in forms], rng))


def hand_options(forms: list[Form]) -> dict[tuple[str, int, str], list[int]]:
    """The forms the hand writes for every (sign, number of e, continuation)."""
    out: dict[tuple[str, int, str], set[int]] = {}
    for f in forms:
        out.setdefault((f.sign, f.n_e, f.rest), set()).add(f.bench)
    return {key: sorted(values) for key, values in out.items()}


def preference_plant(forms: list[Form], label, prefer: dict, share: float, rng: random.Random) -> list[Form]:
    """In `share` of the forms whose label has a preferred form the hand writes for that word, the preferred form."""
    allowed = hand_options(forms)
    out = []
    for f in forms:
        want = prefer.get(label(f))
        if want is not None and want in allowed[(f.sign, f.n_e, f.rest)] and rng.random() < share:
            f = replace(f, bench=want)
        out.append(f)
    return out


def prefix_preferences(forms: list[Form], rng: random.Random, groupings: tuple = (stroke_group,)) -> dict[str, int]:
    """A preferred form for every prefix, redrawn until both forms are preferred inside each group (of every grouping) among its common prefixes."""
    counts = Counter(f.prefix for f in forms)
    common = [[p for p in sorted(counts) if counts[p] >= RARE and group(p) == g] for group in groupings for g in {group(p) for p in counts} - {None}]
    while True:
        prefer = {p: rng.randrange(2) for p in sorted(counts)}
        if all(len({prefer[p] for p in ps}) == 2 for ps in common if len(ps) >= 2):
            return prefer


def slips_in_hand(forms: list[Form], rng: random.Random) -> list[Form]:
    allowed = hand_options(forms)
    return [replace(f, bench=rng.choice(allowed[(f.sign, f.n_e, f.rest)])) if rng.random() < ERRORS else f for f in forms]


def describe_prefixes(name: str, forms: list[Form], classes: dict[str, str]) -> None:
    two = [f for f in forms if f.n_e >= 2]

    def share(fs: list[Form]) -> str:
        return f"{len(fs)} {sum(f.bench for f in fs) / len(fs):.2f}" if fs else "0"

    print(f"\n  {name}: {len(forms)} forms, {len(two)} with >= 2 e")
    print("    prefix classes: " + "; ".join(f"{c} {share([f for f in two if prefix_class(f.prefix) == c])}" for c in ("start", "ee", "qo", "o", "y", "l", "other")))
    for group in GROUPS:
        inside = [f for f in two if stroke_group(f.prefix) == group]
        counts = Counter(classes[f.prefix] for f in inside)
        print(f"    {group}: {share(inside)}; " + "; ".join(f"{c} {share([f for f in inside if classes[f.prefix] == c])}" for c, _ in counts.most_common(10)))


def prefix_reading(verdicts: dict) -> list[str]:
    def count(key: str, word: str) -> int:
        return sum(u.word == word for u in verdicts[key].units)

    passed = {key: not v.failed for key, v in verdicts.items()}
    out = verdict_lines(verdicts)
    binding = binding_word(verdicts)
    within = ("W bench", "W other")
    cipher = any(passed[k] and count(k, "holds") >= 2 for k in within)
    pen = passed["B"] and count("B", "holds") >= 2 and all(passed[k] and count(k, "no") >= 2 for k in within)
    winner = "cipher" if cipher else "pen" if pen else "undecided"
    return out + [f"THE FORM IS BOUND TO THE PREFIX: {binding}", f"PEN OR CIPHER: {winner}"]


def verdict_lines(verdicts: dict) -> list[str]:
    return [f"({k}): {v.word}" + (f" (checks failed: {', '.join(v.failed)})" if v.failed else "") + "; hands " + " / ".join(u.word for u in v.units) for k, v in verdicts.items()]


def binding_word(verdicts: dict) -> str:
    words = [u.word for u in verdicts["P"].units]
    if verdicts["P"].failed:
        return "undecided"
    if words.count("holds") >= 2:
        return "holds"
    if words.count("no") >= 2:
        return "no"
    return "weak"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--prefix", action="store_true", help="the binding of the form to the prefix, pen against cipher (registered after I218)")
    parser.add_argument("--rerun", action="store_true", help="with --prefix: the one rerun the controller allowed (plants 0.6 / 0.8, (W) without the page, the stroke-anywhere reading)")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        args = parse_args()
        if args.rerun and not args.prefix:
            raise ValueError("--rerun goes with --prefix")
        if args.prefix and args.rerun:
            rerun_main()
        elif args.prefix:
            prefix_main()
        else:
            main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
