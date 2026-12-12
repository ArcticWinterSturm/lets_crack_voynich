"""
Is the number of i in the a family (ain / aiin / aiiin) a property of the page?

Asked by RemoteFox (26 Oct): "u iin pozor, máme lehké podezření, že tohle je něco divného; ain se hrozně často píše
dohromady, počet i může značit něco, skoky nebo něco takového; vezme se to z aiin, ze kterého utrhneš půlku." The
second part of e_state_mark (the same machine: measure, null, plants, neighbours; nothing of it changed).

Canon    the a family (ain, aiin, aiiin) is ONE unit of the wheel's alphabet. This test breaks it up on purpose: it
         reads the number of i inside the unit as the variable, the rest of the word as the key.
Words    box.sources.pages(hands=h) for hands 1, 2, 3: his reading where he read the page (f49v in hand 1), ZL
         elsewhere; paragraph text; the main written form of every word; words with ? left out. A word counts when
         its written EVA has a + i (one or more) + n; no word has two.
Key      the word with the run of i blanked: daiin, dain, daiiin -> da·n; qokaiin -> qoka·n. Value: the number of i
         (1, 2, 3, 4).
Measure  e_state_mark.measure: plug-in I(number of i; page | word without the number of i) in bits, only keys with >= 2
         values and >= 2 pages in the hand. (a) the verdict A. (b) the cross-word correlation of the page on the same
         tokens (I202 / I218): the verdict B. (d) e_state_mark.neighbours: Pearson r of the shifts from the key's
         mean between a word of the family and the NEXT word of the family in the same line (the words of the family
         next to each other are too few: 94 / 140 / 255 inner pairs), words first or last in the line left out; the
         verdict D.
Null     (a), (b) pages permuted among the tokens of every key in the hand; (d) the values permuted inside every cell
         key x page x first line of a paragraph. NULL_DRAWS draws (e_state_mark).
Control  box.control, free flow, e_state_mark.controls on the manuscript itself: values dealt inside every key, then
         "page 0.2" / "page 0.4" (every page prefers a number of i, taken where the key has it and it is not its
         dominant one), "skeleton 0.4" (every word without the number of i prefers one: bound to the word, no page)
         and "0 dealt" as negatives; (d) "line 0.8" positive ("line 0.4" printed, not a check: under resolution in
         a calibration before the run), "page 0.4", "skeleton 0.4", "0 dealt"
         negative; 4 % scribal slips. REPLICATES per hand.
What is merged   nothing beyond the key: the rest of the word as written (e material, benches, sh as they stand); i runs
         of 4 (one in hand 2) kept as 4.

--k1-04 (the rerun after the look, asked by the controller): A's K1 on "page 0.4" only; the row "page 0.2" stays in
         the table and stays the reference of the power (the limit of strength); B and D as registered.

Changes  30 Oct 2026 (battery, phase 3a): every row, its null and the plants of e_state.controls from their own stream
         (box.control streams="row"; before, one stream per registration through the hands and replicates in order).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/i_state_mark.py > i_state_mark_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/i_state_mark.py --k1-04 > i_state_mark_k1_run.txt
"""

from __future__ import annotations

import sys
import time
import argparse
from box.language import e_state
from analysis.stranka import e_state_mark as esm

from box import result
from box import control
from box import sources
from collections import Counter
from dataclasses import replace
from box.language.i_tokens import tokens_of

COST = "light"
ALPHABET_AWARE = False
SEED = 2628
STREAMS_CHANGES = "30 Oct 2026 (battery): every row, its null and the plants of e_state.controls from their own stream (streams=row); before, one stream per registration through the hands and replicates in order."
K1_04_CHANGES = "K1 moved to the plant 0.4 after the look (the plant of the row calibrated on the dealt text, K1 at 0.2 may be the limit of the plant, not of the measure)."

