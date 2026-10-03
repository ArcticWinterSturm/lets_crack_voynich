from __future__ import annotations

import re
from pathlib import Path
from variants import merge
from collections import Counter
from q_marker import read_lines
from forward import fingerprint
from variants import FREE_VARIANTS

UNITS = re.compile(r"c[ktpf]h|ch|i+|.")


def main() -> None:
    variants = dict(FREE_VARIANTS, sh="ch")
    lines = [
        [merge(w, variants) for w in line.words if "?" not in w]
        for line in read_lines(Path("ZL3b-n.txt"))
        if line.locus_type == "P" and line.language == "B"
    ]
    report_glued_q(lines)
    report_rule_or_collocation(lines)
    report_joined_fingerprint(lines)


def report_glued_q(lines: list[list[str]]) -> None:
    before_q = Counter()
    glyphs = Counter()
    for line in lines:
        for word in line:
            units = UNITS.findall(word)
            glyphs.update(units)
            before_q.update(units[i - 1] for i, u in enumerate(units) if u == "q" and i > 0)

    total = sum(before_q.values())
    print(f"== a) q inside a word ({total} cases): what stands right before it")
    print("  " + ", ".join(f"{g} {c}" for g, c in before_q.most_common(6)))
    print(f"  share 'y': {before_q['y'] / total:.0%}   (y is {glyphs['y'] / sum(glyphs.values()):.0%} of all glyphs)")


def report_rule_or_collocation(lines: list[list[str]]) -> None:
    counts = Counter(w for line in lines for w in line)
    pairs = [(a, b) for line in lines for a, b in zip(line, line[1:])]

    def rate(selected):
        after_y = [b for a, b in selected if a.endswith("y")]
        after_other = [b for a, b in selected if not a.endswith("y")]
        share = lambda words: sum(1 for w in words if w.startswith("qo")) / max(1, len(words))
        return share(after_y), share(after_other), len(after_y)

    print("\n== b) next word starts with qo-: after a word ending in -y vs after any other ending")
    for label, selected in (
        ("all pairs", pairs),
        ("both words rare (< 5 occurrences)", [(a, b) for a, b in pairs if counts[a] < 5 and counts[b] < 5]),
        ("both words hapax (1 occurrence)", [(a, b) for a, b in pairs if counts[a] == 1 and counts[b] == 1]),
    ):
        y, other, n = rate(selected)
        print(f"  {label:<36} after -y {y:4.0%} (n={n:5})   after other {other:4.0%}   ratio {y / max(other, 1e-9):.1f}")


def report_joined_fingerprint(lines: list[list[str]]) -> None:
    joined = []
    for line in lines:
        out = []
        for word in line:
            if out and out[-1].endswith("y") and word.startswith("qo"):
                out[-1] += word
            else:
                out.append(word)
        joined.append(out)

    before = fingerprint([UNITS.findall(w) for line in lines for w in line])
    after = fingerprint([UNITS.findall(w) for line in joined for w in line])
    print("\n== c) fingerprint before / after joining every '-y qo-' across the space")
    for feature in ("boundary_mi", "glyphs_per_word", "word_length_sd", "type_token", "hapax_share", "neighbour_mi", "bits_per_glyph"):
        print(f"  {feature:<16} {before[feature]:7.2f} -> {after[feature]:7.2f}")
    print("  (natural-language word boundary coupling for comparison: Italian/Latin 0.10)")


if __name__ == "__main__":
    main()
