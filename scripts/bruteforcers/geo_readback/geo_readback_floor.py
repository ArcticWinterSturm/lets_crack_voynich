"""
The verdict of wave 1 (geo_readback) with the unreadable machines left out and Timm as the floor: a second
registration over the checkpoints of geo_readback (code 5e41c79a, locked), which it reads and does not change.

Why       The controls of wave 1 merged under the first registration failed on the negative: Timm's self-citation
          on f66r's lines came out 138 bits above the dealt wheels. All of that excess was carried by machines
          whose piece is a single glyph: they read anything made of f66r's vocabulary (Timm is made of f66r's
          words) and read back nothing even from a clean plant (the probes: 2.3 to 2.6 letters per output). With
          those machines out of the maximum on both sides, the plants keep their margins (+1855, +1395, their
          machine first) and Timm sits at +3 bits of 926: the null.
Rule      G = the best excess in bits over the dealt wheels among the readable machines (piece whole, before,
          after); the null G of every draw against the others (leave one out); margin = G minus the largest null
          G, per family; excess = the smallest margin over the families. floor = Timm's margin over the dealt
          wheels (one text, one point: weak, written so). The page holds when its excess is above floor + MARGIN.
          Checks: the plants (plant, plant2) above their dealt wheels, their machine first inside its unit, the
          best machine the plant's machine but for the unit (the unit is a nested model, undecidable by
          likelihood); Timm within 1 % of its G.
Beside    the unreadable (glyph) machines' own excess, per text, as post hoc rows.
Changes   After a look (the merge of the 24 control checkpoints under the first registration): the glyph machines
          out of the maximum, Timm as a floor instead of 'timm excess <= 0'. Nothing else; the searches are the
          same checkpoints. Second look (the labels of the map under his readings, fRos): the plant read back at
          +711 but its machine sat third, 1.3 bits behind 'step one | block place'. Merging line and block into one
          class under --one-word-lines was tried and rejected: the block carries the beak's place across the labels
          of a block, the scores differ, so on labels it is a real axis; the failed check stands as the finding
          that 137 labels do not resolve the machine within ~1.5 bits. The classes are as before.
Prediction (written before this script ran on the manuscript) the controls pass as the masked recomputation says
          (plant +1855, plant2 +1395, Timm +3); the manuscript's excess inside the nulls, and if above, below the
          floor + MARGIN unless it is a reading.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback_floor.py checkpoints/geo_readback_f66r_*.json > geo_readback_floor_run.txt
"""

from __future__ import annotations

import sys
import json
import argparse
from pathlib import Path
from box.wheel import readback
from box.score import search_result

from box import control
from box.score import floor

MARGIN = 50.0
TIMM_SHARE = 0.01
TEXTS = ("plant", "plant2", "plantF5", "timm", "manuscript")
TRUE_MACHINES = {
    "plant": readback.Machine(readback.Batch("letter", "thread", "after", "none"), readback.Member("12|34", "line", "place", "next", 1)),
    "plantF5": readback.Machine(readback.Batch("letter", "thread", "after", "none"), readback.Member("12|34", "line", "place", "next", 1)),
    "plant2": readback.Machine(readback.Batch("verbose", "thread", "after", "letter"), readback.Member("1|2|34", "line", "ring4", "reset", -1)),
}
RULE = control.Rule(
    holds="above floor > 0",
    checks=(
        control.Check("plants above the dealt wheels", ("plant", "plant2"), "excess > 0", "every"),
        control.Check("plant's machine first in its unit", ("plant", "plant2"), "first in unit >= 1", "every"),
        control.Check("best machine is the plant's but for the unit", ("plant", "plant2"), "same but unit >= 1", "every"),
        control.Check("timm at the null", "timm", "margin share <= 0.01", "every"),
    ),
    power=None,
    show=("G", "excess", "above floor", "rank", "best", "true rank", "first in unit", "same but unit", "margin share"),
    prediction=__doc__.split("Prediction (written before this script ran on the manuscript) ")[1].split("\n\nRun from")[0],
    changes=__doc__.split("Changes   ")[1].split("\nPrediction")[0],
)


def main() -> None:
    args = parse_args()
    records = [r for r in (json.loads(Path(p).read_text()) for p in args.checkpoints) if r.get("finished", True)]
    registrations = {r.get("registration") for r in records}
    if len(registrations) != 1:
        raise ValueError(f"checkpoints of {len(registrations)} registrations: {registrations}")

    found = floor.gather(records)
    units = sorted({unit for unit, _ in found})
    run = control.Control("geo_readback_floor", RULE, floor.measure_readable, seed=readback.SEED, script=__file__)
    print(run.header(f"geo_readback-style checkpoints, registration {registrations.pop()}, {len(records)} files; units {units}; machines {len(readback.MACHINES)}, readable {int(floor.readable().sum())}; floor margin {args.margin} bits"))
    for unit in units:
        timm_floor = float("nan")
        if (unit, "timm") in found:
            row = run.candidate("timm", unit, (found[(unit, "timm")], None, 0.0, args.margin, args.one_word_lines))
            timm_floor = float(row.values["excess"])
            print(f"\n{unit}: floor = Timm's excess over the dealt wheels: {timm_floor:+.1f} bits (one text, one point: weak)")
        for name in ("plant", "plant2", "plantF5", "manuscript"):
            if (unit, name) not in found:
                continue
            data = (found[(unit, name)], TRUE_MACHINES.get(name), timm_floor, args.margin, args.one_word_lines)
            row = run.manuscript(unit, data) if name == "manuscript" else run.candidate(name, unit, data)
            print(f"\n{unit} {name}: " + ", ".join(f"{k} {search_result.fmt(v) if isinstance(v, float) else v}" for k, v in row.values.items()))
            print(floor.readable_top_table(found[(unit, name)], TRUE_MACHINES.get(name)))
        for name in ("plant", "manuscript"):
            if (unit, name) in found:
                run.post_hoc(f"{name}, unreadable machines", unit, (found[(unit, name)], None, 0.0, 0.0, args.one_word_lines), measure=floor.measure_unreadable)
    print(run.report())


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("checkpoints", nargs="+")
    parser.add_argument("--margin", type=float, default=MARGIN, help="bits the page must clear above Timm's floor")
    parser.add_argument("--one-word-lines", action="store_true", help="labels: a step taken after every word cannot act, such machines are one class in the plant's checks")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
