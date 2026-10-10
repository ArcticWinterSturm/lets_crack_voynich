"""
Planted control, second question: when the planted procedure itself is run on the held-out blocks of its own leaf
(no search on the design blocks), is it seen? Separates a weak measure from a weak choice on two blocks.
"""

from __future__ import annotations

import random
import engine
import planted
import pipeline


def main() -> None:
    seen = total = 0
    for variant in planted.PLANTS:
        line = []
        for seed in range(3):
            rng = random.Random(1000 + seed)
            transcript = planted.plant(variant, engine.transcript_blocks(), rng, 0.15)
            project = planted.plant(variant, engine.project_blocks(), rng, 0.15)
            _, groups = pipeline.split(transcript, project)
            result = pipeline.heldout_stage(variant, {"both": groups["held-out, both together"]}, 500, rng, quiet=True)["both"]
            worst = pipeline.worst(result)
            total += 1
            seen += worst <= 0.01
            line.append(f"{result['hits']} of {result['both']} ({result['columns']} columns), worst share {worst:.3f}")
        print(f"  {variant.name()}: " + "; ".join(line))
    print(f"the planted procedure itself is seen on its held-out blocks in {seen} of {total} leaves")


if __name__ == "__main__":
    main()
