"""
Three more tests proposed by the grammar synthesis (docs/gramatika/SYNTEZA.md, section 7, 2 Oct 2026).

T4. Does the ending say where a word belongs, or is it only the seam? Fact G3 split by side. Every frequent
word type gets two vectors (PPMI over frequent word types): the words standing left of it and the words
standing right of it, inside a line. Mean cosine of pairs of types with the same ending and a different core,
divided by the mean cosine of pairs sharing neither. A second ratio holds the beginning of the word fixed
(pairs with the same prefix and first core glyph: same ending against different ending), because the left
neighbour sees the beginning through the seam. Controls: words shuffled inside the page among places of the
same kind (first, inner, last word of a line); the shuffled text with a planted rule "the ending picks the
first core glyph of the word before it"; real texts from period/ (ending = last two letters).

T4b. The same question in bits, with more power. What the ending of a word says about the word before it once
the beginning of the word itself is known (the seam runs from the end of a word into the beginning of the
next, so the beginning carries all of it); the seam itself (ending against the beginning of the next word)
stands beside it. Plug-in conditional information; the control permutes endings among the words of the same
page with the same beginning, which keeps the seam and the page and breaks everything else. Two more columns:
the same number with the whole word up to its ending held fixed (a seam reaching deeper than the first core
glyph), and the same number for words two places apart (a habit of the line instead of a relation of
neighbours).

T5. Is d one layer in A and B? Per page (paragraph text): free d-words standing after a word (daiin, dain, dy,
dar, dal, dol, dor, dam) and attached ones (X + e/o + d + the same endings) per 100 words. Pages are ordered
by the cho/che switch, counted only on words that are in neither group. Controls: a simulation where every
page has the same total and only splits it differently (how flat the sum would be); how often the word before
a free d-word ends in o or e against the page shuffle; correlation of free and attached across pages inside
a fifth of the switch against a permutation.

T6. Does a base form keep to one entry? Recipe section, paragraphs. Base form as in T3 (qo-/o- cut before a
gallows, line-initial letter cut, k/t/p/f, ch/sh and ckh/cth merged, -ain/-aiin, -m to -l, -y/-ey/-eey). Count
(paragraph, form) pairs where the form stands on at least two lines of the paragraph and is absent from the
paragraphs next to it on the page. Controls: words shuffled in the page, lines shuffled in the page, the
paragraph borders rotated along the lines, the order of paragraphs shuffled; the line-shuffled text with a
planted word in a share of the paragraphs; two period texts with real entries.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/grammar_tests2.py
"""

from __future__ import annotations

import re
import random
import numpy as np
from pathlib import Path
from q_marker import LOCUS
from label_pages import read
from word_parts import split
from lm_gain import read_text
from q_marker import PAGE_VAR
from collections import Counter
from q_marker import PAGE_HEADER

SHUFFLES = 30
TYPES = 600
MINIMUM = 8
SAMPLE = 25_000
GROUPS = 14
GALLOWS = ("k", "t", "p", "f")
D_END = "(y|ai+n|ar|al|ol|or|am)"
FREE = re.compile(f"d{D_END}")
ATTACHED = re.compile(f"(.+)(e|o)d{D_END}")
MERGE = {"t": "k", "p": "k", "f": "k", "sh": "ch", "cth": "ckh", "cph": "ckh", "cfh": "ckh", "m": "l"}
ENTRIES = ("latin_herbarium_egerton747", "latin_platearius_practica")


def main() -> None:
    pages = read()
    language = languages()
    affinity(pages, language)
    layer(pages, language)
    entries(pages)


def languages() -> dict[str, str]:
    out = {}
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            out[header.group(1)] = dict(PAGE_VAR.findall(header.group(2))).get("L", "?")
    return out


def paragraph_starts() -> set[str]:
    out = set()
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        locus = LOCUS.match(raw)
        if locus and ("<%>" in locus.group(6) or locus.group(3) in "@*"):
            out.add(f"{locus.group(1)}.{locus.group(2)}")
    return out


