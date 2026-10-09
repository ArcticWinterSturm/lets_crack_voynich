"""
Is the wheel of f57v shut out also from the paragraphs the finder did not learn: those of hand 4 and of hand 5?

Question   Her claim "the words of the wheel do not behave as paragraph text" is measured against hands 1, 2 and
           3. The paragraphs of hand 4 stand on the pages with circles, and hand 5 wrote f66r, the leaf across
           the sheet from the wheel, which RemoteFox reads as the instructions to it. Neither is among her
           seven learned classes (P4 is in her contrasts, P5 only as a class kept out).
Measure    Her four readers among nine classes: her seven and P4, P5. For the class told of the part of the
           wheel and every other class: the share of the pieces of that class that lie as far towards the
           told class as the part, among consecutive pieces and among pieces matched in rarity (opp.py).
           Parts: the whole wheel and the three rings together; five forms.
Known      The kind told right for the pieces of every class, P4 and P5 among them (consecutive / matched): a
answer     class whose kind is not told cannot be shut out by this reader.
Null       As in o1_rarity.py: the matched pieces hold the rarity of the part.
Merged     Nothing in the units (wheel_kind.py).
Prediction None written before; this check was added after o1_rarity.py came out (the paragraphs of hands 1,
           2 and 3 stayed shut out, so the open door is the paragraphs she did not learn).

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o7_other_paragraphs.py > <this folder>/o7_other_paragraphs_run.txt
"""

from __future__ import annotations

import opp
import o1_rarity
import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102107
NINE = wk.TRAINED + ("P4", "P5")
PARTS = ("wheel", "rings")


def main() -> None:
    rng = np.random.default_rng(SEED)
    parts = opp.parts_of_wheel()
    written = wk.book("written")
    rarity = opp.rarity_of_rows(written)
    for name in ("P4", "P5"):
        seen = Counter(row.page for row in written.rows if wk.class_of(row) == name)
        print(f"{name}: {sum(seen.values())} rows on {len(seen)} pages: " + " ".join(f"{page} {count}" for page, count in seen.items()))

    sides = {name: (name,) for name in NINE}
    summary = []
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        matchers = {name: opp.Matcher(shelf.streams[name].rows, rarity) for name in NINE}
        print(f"\n\n=== form {form} ===")
        for part in PARTS:
            runs = parts[part]
            size = sum(map(len, runs))
            units = wk.in_form(runs, form)
            profile = opp.profile_of([word for run in runs for word in run], written)
            print(f"\n--- the {part}: {size} written words, {len(units)} units, form {form} ---")
            summary += [f"{form:<9}{part:<7} {line}" for line in o1_rarity.told(shelf, matchers, "nine classes", sides, {name: name for name in NINE}, wk.kind_of, part, size, profile, units, rng)]

    print("\n\n=== summary: the class told of the part among nine classes; for every other class how far the part is ahead (bits a unit) and the share of its pieces this far or farther: consecutive -> matched ===")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