HANDS = esm.HANDS
PREDICTION = """\
RemoteFox (26 Oct): by the page ("nastavení / skok"): A holds, B holds (a setting of the page), D does not hold.
Fable: "nevím, pro i nikdo neměřil" (no prediction).
Mine (the agent's, before the run; only the counts of ain / aiin / aiiin per hand seen: 229 / 1235 / 24, 594 / 915 /
  45, 774 / 1384 / 41): A holds in hands 2 and 3, hand 1 under 3 (hardly any ain against aiin); B under 3 in at
  least two hands (whole words like dain / daiin preferred by pages, not a setting); D under 3 everywhere.
Rules (fixed before the run, the rules of e_state_mark A, B, D with this prediction): A holds z >= 3, K1 "page 0.2"
  and "page 0.4" median z >= 3, K2 "0 dealt" and "skeleton 0.4" z >= 3 in at most 0.1, power 0.5 x the median excess
  of "page 0.2"; B the same on cross_z; D holds z >= 3, K1 "line 0.8" median z >= 3, K2 "0 dealt", "skeleton 0.4",
  "page 0.4" z >= 3 in at most 0.1, power 0.5 x the median excess of "line 0.8". A failed check: under resolution,
  no word.
Calibration before the run (dealt hands, plants only, no manuscript number): line 0.4 / 0.8 z 2.2 / 6.5, 3.5 / 5.9,
  2.6 / 11.1 in hands 1 / 2 / 3 (292 / 457 / 874 pairs), page 0.4 -1.1 / -0.2 / 1.5; so D's K1 is on line 0.8 only
  (e_state_mark had line 0.4 and 0.8) and its power on half of that plant.
Decision (fixed before the run): "by the page" fits when A holds in >= 2 hands and D holds in no hand (B holds in >= 2
  hands: a setting of the page; else not told from a page vocabulary of whole words). "Not by the page" when A is
  "no" in >= 2 hands. Otherwise undecided."""


def rules(k1_04: bool = False) -> dict[str, control.Rule]:
    a = replace(esm.page_rule("z >= 3", "excess", e_state.SHOW, ""), prediction=f"(a) number of i | word without it\n{PREDICTION}")
    if k1_04:
        a = replace(a, checks=tuple(c for c in a.checks if c.name != "K1"), changes=f"{K1_04_CHANGES}\n{STREAMS_CHANGES}")
    else:
        a = replace(a, changes=STREAMS_CHANGES)
    return {
        "A": a,
        "B": replace(esm.page_rule("cross_z >= 3", "cross_excess", esm.SHOW_CROSS, ""), prediction=f"(b) cross-word correlation of the page\n{PREDICTION}", changes=STREAMS_CHANGES),
        "D": replace(
            esm.neighbour_rule(),
            checks=tuple(c for c in esm.neighbour_rule().checks if c.name != "K1"),
            power=control.Power(effect="excess", sd="sd", reference="line 0.8", share=0.5),
            prediction=f"(d) the next word of the family in the line, beyond the page\n{PREDICTION}",
            changes=STREAMS_CHANGES,
        ),
    }


def describe(name: str, tokens: list[e_state.Token]) -> None:
    values = Counter(t.value for t in tokens)
    print(f"\n  {name}: {len(tokens)} words of the family on {len({t.page for t in tokens})} pages; i: " + "  ".join(f"{v}:{values[v]}" for v in sorted(values)))
    groups: dict[object, Counter] = {}
    for t in tokens:
        groups.setdefault(t.key, Counter())[t.value] += 1
    multi = sorted(((k, c) for k, c in groups.items() if len(c) >= 2), key=lambda x: -sum(x[1].values()))
    print(f"    keys with >= 2 numbers of i: {len(multi)} of {len(groups)}, tokens {sum(sum(c.values()) for _, c in multi)}; the largest:")
    for k, c in multi[:6]:
        print(f"      {k:10} " + "  ".join(f"i{v}:{c[v]}" for v in sorted(c)))


def main() -> None:
    args = parse_args()
    measure_all(sources.using(), args.k1_04)