def affinity(pages: dict, language: dict) -> None:
    print(f"  T4: cosine of contexts, same ending / nothing shared; real, then mean and sd of {SHUFFLES} page shuffles")
    print(f"     {'':<28}{'left':>22}{'right':>22}{'left, same start':>24}{'right, same start':>24}   types")
    for name in ("B", "A"):
        text = [[line.words for line in page.lines if line.kind.startswith("P") and len(line.words) > 1] for page in pages.values() if language[page.name] == name]
        row(f"Voynich {name}", text, glyph_keys, SHUFFLES)
        rng = random.Random(11)
        base = mixed(text, rng)
        for share in (0.1, 0.3):
            row(f"  shuffled {name} + plant {share}", planted(base, share, rng), glyph_keys, 0)
    for name in period_texts():
        words = read_text(name)[:SAMPLE]
        lines = [words[i : i + 10] for i in range(0, len(words), 10)]
        row(name[:27], [lines[i : i + 30] for i in range(0, len(lines), 30)], letter_keys, 5)
    print(f"\n  T4b: what the ending says about a neighbour, in thousandths of a bit: real (permuted mean ± sd)")
    print(f"     {'':<28}{'prev ending':>16}{'prev ending | start':>22}{'prev ending | stem':>22}{'two places apart':>22}{'prev core | start':>22}{'next start (seam)':>20}")
    for name in ("B", "A"):
        text = [[line.words for line in page.lines if line.kind.startswith("P") and len(line.words) > 1] for page in pages.values() if language[page.name] == name]
        bits(f"Voynich {name}", text, glyph_keys, SHUFFLES)
        rng = random.Random(11)
        base = mixed(text, rng)
        bits(f"  shuffled {name}", base, glyph_keys, SHUFFLES)
        for share in (0.1, 0.3):
            bits(f"  shuffled {name} + plant {share}", planted(base, share, rng), glyph_keys, SHUFFLES)
    for name in period_texts():
        words = read_text(name)[:SAMPLE]
        lines = [words[i : i + 10] for i in range(0, len(words), 10)]
        bits(name[:27], [lines[i : i + 30] for i in range(0, len(lines), 30)], letter_keys, 5)


def row(name: str, text: list, keys, shuffles: int) -> None:
    index, masks = prepare(text, keys)
    real = ratios(text, index, masks)
    rng = random.Random(7)
    runs = [ratios(mixed(text, rng), index, masks) for _ in range(shuffles)]
    cells = []
    for key in (("left", "plain"), ("right", "plain"), ("left", "start"), ("right", "start")):
        null = f" ({np.mean([r[key] for r in runs]):.2f} ± {np.std([r[key] for r in runs]):.2f})" if runs else ""
        cells.append(f"{real[key]:.2f}{null}")
    print(f"     {name:<28}{cells[0]:>22}{cells[1]:>22}{cells[2]:>24}{cells[3]:>24}   {len(index)}")


def bits(name: str, text: list, keys, shuffles: int) -> None:
    parts = {w: keys(w) for page in text for line in page for w in line}
    kept = {}
    for i, limit in ((0, 30), (1, 15), (2, 20), (4, 80)):
        values = Counter((p[i][:1] if i == 1 else p[i]) for page in text for line in page for p in (parts[w] for w in line))
        kept[i] = {v for v, _ in values.most_common(limit)}

    def cut(word, i: int):
        value = parts[word][i][:1] if i == 1 else parts[word][i]
        return value if value in kept[i] else "other"

    def columns(distance: int) -> dict:
        rows = [(n, cut(a, 1), cut(a, 2), cut(b, 0), cut(b, 2), cut(b, 4)) for n, page in enumerate(text) for line in page for a, b in zip(line, line[distance:])]
        names = ("page", "core_a", "end_a", "start_b", "end_b", "stem_b")
        out = {name: list(column) for name, column in zip(names, zip(*rows))}
        out["none"] = [0] * len(rows)
        out["group"] = list(zip(out["page"], out["start_b"]))
        return out

    near, far = columns(1), columns(2)
    tests = [(near["end_b"], near["end_a"], near["none"], near["page"]), (near["end_b"], near["end_a"], near["start_b"], near["group"])]
    tests += [(near["end_b"], near["end_a"], near["stem_b"], list(zip(near["page"], near["stem_b"]))), (far["end_b"], far["end_a"], far["start_b"], far["group"])]
    tests += [(near["end_b"], near["core_a"], near["start_b"], near["group"]), (near["end_a"], near["start_b"], near["none"], near["page"])]
    rng = random.Random(17)
    cells = []
    for target, other, given, group in tests:
        real = information(target, other, given)
        places = {}
        for i, g in enumerate(group):
            places.setdefault(g, []).append(i)
        null = []
        for _ in range(shuffles):
            copy = list(target)
            for found in places.values():
                values = [target[i] for i in found]
                rng.shuffle(values)
                for i, value in zip(found, values):
                    copy[i] = value
            null.append(information(copy, other, given))
        cells.append(f"{1000 * real:.0f} ({1000 * np.mean(null):.0f} ± {1000 * np.std(null):.0f})")
    print(f"     {name:<28}{cells[0]:>16}{cells[1]:>22}{cells[2]:>22}{cells[3]:>22}{cells[4]:>22}{cells[5]:>20}")


