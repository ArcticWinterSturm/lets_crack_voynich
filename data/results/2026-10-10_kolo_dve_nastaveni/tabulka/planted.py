"""
Planted control: a leaf written by a procedure of this family on the real wheel, with the signs and line lengths
of the real leaf, decorated words and a share of wrong words. The same pipeline as for the real leaf must find it.
"""

from __future__ import annotations

import sys
import random
import engine
import pipeline
import tab_common as tc

ERRORS = float(sys.argv[1]) if len(sys.argv) > 1 else 0.15
SEEDS = int(sys.argv[2]) if len(sys.argv) > 2 else 3
LEAF_WORDS = [word for block in tc.PACK["leaf_project"] for line in block["lines"] for word in line["words"]]

PLANTS = [
    engine.Variant("A", "ring3", "N", "any", 1, 0, 0.6, "word"),
    engine.Variant("A", "ring1", "B", "own", 2, 0, 0.6, "word"),
    engine.Variant("C", "ring3", "B", "any", 0, 1, 0.6, "word"),
    engine.Variant("Q", "ring1", "N", "r4", 0, 0, 0.6, "word"),
    engine.Variant("B", "ring1", "N", "rowprop", 0, 1, 0.6, "word"),
    engine.Variant("S", "ring3", "N", "own", 0, 1, 0.6, "word"),
    engine.Variant("I", "ring1", "N", "r4", 0, 1, 0.6, "word"),
]


def decorate(text: str, rng: random.Random) -> str:
    word = text
    if rng.random() < 0.35 and not word.startswith(engine.STARTS):
        word = rng.choice(engine.STARTS) + word
    if rng.random() < 0.25 and "e" in word:
        at = word.index("e")
        word = word[:at] + "e" + word[at:]
    if rng.random() < 0.2 and not word.endswith("y"):
        word += "y"
    return word


def item_for(variant: engine.Variant, tables: engine.Tables, sign: str, at: int, value: int, rng: random.Random) -> str | None:
    """
    The item the device shows for this unit at this word of a line with this sign; None when there is none.
    """
    set_to = engine.setting(variant, tables, sign)
    if set_to is None:
        return None

    size = tc.CELLS[variant.ring]
    quarters = tables.quarters[variant.ring]
    items = tables.rings[variant.ring]

    def at_cell(quarter: int, cell: int) -> str | None:
        cells = quarters[quarter % 4]
        return cells[cell]["text"] if cell < len(cells) and cells[cell] is not None else None

    def any_of(quarter: int) -> str:
        return rng.choice([item["text"] for item in quarters[quarter % 4] if item is not None])

    if variant.family == "A":
        return at_cell(set_to + variant.turn, value)
    if variant.family == "C":
        return at_cell(set_to + variant.turn + variant.step * at, value)
    if variant.family == "Q":
        return any_of(value + set_to)
    if variant.family == "B":
        cell = (value + variant.step * set_to) % size
        options = [text for quarter in range(4) if (text := at_cell(quarter, cell)) is not None]
        return rng.choice(options) if options else None
    if variant.family == "S":
        pointer = (set_to[0] * size + set_to[1] + variant.step * at) // size
        return any_of(value + pointer)
    if variant.family == "I":
        return items[(value + variant.step * set_to[2]) % len(items)]["text"]
    raise ValueError(variant.family)


def alphabet(variant: engine.Variant) -> int:
    if variant.family in ("Q", "S"):
        return 4
    if variant.family == "I":
        return len(tc.ring(variant.ring))
    return tc.CELLS[variant.ring]


def plant(variant: engine.Variant, blocks: list[engine.Block], rng: random.Random, errors: float) -> list[engine.Block]:
    tables = engine.Tables(variant.how)
    out = []
    for block in blocks:
        longest = max(len(line.columns) for line in block.lines)
        message = [rng.randrange(alphabet(variant)) for _ in range(longest)]
        lines = []
        for line in block.lines:
            written = []
            for at in range(len(line.columns)):
                text = item_for(variant, tables, line.sign, at, message[at], rng)
                if text is None or rng.random() < errors:
                    written.append((rng.choice(LEAF_WORDS),))
                else:
                    written.append((decorate(text, rng),))
            lines.append(engine.Line(line.sign, tuple(written)))
        out.append(engine.Block(block.word, tuple(lines)))
    return out


def main() -> None:
    print(f"PLANTED CONTROL: {ERRORS:.0%} of words replaced by a random word of the leaf, words decorated (start added 35%, e doubled 25%, y added 20%), {SEEDS} leaves per procedure")
    found = total = 0
    for variant in PLANTS:
        for seed in range(SEEDS):
            rng = random.Random(1000 + seed)
            transcript = plant(variant, engine.transcript_blocks(), rng, ERRORS)
            project = plant(variant, engine.project_blocks(), rng, ERRORS)
            design, groups = pipeline.split(transcript, project)
            frozen, rows = pipeline.design_stage(design, 200, rng, quiet=True)
            result = pipeline.heldout_stage(frozen, groups, 500, rng, quiet=True)
            both = result["held-out, both together"]
            share = pipeline.worst(both)
            same = frozen.family == variant.family and frozen.ring == variant.ring
            hit = share <= 0.01
            total += 1
            found += hit
            print(f"  planted {variant.name()} leaf {seed}")
            print(f"      design: frozen {frozen.name()} (distance {rows[0][0]:.1f}, share {rows[0][1]:.3f}, hits {rows[0][2]} of {rows[0][3]}); {'same family and ring' if same else 'ANOTHER family or ring'}")
            print(f"      held-out both: hits {both['hits']} of {both['both']} ({both['columns']} columns); shares (a) {both['share_columns_dealt']:.3f} (b) {both['share_signs_dealt']:.3f} (c) {both['share_ring_dealt']:.3f}; worst {share:.3f} -> {'FOUND' if hit else 'not found'}")
            for label in ("held-out transcript (sals dary ykeol saly)", "held-out project (blocks after the transcript)"):
                row = result[label]
                print(f"      {label}: hits {row['hits']} of {row['both']} ({row['columns']} columns); worst share {pipeline.worst(row):.3f}")
    print(f"FOUND {found} of {total} planted leaves (held-out, worst of the three null shares at most 0.01)")


if __name__ == "__main__":
    main()
