"""
Step 2 on the real leaf: the variant frozen by run_design.py on the held-out blocks, with the three nulls,
and the frozen procedure walked through every column of the blocks.
"""

from __future__ import annotations

import json
import random
import engine
import pipeline
import tab_common as tc

DRAWS = 2000


def walk(variant: engine.Variant, blocks: list[engine.Block]) -> None:
    table = engine.Tables(variant.how)
    items = table.rings[variant.ring]
    for block in blocks:
        print(f"  block {block.word}")
        units = []
        for line in block.lines:
            set_to = engine.setting(variant, table, line.sign)
            where = "not found" if set_to is None else f"item {set_to[2]} '{items[set_to[2]]['text']}' (quarter {set_to[0] + 1}, cell {set_to[1]})" if isinstance(set_to, tuple) else str(set_to)
            print(f"    sign {line.sign}: {where}")
            row = []
            for at, column in enumerate(line.columns):
                found, value = None, None
                for word in column:
                    value = engine.unit(variant, table, line.sign, word, at)
                    if value is not None:
                        found = table.nearest(variant.ring, None, word, variant.floor)
                        break
                seen = "-" if found is None else f"{items[found[2]]['text']}({found[2]}; {tc.likeness(word, items[found[2]]['text']):.2f})"
                row.append(value)
                print(f"      column {at + 1}: {' '.join(column):22} -> {seen:24} unit {value}")
            units.append(row)
        for a in range(len(units)):
            for b in range(a + 1, len(units)):
                same = [at + 1 for at, (one, two) in enumerate(zip(units[a], units[b])) if one is not None and one == two]
                print(f"    lines {block.lines[a].sign} and {block.lines[b].sign}: same unit in columns {same if same else 'none'}")


def main() -> None:
    frozen = json.loads((tc.HERE / "FROZEN.json").read_text())
    variant = engine.Variant(**frozen["variant"])
    rng = random.Random(6650)
    design, groups = pipeline.split(engine.transcript_blocks(), engine.project_blocks())
    print("FROZEN PROCEDURE: " + variant.name())
    print(f"  on the design blocks: {frozen['design_hits']} hits of {frozen['design_both']} columns read in both lines ({frozen['design_columns']} columns), share {frozen['design_share']:.3f}, picked among {frozen['variants']} variants")
    print("WALK THROUGH THE DESIGN BLOCKS")
    walk(variant, design)
    print("HELD-OUT")
    result = pipeline.heldout_stage(variant, groups, DRAWS, rng)
    print("WALK THROUGH THE HELD-OUT BLOCKS OF THE TRANSCRIPT")
    walk(variant, groups["held-out transcript (sals dary ykeol saly)"])
    both = result["held-out, both together"]
    print(f"HELD-OUT, both together: hits {both['hits']} of {both['both']}; worst of the three null shares {pipeline.worst(both):.3f}")
    (tc.HERE / "HELDOUT.json").write_text(json.dumps({"variant": variant.name(), "result": result}, indent=1))


if __name__ == "__main__":
    main()
