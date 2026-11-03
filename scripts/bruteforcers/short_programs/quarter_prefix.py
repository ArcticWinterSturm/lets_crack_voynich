"""
RemoteFox's candidate rule (3 Nov 2026, his intuition, not a fact): "vem první písmeno z výstupního slova výstupního
kvadrantu = q. a pak přidej slovo pod nití; okeey. a občas přidej další písmeno nějak". A word = the first letter of
the item that stands first in a quarter of the row on the output ring + the whole item under the thread (+ sometimes
one letter, rule unknown). The controller's finding: ring 1 does not turn against the row under any setting, and qokar
(r1:39, 222.3-231.45 degrees) is the first item of ring 1 lying whole inside the row's fourth quarter (row place 52 `o`
at 219.85); daram before it runs over the border by 0.25 degrees.

A  Quarter-first items: per row quarter (box.sources.wheel.geometry().quarters) the first item lying whole inside it,
   on ring 1 (drawn = every setting) and on rings 3 and 4 under every setting of steps.settings() (the angle a ring
   item shows against the row is its drawn angle plus the ring's turn relative to ring 1, as steps.apply crosses).
B  Coverage: the words of f58r, f76r, f66r (his reading where there is one, else ZL; every variant of the envelope in
   the wheel profile, sh and ch one letter) written as P + item, P + item + one letter at the end, P + item with one
   letter inserted anywhere; item = a whole item of rings 1, 3, 4 in any of its readings; P = the four first letters
   of ring 1's quarter-first items. Beside it: the item alone, the item + one letter (what P adds), and P = any letter.
   Null 1: the quarter borders all shifted by one random angle (spacing kept), their first items' letters. Null 2:
   four random items of ring 1, their first letters. The same words, the same code, DRAWS draws each.
C  Do words starting with each such letter behave like q-words (FAKTA I160, I232: q depends on the end of the word
   before, `qo-` after `-y` 1.6 to 1.8 times)? Over the whole manuscript (box.sources), per first letter of a word:
   the ratio P(word starts with it | the word before ends in y) / P(starts with it); and the neighbour pairs of a line
   that differ only by that letter in front (qokal / okal), against the same count with the words of every line
   shuffled (DRAWS // 10 draws). Every first letter is listed, so q, s, sh, o stand among the rest as their null.

Run from data/: PYTHONPATH=../scripts python3 ../scripts/bruteforcers/short_programs/quarter_prefix.py --out DIR
"""

from __future__ import annotations

import random
import argparse
import functools
from pathlib import Path
from collections import Counter

import numpy as np

from box import sources
from box.sources import wheel
from box.wheel import envelope
from bruteforcers.short_programs import steps as st

PAGES = ("f58r", "f76r", "f66r")
ITEM_RINGS = (1, 3, 4)
DRAWS = 2000
SEED = 20261103
EXAMPLE = ("qokeey", "qokey", "qokeed", "okedy")

Letters = tuple[str, ...]


def first_inside(ring: int, border: float, turn: float = 0.0) -> wheel.GlyphItem:
    """The first item of the ring lying whole after the border (row angle), the ring turned by `turn` degrees."""
    items = wheel.glyphs(ring)
    return min(items, key=lambda it: (it.glyphs[0].start + turn - border) % 360)


@functools.cache
def item_first_letters(ring: int) -> list[str]:
    return [envelope.item_readings(it)[0].letters[0] for it in wheel.glyphs(ring)]


def first_letter(item: wheel.GlyphItem) -> str:
    return envelope.item_readings(item)[0].letters[0]


@functools.cache
def whole_items() -> frozenset[Letters]:
    return frozenset(r.letters for ring in ITEM_RINGS for it in wheel.glyphs(ring) for r in envelope.item_readings(it))


@functools.cache
def letters_of(spellings: tuple[str, ...]) -> tuple[Letters, ...]:
    return tuple(v.letters for v in envelope.decompose_spellings(spellings, envelope.MODE))


