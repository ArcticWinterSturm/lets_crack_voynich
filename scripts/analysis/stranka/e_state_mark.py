"""
Is the number of e in a word a property of the page EVERYWHERE in the word, or only at the high sign?

Asked by RemoteFox (26 Oct): "ch je divné. je tam relativně často, ale na kole skoro není ... chtělo by to vysvětlit,
kde se v ciphertextu bere ch, když na kole je ho málo." The wheel has ch in 6 items, ee in 8, a lone sh twice; the text
has ch in 29 % of the words. Hypothesis "e is a state mark" (RemoteFox's I202 + Fable, teorie.toml e_znacka_stavu):
the e material (e, ch = ee, a bench) is not material of the wheel; the scribe writes it by hand by the setting of the
page. It predicts page binding of the number of e everywhere in the word and no coupling to the neighbours beyond the
page. Hypothesis "e is wheel material" predicts page binding only where I202 found it, at the high sign.

Words    box.sources.pages(hands=h) for hands 1, 2, 3: his reading where he read the page (f49v in hand 1), ZL
         elsewhere; paragraph text; the main written form of every word (his {a|b} alternatives beyond the first are
         not read); words with ? left out.
e count  canon: e 1, ch 2 (= ee), a bench c K h (K in k t p f) 2 around its sign (e K e), bare c and bare h 1 each
         (canon: bare h = e, bare c = a begun bench), sh 2 (a bench with s / r / d).
Skeleton ("kostra") the word without its e material: a bench leaves its sign, sh leaves one letter S (its sign, s / r /
         d not told apart), ch, e, bare c, bare h leave nothing: qockhy, qokchy, qokeey -> qoky; chol, ol -> ol.
Runs     maximal runs of e between skeleton letters (the e of sh is fixed by S and belongs to no run). A run touching a
         high sign (k t p f; a bench's own e always do) is "at the high sign" (I202's core); a run before the first
         letter and not touching a high sign is "start"; the rest is "inner". Frame = start + inner.
Measure  plug-in I(number of e; page | key) in bits (page_e_given_skeleton.conditional_mi), only keys with >= 2 values
         and >= 2 pages in the hand; the number of e capped at 4 (I202's cap).
         (a) every word: number of e | skeleton. The verdict A.
         (b) the same tokens: cross-word correlation of the page (page_e_given_skeleton.cross_word_correlation, I202 /
             I218): two tokens of one page with different skeletons, product of their shifts from their skeleton's
             mean, over the mean square shift. The verdict B (separate registration, same tokens).
         (c) parts, each its own registration: C1 at the high sign (words with a high sign; e at the sign | skeleton,
             e of the frame); C2 frame of a word with a high sign (e of the frame | skeleton, e at the sign); C3 words
             without a high sign (every e | skeleton); C4 start of the word, every word (e of the start | skeleton,
             the other e).
         (d) neighbours: Pearson r over pairs of words next to each other in a line (the first and the last word of
             a line left out) of the shift of the number of e from its skeleton's mean (a).
Null     (a)-(c) the hand's words dealt: pages permuted among the tokens of every key, NULL_DRAWS draws; excess =
         real - null mean, z (I202, T1(b)). (d) the numbers of e permuted inside every cell skeleton x page x first
         line of a paragraph (the page and the skeleton held, the line broken), NULL_DRAWS draws.
Control  box.control, free flow, the T1(b) machine of bench_shape_page on the manuscript itself: in each hand the
         numbers of e dealt among the tokens of every key (nothing of the page left), then planted and 4 % scribal
         slips (a token takes another value of its key). "page 0.2" / "page 0.4": every page draws a preferred number
         of e uniformly from the hand's values; in that share of the tokens whose key has it and where it is not the
         key's dominant value, the token takes it (bench_shape_page.page_plant, minority). "skeleton 0.4": every key
         draws a preferred non-dominant value and takes it in 0.4 of its tokens (bound to the word, no page): a
         negative, as is "0 dealt". (d): "line 0.4" / "line 0.8" the page plant by the line instead of the page
         (positive; 0.2 is under resolution, z 2.1 / 2.8 on dealt hands 1 / 3 in a calibration before the run), "page 0.4", "skeleton 0.4", "0 dealt" negatives. REPLICATES draws per hand.
What is merged   s / r / d inside sh (one letter S); bench orders (tee / ete / eet: a bench is e K e); numbers of e from
         4 up; nothing else. Beside A: r and s merged in the skeleton (rs_hook, rule 6) and sh read as s + ee
         (canon "see": S -> s).
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription; the written EVA form,
          so the alphabet profile does not reach it); every row, its null and its plants (box.language.e_state.controls)
          from their own stream (box.control streams="row"; before, one stream through the rows in their order).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/e_state_mark.py > e_state_mark_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np

from box import result
from box import control
from box import sources
from collections import Counter
from box.language.e_state import SHOW
from box.language.e_state import Token
from box.language.e_state import measure
from box.language.e_state import controls
from box.language.e_state import NULL_DRAWS
from box.language.e_state import SKELETON_SHARE
from box.language.e_words import cap
from box.language.e_words import Word
from box.language.e_words import token
from box.language.e_words import Parsed
from box.language.e_words import words_of
from box.language.e_words import rs_merged
from box.language.e_words import tokens_all

COST = "heavy"
ALPHABET_AWARE = False
SEED = 2627
HANDS = ("1", "2", "3")
REPLICATES = 4
SHOW_CROSS = ("tokens", "kept", "cross", "cross_null", "cross_excess", "cross_z")
SHOW_NEIGHBOURS = ("pairs", "r", "null mean", "sd", "excess", "z")
PARTS = {
    "C1": "at the high sign",
    "C2": "frame of a word with a high sign",
    "C3": "words without a high sign",
    "C4": "start of the word",
}
PREDICTION = """\
"e is a state mark" (RemoteFox I202 + Fable): the page binds the number of e everywhere: A holds, B holds, C1 to C4
  hold, D (neighbours beyond the page) does not hold.
