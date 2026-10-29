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
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback_floor.py checkpoints/geo_readback_f66r_*.json > geo_readback_floor_run.txt
"""

from __future__ import annotations

import sys
import json
import argparse
import numpy as np
from box.score import search_result
from box.wheel import readback
from pathlib import Path

from box import control

MARGIN = 50.0
TIMM_SHARE = 0.01
TEXTS = ("plant", "plant2", "plantF5", "timm", "manuscript")
UNREADABLE = "glyph"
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
    found = gather(records)
    units = sorted({unit for unit, _ in found})
    run = control.Control("geo_readback_floor", RULE, measure, seed=readback.SEED, script=__file__)
    print(run.header(f"geo_readback-style checkpoints, registration {registrations.pop()}, {len(records)} files; units {units}; machines {len(readback.MACHINES)}, readable {int(readable().sum())}; floor margin {args.margin} bits"))
    for unit in units:
        floor = float("nan")
        if (unit, "timm") in found:
            row = run.candidate("timm", unit, (found[(unit, "timm")], None, 0.0, args.margin))
            floor = float(row.values["excess"])
            print(f"\n{unit}: floor = Timm's excess over the dealt wheels: {floor:+.1f} bits (one text, one point: weak)")
        for name in ("plant", "plant2", "plantF5", "manuscript"):
            if (unit, name) not in found:
                continue
            data = (found[(unit, name)], TRUE_MACHINES.get(name), floor, args.margin)
            row = run.manuscript(unit, data) if name == "manuscript" else run.candidate(name, unit, data)
            print(f"\n{unit} {name}: " + ", ".join(f"{k} {search_result.fmt(v) if isinstance(v, float) else v}" for k, v in row.values.items()))
            print(top_table(found[(unit, name)], TRUE_MACHINES.get(name)))
        for name in ("plant", "manuscript"):
            if (unit, name) in found:
                run.post_hoc(f"{name}, unreadable machines", unit, (found[(unit, name)], None, 0.0, 0.0), measure=measure_unreadable)
    print(run.report())


def gather(records: list[dict]) -> dict[tuple[str, str], dict]:
    """Per (unit, text): real scores and the draws of every family; the unit is the record's hand (labels) or f66r."""
    found: dict[tuple[str, str], dict] = {}
    for record in records:
        unit = f"hand {record['hand']}" if "hand" in record else "f66r"
        slot = found.setdefault((unit, record["text"]), {})
        for search, got in record["searches"].items():
            family, _, _ = search.partition(":")
            scores = readback.decode_array(got["scores"])
            if family == "real":
                slot["real"] = scores
            else:
                slot.setdefault(family, []).append(scores)
    for name, slot in found.items():
        if "real" not in slot:
            raise ValueError(f"{name}: no real search among the checkpoints")
        for family in list(slot):
            if family != "real":
                slot[family] = np.array(slot[family])
    return found


def readable() -> np.ndarray:
    return np.array([m.batch.piece != UNREADABLE for m in readback.MACHINES])


def measure(data, rng) -> dict[str, object]:
    found, truth, floor, margin = data
    mask = readable()
    real = found["real"][mask]
    machines = [m for m, keep in zip(readback.MACHINES, mask) if keep]
    out: dict[str, object] = {}
    margins = []
    for family in [f for f in readback.FAMILIES if f in found]:
        stats = readback.statistic(real, found[family][:, mask])
        out[f"G {family}"] = stats["G"]
        out[f"null G max {family}"] = stats["null G max"]
        margins.append(stats["margin"])
    wheel = real - found["wheel"][:, mask].mean(0)
    best = int(wheel.argmax())
    excess = float(min(margins))
    out |= {"G": float(wheel.max()), "excess": excess, "above floor": excess - max(floor, 0.0) - margin if not np.isnan(floor) else float("nan"), "rank": int(sum(1 for m in margins if m <= 0)) + 1, "best": machines[best].describe(), "margin share": float(excess / wheel.max()) if wheel.max() else float("nan")}
    if truth is not None:
        k = machines.index(truth)
        unit = [i for i, m in enumerate(machines) if m.batch.unit == truth.batch.unit and not equivalent_step(machines[i], truth)]
        out["true rank"] = int((wheel > wheel[k]).sum()) + 1
        out["first in unit"] = int(all(wheel[i] <= wheel[k] for i in unit))
        out["same but unit"] = int(same_but_unit(machines[best], truth))
    return out


ONE_WORD_LINES = False
WORD_CLASS = frozenset(("none", *readback.WORD_STEPS))


def equivalent_step(a: readback.Machine, b: readback.Machine) -> bool:
    """On texts of one word per line (labels) a step taken after every word cannot act: those steps are one class."""
    same_rest = (a.batch.unit, a.batch.shape, a.batch.piece, a.member.discs, a.member.setting, a.member.rule, a.member.direction) == (b.batch.unit, b.batch.shape, b.batch.piece, b.member.discs, b.member.setting, b.member.rule, b.member.direction)
    return ONE_WORD_LINES and a != b and a.batch.step in WORD_CLASS and b.batch.step in WORD_CLASS and same_rest


def measure_unreadable(data, rng) -> dict[str, object]:
    found, _, _, _ = data
    mask = ~readable()
    wheel = found["real"][mask] - found["wheel"][:, mask].mean(0)
    stats = readback.statistic(found["real"][mask], found["wheel"][:, mask])
    machines = [m for m, keep in zip(readback.MACHINES, mask) if keep]
    return {"G": stats["G"], "excess": stats["margin"], "best": machines[int(wheel.argmax())].describe()}


def same_but_unit(a: readback.Machine, b: readback.Machine) -> bool:
    steps_agree = a.batch.step == b.batch.step or (ONE_WORD_LINES and a.batch.step in WORD_CLASS and b.batch.step in WORD_CLASS)
    return steps_agree and (a.batch.shape, a.batch.piece, a.member) == (b.batch.shape, b.batch.piece, b.member)


def top_table(found: dict, truth: readback.Machine | None, n: int = 8) -> str:
    mask = readable()
    machines = [m for m, keep in zip(readback.MACHINES, mask) if keep]
    wheel = found["real"][mask] - found["wheel"][:, mask].mean(0)
    order = np.argsort(-wheel)[:n]
    lines = ["  excess over the mean of the dealt wheels, readable machines:", f"  {'bits':>8}  machine"]
    for i in order:
        lines.append(f"  {wheel[i]:8.1f}  {machines[i].describe()}" + ("  <- true" if truth is not None and machines[i] == truth else ""))
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("checkpoints", nargs="+")
    parser.add_argument("--margin", type=float, default=MARGIN, help="bits the page must clear above Timm's floor")
    parser.add_argument("--one-word-lines", action="store_true", help="labels: a step taken after every word cannot act, such machines are one class in the plant's checks")
    args = parser.parse_args()
    global ONE_WORD_LINES
    ONE_WORD_LINES = args.one_word_lines
    return args


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