def ways(letters: Letters, prefixes: frozenset[str] | None) -> set[str]:
    """
    How a word is written by the rule: `P+item`, `P+item+x`, `P+item, x inside`, `item`, `item+x`; prefixes None: the
    item part alone is tried (no prefix).
    """
    items = whole_items()
    out = set()
    if prefixes is None:
        body = letters
        if body in items:
            out.add("item")
        if body[:-1] in items:
            out.add("item+x")
        return out
    if not letters or letters[0] not in prefixes:
        return out
    body = letters[1:]
    if body in items:
        out.add("P+item")
    if len(body) > 1 and body[:-1] in items:
        out.add("P+item+x")
    if len(body) > 1 and any(body[:k] + body[k + 1 :] in items for k in range(len(body))):
        out.add("P+item, x inside")
    return out


def coverage(words: list[tuple[Letters, ...]], prefixes: frozenset[str] | None) -> Counter:
    out: Counter = Counter()
    for variants in words:
        found = set().union(*(ways(v, prefixes) for v in variants))
        for name in found:
            out[name] += 1
        out["P+item (+x)"] += bool(found & {"P+item", "P+item+x"})
        out["any"] += bool(found)
    return out


def quarter_letters(shift: float = 0.0) -> frozenset[str]:
    return frozenset(first_letter(first_inside(1, (b + shift) % 360)) for b in wheel.geometry().quarters)


def part_a(out: list[str]) -> None:
    quarters = wheel.geometry().quarters
    out.append("## A) The first item lying whole inside each row quarter")
    out.append("| quarter | border | ring 1 (every setting) | first letter | item before it (over the border) |")
    out.append("|---|---|---|---|---|")
    for q, b in enumerate(quarters, 1):
        it = first_inside(1, b)
        before = min(wheel.glyphs(1), key=lambda x: (b - x.glyphs[0].start) % 360)
        out.append(
            f"| {q} | {b} | r1:{it.place} `{it.text}` {it.glyphs[0].start:.2f}-{it.glyphs[-1].end:.2f} | `{first_letter(it)}` "
            f"| r1:{before.place} `{before.text}` {before.glyphs[0].start:.2f}-{before.glyphs[-1].end:.2f} |"
        )
    settings = st.settings()
    for ring in (3, 4):
        out.append(
            f"\nring {ring} over {len(settings)} settings: first letters of the quarter-first items (settings with it)"
        )
        for q, b in enumerate(quarters, 1):
            got = Counter()
            for s in settings:
                turn = s.rotation.relative(ring, 1)
                got[first_letter(first_inside(ring, b, turn))] += 1
            drawn = first_inside(ring, b)
            out.append(
                f"- quarter {q}: drawn r{ring}:{drawn.place} `{drawn.text}`; "
                + ", ".join(f"`{k}` {v}" for k, v in got.most_common())
            )


def part_b(out: list[str], draws: int) -> None:
    rng = random.Random(SEED)
    prefixes = quarter_letters()
    out.append(f"\n## B) Words as P + whole item, P = {sorted(prefixes)} (ring 1's quarter-first letters)")
    out.append(
        "| page | words | P+item | P+item+x | P+item, x inside | item alone | item+x | null 1 shifted borders P+item (+x): mean, z | null 2 random items: mean, z | P = any letter: P+item (+x) |"
    )
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    any_letter = frozenset(x for ring in (1, 2, 3, 4) for x in item_first_letters(ring))
    for page in PAGES:
        lines = sources.page(page).lines()
        words = [letters_of(tuple(w.variants)) for line in lines for w in line]
        real = coverage(words, prefixes)
        plain = coverage(words, None)
        n1 = [coverage(words, quarter_letters(rng.uniform(0, 360)))["P+item (+x)"] for _ in range(draws)]
        ring1 = item_first_letters(1)
        n2 = [coverage(words, frozenset(rng.sample(ring1, 4)))["P+item (+x)"] for _ in range(draws)]
        loose = coverage(words, any_letter)
        z1 = (real["P+item (+x)"] - np.mean(n1)) / (np.std(n1) or float("nan"))
        z2 = (real["P+item (+x)"] - np.mean(n2)) / (np.std(n2) or float("nan"))
        out.append(
            f"| {page} | {len(words)} | {real['P+item']} | {real['P+item+x']} | {real['P+item, x inside']} | {plain['item']} "
            f"| {plain['item+x']} | {np.mean(n1):.1f}, {z1:+.2f} | {np.mean(n2):.1f}, {z2:+.2f} | {loose['P+item (+x)']} |"
        )
        listing = []
        for line in lines:
            for w in line:
                found = set().union(*(ways(v, prefixes) for v in letters_of(tuple(w.variants))))
                if found & {"P+item", "P+item+x"}:
                    listing.append(f"`{w.written}` ({'P+item' if 'P+item' in found else '+x'})")
        out.append(f"  {page} written by the rule: " + ", ".join(listing))
    out.append(f"\nThe example {' '.join(EXAMPLE)} (f76r.3):")
    for word in EXAMPLE:
        found = set().union(*(ways(v, prefixes) for v in letters_of((word,))))
        alone = set().union(*(ways(v, None) for v in letters_of((word,))))
        out.append(f"- `{word}`: {sorted(found) or 'not by the rule'}; without P: {sorted(alone) or '-'}")


