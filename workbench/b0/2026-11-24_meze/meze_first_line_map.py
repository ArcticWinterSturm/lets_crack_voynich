"""
Is the first line of a paragraph the same text written with `p` for `k` and `f` for `t`?

Question  (the subagent's hypothesis from paragraph_unit: the border at a paragraph lies wholly in its first line, which
          writes another set of gallows; I255: p / f stand in the first line 39.5 a thousand units against 3.0
          elsewhere; I392: f against p goes with hand and language; remotefox_abeceda.md: "v prvním řádku odstavce píše
          kniha p/f tam, kde jinde k/t". Nobody remapped and measured what is left.) In the first lines of
          paragraphs every gallows mapped by MAPS (benches by their gallows), then:
          (a) the border of paragraph_unit (gallows, in one paragraph minus across, above each pair's own page);
          (b) the share of the first lines' remapped words (those with p / f) that are words of the book outside the
              first lines, of the rest of their page, of the rest of their paragraph, before and after the mapping;
          (c) the gallows shares of the first lines against the rest of the paragraphs (total variation), before
              and after; the run of e beside (no mapping touches it).
Controls  (i) the same mapping on the words with p / f of the other lines of a paragraph (it should not make them more
          a book's words); (ii) a plant: every paragraph's first line replaced by an ordinary line of its own page
          with k -> p, t -> f at PLANT_HOLD (an ordinary line written with p / f), (iii) the same with a line of a
          page of another hand (other content). Mapped back, (ii) must lose the border and gain words of its page;
          (iii) gains words of the book but not of its page.
(3) left  after the mapping, the first line against the second line of the paragraph: units a word, words a line, the
          first word's first unit (an extra sign: one of the line-start signs), the last word ending in `m`, the
          prefix before the gallows, ch / sh.
(4) by    A and B, hands 1 to 3: for words with p and words with f apart, the share that become book words under
          p -> k, p -> t, f -> t, f -> k.
(5) f66r  the first lines of its five paragraphs before and after, and which words become words of the page.
Registered with box.control before any measurement.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_first_line_map.py > results/2026-11-24_paragraph_unit/first_line_map_run.txt
"""

from __future__ import annotations

import sys
import random
import collections
from dataclasses import replace

import numpy as np

from box import control
from box import sources

import meze_line_state as state_probe
import meze_line_centre as centre_probe
import meze_paragraph_unit as paragraph_probe

