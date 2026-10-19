"""
Can the inventory of word parts of the manuscript be put together from the texts of the items of the wheel f57v at
all? The unit of the next family is "word part <-> item of the wheel" instead of "letter <-> item" (I135, I136); a
cheap gate before any breaker: no key search, only the inventories.

Question  every word of the manuscript is cut by word_parts.split into start (prefix), core and ending. For every
          bin (starts, cores, endings), for every ring and the whole wheel: what share of the types and of the
          tokens of the bin is the text of some item, at three levels:
            exact   the part equals the text of an item, the free variants merged on both sides (corpus `merged`:
                    t = k, f = p, sh = ch, cth = ckh, cfh = cph, i runs = i, so ain = aiin)
            canon   the same after the canon of the alphabet (canon_alphabet.to_wheel: ch = e e, bench gallows =
                    k e e, g = m, bare c, h, I = e, j = d, b = i n, u = a n), as kostra / fingerprints use it
            pair    canon, or the concatenation of two neighbouring items of one ring (i, i+1 cyclic, either order)
          The a family is one character: the parts are cut by word_parts, whose endings hold ain, aiin, ar, al,
          am whole, and a pair of items is joined only at item borders, so no level splits an a-family unit.
Measure   word coverage: the share of the tokens of the manuscript whose every non-empty part is in the
          inventory of the level (per ring all three parts from that ring; wheel = any ring per part). That is
          the upper bound of what a machine with this unit can write of the book. Also printed: the share of
          tokens with all three parts non-empty, and the cores the wheel does not hold, by tokens.
Null      the same wheel with the glyph units of every ring pooled, shuffled and dealt back into its items with
          their lengths (units: a-family groups ain / air / ar / al / am whole, bench gallows, ch, sh, i runs,
          numbered signs, else one glyph), NULLS draws. Chosen over shuffling the glyphs inside each item: the
          wheel's items are mostly one to three glyphs, and a shuffle inside such an item leaves it as it was or
          only reverses it, so the null would equal the wheel on exactly the short parts that dominate the
          tokens. Pooling per ring keeps the ring's glyph frequencies and its distribution of item lengths and
          asks only whether the particular strings of the items matter.
Control   a plant: the manuscript's own parts re-enciphered by a machine that uses exactly this unit (every
          type of start, core and ending of the book -> one random item of the wheel, starts only to items that
          word_parts reads as a prefix, endings to items it reads as an ending, cores to items that split back
          as the core whatever start and ending stand around them; the pair plant takes its cores from pairs of
          neighbouring items). The plant goes through the same split and the same inventories and must give
          coverage 1; with NOISE of its glyphs replaced by random glyphs of the wheel it shows how fast a true
          plant drops.
Merges    the careful stack of the corpus with the free variants merged (as above) for the manuscript, the
          same merge for the items; canon on both sides from the level canon on. q stays (it is a start); forms
          A (hand 1) and B (hands 2, 3) apart.
Reading   --sh and --bench-order (TODO.md, RemoteFox 11, 16 and 19 Oct 2026): a bench with a glyph X written
          into it is e + X + e, bare ch is e e. sh bench (default): sh is not merged into ch and from the level
          canon on reads as such a bench with X one of s, r, d; sh ch: merged into ch as the corpus layer merged
          does (the reading of I137 until 19 Oct 2026); sh glyph: kept one glyph. bench-order open (default):
          eXe, eeX, Xee are alternatives for the bench gallows (X = k or p after the merge) and for sh; fixed: Xee
          only (canon_alphabet.DEFAULT_ORDER, as I137). A part (and an item, and a pair of items) carries every
          reading (fingerprints.Reading, at most fingerprints.MOST_READINGS), and it is held when one reading is
          in the inventory. The library functions default to the old reading (wheel_ring3_parts reads with it).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_part_gate.py > wheel_part_gate_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_part_gate.py --sh ch --bench-order fixed > wheel_part_gate_old_reading_run.txt
"""

from __future__ import annotations

import re
import sys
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
import lamac_kolo as kolo  # noqa: E402
import fingerprints as fp  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from variants import FREE_VARIANTS  # noqa: E402

