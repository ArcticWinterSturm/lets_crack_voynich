"""
Real scores of the frozen procedure on design and held-out blocks, with every pair of lines shown.
"""

from __future__ import annotations

import core


def show(title: str, blocks: list[dict]) -> None:
    wheel = core.Wheel()
    result = core.score_blocks(wheel, blocks)
    print(f"== {title}: pairs {result['pairs']}, columns {result['columns']}, agree {result['agree']}, expected {result['expected']:.3f}, excess {result['excess']:.3f}")
    for block in blocks:
        signs = [line["sign"] for line in block["lines"]]
        turns = core.turns_of(wheel, signs)
        print(f"  block {block['name']}: " + "; ".join(f"{line['locus']} sign {line['sign']} turn {'-' if turn is None else format(turn, '.1f')} ({len(line['columns'])} col)" for line, turn in zip(block["lines"], turns)))
    for pair in result["detail"]:
        print(f"  {pair['block']} {pair['lines']} turns {pair['turns'][0]:.1f}/{pair['turns'][1]:.1f} agree {pair['agree']} expected {pair['expected']:.3f} of {pair['width']}")
        for read in pair["read"]:
            print("      " + " ".join(f"{sign or '-':>4}" for sign in read))


def words_of(blocks: list[dict]) -> None:
    wheel = core.Wheel()
    for block in blocks:
        signs = [line["sign"] for line in block["lines"]]
        turns = core.turns_of(wheel, signs)
        for line, turn in zip(block["lines"], turns):
            if turn is None or not line["columns"]:
                continue
            print(f"  {block['name']} {line['locus']} sign {line['sign']} turn {turn:.1f}")
            for at, column in enumerate(line["columns"], 1):
                item = wheel.best_word(column)
                if item is None:
                    best = max(wheel.words, key=lambda candidate: core.likeness(column, candidate["text"]))
                    print(f"     {at} {column:<14} -          (best {best['text']} {core.likeness(column, best['text']):.2f})")
                    continue
                angle = (item["middle"] + turn) % 360
                print(f"     {at} {column:<14} {item['text']:<9} #{item['index']:<2} like {core.likeness(column, item['text']):.2f} mid {item['middle']:6.1f} -> {angle:6.1f} reads {wheel.cell_at(angle) or '-'}")


if __name__ == "__main__":
    show("design (rary, qor), transcript", core.transcript_blocks(core.DESIGN))
    show("held-out transcript (sals, dary, ykeol, saly)", core.transcript_blocks(core.HELD_TRANSCRIPT))
    show("held-out project-only (f66r.63 to f66r.81)", core.project_only_blocks())
    print("== word by word, design")
    words_of(core.transcript_blocks(core.DESIGN))
    print("== word by word, held-out project-only")
    words_of(core.project_only_blocks())
