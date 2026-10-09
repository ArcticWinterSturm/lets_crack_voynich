"""
Does "the wheel of f57v falls on the side of the labels" in the contrasts of hands 1 and 2 tell it apart from the
running text of hand 4?

Question   The finder: the contrast label | paragraph learned in hand 1 and in hand 2 puts the wheel on the side
           of the labels, and no true piece of paragraphs of that hand lies as far (0.0 % in five forms). The
           rings of the wheel are told as paragraphs of hand 4 when that class is offered. Where do pieces of
           paragraphs of hand 4 fall in the contrasts of the other hands, and how many lie as far towards
           the labels as the wheel and as the rings?
Measure    Her four readers between label and paragraph learned in hand 1 (L1 | P1) and in hand 2 (L2 | P2),
           on consecutive pieces and on pieces matched in rarity (opp.py) of P4, and for comparison of P5,
           C4, R4 and L4: the share told "label", and the share that lie as far towards the side told of the
           part as the part does.
Known      Her d_contrasts.py: the side told right on the pieces of the other hands (91 to 100 % at 65 words
answer     as written, the mean of the two sides). Here the paragraph side alone, for P4 and P5.
Null       The matched pieces.
Merged     Nothing in the units (wheel_kind.py).
Prediction None written before; added after o7_other_paragraphs.py and o10_place_p4.py came out.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o11_label_side_p4.py > <this folder>/o11_label_side_p4_run.txt
"""

from __future__ import annotations

import opp
import numpy as np
import wheel_kind as wk

SEED = 9102111
PIECES = 300
CONTRASTS = {"hand 1": {"label": ("L1",), "paragraph": ("P1",)}, "hand 2": {"label": ("L2",), "paragraph": ("P2",)}}
READ = ("P4", "P5", "C4", "R4", "L4")
PARTS = ("wheel", "rings")
SHOWN = ("all", "shape", "glyph pairs")


def main() -> None:
    rng = np.random.default_rng(SEED)
    parts = opp.parts_of_wheel()
    written = wk.book("written")
    rarity = opp.rarity_of_rows(written)
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        matchers = {name: opp.Matcher(shelf.streams[name].rows, rarity) for name in READ}
        print(f"\n\n=== form {form} ===")
        for part in PARTS:
            runs = parts[part]
            size = sum(map(len, runs))
            units = wk.in_form(runs, form)
            profile = opp.profile_of([word for run in runs for word in run], written)
            for hand, sides in CONTRASTS.items():
                wheel = shelf.units_read(part, units, sides)
                consecutive = {name: [shelf.rows_read(name, int(start), size, sides) for start in shelf.streams[name].starts(size, PIECES, rng)] for name in READ}
                matched = {name: [opp.read_rows(shelf, name, rows, sides) for rows, _ in matchers[name].pieces(profile, PIECES, rng)] for name in READ}
                print(f"\n--- the {part} ({size} written words), label | paragraph learned in {hand}, form {form} ---")
                for reader in SHOWN:
                    told = wheel.told(reader)
                    other = "paragraph" if told == "label" else "label"
                    ahead = wheel.ahead(reader, told, other)
                    cells = []
                    for name in READ:
                        labels = [opp.share([piece.told(reader) == "label" for piece in found[name]]) for found in (consecutive, matched)]
                        far = [opp.share([piece.ahead(reader, told, other) >= ahead for piece in found[name]]) for found in (consecutive, matched)]
                        cells.append(f"{name} told label {labels[0]:.0%} / {labels[1]:.0%}, as far {far[0]:.1%} / {far[1]:.1%}")
                    print(f"    reader {reader:<11}: the {part} is told {told} by {ahead:.3f} bits a unit; pieces of the class (consecutive / matched): " + "; ".join(cells))


if __name__ == "__main__":
    main()
