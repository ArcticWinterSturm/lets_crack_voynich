"""
Is the trace of ring 3 in the word part gate (I137) real, and what does it carry?

In I137 ring 3 of f57v was the only ring whose item texts cover more words of the manuscript than its shuffled
self (form A z 2.2 canon, 2.8 pair; B 1.6 to 1.7). Cheap and local, no key search.

Question  1. Which parts (starts, cores, endings; word_parts.split) make the excess, written by which items of
             ring 3 (index on the ring, text), and is it a few items or spread over the ring?
          2. Does it hold under a second null, in both halves of the pages, in all five forms of the corpus?
          3. Are the parts ring 3 covers the parts of the seam (ending of a word -> start of the next, I90)?
Prediction (written before the first run)
          The excess is three to five one-glyph items, the I90 marks `k`, `sh` (= `ch`), `y`, `l`, `o`, `d`,
          plus the item `aiin`: they give the cores `k`, `ch` and the endings `y`, `l`, `ain` that dominate the
          tokens. The I137 null loses them because it deals the glyphs of ring 3's long words into those slots.
          Under the length-matched null from rings 1, 2, 4 it falls to z < 1, since rings 1 and 4 carry the same
          one-glyph items. It holds in both halves and in all five forms (it is a property of the inventory, not
          of pages). No seam link beyond the null (seam excess z < 2).
Measure   word coverage as in I137 (wheel_part_gate.word_coverage): the share of tokens whose every non-empty
          part is the text of an item of ring 3 (level canon) or of an item or two neighbouring items (level
          pair). Excess = coverage minus the null mean, z in null standard deviations.
          Contribution of a part p: the tokens lost when p is taken out of the inventory (words otherwise covered
          that have p as a part), minus the same loss averaged over the null inventories, as a share of all
          tokens. Contributions do not add up to the excess exactly (a word needs all its parts); the sum is
          printed beside it. Knock-out of an item: coverage with the item (and the pairs touching it) left out.
Nulls     1. I137: the glyph units of ring 3 pooled, shuffled, dealt back with the item lengths
             (wheel_part_gate.shuffled_rings), NULLS draws.
          2. Ring 3 replaced item by item by items of rings 1, 2, 4 of the same length in glyph units (drawn
             without replacement inside a draw; when a length runs out, the nearest length), NULLS draws: asks
             whether ring 3 is special or any wheel items of its lengths would do. Added after the first run
             (null 2 came out far below the real ring, against the prediction): every ring under both nulls,
             null 2 drawn from the other three rings, to see whether ring 3 is the only one above them.
          Halves: the pages of the form in their order, alternately into two halves (held out from each other).
          Forms: as written, clean (noise, letters), careful, loose, standing words; all with the free variants
          merged. Form A = hand 1, B = hands 2, 3; hands 2 and 3 apart in the careful form.
Control   a planted ring: ring 3 with its one-unit items replaced by the commonest parts of form B (as many as
          there are one-unit items). It must stand above both nulls in both halves; that shows the nulls and
          the halves can see a ring that really carries parts of the book.
Seam      pairs of neighbouring words in a line, (ending of the first, start of the next), canon level. The
          seam's mutual information is split into cells; the share of it in cells whose ending and start ring 3
          both covers (an empty part counts as covered), beside the share of pair tokens in those cells. Seam
          excess = MI share minus token share; its z against null 1. The one number: that z.
Merges    the free variants merged on both sides (wheel_part_gate.VARIANTS, corpus layer merged), canon of the
          alphabet from the level canon on; the a family one unit; q stays a start.
Reading   --sh, --bench-order as wheel_part_gate (default sh bench, order open: sh is a bench with s, r or d,
          not merged into ch, and every bench eXe / eeX / Xee as alternatives; TODO.md, RemoteFox 11, 16 and
          19 Oct 2026). I138 (until 19 Oct 2026) read sh merged into ch and one order: --sh ch --bench-order fixed.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_ring3_parts.py > wheel_ring3_parts_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_ring3_parts.py --sh ch --bench-order fixed > wheel_ring3_parts_old_reading_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import itertools
import statistics
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import word_parts  # noqa: E402
import fingerprints as fp  # noqa: E402
import wheel_part_gate as gate  # noqa: E402
from variants import FREE_VARIANTS  # noqa: E402

RING = 3
OTHERS = (1, 2, 4)
LEVELS = ("canon", "pair")
NULLS = 200
STACKS = {
    "as written": ("merged",),
    "clean": (*metrics.LAYERS["clean"], "merged"),
    "careful": (*metrics.LAYERS["careful"], "merged"),
    "loose": (*metrics.LAYERS["loose"], "merged"),
    "standing": (*metrics.LAYERS["standing"], "merged"),
}
MAIN = "careful"
FORMS = {"A": ("A", "1"), "B": ("B", "23")}
HANDS = {"hand 2": ("B", "2"), "hand 3": ("B", "3")}
MARKS = frozenset({4, 5, 7, 8, 11, 13, 14, 16, 18, 20, 22, 25})
TOP_PARTS = 16
TOP_ITEMS = 10
TOP_CELLS = 14
SHOWN = 0.002
MIN_SD = 0.001

Word = tuple[str, ...]
Parts = tuple[Word, Word, Word]
Line = list[Parts]

READING = gate.OLD_READING


def main() -> None:
    global READING
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sh", choices=gate.SH_READINGS, default="bench")
    p.add_argument("--bench-order", choices=fp.BENCH_ORDERS, default="open")
    args = p.parse_args()
    READING = (args.sh, args.bench_order)
    rings = gate.wheel_texts()
    texts = rings[RING]
    nulls1 = [gate.shuffled_rings({RING: texts}, random.Random(f"n1:{k}"))[RING] for k in range(NULLS)]
    nulls2 = [length_matched(texts, [t for r in OTHERS for t in rings[r]], random.Random(f"n2:{k}")) for k in range(NULLS)]
    inv = {lv: ring_inventory(texts, lv) for lv in LEVELS}
    inv1 = {lv: [ring_inventory(t, lv) for t in nulls1] for lv in LEVELS}
    inv2 = {lv: [ring_inventory(t, lv) for t in nulls2] for lv in LEVELS}
    print(f"ring {RING}: {len(texts)} items; nulls {NULLS} + {NULLS}; I90 marks at items {sorted(MARKS)}; reading: sh {READING[0]}, bench order {READING[1]}")
    print("  items: " + "  ".join(f"{i}:{t}{'*' if i in MARKS else ''}" for i, t in enumerate(texts)))

    texts_of = {name: form_lines(MAIN, *fh) for name, fh in FORMS.items()}
    words_of = {name: counted(lines) for name, lines in texts_of.items()}
    for lv in LEVELS:
        print()
        print(f"##### 1. what ring 3 carries, level {lv}, form {MAIN}")
        decomposition(words_of, texts, lv, inv[lv], inv1[lv], inv2[lv])

    print()
    print("##### 2. robustness: coverage, null 1 (I137 shuffle) and null 2 (items of rings 1, 2, 4 of the same length)")
    plant = planted(texts, words_of["B"])
    plant_inv = {lv: ring_inventory(plant, lv) for lv in LEVELS}
    print(f"  plant: ring 3 with its one-unit items replaced: " + " ".join(f"{a}->{b}" for a, b in zip(texts, plant) if a != b))
    print(f"  {'form':7s} {'stack':10s} {'half':5s} {'level':5s} {'cover':>6s} {'null1':>12s} {'z1':>5s} {'null2':>12s} {'z2':>5s} | {'plant':>6s} {'pz1':>5s} {'pz2':>5s}")
    rows = [(name, stack) for name in FORMS for stack in STACKS] + [(name, MAIN) for name in HANDS]
    for name, stack in rows:
        language, hands = {**FORMS, **HANDS}[name]
        pages = form_pages(language, hands)
        for half, chosen in (("all", None), ("even", frozenset(pages[0::2])), ("odd", frozenset(pages[1::2]))):
            words = counted(form_lines(stack, language, hands, chosen))
            for lv in LEVELS:
                here = gate.leveled(words, lv, READING)
                cover = gate.word_coverage(here, inv[lv])
                c1 = [gate.word_coverage(here, i) for i in inv1[lv]]
                c2 = [gate.word_coverage(here, i) for i in inv2[lv]]
                pc = gate.word_coverage(here, plant_inv[lv])
                print(f"  {name:7s} {stack:10s} {half:5s} {lv:5s} {cover:6.3f} {stats(c1)} {z(cover, c1):5.1f} {stats(c2)} {z(cover, c2):5.1f} | {pc:6.3f} {z(pc, c1):5.1f} {z(pc, c2):5.1f}")

    print()
    print(f"  every ring under its own null 2 (items of the other three rings of the same length), form {MAIN}, all pages")
    print(f"  {'ring':4s} {'form':4s} {'level':5s} {'cover':>6s} {'null1':>12s} {'z1':>5s} {'null2':>12s} {'z2':>5s}")
    for ring in (1, 2, 3, 4):
        own = rings[ring]
        n1 = [gate.shuffled_rings({ring: own}, random.Random(f"r{ring}n1:{k}"))[ring] for k in range(NULLS)]
        n2 = [length_matched(own, [t for r in rings if r != ring for t in rings[r]], random.Random(f"r{ring}n2:{k}")) for k in range(NULLS)]
        for name, words in words_of.items():
            for lv in LEVELS:
                here = gate.leveled(words, lv, READING)
                cover = gate.word_coverage(here, ring_inventory(own, lv))
                c1 = [gate.word_coverage(here, ring_inventory(t, lv)) for t in n1]
                c2 = [gate.word_coverage(here, ring_inventory(t, lv)) for t in n2]
                print(f"  {ring:<4d} {name:4s} {lv:5s} {cover:6.3f} {stats(c1)} {z(cover, c1):5.1f} {stats(c2)} {z(cover, c2):5.1f}")

    print()
    print(f"##### 3. the seam: (ending of a word, start of the next) in a line, level canon, form {MAIN}")
    for name, lines in texts_of.items():
        seam(name, lines, inv["canon"], inv1["canon"])


def form_pages(language: str, hands: str) -> list[str]:
    """The pages of the form in the order of the text."""
    out: dict[str, None] = {}
    for paragraph in corpus.paragraph_tokens(language=language, hands=hands):
        for line in paragraph:
            for token in line:
                out.setdefault(token.page, None)
    return list(out)


def form_lines(stack: str, language: str, hands: str, pages: frozenset[str] | None = None) -> list[Line]:
    """The lines of the form under the stack, every word as (start, core, ending) in merged glyphs (sh into ch only under sh ch)."""
    if READING[0] == "ch":
        return [[word_parts.split(w) for w in line] for paragraph in corpus.paragraphs(STACKS[stack], language=language, hands=hands, pages=pages) for line in paragraph]
    layers = STACKS[stack][:-1]
    return [[word_parts.split(tuple(FREE_VARIANTS.get(g, g) for g in w)) for w in line] for paragraph in corpus.paragraphs(layers, language=language, hands=hands, pages=pages) for line in paragraph]


def counted(lines: list[Line]) -> Counter[Parts]:
    return Counter(p for line in lines for p in line)


def ring_inventory(texts: list[str], level: str, without: frozenset[int] = frozenset()) -> frozenset[Word]:
    """Item texts of one ring at the level (every reading), for pair also two neighbours joined; items in `without` left out."""
    items = item_readings(texts, level)
    found = {r for i, alts in enumerate(items) if i not in without for r in alts}
    if level == "pair":
        for i, here in enumerate(items):
            j = (i + 1) % len(items)
            if i not in without and j not in without:
                for a, b in itertools.product(here, items[j]):
                    found.add(a + b)
                    found.add(b + a)
    return frozenset(found)


def item_readings(texts: list[str], level: str) -> list[tuple[Word, ...]]:
    return [fp.alternatives(gate.at_level(gate.item_glyphs(t, READING), level, READING)) for t in texts]


def writers(texts: list[str], level: str) -> dict[Word, list[str]]:
    """Which items (index:text) or neighbouring pairs (i+j:text text) of the ring write each part (every reading)."""
    items = item_readings(texts, level)
    out: dict[Word, list[str]] = {}
    for i, alts in enumerate(items):
        for g in alts:
            out.setdefault(g, []).append(f"{i}:{texts[i]}")
    if level == "pair":
        for i in range(len(items)):
            j = (i + 1) % len(items)
            for a, b in ((i, j), (j, i)):
                for x, y in itertools.product(items[a], items[b]):
                    if x + y not in out:
                        out.setdefault(x + y, []).append(f"{a}+{b}:{texts[a]} {texts[b]}")
    return out


def writers_of(part: Word, who: dict[Word, list[str]]) -> list[str]:
    """The writers of some reading of the part."""
    return list(dict.fromkeys(w for r in fp.alternatives(part) for w in who.get(r, [])))


def length_matched(texts: list[str], pool: list[str], rng: random.Random) -> list[str]:
    """Every item replaced by an item of the pool of the same length in glyph units (null 2)."""
    by_length: dict[int, list[str]] = {}
    for t in pool:
        by_length.setdefault(len(gate.UNIT.findall(t)), []).append(t)
    left = {n: rng.sample(ts, len(ts)) for n, ts in by_length.items()}
    out = []
    for t in texts:
        n = len(gate.UNIT.findall(t))
        near = min((m for m in left if left[m]), key=lambda m: (abs(m - n), m), default=None)
        if near is None:
            left = {m: rng.sample(ts, len(ts)) for m, ts in by_length.items()}
            near = min(left, key=lambda m: (abs(m - n), m))
        out.append(left[near].pop())
    return out


def planted(texts: list[str], words: Counter[Parts]) -> list[str]:
    """Ring 3 with its one-unit items replaced by the commonest parts of the text (the control)."""
    parts: Counter[Word] = Counter()
    for p, n in words.items():
        for part in p:
            if part:
                parts[part] += n
    top = ["".join(part) for part, _ in parts.most_common()]
    short = [i for i, t in enumerate(texts) if len(gate.UNIT.findall(t)) == 1]
    out = list(texts)
    for i, part in zip(short, top):
        out[i] = part
    return out


def lost(words: Counter[Parts], inv: frozenset[Word]) -> Counter[Word]:
    """Tokens lost when one part is taken out of the inventory, for every part (words already leveled)."""
    out: Counter[Word] = Counter()
    for p, n in words.items():
        if all(not part or gate.held(part, inv) for part in p):
            for part in {part for part in p if part}:
                out[part] += n
    return out


def decomposition(words_of: dict[str, Counter[Parts]], texts: list[str], level: str, inv: frozenset[Word], inv1: list[frozenset[Word]], inv2: list[frozenset[Word]]) -> None:
    who = writers(texts, level)
    contrib: dict[str, Counter[Word]] = {}
    bins: dict[str, list[Counter[Word]]] = {}
    for name, words in words_of.items():
        here = gate.leveled(words, level, READING)
        total = sum(here.values())
        cover = gate.word_coverage(here, inv)
        c1 = [gate.word_coverage(here, i) for i in inv1]
        c2 = [gate.word_coverage(here, i) for i in inv2]
        real = lost(here, inv)
        mean1: Counter[Word] = Counter()
        for ni in inv1:
            mean1.update(lost(here, ni))
        parts = set(real) | set(mean1)
        contrib[name] = Counter({p: (real[p] - mean1[p] / len(inv1)) / total for p in parts})
        bins[name] = [Counter(), Counter(), Counter()]
        for p, n in here.items():
            for b in range(3):
                if p[b]:
                    bins[name][b][p[b]] += n
        excess = cover - statistics.fmean(c1)
        print(
            f"  form {name}: cover {cover:.3f}, null 1 {stats(c1)} z {z(cover, c1):.1f}, null 2 {stats(c2)} z {z(cover, c2):.1f}; excess {excess:+.3f}, sum of part contributions {sum(contrib[name].values()):+.3f}"
        )

    names = list(words_of)
    print(f"  parts by contribution to the excess over null 1 (share of tokens), |contribution| >= {SHOWN} in a form; P1 = share of null-1 rings holding the part")
    print(f"  {'part':9s} {'bins: tokens ' + ' / '.join(names):34s} {'P1':>5s} " + " ".join(f"{'contr ' + n:>9s}" for n in names) + "  written by items of ring 3")
    order = sorted(set().union(*contrib.values()), key=lambda p: -max(abs(contrib[n][p]) for n in names))
    shown = [p for p in order if max(abs(contrib[n][p]) for n in names) >= SHOWN][:TOP_PARTS]
    held1 = {p: sum(gate.held(p, ni) for ni in inv1) for p in shown}
    for p in shown:
        where = ", ".join(f"{bn[0]} " + "/".join(str(bins[n][b][p]) for n in names) for b, bn in enumerate(gate.BINS) if any(bins[n][b][p] for n in names))
        print(f"  {''.join(p):9s} {where:34s} {held1[p] / len(inv1):5.2f} " + " ".join(f"{contrib[n][p]:+9.3f}" for n in names) + "  " + (", ".join(writers_of(p, who)) or "-, not on ring 3"))
    for n in names:
        positive = sorted((v for v in contrib[n].values() if v > 0), reverse=True)
        whole = sum(positive)
        run, k = 0.0, 0
        for v in positive:
            run += v
            k += 1
            if run >= 0.9 * whole:
                break
        print(f"  form {n}: positive contributions {whole:+.3f} from {len(positive)} parts; 90 % of it in the top {k}")

    print(f"  knock-out of one item (and its pairs): coverage and z against null 1 without it; * = I90 mark")
    print(f"  {'item':16s} " + " ".join(f"{'cover ' + n:>9s} {'d':>7s} {'z':>5s}" for n in names))
    rows = []
    for i, t in enumerate(texts):
        cells, drop = [], 0.0
        knocked = ring_inventory(texts, level, frozenset({i}))
        for n in names:
            here = gate.leveled(words_of[n], level, READING)
            base = gate.word_coverage(here, inv)
            cover = gate.word_coverage(here, knocked)
            c1 = [gate.word_coverage(here, ni) for ni in inv1]
            cells.append(f"{cover:9.3f} {cover - base:+7.3f} {z(cover, c1):5.1f}")
            drop += base - cover
        rows.append((drop, f"  {f'{i}:{t}' + ('*' if i in MARKS else ''):16s} " + " ".join(cells)))
    for _, row in sorted(rows, key=lambda r: -r[0])[:TOP_ITEMS]:
        print(row)


def seam(name: str, lines: list[Line], inv: frozenset[Word], inv1: list[frozenset[Word]]) -> None:
    cells: Counter[tuple[Word, Word]] = Counter()
    for line in lines:
        leveled = [tuple(gate.at_level(part, "canon", READING) for part in p) for p in line]
        for a, b in zip(leveled, leveled[1:]):
            cells[(a[2], b[0])] += 1
    total = sum(cells.values())
    ends, starts = Counter(), Counter()
    for (e, s), n in cells.items():
        ends[e] += n
        starts[s] += n
    pmi = {c: n / total * math.log2(n * total / (ends[c[0]] * starts[c[1]])) for c, n in cells.items()}
    mi = sum(pmi.values())

    def shares(held: frozenset[Word]) -> tuple[float, float]:
        covered = [c for c in cells if all(not part or gate.held(part, held) for part in c)]
        return sum(pmi[c] for c in covered) / mi, sum(cells[c] for c in covered) / total

    mi_share, tok_share = shares(inv)
    null = [shares(ni) for ni in inv1]
    excess = [m - t for m, t in null]
    print(f"  form {name}: {total} pairs, MI(ending; next start) {mi:.3f} bits; ring 3 covers cells with {tok_share:.3f} of the pairs and {mi_share:.3f} of the MI")
    print(
        f"    null 1: pairs {stats([t for _, t in null])}, MI {stats([m for m, _ in null])}; seam excess (MI share - pair share) {mi_share - tok_share:+.3f}, null {stats(excess)}, z {z(mi_share - tok_share, excess):.1f}"
    )
    held1: Counter[tuple[Word, Word]] = Counter()
    for ni in inv1:
        for c in cells:
            if all(not part or gate.held(part, ni) for part in c):
                held1[c] += 1
    print(f"    {'ending':>7s} -> {'start':5s} {'pairs':>6s} {'lift':>5s} {'MI bit':>7s} {'ring3':>5s} {'P1':>5s}")
    for c in sorted(cells, key=lambda c: -abs(pmi[c]))[:TOP_CELLS]:
        lift = cells[c] * total / (ends[c[0]] * starts[c[1]])
        cover = "yes" if all(not part or gate.held(part, inv) for part in c) else "no"
        print(f"    {''.join(c[0]) or '-':>7s} -> {''.join(c[1]) or '-':5s} {cells[c]:6d} {lift:5.2f} {pmi[c]:+7.4f} {cover:>5s} {held1[c] / len(inv1):5.2f}")


def stats(values: list[float]) -> str:
    return f"{statistics.fmean(values):.3f}±{statistics.pstdev(values):.3f}"


def z(value: float, values: list[float]) -> float:
    sd = statistics.pstdev(values)
    return (value - statistics.fmean(values)) / sd if sd >= MIN_SD else float("nan")


if __name__ == "__main__":
    main()
