"""
How much text does the breaker need to find the wheel? (follows wheel_device_solver.py, FAKTA I41)

The first breaker did not break the wheel device from 12 000 written words: every word of the wheel had too
little evidence (a median of nine turns, half of them seen once), and a wrong wheel scored better than the
true one. The manuscript has some 35 000 words, of which language B about 23 000. Here the same breaker on
texts of growing length, to see where it starts to find the wheel, and so whether the manuscript is short by
a little or by an order of magnitude.

Measure   As in wheel_device_solver.py: the share of the placed text read as the plain unit, the order of the
          units read (information of neighbouring units over random pairing, millibits) next to that of the
          plain units and of the rests before breaking, and the entropy the breaker reaches next to the one
          the true wheel gives.
Texts     Italian (Boccaccio, the longest plain text at hand) cut into syllables, the device with step 2
          dealt, full turns and small turns; SIZES written words. The quarter of the page known.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_device_solver_scale.py > wheel_device_solver_scale_run.txt
"""

from __future__ import annotations

import corpus
import metrics
import wheel_device_trial as trial
import wheel_device_step2 as device
import wheel_device_solver as solver
from collections import Counter

SIZES = (12000, 24000, 48000, 96000, 192000)
LANGUAGE = "italian"
VARIANTS = (solver.FULL, solver.SMALL)


def main() -> None:
    text = corpus.paragraphs(metrics.LAYERS["written"], language="B")
    words = [word for paragraph in text for line in paragraph for word in line]
    ring = [rest for rest, _ in Counter(device.rest_of(word) for word in words if device.rest_of(word)).most_common()]
    elsewhere = Counter(device.rest_of(word) for paragraph in corpus.paragraphs(metrics.LAYERS["written"]) for line in paragraph for word in line if device.rest_of(word))
    ring += [rest for rest, _ in elsewhere.most_common() if rest not in set(ring)]
    table = device.start_table(text)
    wheel = {rest: cell for cell, rest in enumerate(ring)}
    plain = trial.units_of(trial.PLAIN[LANGUAGE].read_text().split(), "syllable")
    print(f"{LANGUAGE}: {len(plain)} syllables at hand")

    for variant in VARIANTS:
        for size in SIZES:
            units = plain[:size]
            if len(units) < size:
                continue

            written, _ = device.write(units, variant, ring, table)
            rank = {unit: place for place, (unit, _) in enumerate(Counter(units).most_common())}
            truth = [[rank[unit] for unit in units[start : start + trial.LINE]] for start in range(0, len(units), trial.LINE)]
            seen = solver.observed(written, solver.Case(variant.name, LANGUAGE, variant))
            print(f"\n##### {variant.name}, {size} written words, {len(rank)} different units")
            print(f"  order of the plain units {solver.order(truth):7.1f} mbit, of the rests {solver.order([[rest for rest, _ in line] for line in seen]):7.1f}", flush=True)
            solver.report("the breaker", seen, truth, wheel)


if __name__ == "__main__":
    main()