FORMS = {"A": "1", "B": "23"}
LAYERS = (*metrics.LAYERS["careful"], "merged")
LEVELS = ("exact", "canon", "pair")
BINS = ("start", "core", "ending")
RINGS = (1, 2, 3, 4)
NULLS = 100
NOISE = 0.05
TOP_MISSING = 15
VARIANTS = dict(FREE_VARIANTS, sh="ch")
UNIT = re.compile(r"@\d+;|ai*[nr]|a[lm]|c[ktpf]h|ch|sh|i+|.")
SH_READINGS = ("bench", "ch", "glyph")
OLD_READING = ("ch", "fixed")

Word = tuple[str, ...]
Parts = tuple[Word, Word, Word]
Inventory = dict[str, frozenset[Word]]
Reading = tuple[str, str]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sh", choices=SH_READINGS, default="bench")
    p.add_argument("--bench-order", choices=fp.BENCH_ORDERS, default="open")
    args = p.parse_args()
    reading = (args.sh, args.bench_order)
    rings = wheel_texts()
    print(f"wheel part gate: nulls {NULLS}, noise {NOISE}; reading: sh {args.sh}, bench order {args.bench_order}; items per ring " + ", ".join(f"{r}: {len(rings[r])}" for r in RINGS))
    for form, hands in FORMS.items():
        report_form(form, manuscript_parts(form, hands, reading), rings, reading)


def wheel_texts() -> dict[int, list[str]]:
    return {ring: [text for text, _, _ in items] for ring, items in kolo.load_rings().items()}


def manuscript_parts(form: str, hands: str, reading: Reading = OLD_READING) -> Counter[Parts]:
    """Tokens of the form as (start, core, ending) in merged EVA glyphs (sh into ch only under sh ch), counted."""
    out: Counter[Parts] = Counter()
    if reading[0] == "ch":
        for paragraph in corpus.paragraphs(LAYERS, language=form, hands=hands):
            for line in paragraph:
                for word in line:
                    out[word_parts.split(word)] += 1
        return out

    for paragraph in corpus.paragraphs(LAYERS[:-1], language=form, hands=hands):
        for line in paragraph:
            for word in line:
                out[word_parts.split(tuple(FREE_VARIANTS.get(g, g) for g in word))] += 1
    return out


def report_form(form: str, words: Counter[Parts], rings: dict[int, list[str]], reading: Reading = OLD_READING) -> None:
    tokens = sum(words.values())
    full = sum(n for p, n in words.items() if all(p)) / tokens
    print()
    print(f"=== form {form}: {tokens} tokens, {len(words)} word types; all three parts non-empty in {full:.3f} of tokens")
    for b, name in enumerate(BINS):
        parts = Counter()
        for p, n in words.items():
            if p[b]:
                parts[p[b]] += n
        print(f"  {name}: {len(parts)} types, {sum(parts.values())} tokens non-empty; top " + ", ".join(f"{''.join(k)} {v}" for k, v in parts.most_common(8)))

    nulls = [shuffled_rings(rings, random.Random(f"{form}:{k}")) for k in range(NULLS)]
    for level in LEVELS:
        here = leveled(words, level, reading)
        null_invs = [inventories(nr, level, reading) for nr in nulls]
        print()
        print(f"  level {level}")
        print(f"  {'inventory':9s} {'start typ/tok':>14s} {'core typ/tok':>14s} {'ending typ/tok':>15s} {'words':>6s} {'null words mean±sd (max)':>26s} {'z':>6s} {'null core tok':>14s}")
        for name in (*(f"ring{r}" for r in RINGS), "wheel"):
            inv = inventories(rings, level, reading)
            shares = bin_shares(here, inv[name])
            cover = word_coverage(here, inv[name])
            null_cover = [word_coverage(here, ni[name]) for ni in null_invs]
            null_core = [bin_shares(here, ni[name])[1][1] for ni in null_invs]
            mean, sd = statistics.fmean(null_cover), statistics.pstdev(null_cover)
            z = (cover - mean) / sd if sd else float("nan")
            cells = " ".join(f"{t:6.3f}/{k:.3f}" for t, k in shares)
            print(f"  {name:9s} {cells}  {cover:6.3f} {mean:9.3f}±{sd:.3f} ({max(null_cover):.3f}) {z:6.1f} {statistics.fmean(null_core):9.3f}")

        missing = missing_cores(here, inventories(rings, level, reading)["wheel"])
        print(
            f"  cores the whole wheel does not hold at level {level}, by tokens: "
            + ", ".join(f"{'/'.join(''.join(a) for a in fp.alternatives(c)[:3])}{'/...' if len(fp.alternatives(c)) > 3 else ''} {n}" for c, n in missing[:TOP_MISSING])
        )

    print()
    for kind in ("single", "pair"):
        level = "exact" if kind == "single" else "pair"
        plant = planted(words, rings, kind, random.Random(f"{form}:plant:{kind}"), reading)
        wheel = inventories(rings, level, reading)["wheel"]
        clean = word_coverage(leveled(plant, level, reading), wheel)
        noisy = word_coverage(leveled(with_noise(plant, rings, NOISE, random.Random(f"{form}:noise:{kind}"), reading), level, reading), wheel)
        print(f"  control: plant with {kind}-item cores, level {level}, whole wheel: word coverage {clean:.3f}; with {NOISE:.0%} glyph noise {noisy:.3f}")


