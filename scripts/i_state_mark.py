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

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/i_state_mark.py > i_state_mark_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/i_state_mark.py --k1-04 > i_state_mark_k1_run.txt
"""

from __future__ import annotations

import re
import sys
import time
import argparse
import lamac
import e_state_mark as esm

from box import control
from box import sources
from collections import Counter
from pathlib import Path
from dataclasses import replace

SEED = 2628
STATUS_DIR = Path("lamac_status")
K1_04_CHANGES = """\
A registration after a look. The numbers of hand 3 were seen before the registration of the first run (the prediction
already stood). The plant of the row is calibrated on the dealt text, so K1 at 0.2 need not be the limit of the
measure but of the plant. K1 moved to 0.4 after the look (first run: K1 "page 0.2" median z 2.3, FAIL; "page 0.4"
7.97, pass). The row "page 0.2" stays in the table and stays the reference of the power, as the limit of strength."""

HANDS = esm.HANDS
FAMILY = re.compile(r"ai+n")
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


def tokens_of(text) -> list[esm.Token]:
    out = []
    for page in text:
        for p, paragraph in enumerate(page.paragraphs):
            for k, line in enumerate(paragraph):
                rank = 0
                for n, w in enumerate(line):
                    if "?" in w.written:
                        continue
                    m = FAMILY.search(w.written)
                    if m is None:
                        continue
                    key = f"{w.written[: m.start() + 1]}·{w.written[m.end() - 1 :]}"
                    out.append(esm.Token(page.name, key, m.end() - m.start() - 2, k == 0, (page.name, p, k), rank, 0 < n < len(line) - 1))
                    rank += 1
    return out


def rules(k1_04: bool = False) -> dict[str, control.Rule]:
    a = replace(esm.page_rule("z >= 3", "excess", esm.SHOW, ""), prediction=f"(a) number of i | word without it\n{PREDICTION}")
    if k1_04:
        a = replace(a, checks=tuple(c for c in a.checks if c.name != "K1"), changes=K1_04_CHANGES)
    return {
        "A": a,
        "B": replace(esm.page_rule("cross_z >= 3", "cross_excess", esm.SHOW_CROSS, ""), prediction=f"(b) cross-word correlation of the page\n{PREDICTION}"),
        "D": replace(
            esm.neighbour_rule(),
            checks=tuple(c for c in esm.neighbour_rule().checks if c.name != "K1"),
            power=control.Power(effect="excess", sd="sd", reference="line 0.8", share=0.5),
            prediction=f"(d) the next word of the family in the line, beyond the page\n{PREDICTION}",
        ),
    }


def describe(name: str, tokens: list[esm.Token]) -> None:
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
    texts = {f"hand {h}": sources.pages(hands=h) for h in HANDS}
    measures = {"A": esm.measure, "B": esm.measure, "D": esm.neighbours}
    tag = " (K1 0.4)" if args.k1_04 else ""
    job = "i_state_mark_k1" if args.k1_04 else "i_state_mark"
    runs = {key: control.Control(f"i_state_mark {key}{tag if key == 'A' else ''}", rule, measures[key], SEED + k, None, __file__) for k, (key, rule) in enumerate(rules(args.k1_04).items())}
    print(runs["A"].header(sources.banner(*texts.values())))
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
    steps = len(hands) * esm.REPLICATES
    for h, (name, tokens) in enumerate(hands.items()):
        for k in range(esm.REPLICATES):
            text = f"{name} #{k}"
            esm.controls(runs["A"], tokens, text)
            esm.controls(runs["B"], tokens, text)
            esm.controls(runs["D"], tokens, text, line=True)
            print(f"  controls {text} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
            status(job, h * esm.REPLICATES + k + 1, steps, f"controls {text}", started)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nDECISION (the rule of the header)")
    for line in decide(verdicts):
        print("  " + line)


def status(job: str, step: int, steps: int, what: str, started: float) -> None:
    elapsed = time.time() - started
    left = (steps - step) * elapsed / step / 60
    head = f"{job} @{lamac.machine_name()}  controls {step}/{steps} {what}  {100 * step / steps:.0f}%  … left {left:.0f} min  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    lamac.put_status(job, head + "\n", STATUS_DIR, force=step == steps)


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