SEED = 20261124
PLANT_HOLD = 0.8
MAPS = {
    "p>k f>t": {"p": "k", "f": "t", "cph": "ckh", "cfh": "cth"},
    "p>t f>k": {"p": "t", "f": "k", "cph": "cth", "cfh": "ckh"},
    "p>k f>t, benches kept": {"p": "k", "f": "t"},
}
MAIN = "p>k f>t"
PF = {"p", "f", "cph", "cfh"}
PREDICTION = """\
(a) p>k f>t takes away most of the border (+0.0385 to under +0.015) and p>t f>k less.
(b) the first lines' words with p / f become words of the book outside the first lines more often after p>k f>t than
    before (most of them are not book words before), and more than under p>t f>k; the same mapping on the other lines
    does not raise their share.
(c) the first lines' gallows shares come near the rest's after the mapping.
(ii) the plant of an ordinary line written with p / f loses its border and gains its page's words; (iii) gains the book's
    words, not its page's.
(3) after the mapping the first line is still longer in units a word and starts with an extra sign more often.
(4) in A f>t maps to book words more often than in B."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(
        control.Check("plant ordinary line, border gone", ("plant own page",), "|z| < 3", "at least 0.8"),
        control.Check("middle lines, no gain", ("middle lines",), "gain <= 0", "every"),
    ),
    power=None,
    show=("value", "z"),
    prediction=PREDICTION,
    changes="the border is paragraph_unit's measure",
)
Line = centre_probe.Line


def main() -> None:
    run = control.Control("first_line_map", RULE, mapped_share, SEED, None, __file__)
    print(
        run.header(sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(["f66r"])))),
        flush=True,
    )
    rng = random.Random(SEED)
    zl = centre_probe.lines_of("zl", None, None)
    pages = list(sources.pages("zl"))
    language = {page.name: page.language for page in pages}
    hand = {page.name: page.hand for page in pages}
    texts = {
        "ZL all": zl,
        "ZL A": [l for l in zl if language.get(l.page) == "A"],
        "ZL B": [l for l in zl if language.get(l.page) == "B"],
    }
    for h in ("1", "2", "3"):
        texts[f"ZL hand {h}"] = [l for l in zl if hand.get(l.page) == h]
    book = collections.Counter(w for l in zl if not l.first_of_paragraph for w in l.words)

    print("\n(2) controls first")
    own, other = plants(zl, hand, rng)
    for name, text in (
        ("plant: an ordinary line of its own page with p / f", own),
        ("plant: a line of another hand's page with p / f", other),
    ):
        print(
            describe_text(
                name, text, collections.Counter(w for l in text if not l.first_of_paragraph for w in l.words)
            ),
            flush=True,
        )
    print(describe_middle("middle lines of ZL, the same mapping", zl, book), flush=True)

    print("\n(1) the first lines of ZL mapped")
    for name, text in texts.items():
        print(describe_text(name, text, book), flush=True)

    print("\n(3) what is left: the first line against the second line of the paragraph, after p>k f>t")
    for name in ("ZL all", "ZL A", "ZL B"):
        print(describe_left(name, texts[name]), flush=True)

    print("\n(4) by language and hand: the share of words with p and with f that are book words under each mapping")
    for name, text in texts.items():
        print(describe_by_letter(name, text, book), flush=True)

    print("\n(5) f66r")
    print(describe_f66r(zl))


def mapped(word: tuple[str, ...], mapping: dict[str, str]) -> tuple[str, ...]:
    return tuple(mapping.get(u, u) for u in word)


def remap_first_lines(lines: list[Line], mapping: dict[str, str]) -> list[Line]:
    return [replace(l, words=tuple(mapped(w, mapping) for w in l.words)) if l.first_of_paragraph else l for l in lines]


def mapped_share(
    lines: list[Line], vocabulary: collections.Counter, mapping: dict[str, str], first: bool = True
) -> tuple[float, float, int]:
    """
    Of the words with p / f in the first lines (first=False: in the other lines, their own line's words taken out of the
    vocabulary), the share that are words of `vocabulary` before and after the mapping.
    """
    before = after = n = 0
    for l in lines:
        if l.first_of_paragraph != first:
            continue
        own = collections.Counter(l.words) if not first else collections.Counter()
        for w in l.words:
            if PF & set(w):
                m = mapped(w, mapping)
                n += 1
                before += vocabulary[w] - own[w] > 0
                after += vocabulary[m] - own[m] > 0
    return before / max(1, n), after / max(1, n), n


def page_and_paragraph_share(lines: list[Line], mapping: dict[str, str]) -> tuple[float, float, float, float]:
    """The same share against the rest of each page and of each paragraph (the line itself out), before and after."""
    out = np.zeros(4)
    n = 0
    for page_lines in centre_probe.by_page(lines).values():
        rest_page = collections.Counter(w for l in page_lines if not l.first_of_paragraph for w in l.words)
        for paragraph in paragraph_probe.paragraphs_of(page_lines):
            rest_para = collections.Counter(w for l in paragraph[1:] for w in l.words)
            for w in paragraph[0].words:
                if PF & set(w):
                    m = mapped(w, mapping)
                    out += (rest_page[w] > 0, rest_page[m] > 0, rest_para[w] > 0, rest_para[m] > 0)
                    n += 1
    return tuple(out / max(1, n))


def gallows_tvd(lines: list[Line]) -> tuple[float, float]:
    """Total variation of the gallows shares (and of the runs) of the first lines against the other lines."""
    first, rest = collections.Counter(), collections.Counter()
    first_run, rest_run = collections.Counter(), collections.Counter()
    for l in lines:
        for w in l.words:
            g = paragraph_probe.gallows_value(w, "gallows")
            r = paragraph_probe.gallows_value(w, "erun")
            if g is not None:
                (first if l.first_of_paragraph else rest)[g] += 1
            if r is not None:
                (first_run if l.first_of_paragraph else rest_run)[r] += 1
    return tvd(first, rest), tvd(first_run, rest_run)


def tvd(a: collections.Counter, b: collections.Counter) -> float:
    na, nb = sum(a.values()) or 1, sum(b.values()) or 1
    return 0.5 * sum(abs(a[k] / na - b[k] / nb) for k in set(a) | set(b))


def describe_text(name: str, lines: list[Line], book: collections.Counter) -> str:
    diff, z, _ = paragraph_probe.border_difference(lines, "gallows")
    g, r = gallows_tvd(lines)
    rows = [
        f"  {name}: border {diff:+.4f} (z {z:+.1f}); first lines against the rest: gallows total variation {g:.3f}, runs {r:.3f}"
    ]
    for label, mapping in MAPS.items():
        text = remap_first_lines(lines, mapping)
        d, zz, _ = paragraph_probe.border_difference(text, "gallows")
        gg, _ = gallows_tvd(text)
        before, after, n = mapped_share(lines, book, mapping)
        pb, pa, qb, qa = page_and_paragraph_share(lines, mapping)
        rows.append(
            f"    {label:22s} border {d:+.4f} (z {zz:+.1f}); gallows total variation {gg:.3f}; the {n} words with p / f, book words {before:.3f} -> {after:.3f},"
            f" of the rest of the page {pb:.3f} -> {pa:.3f}, of the rest of the paragraph {qb:.3f} -> {qa:.3f}"
        )
    return "\n".join(rows)


def describe_middle(name: str, lines: list[Line], book: collections.Counter) -> str:
    rows = [f"  {name}:"]
    for label, mapping in MAPS.items():
        before, after, n = mapped_share(lines, book, mapping, first=False)
        rows.append(
            f"    {label:22s} the {n} words with p / f of the other lines, book words {before:.3f} -> {after:.3f} (gain {after - before:+.3f})"
        )
    first_before, first_after, _ = mapped_share(lines, book, MAPS[MAIN])
    rows.append(
        f"    beside: the first lines under {MAIN} {first_before:.3f} -> {first_after:.3f} (gain {first_after - first_before:+.3f})"
    )
    return "\n".join(rows)


def plants(lines: list[Line], hand: dict[str, str], rng: random.Random) -> tuple[list[Line], list[Line]]:
    """(module, Controls (ii), (iii)): every first line replaced by an ordinary line written with p for k and f for t."""
    to_pf = {"k": "p", "t": "f", "ckh": "cph", "cth": "cfh"}
    middle_by_page = collections.defaultdict(list)
    for l in lines:
        if not l.first_of_paragraph:
            middle_by_page[l.page].append(l)
    pages = list(middle_by_page)
    out = ([], [])
    for line in lines:
        if not line.first_of_paragraph:
            out[0].append(line)
            out[1].append(line)
            continue
        own_page = middle_by_page.get(line.page) or middle_by_page[pages[0]]
        others = [p for p in pages if hand.get(p) != hand.get(line.page)] or pages
        foreign = middle_by_page[rng.choice(others)]
        for k, source in enumerate((rng.choice(own_page), rng.choice(foreign))):
            words = tuple(tuple(to_pf.get(u, u) if rng.random() < PLANT_HOLD else u for u in w) for w in source.words)
            out[k].append(replace(line, words=words))
    return out


def describe_left(name: str, lines: list[Line]) -> str:
    text = remap_first_lines(lines, MAPS[MAIN])
    starts = {"d", "s", "y", "o", "t", "p", "q"}
    rows = {"first": [], "second": []}
    for paragraph in paragraph_probe.paragraphs_of(text):
        for kind, line in (("first", paragraph[0]), ("second", paragraph[1] if len(paragraph) > 1 else None)):
            if line is None:
                continue
            words = line.words
            rows[kind].append(
                (
                    np.mean([len(w) for w in words]),
                    len(words),
                    words[0][0],
                    "".join(words[-1]).endswith(("m", "g")) or words[-1][-1] == "am",
                    centre_probe.value(words[1], "prefix") if len(words) > 1 else None,
                    np.mean(["ch" in w or "sh" in w for w in words]),
                )
            )
    out = [f"  {name}:"]
    for kind, values in rows.items():
        first_units = collections.Counter(v[2] for v in values)
        prefixes = collections.Counter(v[4] for v in values if v[4] is not None)
        out.append(
            f"    {kind:6s} line ({len(values)}): units a word {np.mean([v[0] for v in values]):.2f}, words {np.mean([v[1] for v in values]):.1f}, the last word ends in m {np.mean([v[3] for v in values]):.3f},"
            f" words with ch / sh {np.mean([v[5] for v in values]):.3f}; first units of its first word "
            + " ".join(f"{u} {n / len(values):.2f}" for u, n in first_units.most_common(7))
            + "; prefix of its second word "
            + " ".join(f"{u} {n / max(1, sum(prefixes.values())):.2f}" for u, n in prefixes.most_common(5))
        )
    return "\n".join(out)


def describe_by_letter(name: str, lines: list[Line], book: collections.Counter) -> str:
    cells = []
    for letter, options in (("p", ("k", "t")), ("f", ("t", "k"))):
        words = [w for l in lines if l.first_of_paragraph for w in l.words if letter in w or f"c{letter}h" in w]
        if not words:
            continue
        shares = []
        for target in options:
            mapping = {letter: target, f"c{letter}h": f"c{target}h"}
            shares.append(f"{letter}>{target} {np.mean([book[mapped(w, mapping)] > 0 for w in words]):.3f}")
        cells.append(
            f"words with {letter} ({len(words)}): as they are {np.mean([book[w] > 0 for w in words]):.3f}, "
            + ", ".join(shares)
        )
    return f"  {name}: " + "; ".join(cells)


def describe_f66r(zl: list[Line]) -> str:
    lines = centre_probe.lines_of("remotefox", ("f66r",), None)
    page = collections.Counter(w for l in lines if not l.first_of_paragraph for w in l.words)
    book = collections.Counter(w for l in zl if not l.first_of_paragraph for w in l.words)
    out = []
    for paragraph in paragraph_probe.paragraphs_of(lines):
        first = paragraph[0]
        after = [mapped(w, MAPS[MAIN]) for w in first.words]
        became = [
            ("".join(a), "page" if page[a] else "book")
            for w, a in zip(first.words, after)
            if a != w and (page[a] or book[a])
        ]
        out.append(f"  {first.locus}  before: " + " ".join("".join(w) for w in first.words))
        out.append(f"  {' ' * len(first.locus)}  after:  " + " ".join("".join(w) for w in after))
        out.append(
            f"  {' ' * len(first.locus)}  become words of the page / book: "
            + (", ".join(f"{w} ({where})" for w, where in became) or "none")
        )
    return "\n".join(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