def shuffled_rings(rings: dict[int, list[str]], rng: random.Random) -> dict[int, list[str]]:
    """Every ring's glyph units pooled, shuffled and dealt back into its items with their lengths (the null)."""
    out = {}
    for ring, texts in rings.items():
        units = [UNIT.findall(t) for t in texts]
        pool = [u for us in units for u in us]
        rng.shuffle(pool)
        dealt, at = [], 0
        for us in units:
            dealt.append("".join(pool[at : at + len(us)]))
            at += len(us)
        out[ring] = dealt
    return out


def inventories(rings: dict[int, list[str]], level: str, reading: Reading = OLD_READING) -> Inventory:
    """The item texts (and for pair the joined neighbours) of every ring and of the whole wheel at the level, every reading."""
    out = {}
    for ring, texts in rings.items():
        items = [fp.alternatives(at_level(item_glyphs(t, reading), level, reading)) for t in texts]
        found = {r for alts in items for r in alts}
        if level == "pair":
            for i, here in enumerate(items):
                after = items[(i + 1) % len(items)]
                for a, b in itertools.product(here, after):
                    found.add(a + b)
                    found.add(b + a)
        out[f"ring{ring}"] = frozenset(found)
    out["wheel"] = frozenset().union(*out.values())
    return out


def item_glyphs(text: str, reading: Reading = OLD_READING) -> Word:
    """An item's text in glyphs with the free variants merged as the manuscript's (sh into ch only under sh ch)."""
    merge = VARIANTS if reading[0] == "ch" else FREE_VARIANTS
    return tuple(merge.get(g, g) for g in canon.GLYPHS.findall(text))


def at_level(part: Word, level: str, reading: Reading = OLD_READING) -> Word:
    """The part at the level; from canon on with every reading of its benches (a fingerprints.Reading when several)."""
    if level == "exact":
        return part
    return fp.as_word(canon_readings(part, reading)) if part else part


def canon_readings(part: Word, reading: Reading) -> tuple[Word, ...]:
    """
    Every reading of a part in the alphabet of the wheel: a bench with X written into it is e + X + e
    (canon_alphabet.bench_with), the bench gallows with X its letter after the merge (k, p), sh with X one of
    s, r, d under sh bench; the orders as bench order says. The rest as canon_alphabet.to_wheel.
    """
    sh, order = reading
    orders = canon.ORDERS if order == "open" else (canon.DEFAULT_ORDER,)
    per_glyph = []
    for g in part:
        if g in canon.BENCH_GALLOWS:
            per_glyph.append(canon.bench_with(canon.BENCH_GALLOWS[g], orders))
        elif g == "sh" and sh == "bench":
            per_glyph.append(tuple(r for letter in canon.SH_LETTERS for r in canon.bench_with(letter, orders)))
        else:
            per_glyph.append((canon.to_wheel((g,)),))
    product = itertools.islice(itertools.product(*per_glyph), fp.MOST_READINGS)
    return tuple(dict.fromkeys(tuple(x for piece in combo for x in piece) for combo in product))


