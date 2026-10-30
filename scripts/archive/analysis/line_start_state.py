"""
The setting of a line from its start: can a reader who opens the book anywhere learn the wheel's setting at the start
of a line from the text? (RemoteFox, 22 Oct 2026: the owner had the book read to him, five scribes read it; whoever
opens the book at a page must set the wheel there.) A property of the MANUSCRIPT, a condition of the sieve of machines.

Question  does the first unit of a line (or the extra glyph in front of its first word, I99, the letters layer of
          corpus.py) carry information about the REST of the line beyond what the seam and the place in the line
          give? A line written from one setting fixed by its start ties its first unit to the pieces of all its words.
X         first: the first coarse symbol of the line's first word as written (the extra glyph kept); letter: only the
          lines whose first word carries an extra glyph by the letters rule, X = that glyph.
Rest      w2: the first symbol of the second word (next to the seam); first3: the first symbols of the words from the
          third on, pooled; all3: every symbol of the words from the third on, pooled (the whole line).
Measure   mutual information I(X; rest symbol) in bits over the pooled pairs of a hand, minus the mean of the same
          over NULL_DRAWS nulls (excess), and z against the nulls' spread.
Nulls     both permute X among lines, keeping every rest word at its place in its line (the place in the line held
          by construction): seam = within (first line of a paragraph or not, the last coarse symbol of the line's
          first word): holds the seam from word 1 to word 2 and the paragraph's opening line; page = within the page:
          holds what a page shares (topic, a page's setting, the hand's habits on that page); both = within (page,
          class of the last symbol of word 1: y, ...n, l, r, s, other): holds the two at once (added after the
          first run: each single null holds one path only, and a page-set plant passes the seam null at z 11). The
          condition asks for excess over all three: a line's own setting is neither a page's nor the seam's.
Reading   the canon through sieve_targets.coarse_word (units of canon_alphabet.unit_readings, the canonical reading,
          benches one symbol). Systematic slips of the transcription as merged readings (hooks): rs = a bare r and s
          one symbol (canon rule 6); bn = the a-family units ai+n merged whatever the count of i, and a bare n with
          i n (RemoteFox: the transcription reads n for b; the canon reads b = i n, kept, so a slip between n and b
          is one i more or less before n: ain / aiin / aiiin); the hook merges the whole chain, coarser than the
          one-step alternative). b is 15 times in the corpus and a bare n 13 times; the hook acts on the a family.
Text      paragraphs of hands 1, 2, 3; rest words under every stack of metrics.STACKS with the letters layer taken
          off the stack (the extra glyph is X's, not cut away); hooks off and on.
Check     a planted text from sieve_grammar (shape of hand 2's even pages): the machine in2sign twin out4spoke with
          the indicator rule (a row sign glued in front of the line sets the turn, every word written from it), nulls
          F 0.3 inside words, the generator's scribe errors (4 % of letters), then transcription errors on the coarse
          symbols: 3 % replaced by a random symbol, r <-> s swapped at 25 %, i n <-> n at 25 %. It must be found
          (excess over both nulls, z > 3, hooks off and on); the same text with X shuffled across all lines must not;
          a machine with no setting at all (driver none) must not; a machine set by the page (driver page) must
          not pass the page null.
What RemoteFox said vs what the agent added: RemoteFox said the reader must be able to start anywhere and that the
transcription has systematic slips (r/s, n/b). The agent chose X (first symbol, extra glyph), the rest features,
the two nulls, the bn merge and the plant's error rates.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Randomness (page_seed): every measurement (hand, stack, hooks; check per plant) draws its null from its own stream.
Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/line_start_state.py > line_start_state_run.txt
"""

from __future__ import annotations

import re
import sys
import random
import dataclasses
from pathlib import Path
from collections import Counter

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import sieve_targets as st  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import page_seed  # noqa: E402

Word = tuple[str, ...]

NULL_DRAWS = 200
HANDS = ("1", "2", "3")
FEATURES = ("w2", "first3", "all3")
NULLS = ("seam", "page", "both")
Z_FOUND = 3.0
SEED = 5
BN = re.compile(r"ai+n")
PLANT_UNIT_ERRORS = 0.03
PLANT_SWAP = 0.25
PLANT_F = 0.3


@dataclasses.dataclass
class Line:
    x: str
    words: list[Word]
    first_line: bool
    page: str


def bn_merge(word: Word) -> Word:
    out: list[str] = []
    i = 0
    while i < len(word):
        s = word[i]
        if BN.fullmatch(s) or s == "n":
            out.append("ai*n" if s != "n" else "in")
        elif s == "i" and i + 1 < len(word) and word[i + 1] == "n":
            out.append("in")
            i += 1
        else:
            out.append(s)
        i += 1
    return tuple(out)


def read(written: str, rs: bool, bn: bool) -> Word:
    w = st.coarse_word(written, rs)
    return bn_merge(w) if bn else w