def information(a: list, b: list, c: list) -> float:
    def entropy(items) -> float:
        counts = np.array(list(Counter(items).values()), dtype=float)
        share = counts / counts.sum()
        return float(-(share * np.log2(share)).sum())

    return entropy(zip(a, c)) + entropy(zip(b, c)) - entropy(zip(a, b, c)) - entropy(c)


def glyph_keys(word: tuple) -> tuple:
    prefix, core, ending = split(word)
    return prefix + core[:1], core, ending, bool(ending), prefix + core


def letter_keys(word: str) -> tuple:
    return word[:2], word[:-2], word[-2:], len(word) > 3, word[:-2]


def prepare(text: list, keys) -> tuple[dict, dict]:
    counts = Counter(w for page in text for line in page for w in line)
    types = [w for w, n in counts.most_common(TYPES) if n >= MINIMUM]
    parts = [keys(w) for w in types]
    size = len(types)
    table = {name: np.array([[a[i] == b[i] for b in parts] for a in parts]) for i, name in enumerate(("start", "core", "ending"))}
    valid = np.array([p[3] for p in parts])
    pair = np.triu(np.ones((size, size), dtype=bool), 1) & valid[:, None] & valid[None, :]
    masks = {
        "plain": (pair & table["ending"] & ~table["core"], pair & ~table["ending"] & ~table["core"]),
        "start": (pair & table["start"] & table["ending"], pair & table["start"] & ~table["ending"]),
    }
    return {w: i for i, w in enumerate(types)}, masks


def ratios(text: list, index: dict, masks: dict) -> dict:
    left = np.zeros((len(index), len(index)))
    for page in text:
        for line in page:
            ids = [index.get(w, -1) for w in line]
            for a, b in zip(ids, ids[1:]):
                if a >= 0 and b >= 0:
                    left[b, a] += 1
    out = {}
    for side, table in (("left", left), ("right", left.T)):
        expected = np.outer(table.sum(1), table.sum(0)) / table.sum()
        with np.errstate(divide="ignore", invalid="ignore"):
            ppmi = np.where(table > 0, np.maximum(np.log(table / expected), 0), 0)
        norm = np.linalg.norm(ppmi, axis=1)
        unit = ppmi / np.where(norm > 0, norm, 1)[:, None]
        cosine = unit @ unit.T
        for name, (same, other) in masks.items():
            out[side, name] = cosine[same].mean() / cosine[other].mean()
    return out


def mixed(text: list, rng: random.Random) -> list:
    """
    Words shuffled inside a page among places of the same kind: first, inner or last word of a line.
    """
    out = []
    for page in text:
        copy = [list(line) for line in page]
        for kind in range(3):
            cells = [(n, i) for n, line in enumerate(copy) for i in range(len(line)) if (0 if i == 0 else 2 if i == len(line) - 1 else 1) == kind]
            words = [copy[n][i] for n, i in cells]
            rng.shuffle(words)
            for (n, i), word in zip(cells, words):
                copy[n][i] = word
        out.append(copy)
    return out