def first_of(variants: tuple[Letters, ...]) -> str:
    return variants[0][0] if variants and variants[0] else ""


def part_c(out: list[str], draws: int) -> None:
    rng = random.Random(SEED)
    text = sources.pages()
    lines = [[letters_of(tuple(w.variants)) for w in line] for line in text.lines()]
    lines = [[v[0] for v in line if v and v[0]] for line in lines]
    starts = Counter(w[0] for line in lines for w in line)
    total = sum(starts.values())
    after_y, n_after_y = Counter(), 0
    for line in lines:
        for a, b in zip(line, line[1:]):
            if a[-1] == "y":
                after_y[b[0]] += 1
                n_after_y += 1

    def drop_pairs(rows: list[list[Letters]]) -> Counter:
        found = Counter()
        for line in rows:
            for a, b in zip(line, line[1:]):
                if len(a) == len(b) + 1 and a[1:] == b:
                    found[a[0]] += 1
                elif len(b) == len(a) + 1 and b[1:] == a:
                    found[b[0]] += 1
        return found

    real = drop_pairs(lines)
    null = []
    for _ in range(max(50, draws // 10)):
        shuffled = []
        for line in lines:
            row = list(line)
            rng.shuffle(row)
            shuffled.append(row)
        null.append(drop_pairs(shuffled))
    prefixes = quarter_letters()
    out.append(
        f"\n## C) First letters as q (whole manuscript, {total} words, {n_after_y} words after a word ending in y)"
    )
    out.append(
        "| first letter | words | share | after -y | ratio after -y | neighbours w / P+w | shuffled in line mean | z |"
    )
    out.append("|---|---|---|---|---|---|---|---|")
    for letter, n in starts.most_common():
        if n < 100:
            continue
        ratio = (after_y[letter] / max(1, n_after_y)) / (n / total)
        values = [c[letter] for c in null]
        m, sd = float(np.mean(values)), float(np.std(values))
        z = (real[letter] - m) / sd if sd else float("nan")
        mark = " (ring 1 quarter-first)" if letter in prefixes else ""
        out.append(
            f"| `{letter}`{mark} | {n} | {n / total:.3f} | {after_y[letter]} | {ratio:.2f} | {real[letter]} | {m:.1f} | {z:+.1f} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--draws", type=int, default=DRAWS)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    out = [sources.banner(sources.pages()), f"profile {envelope.MODE}, draws {args.draws}, seed {SEED}"]
    out.append(
        "Prediction (written before the run): ring 1's quarter-first letters are s, sh, o, q; o and s start many words "
        "anyway, so P + item will cover more than null 2 only if q, sh, s are special; the shifted borders draw the same "
        "kind of letters, so z near 0 means the borders do not matter."
    )
    part_a(out)
    print("\n".join(out), flush=True)
    part_b(out, args.draws)
    print("\n".join(out[-12:]), flush=True)
    part_c(out, args.draws)
    (args.out / "quarter_prefix_run.txt").write_text("\n".join(out) + "\n")
    print(f"written {args.out}", flush=True)


if __name__ == "__main__":
    main()