def manuscript_lines(hand: str, stack: str, rs: bool, bn: bool, x_kind: str) -> list[Line]:
    layers = tuple(layer for layer in metrics.STACKS[stack] if layer != "letters")
    out = []
    for paragraph in corpus.paragraph_tokens(hands=hand):
        for k, line in enumerate(paragraph):
            first = line[0]
            if first.noise == "unreadable":
                continue
            w1 = read(first.written, rs, bn)
            if not w1:
                continue
            if x_kind == "letter":
                if first.letter == "-":
                    continue
                x = read(first.letter.split(":", 1)[1], rs, bn)
                if not x:
                    continue
                x = x[0]
            else:
                x = w1[0]
            rest = [read("".join(g), rs, bn) for t in line[1:] for g in corpus.words_of(t, layers)]
            out.append(Line(x, [w1] + [w for w in rest if w], k == 0, first.page))
    return out


def ending(symbol: str) -> str:
    """A coarse class of the last symbol of the first word, for the joint null (pages are too small for every symbol)."""
    if symbol.endswith("n"):
        return "n"
    return symbol if symbol in ("y", "l", "r", "s", "rs") else "other"


def rest_symbols(line: Line, feature: str) -> list[str]:
    if feature == "w2":
        return [line.words[1][0]] if len(line.words) > 1 else []
    if feature == "first3":
        return [w[0] for w in line.words[2:]]
    return [s for w in line.words[2:] for s in w]


def mi(table: np.ndarray) -> float:
    n = table.sum()
    if n == 0:
        return 0.0
    p = table / n
    px = p.sum(1, keepdims=True)
    py = p.sum(0, keepdims=True)
    nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (px @ py)[nz])).sum())


def measure(lines: list[Line], rng: random.Random, draws: int = NULL_DRAWS) -> dict:
    """For every feature: observed MI, and per null the excess over the mean null and z."""
    xs = sorted({ln.x for ln in lines})
    xi = np.array([xs.index(ln.x) for ln in lines])
    strata = {
        "seam": [(ln.first_line, ln.words[0][-1]) for ln in lines],
        "page": [ln.page for ln in lines],
        "both": [(ln.page, ending(ln.words[0][-1])) for ln in lines],
    }
    groups = {}
    for name, keys in strata.items():
        g: dict = {}
        for i, k in enumerate(keys):
            g.setdefault(k, []).append(i)
        groups[name] = [np.array(v) for v in g.values() if len(v) > 1]
    out = {"lines": len(lines), "x_values": len(xs)}
    for feature in FEATURES:
        syms = [rest_symbols(ln, feature) for ln in lines]
        alphabet = sorted({s for ss in syms for s in ss})
        idx = {s: j for j, s in enumerate(alphabet)}
        rest = np.zeros((len(lines), len(alphabet)))
        for i, ss in enumerate(syms):
            for s in ss:
                rest[i, idx[s]] += 1
        onehot = np.zeros((len(lines), len(xs)))
        onehot[np.arange(len(lines)), xi] = 1
        observed = mi(onehot.T @ rest)
        row = {"mi": observed, "pairs": int(rest.sum())}
        for name in NULLS:
            vals = []
            for _ in range(draws):
                perm = xi.copy()
                for g in groups[name]:
                    perm[g] = perm[rng.sample(list(g), len(g))]
                oh = np.zeros_like(onehot)
                oh[np.arange(len(lines)), perm] = 1
                vals.append(mi(oh.T @ rest))
            mean, sd = float(np.mean(vals)), float(np.std(vals))
            row[name] = (observed - mean, (observed - mean) / sd if sd > 0 else 0.0)
        out[feature] = row
    return out


def found(m: dict, feature: str) -> bool:
    return all(m[feature][n][0] > 0 and m[feature][n][1] > Z_FOUND for n in NULLS)


def show(label: str, m: dict) -> None:
    cells = []
    for f in FEATURES:
        r = m[f]
        cells.append(f"{f} {r['mi']:.4f} ex " + "/".join(f"{r[n][0]:+.4f}" for n in NULLS) + " z " + "/".join(f"{r[n][1]:+.1f}" for n in NULLS) + (" *" if found(m, f) else "  "))
    print(f"  {label:34} lines {m['lines']:4} X {m['x_values']:2}  " + "   ".join(cells))


def plant_lines(machine: sg.Machine, rng: random.Random, shuffle: bool = False) -> list[Line]:
    device = sg.Device(sg.wheel(), machine.program)
    pages, _ = sg.generate(device, machine, "latin", PLANT_F, rng)
    symbols = sorted({s for p in pages for ln in p for w in ln for s in w})
    out = []
    for pn, page in enumerate(pages):
        for line in page:
            words = [garble(w, symbols, rng) for w in line]
            words = [w for w in words if w]
            if len(words) < 2:
                continue
            out.append(Line(words[0][0], words, False, str(pn)))
    if shuffle:
        xs = [ln.x for ln in out]
        rng.shuffle(xs)
        out = [dataclasses.replace(ln, x=x) for ln, x in zip(out, xs)]
    return out