"e is wheel material": the page binds the number of e only at the high sign (where I202 found it): C1 holds, C2, C3,
  C4 no.
Mine (the agent's, before the run; none of these measures seen, the word counts per hand seen): A holds in all three
  hands; C1 holds (I202 in this parse); C2 to C4 hold in at least two hands as well, because the measure cannot tell
  a setting of the page from a vocabulary of the page (chol / ol are two words a page may prefer); B is what tells
  them apart, and I expect it to hold in hands 2 and 3, hand 1 under 3; D: z under 3 in hand 1, maybe over 3 in
  hand 3 (I202's neighbours 1.02 to 1.12 x the null).
Seen before the registration (the agent's timing probe, after the prediction above was written): hand 3 only, A z 9.7,
  B cross_z 32.0, D z -0.35. Nothing else. Then a calibration of the line plant on the dealt hands 1 and 3 (no
  manuscript number): line 0.2 / 0.4 / 0.8 z 2.1 / 4.7 / 11.6 and 2.8 / 4.9 / 17.3, page 0.4 -0.9 / -0.2; so D's
  plants moved from 0.2 / 0.4 to 0.4 / 0.8 and its power to the full effect of line 0.4. The rest of the rules was
  fixed before the probe.
Rules (fixed before the run; box.control per measure, verdict per hand):
  A, C1-C4: holds z >= 3; K1 "page 0.2" and "page 0.4" median z >= 3; K2 "0 dealt" and "skeleton 0.4" z >= 3 in at
    most 0.1 of their texts; power 0.5 x the median excess of "page 0.2" at 0.8.
  B: holds cross_z >= 3; K1 "page 0.2", "page 0.4" median cross_z >= 3; K2 "0 dealt", "skeleton 0.4" cross_z >= 3 in at
    most 0.1; power 0.5 x the median cross_excess of "page 0.2".
  D: holds z >= 3; K1 "line 0.4", "line 0.8" median z >= 3; K2 "0 dealt", "skeleton 0.4", "page 0.4" z >= 3 in at most
    0.1; power 1.0 x the median excess of "line 0.4" (a line binding as strong as that plant).
  A failed check: "under resolution" for that measure, no verdict word.
Decision (fixed before the run): "state mark" fits when A holds in >= 2 hands, at least two of C2, C3, C4 hold in >= 2
  hands each, and D holds in no hand. "Wheel material" fits when C1 holds in >= 2 hands and each of C2, C3, C4 is "no"
  in >= 2 hands. Otherwise neither fits ("undecided"). B decides between a setting of the page (B holds in >= 2
  hands) and a page vocabulary of whole types (B not): it qualifies "state mark", it does not overturn it."""


def tokens_part(words: list[Word], part: str) -> list[Token]:
    if part == "C1":
        return [token(w, (w.parsed.skeleton, cap(w.parsed.frame)), w.parsed.e_high) for w in words if w.parsed.high]
    if part == "C2":
        return [token(w, (w.parsed.skeleton, cap(w.parsed.e_high)), w.parsed.frame) for w in words if w.parsed.high]
    if part == "C3":
        return [token(w, w.parsed.skeleton, w.parsed.total) for w in words if not w.parsed.high]
    if part == "C4":
        return [token(w, (w.parsed.skeleton, cap(w.parsed.e_high + w.parsed.e_inner)), w.parsed.e_start) for w in words]
    raise ValueError(f"unknown part {part}")


def sh_as_s(p: Parsed) -> str:
    return p.skeleton.replace("S", "s")


def neighbour_pairs(tokens: list[Token]) -> list[tuple[int, int]]:
    at = {(t.line, t.pos): i for i, t in enumerate(tokens)}
    return [(i, at[(t.line, t.pos + 1)]) for i, t in enumerate(tokens) if t.inner and (t.line, t.pos + 1) in at and tokens[at[(t.line, t.pos + 1)]].inner]


def neighbours(tokens: list[Token], rng: random.Random) -> dict:
    """(d) Pearson r of the shifts from the key's mean over inner neighbour pairs; null: values permuted inside key x page x first line."""
    pairs = neighbour_pairs(tokens)
    values = np.array([t.value for t in tokens], dtype=float)
    keys: dict[object, list[int]] = {}
    for i, t in enumerate(tokens):
        keys.setdefault(t.key, []).append(i)
    means = np.empty(len(tokens))
    for idx in keys.values():
        means[idx] = values[idx].mean()
    cells: dict[object, list[int]] = {}
    for i, t in enumerate(tokens):
        cells.setdefault((t.key, t.page, t.first_line), []).append(i)
    movable = [np.array(idx) for idx in cells.values() if len(idx) > 1 and len(set(values[idx])) > 1]
    a = np.array([i for i, _ in pairs])
    b = np.array([j for _, j in pairs])

    def r_of(v: np.ndarray) -> float:
        x = v - means
        xa, xb = x[a], x[b]
        if xa.std() == 0 or xb.std() == 0:
            return math.nan
        return float(np.corrcoef(xa, xb)[0, 1])

    real = r_of(values)
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = []
    for _ in range(NULL_DRAWS):
        v = values.copy()
        for idx in movable:
            v[idx] = v[nrng.permutation(idx)]
        nulls.append(r_of(v))
    mean, sd = float(np.nanmean(nulls)), float(np.nanstd(nulls, ddof=1))
    return {"pairs": len(pairs), "r": real, "null mean": mean, "sd": sd, "excess": real - mean, "z": (real - mean) / sd if sd else math.nan}


def page_rule(holds: str, effect: str, show: tuple[str, ...], what: str) -> control.Rule:
    key = holds.split()[0]
    return control.Rule(
        holds=holds,
        checks=(
            control.Check("K1", "page 0.2", f"{key} >= 3"),
            control.Check("K1 0.4", "page 0.4", f"{key} >= 3"),
            control.Check("K2", ("0 dealt", f"skeleton {SKELETON_SHARE}"), f"{key} >= 3", "at most 0.1"),
        ),
        power=control.Power(effect=effect, sd="sd" if effect == "excess" else "cross_sd", reference="page 0.2", share=0.5),
        show=show,
        prediction=f"{what}\n{PREDICTION}",
        changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
    )


def neighbour_rule() -> control.Rule:
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", "line 0.4", "z >= 3"),
            control.Check("K1 0.8", "line 0.8", "z >= 3"),
            control.Check("K2", ("0 dealt", f"skeleton {SKELETON_SHARE}", "page 0.4"), "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="line 0.4", share=1.0),
        show=SHOW_NEIGHBOURS,
        prediction=f"(d) neighbours beyond the page\n{PREDICTION}",
        changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
    )


def describe(name: str, words: list[Word]) -> None:
    n = len(words)
    with_e = sum(w.parsed.total > 0 for w in words)
    high = [w for w in words if w.parsed.high]
    print(f"\n  {name}: {n} words ({len({w.page for w in words})} pages), with e material {with_e} ({with_e / n:.2f}); with a high sign {len(high)}")
    print(f"    e by place (sum over words): at the high sign {sum(w.parsed.e_high for w in words)}, start {sum(w.parsed.e_start for w in words)}, inner {sum(w.parsed.e_inner for w in words)}, in sh {sum(w.parsed.e_sh for w in words)}")
    groups: dict[str, Counter] = {}
    for w in words:
        groups.setdefault(w.parsed.skeleton, Counter())[cap(w.parsed.total)] += 1
    multi = sorted(((k, c) for k, c in groups.items() if len(c) >= 2), key=lambda x: -sum(x[1].values()))
    print(f"    skeletons with >= 2 numbers of e: {len(multi)} of {len(groups)}, tokens {sum(sum(c.values()) for _, c in multi)}; the largest:")
    for k, c in multi[:6]:
        print(f"      {k:8} " + "  ".join(f"e{v}:{c[v]}" for v in sorted(c)))


def main() -> None:
    parse_args()
    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: z per hand of A, B, C1-C4 and D; the verdict is the registered decision."""
    runs, verdicts, banner, fits = measure_all(setting)
    keys = {"A": ("z", "A celé slovo"), "B": ("cross_z", "B korelace stránky"), "C1": ("z", "C1 u vysokého znaku"), "C2": ("z", "C2 rám slova s vysokým znakem"), "C3": ("z", "C3 slova bez vysokého znaku"), "C4": ("z", "C4 začátek slova"), "D": ("z", "D sousedé")}
    numbers = []
    for key, (value, label) in keys.items():
        for h in HANDS:
            numbers.append(result.Number(f"{key} z {h}", result.row_value(runs[key], f"hand {h}", value), "", f"z, {label}, ruka {h}"))

    def zs(key: str) -> str:
        return " / ".join(result.czech(result.row_value(runs[key], f"hand {h}", keys[key][0])) for h in HANDS)

    failed = [key for key, v in verdicts.items() if v.failed]
    word = "control failed" if "A" in failed else {"state": "holds", "material": "no"}.get(fits, "undecided")
    page_z = result.row_value(runs["A"], "page 0.2", "z")
    return result.Result(
        name="e_state_mark",
        title="Mění se počet `e` se stránkou všude ve slově?",
        question="Je počet `e` ve slově vlastnost stránky (konfigurace kola) všude ve slově, nebo jen u vysokého znaku?",
        sentence=f"I(počet `e`; stránka | kostra) z {zs('A')} (ruce 1 / 2 / 3); korelace stránky z {zs('B')}; u vysokého znaku {zs('C1')}, rám slova s vysokým znakem {zs('C2')}, bez vysokého znaku {zs('C3')}, začátek slova {zs('C4')}; sousedé nad stránku {zs('D')}.",
        numbers=tuple(numbers),
        null=f"stránky zamíchané mezi tokeny každé kostry ({NULL_DRAWS} losů); u sousedů počty `e` zamíchané v buňce kostra × stránka × první řádek",
        check=result.Check("A" not in failed, f"zasazená stránka 0,2 a 0,4 musí vyjít, rozdané hodnoty a kostra 0,4 ne; u sousedů zasazený řádek 0,4 a 0,8 (A: medián z stránky 0,2 {result.czech(page_z)})" + (f"; neprošla v {', '.join(failed)} (ta část je pod rozlišením, registrované rozhodnutí ji nepočítá)." if failed else "; prošla.") + f" Rozhodnutí: {fits}.", (result.Number("A page 0.2 z", page_z, "", "z zasazené stránky 0,2 (A)"), result.Number("failed registrations", len(failed), "", "registrací s neprošlou kontrolou")), bounds=result.control_bounds(runs['A'], 'A')),
        verdict=result.from_control(word),
        facts=("I219",),
        reads="zapsané EVA hlavní podoby slova (počet `e`: e 1, ch 2, lavice 2, sh 2; profil abecedy se neuplatní), text odstavců po rukou, slova s ? vynechaná",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[dict, dict, str, str]:
    texts = {f"hand {h}": setting.pages(hands=h) for h in HANDS}
    made = {"alphabet": setting.alphabet, "streams": "row"}
    runs = {
        "A": control.Control("e_state_mark A", page_rule("z >= 3", "excess", SHOW, "(a) every word: number of e | skeleton"), measure, SEED, None, __file__, **made),
        "B": control.Control("e_state_mark B", page_rule("cross_z >= 3", "cross_excess", SHOW_CROSS, "(b) every word: cross-word correlation of the page"), measure, SEED + 1, None, __file__, **made),
        **{part: control.Control(f"e_state_mark {part}", page_rule("z >= 3", "excess", SHOW, f"({part}) {what}"), measure, SEED + 2 + k, None, __file__, **made) for k, (part, what) in enumerate(PARTS.items())},
        "D": control.Control("e_state_mark D", neighbour_rule(), neighbours, SEED + 9, None, __file__, **made),
    }
    banner = sources.banner(*texts.values())
    print(runs["A"].header(banner))
    for key, run in runs.items():
        if key != "A":
            print("\n" + run.header())

    started = time.time()
    hands = {name: words_of(text) for name, text in texts.items()}
    print("\n" + "=" * 110 + "\nTHE WORDS (descriptive, no null)")
    for name, words in hands.items():
        describe(name, words)

    for name, words in hands.items():
        every = tokens_all(words)
        runs["A"].manuscript(name, every)
        runs["A"].manuscript(f"{name} rs", tokens_all(words, rs_merged), verdict=False)
        runs["A"].manuscript(f"{name} sh=s", tokens_all(words, sh_as_s), verdict=False)
        runs["B"].manuscript(name, every)
        for part in PARTS:
            runs[part].manuscript(name, tokens_part(words, part))
        runs["D"].manuscript(name, every)
        print(f"  manuscript {name} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    for name, words in hands.items():
        every = tokens_all(words)
        parts = {part: tokens_part(words, part) for part in PARTS}
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            controls(runs["A"], every, text)
            controls(runs["B"], every, text)
            for part, tokens in parts.items():
                controls(runs[part], tokens, text)
            controls(runs["D"], every, text, line=True)
            print(f"  controls {text} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nDECISION (the rule of the header)")
    lines = decide(verdicts)
    for line in lines:
        print("  " + line)
    fits = "state" if "'e is a state mark' fits" in lines[-1] else "material" if "'e is wheel material' fits" in lines[-1] else "neither"
    return runs, verdicts, banner, fits


def words_by_hand(verdict) -> dict[str, str]:
    return {u.unit: u.word for u in verdict.units}


def count(verdict, word: str) -> int:
    return 0 if verdict.failed else sum(u.word == word for u in verdict.units)


def decide(verdicts: dict) -> list[str]:
    out = [f"{key}: {'under resolution (checks failed: ' + ', '.join(v.failed) + ')' if v.failed else v.word}  " + "  ".join(f"{u}: {w}" for u, w in words_by_hand(v).items()) for key, v in verdicts.items()]
    frame_holds = sum(count(verdicts[p], "holds") >= 2 for p in ("C2", "C3", "C4"))
    state = count(verdicts["A"], "holds") >= 2 and frame_holds >= 2 and count(verdicts["D"], "holds") == 0 and not verdicts["D"].failed
    material = count(verdicts["C1"], "holds") >= 2 and all(count(verdicts[p], "no") >= 2 for p in ("C2", "C3", "C4"))
    setting = count(verdicts["B"], "holds") >= 2
    out.append(f"parts of the frame holding in >= 2 hands: {frame_holds} of 3")
    if state and not material:
        out.append(f"-> 'e is a state mark' fits; B: {'a setting of the page' if setting else 'not told from a page vocabulary of whole types'}")
    elif material and not state:
        out.append("-> 'e is wheel material' fits")
    else:
        out.append("-> neither prediction fits (undecided)")
    return out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    return parser.parse_args()


if __name__ == "__main__":
    main()
