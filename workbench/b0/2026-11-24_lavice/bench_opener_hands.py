"""
C ii by hands: is the split of language A (the bench takes in no e, it stands as a bare gallows) against B (e +
gallows + e) a matter of the language or of hand 1?

Asked by the controller for the agent of the wheel (24 Nov 2026), after bench_choice opener (book eXe, A X, B eXe) and
both (inside frames written both ways hand 1 z +10.8, hand 3 -7.4).

Units    the words of every hand 1 to 5 (box.sources default: his reading where he read the page, ZL elsewhere), and
         the languages inside a hand where the hand writes both with >= 100 benches in each (only hand 3 comes near).
Measure  bench_choice.form_scores, unchanged: for every form e^m X e^n (m, n 0 to 2) the mean log likelihood of the
         benches' (left, right) neighbours under the written-out forms of the same unit; best form, ligature margin
         (best n >= 1 minus best n = 0), left e margin (best m >= 1 minus best m = 0).
Control  bench_choice.plant_form inside every unit: the unit's words without a bench, as many sites of a form as the
         unit has benches (at most 40 % of the form's sites) rewritten as the bench, 10 texts per form, forms X, Xe,
         Xee, eX, eXe. A check per unit and form with >= 40 planted benches (chosen in >= 9 of 10; the sides in 10 of
         10); fewer than 40 are printed, not checked. Power: a unit with fewer than 100 benches is said to have none
         (the controller's bar).

Run from data/: OMP_NUM_THREADS=1 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_lavice/bench_opener_hands.py
"""

from __future__ import annotations

import sys
import random
import collections
from pathlib import Path

from box import control
from box import sources

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bench_choice

SEED = 24_11_17
PLANT_TEXTS = 10
CHECKED_FORMS = ("X", "Xe", "Xee", "eX", "eXe")
CHECK_AT = 40
POWER_AT = 100
PREDICTION = """Written before: the book gave eXe, A X (margin -0.31), B eXe (+0.23); both gave hand 1 +10.8 and hand 3 -7.4.
The agent expects the split to follow hand 1, not the language: hand 1 (all A) X, hands 2 and 3 (B) eXe, hand 3's
few A pages too small to say (under 100 benches). Plants: every checked form chosen 9 of 10 where >= 40 planted."""


def main() -> None:
    text, words = bench_choice.manuscript_words()
    units = units_of(words)
    plans = {}
    for name, members in units.items():
        units_lists = [w["units"] for w in members]
        base = [u for u in units_lists if not any(x in bench_choice.BENCHES or x in bench_choice.OPEN for x in u)]
        n_bench = sum(x in bench_choice.BENCHES for u in units_lists for x in u)
        planted = {f.name: min(n_bench, int(0.4 * len(bench_choice.form_sites(base, f)))) for f in bench_choice.FORMS if f.name in CHECKED_FORMS}
        plans[name] = (units_lists, base, n_bench, planted)

    checks = []
    for name, (_, _, _, planted) in plans.items():
        for form, n in planted.items():
            if n >= CHECK_AT:
                checks.append(control.Check(f"{name} {form} chosen", f"{name} plant {form}", "chosen right >= 1", "at least 0.9"))
                checks.append(control.Check(f"{name} {form} side", f"{name} plant {form}", "side right >= 1", "every"))
    rule = control.Rule(
        holds="ligature margin >= 0.05",
        checks=tuple(checks),
        power=None,
        show=("benches", "best m", "best n", "ligature margin", "left e margin", "chosen right", "side right"),
        prediction=PREDICTION,
    )
    run = control.Control("bench_opener_hands", rule, bench_choice.measure_opener, SEED, script=__file__, streams="row")
    print(run.header(sources.banner(text)))
    print()
    print("units: words, benches, planted per form (checked at >= 40; power at >= 100 benches)")
    for name, (units_lists, _, n_bench, planted) in plans.items():
        power = "power" if n_bench >= POWER_AT else "NO POWER"
        print(f"  {name:12} words {len(units_lists):6d}  benches {n_bench:5d} ({power})  planted " + "  ".join(f"{f} {n}" for f, n in planted.items()))
    print()

    for name, (units_lists, base, n_bench, planted) in plans.items():
        for form in bench_choice.FORMS:
            if form.name not in planted or planted[form.name] == 0:
                continue
            for r in range(PLANT_TEXTS):
                rng: random.Random = run.stream("plant", name, form.name, r)
                text_words = bench_choice.plant_form(base, form, n_bench, rng)
                if planted[form.name] >= CHECK_AT:
                    run.candidate(f"{name} plant {form.name}", f"r{r}", (text_words, form.name))
                else:
                    run.post_hoc(f"{name} plant {form.name} (under {CHECK_AT})", f"r{r}", (text_words, form.name))
        run.manuscript(name, (units_lists, ""), verdict=n_bench >= POWER_AT)
        print(f"  measured {name}", file=sys.stderr, flush=True)
    print(run.report())
    print()
    print("log likelihood per bench of each form (bits), manuscript units")
    for name, (units_lists, _, n_bench, _) in plans.items():
        scores, n = bench_choice.form_scores(units_lists, "")
        best = max(bench_choice.FORMS, key=lambda f: scores[f.name])
        print(f"  {name:12} benches {n:5d}  best {best.name:5}  " + "  ".join(f"{f.name} {scores[f.name]:+.2f}" for f in bench_choice.FORMS))
        print(f"  {'':12} by side: left m=0 {scores['X left']:+.2f} m=1 {scores['eX left']:+.2f} m=2 {scores['eeX left']:+.2f};  right n=0 {scores['X right']:+.2f} n=1 {scores['Xe right']:+.2f} n=2 {scores['Xee right']:+.2f}")


def units_of(words: list[dict]) -> dict[str, list[dict]]:
    """Hands 1 to 5, then the languages inside a hand that writes both (each listed; power decides what is judged)."""
    by_hand: dict[str, list[dict]] = collections.defaultdict(list)
    for w in words:
        by_hand[w["hand"]].append(w)
    units = {f"hand {h}": by_hand[h] for h in ("1", "2", "3", "4", "5")}
    for h in ("1", "2", "3", "4", "5"):
        langs = collections.Counter(w["lang"] for w in by_hand[h] if w["lang"] in ("A", "B"))
        if len(langs) == 2:
            for lang in ("A", "B"):
                units[f"hand {h} {lang}"] = [w for w in by_hand[h] if w["lang"] == lang]
    return units


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