def garble(word: Word, symbols: list[str], rng: random.Random) -> Word:
    """Transcription errors on a coarse word: a random symbol, r <-> s, i n <-> n."""
    out: list[str] = []
    i = 0
    while i < len(word):
        s = word[i]
        if rng.random() < PLANT_UNIT_ERRORS:
            out.append(rng.choice(symbols))
        elif s in ("r", "s") and rng.random() < PLANT_SWAP:
            out.append("s" if s == "r" else "r")
        elif s == "i" and i + 1 < len(word) and word[i + 1] == "n" and rng.random() < PLANT_SWAP:
            out.append("n")
            i += 1
        elif s == "n" and rng.random() < PLANT_SWAP:
            out.extend(("i", "n"))
        else:
            out.append(s)
        i += 1
    return tuple(out)


def hooked(lines: list[Line], rs: bool, bn: bool) -> list[Line]:
    def h(w: Word) -> Word:
        w = tuple("rs" if rs and s in ("r", "s") else s for s in w)
        return bn_merge(w) if bn else w

    return [dataclasses.replace(ln, x=h((ln.x,))[0], words=[h(w) for w in ln.words]) for ln in lines]


def main() -> None:
    corpus.reading_from_argv()
    print("THE SETTING OF A LINE FROM ITS START: I(X; rest of the line) in bits, excess over the nulls seam / page / both, z;")
    print(f"  * = found (excess > 0 and z > {Z_FOUND} over both nulls). Features: w2 first symbol of word 2, first3 first symbols")
    print("  of words 3.., all3 every symbol of words 3...")
    print("PREDICTION (written before the numbers): the check finds the indicator plant in first3 and all3 with hooks off")
    print("  and on, not the shuffled one, not the machine without a setting, not the page-set one over the page null.")
    print("  On the manuscript: the seam null shows excess (pages and sections share vocabulary), the page null removes")
    print("  most of it; all3 / first3 over the page null within +-0.003 bits, z < 3 in most hands and stacks, so no line")
    print("  setting readable from the start (a weak trace at most from the extra glyph, I99, in w2).")
    print("SECOND PREDICTION (after the first run without the null both: the page null gave MORE excess than the seam null,")
    print("  each null holds one path): over the joint null both, all3 / first3 of hands 1 and 2 keep a small excess")
    print("  (0.002 to 0.006 bits, z 2 to 4), hand 3 none; the check still passes.")
    print("\nCHECK (planted text, latin, F 0.3, 4 % scribe errors, transcription errors 3 % + r/s and n/in swaps 25 %):")
    P = sg.Program
    machines = {
        "indicator": sg.Machine(P((2, "sign"), ("twin",), (4, "spoke")), "indicator", 1, "group"),
        "none": sg.Machine(P((2, "sign"), ("twin",), (4, "spoke")), "none", 0, "group"),
        "page": sg.Machine(P((2, "sign"), ("twin",), (4, "spoke")), "page", 0, "group"),
    }
    want = {"indicator": True, "indicator shuffled": False, "none": False, "page": False}
    ok = True
    for name in ("indicator", "indicator shuffled", "none", "page"):
        base = plant_lines(machines[name.split()[0]], page_seed.rng(SEED, "check", "plant"), shuffle="shuffled" in name)
        for rs, bn in ((False, False), (True, True)):
            m = measure(hooked(base, rs, bn), page_seed.rng(SEED, "check", name, rs, bn, "null"))
            show(f"{name} hooks {'on ' if rs else 'off'}", m)
            hit = found(m, "first3") or found(m, "all3")
            if hit != want[name]:
                ok = False
                print(f"    ^ expected {'found' if want[name] else 'not found'}")
    print(f"  CHECK {'PASSED' if ok else 'FAILED'}")

    print("\nMANUSCRIPT, X = first symbol of the line (extra glyph kept), by hand and stack, hooks rs/bn:")
    for hand in HANDS:
        for stack in metrics.STACKS:
            for rs, bn in ((False, False), (True, False), (False, True), (True, True)):
                if stack != "bucket" and (rs, bn) not in ((False, False), (True, True)):
                    continue
                show(f"hand {hand} {stack:8} rs {int(rs)} bn {int(bn)}", measure(manuscript_lines(hand, stack, rs, bn, "first"), page_seed.rng(SEED, f"hand {hand}", "first", stack, rs, bn, "null")))
    print("\nMANUSCRIPT, X = the extra glyph (lines with one by the letters rule), bucket stack:")
    for hand in HANDS + ("123",):
        for rs, bn in ((False, False), (True, True)):
            show(f"hand {hand} letter rs {int(rs)} bn {int(bn)}", measure(manuscript_lines(hand, "bucket", rs, bn, "letter"), page_seed.rng(SEED, f"hand {hand}", "letter", rs, bn, "null")))


if __name__ == "__main__":
    main()