def leveled(words: Counter[Parts], level: str, reading: Reading = OLD_READING) -> Counter[Parts]:
    out: Counter[Parts] = Counter()
    for p, n in words.items():
        out[tuple(at_level(part, level, reading) for part in p)] += n
    return out


def held(part: Word, inv: frozenset[Word]) -> bool:
    """Whether some reading of the part is in the inventory."""
    return any(r in inv for r in fp.alternatives(part))


def bin_shares(words: Counter[Parts], inv: frozenset[Word]) -> list[tuple[float, float]]:
    """(type share, token share) of every bin's non-empty parts held by the inventory (words already leveled)."""
    out = []
    for b in range(3):
        parts: Counter[Word] = Counter()
        for p, n in words.items():
            if p[b]:
                parts[p[b]] += n
        kept = [k for k in parts if held(k, inv)]
        out.append((len(kept) / len(parts), sum(parts[k] for k in kept) / sum(parts.values())))
    return out


def word_coverage(words: Counter[Parts], inv: frozenset[Word]) -> float:
    """Share of tokens whose every non-empty part is in the inventory in some reading (words already leveled)."""
    covered = sum(n for p, n in words.items() if all(not part or held(part, inv) for part in p))
    return covered / sum(words.values())


def missing_cores(words: Counter[Parts], inv: frozenset[Word]) -> list[tuple[Word, int]]:
    out: Counter[Word] = Counter()
    for (_, core, _), n in words.items():
        if core and not held(core, inv):
            out[core] += n
    return out.most_common()


def planted(words: Counter[Parts], rings: dict[int, list[str]], kind: str, rng: random.Random, reading: Reading = OLD_READING) -> Counter[Parts]:
    """
    The manuscript's parts re-enciphered part type -> item (see Control); the result split again by word_parts.

    Raises:
        ValueError: when the wheel has no item word_parts reads as a prefix, an ending or a safe core.
    """
    items = sorted({item_glyphs(t, reading) for texts in rings.values() for t in texts})
    starts = [g for g in items if g in word_parts.PREFIXES]
    endings = [g for g in items if g in word_parts.ENDINGS]
    if kind == "single":
        cores = [g for g in items if safe_core(g)]
    else:
        cores = []
        for texts in rings.values():
            glyphs = [item_glyphs(t, reading) for t in texts]
            cores.extend(g + glyphs[(i + 1) % len(glyphs)] for i, g in enumerate(glyphs))
        cores = sorted({g for g in cores if safe_core(g)})
    if not (starts and endings and cores):
        raise ValueError(f"plant {kind}: {len(starts)} starts, {len(endings)} endings, {len(cores)} cores")

    key: list[dict[Word, Word]] = [{}, {}, {}]
    out: Counter[Parts] = Counter()
    for p, n in words.items():
        word = []
        for b, choices in enumerate((starts, cores, endings)):
            if p[b]:
                word.extend(key[b].setdefault(p[b], rng.choice(choices)))
        out[word_parts.split(tuple(word))] += n
    return out


def safe_core(core: Word) -> bool:
    """The core splits back as the core whatever prefix and ending stand around it (or none)."""
    return all(word_parts.split(s + core + e) == (s, core, e) for s in ((), *word_parts.PREFIXES) for e in ((), *word_parts.ENDINGS))


def with_noise(words: Counter[Parts], rings: dict[int, list[str]], share: float, rng: random.Random, reading: Reading = OLD_READING) -> Counter[Parts]:
    """Every token's glyphs replaced at random with the given share by glyphs of the wheel; split again."""
    glyphs = sorted({g for texts in rings.values() for t in texts for g in item_glyphs(t, reading)})
    out: Counter[Parts] = Counter()
    for p, n in words.items():
        word = p[0] + p[1] + p[2]
        for _ in range(n):
            noisy = tuple(rng.choice(glyphs) if rng.random() < share else g for g in word)
            out[word_parts.split(noisy)] += 1
    return out


if __name__ == "__main__":
    main()