def planted(text: list, share: float, rng: random.Random) -> list:
    """
    The ending of a word picks the first core glyph of the word before it, in the given share of places.
    """
    endings = sorted({split(w)[2] for page in text for line in page for w in line})
    heads = [h for h, _ in Counter(split(w)[1][:1] for page in text for line in page for w in line).most_common(4)]
    wanted = {e: heads[i % len(heads)] for i, e in enumerate(endings)}
    out = []
    for page in text:
        copy = [list(line) for line in page]
        cells = {}
        for n, line in enumerate(copy):
            for i, word in enumerate(line):
                cells.setdefault(split(word)[1][:1], []).append((n, i))
        for n, line in enumerate(copy):
            for i in range(1, len(line)):
                found = cells.get(wanted[split(line[i])[2]])
                if rng.random() < share and found:
                    m, j = rng.choice(found)
                    if split(copy[m][j])[1][:1] == wanted[split(line[i])[2]] and (m, j) != (n, i):
                        copy[m][j], line[i - 1] = line[i - 1], copy[m][j]
        out.append(copy)
    return out


def period_texts() -> list[str]:
    names = sorted(p.stem for p in Path("period").glob("*.txt") if "_" in p.stem and p.stem.split("_")[0] != "MANIFEST")
    groups = [g for g, _ in Counter(n.split("_")[0] for n in names).most_common()]
    out = []
    for group in groups:
        found = next((n for n in names if n.split("_")[0] == group and Path(f"period/{n}.txt").stat().st_size > 5 * SAMPLE and len(read_text(n)) >= SAMPLE), None)
        if found:
            out.append(found)
        if len(out) == GROUPS:
            break
    return out


