"""
Step 1 on the real leaf: all variants on blocks rary and qor only. Writes FROZEN.json; the held-out blocks are not touched here.
"""

from __future__ import annotations

import json
import random
import engine
import pipeline
import tab_common as tc


def main() -> None:
    rng = random.Random(66)
    design, _ = pipeline.split(engine.transcript_blocks(), engine.project_blocks())
    print("DESIGN on blocks " + ", ".join(block.word for block in design) + " (transcript of RemoteFox, his columns)")
    for block in design:
        for line in block.lines:
            print(f"  {block.word:5} {line.sign:3} " + " | ".join(" ".join(column) for column in line.columns))
    variant, rows = pipeline.design_stage(design, 1000, rng, show=25)
    print("FROZEN: " + variant.name())
    by_family: dict[str, list] = {}
    for row in rows:
        by_family.setdefault(row[6].family, []).append(row)
    for family, group in sorted(by_family.items()):
        best = group[0]
        print(f"  family {family}: {len(group)} variants, {sum(row[2] > 0 for row in group)} with a hit; best distance {best[0]:.2f}, share {best[1]:.3f}, {best[2]} hits of {best[3]} ({best[6].name()})")
    shares = sorted(row[1] for row in rows if row[0] > -9)
    print(f"  shares of the {len(shares)} variants that could be judged: lowest {shares[0]:.3f}; at most 0.05: {sum(share <= 0.05 for share in shares)} (chance gives about {0.05 * len(shares):.1f}); at most 0.01: {sum(share <= 0.01 for share in shares)}")
    (tc.HERE / "FROZEN.json").write_text(json.dumps({"variant": variant._asdict(), "design_distance": rows[0][0], "design_share": rows[0][1], "design_hits": rows[0][2], "design_both": rows[0][3], "design_columns": rows[0][4], "variants": len(rows), "table": [[row[0], row[1], row[2], row[3], row[4], row[6].name()] for row in rows]}, indent=1))


if __name__ == "__main__":
    main()