def run(setting: sources.Sources) -> result.Result:
    """The battery: the rerun after the look (--k1-04, the run of I220); A, B, D per hand as numbers."""
    runs, verdicts, banner = measure_all(setting, k1_04=True)
    numbers = []
    for key, value, label in (("A", "z", "z počtu `i` podle stránky (A)"), ("B", "cross_z", "z korelace stránky přes slova (B)"), ("D", "z", "z souseda v řádku (D)")):
        for row in runs[key].rows:
            if row.kind == "manuscript":
                numbers.append(result.Number(f"{key} {value} {row.name}", float(row.values[value]), "", f"{label}, {row.name.replace('hand', 'ruka')}"))
    by_page = esm.count(verdicts["A"], "holds") >= 2 and esm.count(verdicts["D"], "holds") == 0 and not verdicts["D"].failed
    failed = [key for key, verdict in verdicts.items() if verdict.failed]
    said = {key: " / ".join(result.czech(n.value) for n in numbers if n.name.startswith(f"{key} ")) for key in runs}
    verdict = result.CHECK_FAILED if failed else result.HOLDS if by_page else result.NO if esm.count(verdicts["A"], "no") >= 2 else result.UNDECIDED
    return result.Result(
        name="i_state_mark",
        title="Počet `i` v rodině `a` jako vlastnost stránky",
        question="Je počet `i` v `ain` / `aiin` / `aiiin` vlastností stránky (konfigurace kola), nebo slova?",
        sentence=f"Počet `i` v rodině `a` při stejném zbytku slova závisí na stránce se z {said['A']} (ruce 1 / 2 / 3), stránka koreluje přes slova se z {said['B']} a soused z rodiny v řádku se z {said['D']}: {'jde se stránkou (konfigurace kola)' if by_page else 'se stránkou to nerozhodne'}.",
        numbers=tuple(numbers),
        null="stránky permutované mezi tokeny téhož klíče v ruce; u souseda hodnoty permutované v buňce klíč × stránka × první řádek odstavce",
        check=result.Check(not failed, "zasazená stránka 0,4 (A, B) a řádek 0,8 (D) musí vyjít, rozdané hodnoty a vazba na slovo ne" + (f"; neprošla v {', '.join(failed)}." if failed else "; prošla."), bounds=tuple(found for key, registered in runs.items() if key in verdicts for found in result.control_bounds(registered, key))),
        verdict=verdict,
        facts=("I220",),
        reads="zapsané EVA hlavní podoby slova (běh `i` uvnitř jednotky rodiny `a`; profil abecedy se neuplatní), text odstavců po rukou, slova s ? vynechaná",
        banner=banner,
    )


def measure_all(setting: sources.Sources, k1_04: bool) -> tuple[dict[str, control.Control], dict[str, control.Verdict], str]:
    texts = {f"hand {h}": setting.pages(hands=h) for h in HANDS}
    measures = {"A": e_state.measure, "B": e_state.measure, "D": esm.neighbours}
    tag = " (K1 0.4)" if k1_04 else ""
    runs = {key: control.Control(f"i_state_mark {key}{tag if key == 'A' else ''}", rule, measures[key], SEED + k, None, __file__, alphabet=setting.alphabet, streams="row") for k, (key, rule) in enumerate(rules(k1_04).items())}
    banner = sources.banner(*texts.values())
    print(runs["A"].header(banner))
    for key in ("B", "D"):
        print("\n" + runs[key].header())

    started = time.time()
    hands = {name: tokens_of(text) for name, text in texts.items()}
    print("\n" + "=" * 110 + "\nTHE WORDS OF THE a FAMILY (descriptive, no null)")
    for name, tokens in hands.items():
        describe(name, tokens)
        print(f"    pairs for (d): {len(esm.neighbour_pairs(tokens))}")

    for name, tokens in hands.items():
        for run in runs.values():
            run.manuscript(name, tokens)
    for name, tokens in hands.items():
        for k in range(esm.REPLICATES):
            text = f"{name} #{k}"
            e_state.controls(runs["A"], tokens, text)
            e_state.controls(runs["B"], tokens, text)
            e_state.controls(runs["D"], tokens, text, line=True)
            print(f"  controls {text} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nDECISION (the rule of the header)")
    for line in decide(verdicts):
        print("  " + line)
    return runs, verdicts, banner


def decide(verdicts: dict) -> list[str]:
    out = [f"{key}: {'under resolution (checks failed: ' + ', '.join(v.failed) + ')' if v.failed else v.word}  " + "  ".join(f"{u}: {w}" for u, w in esm.words_by_hand(v).items()) for key, v in verdicts.items()]
    page = esm.count(verdicts["A"], "holds") >= 2 and esm.count(verdicts["D"], "holds") == 0 and not verdicts["D"].failed
    setting = esm.count(verdicts["B"], "holds") >= 2
    if page:
        out.append(f"-> 'by the page' fits; B: {'a setting of the page' if setting else 'not told from a page vocabulary of whole words'}")
    elif esm.count(verdicts["A"], "no") >= 2:
        out.append("-> 'not by the page' fits")
    else:
        out.append("-> undecided")
    return out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--k1-04", action="store_true", help="the rerun after the look: A's K1 on page 0.4 only (i_state_mark_k1_run.txt)")
    return parser.parse_args()


if __name__ == "__main__":
    main()