def layer(pages: dict, language: dict) -> None:
    rows = []
    before = Counter()
    for page in pages.values():
        lines = [["".join(w) for w in line.words] for line in page.lines if line.kind.startswith("P") and line.words]
        size = sum(len(line) for line in lines)
        if size < 60:
            continue
        counts = Counter()
        for line, original in zip(lines, (line.words for line in page.lines if line.kind.startswith("P") and line.words)):
            for i, (word, glyphs) in enumerate(zip(line, original)):
                kind = d_kind(word, glyphs)
                if kind == "free":
                    kind = "free" if i else "free first"
                    if i:
                        before["o/e" if line[i - 1][-1] in "oe" else "other"] += 1
                if kind:
                    counts[kind] += 1
                else:
                    counts["che"] += word.count("che")
                    counts["cho"] += word.count("cho")
        if counts["che"] + counts["cho"] < 5:
            continue
        rows.append({"page": page, "size": size, "switch": counts["che"] / (counts["che"] + counts["cho"]), **{k: counts[k] for k in ("free", "free first", "att o", "att e", "other d")}})
    rows.sort(key=lambda r: r["switch"])
    print(f"\n  T5: d-words per 100 words of paragraph text, {len(rows)} pages in fifths by the cho/che switch (share of che, counted without d-words)")
    print(f"     {'fifth':<8}{'switch':>14}{'pages A/B':>11}{'words':>8}{'free':>8}{'X-od…':>8}{'X-ed…':>8}{'free+att':>10}{'free 1st':>10}{'other X-d…':>12}")
    fifths = [rows[i * len(rows) // 5 : (i + 1) * len(rows) // 5] for i in range(5)]
    groups = [(f"{i + 1}", group) for i, group in enumerate(fifths)] + [(f"lang {name}", [r for r in rows if language[r["page"].name] == name]) for name in ("A", "B")]
    groups += [(f"hand {hand}", [r for r in rows if r["page"].hand == hand]) for hand in "12345"]
    for name, group in groups:
        size = sum(r["size"] for r in group)
        rate = {k: 100 * sum(r[k] for r in group) / size for k in ("free", "free first", "att o", "att e", "other d")}
        span = f"{group[0]['switch']:.2f}-{group[-1]['switch']:.2f}" if name.isdigit() else f"{np.median([r['switch'] for r in group]):.2f}"
        mix = f"{sum(language[r['page'].name] == 'A' for r in group)}/{sum(language[r['page'].name] == 'B' for r in group)}"
        print(f"     {name:<8}{span:>14}{mix:>11}{size:>8}{rate['free']:>8.2f}{rate['att o']:>8.2f}{rate['att e']:>8.2f}{rate['free'] + rate['att o'] + rate['att e']:>10.2f}{rate['free first']:>10.2f}{rate['other d']:>12.2f}")

    def total(group: list, keys: tuple) -> float:
        return sum(r[k] for r in group for k in keys) / sum(r["size"] for r in group)

    both = ("free", "att o", "att e")
    observed = total(fifths[4], both) / total(fifths[0], both)
    rng = np.random.default_rng(3)
    pooled = total(rows, both)
    simulated = []
    for _ in range(500):
        draw = {id(r): rng.binomial(r["size"], pooled) for r in rows}
        simulated.append(sum(draw[id(r)] for r in fifths[4]) / sum(r["size"] for r in fifths[4]) / (sum(draw[id(r)] for r in fifths[0]) / sum(r["size"] for r in fifths[0])))
    print(f"     free + attached, last fifth / first fifth: {observed:.2f}; if every page had the same total (500 simulations): {np.percentile(simulated, 2.5):.2f}-{np.percentile(simulated, 97.5):.2f}")
    switch = np.array([r["switch"] for r in rows])
    for name, keys in (("free", ("free",)), ("attached", ("att o", "att e")), ("free + attached", both), ("free + attached + free first", both + ("free first",))):
        values = np.array([sum(r[k] for k in keys) / r["size"] for r in rows])
        print(f"     correlation with the switch across pages (ranks): {name:<30}{rank_correlation(switch, values):+.2f}")

    free = [np.array([r["free"] / r["size"] for r in group]) for group in fifths]
    attached = [np.array([(r["att o"] + r["att e"]) / r["size"] for r in group]) for group in fifths]
    real = np.mean([rank_correlation(f, a) for f, a in zip(free, attached)])
    null = [np.mean([rank_correlation(f, rng.permutation(a)) for f, a in zip(free, attached)]) for _ in range(500)]
    print(f"     free against attached across pages inside a fifth (mean rank correlation): {real:+.2f}; pages permuted: {np.mean(null):+.2f} ± {np.std(null):.2f}; a spilling layer needs a clearly negative number")

    text = [[line.words for line in page.lines if line.kind.startswith("P") and line.words] for page in pages.values()]
    mix_rng = random.Random(5)
    shares = []
    for _ in range(SHUFFLES):
        count = Counter()
        for page in mixed(text, mix_rng):
            for line in page:
                words = ["".join(w) for w in line]
                for i in range(1, len(words)):
                    if FREE.fullmatch(words[i]):
                        count[words[i - 1][-1] in "oe"] += 1
        shares.append(count[True] / (count[True] + count[False]))
    print(f"     word before a free d-word ends in o or e: {before['o/e'] / sum(before.values()):.3f} of {sum(before.values())}; page shuffle {np.mean(shares):.3f} ± {np.std(shares):.3f}")
    for name in ("A", "B"):
        chosen = [r for r in rows if language[r["page"].name] == name]
        ends = Counter()
        for r in chosen:
            for line in r["page"].lines:
                if line.kind.startswith("P"):
                    words = ["".join(w) for w in line.words]
                    ends.update((words[i - 1][-1] in "oe", bool(FREE.fullmatch(words[i]))) for i in range(1, len(words)))
        print(f"     language {name}: words ending in o or e are followed by a free d-word in {ends[True, True] / (ends[True, True] + ends[True, False]):.3f} ({ends[True, True] + ends[True, False]} places), other words in {ends[False, True] / (ends[False, True] + ends[False, False]):.3f}")


def d_kind(word: str, glyphs: tuple) -> str:
    if FREE.fullmatch(word):
        return "free"
    _, core, ending = split(glyphs)
    rest = "".join(core + ending)
    found = ATTACHED.fullmatch(rest)
    if found:
        return f"att {found.group(2)}"
    if re.fullmatch(f".+d{D_END}", rest):
        return "other d"
    return ""


def rank_correlation(a: np.ndarray, b: np.ndarray) -> float:
    if len(a) < 3 or np.std(a) == 0 or np.std(b) == 0:
        return 0.0
    return float(np.corrcoef(np.argsort(np.argsort(a)), np.argsort(np.argsort(b)))[0, 1])


def base(word: tuple, first: bool) -> str:
    prefix, core, ending = split(word)
    if prefix in (("q", "o"), ("o",), ("q",)) and core[:1] and core[0] in GALLOWS:
        prefix = ()
    if first and ((prefix in (("y",), ("d",), ("s",)) and core[:1] in (("ch",), ("sh",))) or (prefix == ("o",) and core[:1] == ("l",))):
        prefix = ()
    if ending in (("e", "y"), ("e", "e", "y")):
        ending = ("y",)
    glyphs = [MERGE.get(g, g) for g in prefix + core + ending]
    return "".join("ii" if g.startswith("i") else g for g in glyphs)


def entries(pages: dict) -> None:
    starts = paragraph_starts()
    print(f"\n  T6: (paragraph, word) pairs where the word stands on two or more lines of the paragraph and in no neighbouring paragraph of the page; in brackets paragraphs with such a word; controls: mean ± sd of {SHUFFLES * 2} runs")
    for name, form in (("base forms", base), ("raw words", lambda w, first: "".join(w))):
        text = []
        for page in pages.values():
            if page.section != "S":
                continue
            paragraphs = []
            for line in page.lines:
                if not line.kind.startswith("P") or not line.words:
                    continue
                if line.locus in starts or not paragraphs:
                    paragraphs.append([])
                paragraphs[-1].append([form(w, i == 0) for i, w in enumerate(line.words)])
            if len(paragraphs) > 1:
                text.append(paragraphs)
        report(f"recipes, {name}", text)
        if form is base:
            rng = random.Random(9)
            flat = [reshaped(page, rng, "lines") for page in text]
            for share in (0.1, 0.25, 0.5):
                report(f"  lines shuffled + plant in {share:.0%}", [topic(page, share, rng) for page in flat])
    for name in ENTRIES:
        raw = [re.findall(r"[^\W\d_]+", p.lower()) for p in Path(f"period/{name}.txt").read_text().split("\n") if p.strip()]
        paragraphs = [[p[i : i + 10] for i in range(0, len(p), 10)] for p in raw if 20 <= len(p) <= 150][:400]
        report(name[:30], [paragraphs[i : i + 8] for i in range(0, len(paragraphs), 8)])


def report(name: str, text: list) -> None:
    real = bound(text)
    count = sum(len(page) for page in text)
    lines = sum(len(p) for page in text for p in page)
    print(f"     {name:<34}{real[0]:>5} ({real[1]} of {count} paragraphs, {lines} lines)")
    for kind in ("words", "lines", "borders", "order"):
        rng = random.Random(13)
        runs = [bound([reshaped(page, rng, kind) for page in text]) for _ in range(SHUFFLES * 2)]
        values = [r[0] for r in runs]
        print(f"        {kind + ' shuffled' if kind != 'borders' else 'borders rotated':<31}{np.mean(values):>7.1f} ± {np.std(values):.1f}   z {(real[0] - np.mean(values)) / max(np.std(values), 1e-9):+.1f}   higher in {sum(v >= real[0] for v in values)} of {len(values)}")


def bound(text: list) -> tuple[int, int]:
    pairs = 0
    hit = 0
    for page in text:
        words = [set(w for line in p for w in line) for p in page]
        for i, paragraph in enumerate(page):
            around = set().union(*(words[j] for j in (i - 1, i + 1) if 0 <= j < len(page)))
            found = sum(1 for w, n in Counter(w for line in paragraph for w in set(line)).items() if n > 1 and w not in around)
            pairs += found
            hit += found > 0
    return pairs, hit


def reshaped(page: list, rng: random.Random, kind: str) -> list:
    if kind == "order":
        return rng.sample(page, len(page))
    lines = [list(line) for p in page for line in p]
    if kind == "words":
        words = [w for line in lines for w in line]
        rng.shuffle(words)
        lines = [[words.pop() for _ in line] for line in lines]
    elif kind == "lines":
        rng.shuffle(lines)
    elif len(lines) > 1:
        shift = rng.randrange(1, len(lines))
        lines = lines[shift:] + lines[:shift]
    lengths = iter([len(p) for p in page])
    out = []
    for length in lengths:
        out.append(lines[:length])
        lines = lines[length:]
    return out


def topic(page: list, share: float, rng: random.Random) -> list:
    """
    In the given share of paragraphs a word that stands once on the page is written into a second line.
    """
    counts = Counter(w for p in page for line in p for w in line)
    out = [[list(line) for line in p] for p in page]
    for paragraph in out:
        once = [(n, w) for n, line in enumerate(paragraph) for w in line if counts[w] == 1]
        if len(paragraph) < 2 or not once or rng.random() >= share:
            continue
        n, word = rng.choice(once)
        other = rng.choice([m for m in range(len(paragraph)) if m != n])
        paragraph[other][rng.randrange(len(paragraph[other]))] = word
    return out


if __name__ == "__main__":
    main()
