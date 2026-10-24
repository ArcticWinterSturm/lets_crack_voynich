"""
The reader with the language of measure 3 of the sieve (RemoteFox, 24 Oct 2026, "asi to udělej": the reader with
the key may read by the language; the readback cut is lmcer <= TAU and the value is kept in the record so that the
threshold can change later without a recount). The algorithms are those of sieve_readback_audit.py (commit
9f1e2b8c), moved here so the sieve (sieve_axes, measure 3) and its native code (native_sieve.c, sn_lmcer) share
one reference; tests/test_sieve_lmreader.py checks them against the audit's own functions.

lmcer     a reader who knows the key, the setting and the language: every cipher word cut into codebook pieces
          (the n-th piece in the true context of the n-th letter, as Reader.ambiguous), each cut read as every
          letter string of its cells; per line a beam (BEAM) over the strings of the words, scored by a letter
          trigram of the text's language (the language's words run on without spaces, add-one smoothing); the
          share of letters of the best reading that differ from the plain text (edit distance per word / letters).
          A word with more than MAX_STRINGS cuts or strings, or with no cut at all (a reader with another
          codebook than the scribe's, sieve_pool.twin_readback), is read as nothing (all its letters wrong).
Key       designed_key: the key a designer could pick on an input with at least as many cells as letters: drop
          the cell with the most shared pieces (over every turn x quarter) until as many are left as letters, the
          frequent letters on the cleanest cells. None when the input has fewer cells than letters.

What RemoteFox said vs what the agent added: RemoteFox said the reader with the key may read by the language and
the value goes into the record. The agent (24 Oct 2026): the letter trigram, add-one smoothing, BEAM 12,
MAX_STRINGS 400, the edit distance per word, the threshold 0.10 (sieve_axes.TAU, as amb2), the greedy designed key.
"""

from __future__ import annotations

import math
from collections import Counter
from collections import defaultdict

import sieve_grammar as sg

BEAM = 12
MAX_STRINGS = 400


def lmcer_errors(lines, reader, on_cell: dict[int, list[str]], lm: Trigram, check_truth: bool = True) -> int:
    """
    Letters of the best reading of every line that differ from the plain text (sieve_readback_audit.measure_text).

    Args:
        lines: lines of sieve_axes.Written words (the reader's text, markers cut off).
        reader: the sieve_axes.Reader of the text (its codebook).
        on_cell: the letters of the text on every cell, sorted.
        lm: the letter trigram of the text's language and alphabet.
        check_truth: the true reading must be among the cuts (False for a reader with a wrong key, the null).
    """
    errors = 0
    for line in lines:
        beam: list[tuple[float, str, list[str]]] = [(0.0, "", [])]
        for w in line:
            truth = "".join(w.chars)
            cell_cuts = cuts(reader, w)
            strings = strings_of(cell_cuts, on_cell) if cell_cuts else None
            if strings is None:
                strings = [""]
            elif check_truth and truth not in strings:
                raise AssertionError(f"the true reading {truth!r} is not among the cuts of {w.units}")
            nxt = []
            for score, hist, read in beam:
                for s in strings:
                    sc = score
                    h = hist
                    for ch in s:
                        sc += lm.logp(h, ch)
                        h = (h + ch)[-2:]
                    nxt.append((sc, h, read + [s]))
            nxt.sort(key=lambda x: -x[0])
            beam = nxt[:BEAM]
        for w, s in zip(line, beam[0][2]):
            errors += edit_distance(s, "".join(w.chars))
    return errors


def cuts(reader, w) -> list[tuple[int, ...]] | None:
    """Every cut of the whole word into codebook pieces as cell strings (the n-th piece in the n-th true context); None past MAX_STRINGS."""
    u, n_units = w.units, len(w.units)
    memo: dict[tuple[int, int], list[tuple[int, ...]] | None] = {}

    def rec(i: int, n: int):
        if i == n_units:
            return [()]
        if (i, n) in memo:
            return memo[i, n]
        out: list[tuple[int, ...]] = []
        for p, cells in reader.book(w.ctx[min(n, len(w.ctx) - 1)]).get(u[i], ()):
            e = i + len(p)
            if e <= n_units and p == u[i:e]:
                rest = rec(e, n + 1)
                if rest is None:
                    memo[i, n] = None
                    return None
                for c in cells:
                    out.extend((c,) + r for r in rest)
                if len(out) > MAX_STRINGS:
                    memo[i, n] = None
                    return None
        memo[i, n] = out
        return out

    return rec(0, 0)


def strings_of(cell_cuts: list[tuple[int, ...]], on_cell: dict[int, list[str]]) -> list[str] | None:
    """The distinct letter strings of the cuts, sorted; None past MAX_STRINGS."""
    out: set[str] = set()
    for cut in cell_cuts:
        partial = [""]
        for c in cut:
            partial = [s + ch for s in partial for ch in on_cell[c]]
            if len(partial) > MAX_STRINGS:
                return None
        out.update(partial)
        if len(out) > MAX_STRINGS:
            return None
    return sorted(out)


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


_TRIGRAMS: dict[tuple[str, str], Trigram] = {}


def trigram(group: str, alphabet: str) -> Trigram:
    if (group, alphabet) not in _TRIGRAMS:
        _TRIGRAMS[group, alphabet] = Trigram(group, alphabet)
    return _TRIGRAMS[group, alphabet]


_CONFLICTS: dict[tuple, list[list[int]]] = {}
_DESIGNED: dict[tuple, dict[str, int] | None] = {}


def designed_key(device, core, group: str, alphabet: str) -> dict[str, int] | None:
    """
    A key the designer could pick: drop the cell with the most conflicts with the cells left until as many cells as
    letters are left; the most frequent letters on the cells with the fewest conflicts (letters in key_of's order).
    None when the input has fewer cells than letters. Cached by what it reads.
    """
    key = (core.program, core.cell, core.graph, core.control, group, alphabet)
    if key not in _DESIGNED:
        _DESIGNED[key] = build_designed_key(device, core, group, alphabet)
    got = _DESIGNED[key]
    return None if got is None else dict(got)


def build_designed_key(device, core, group: str, alphabet: str) -> dict[str, int] | None:
    counts = Counter("".join(sg.alphabet_words(group, alphabet)[:20000]))
    letters = [c for c, _ in counts.most_common()]
    n = len(device.cells)
    if n < len(letters):
        return None
    conf = conflicts(device, core)
    left = set(range(n))

    def load(c: int) -> int:
        return sum(conf[c][d] for d in left if d != c)

    while len(left) > len(letters):
        left.remove(max(sorted(left), key=load))
    order = sorted(left, key=lambda c: (load(c), c))
    return {ch: order[i] for i, ch in enumerate(letters)}


def conflicts(device, core) -> list[list[int]]:
    """For every pair of cells, the contexts (turn x quarter) where their codebook entries share a piece."""
    key = (core.program, core.cell, core.graph, core.control)
    if key in _CONFLICTS:
        return _CONFLICTS[key]
    n = len(device.cells)
    out = [[0] * n for _ in range(n)]
    quarters = range(4) if core.graph != "none" else (0,)
    for t in range(sg.STEPS):
        for q in quarters:
            by_piece: dict[tuple, list[int]] = defaultdict(list)
            for c in range(n):
                for piece in device.options(c, t, q, core):
                    by_piece[tuple(piece)].append(c)
            for cs in by_piece.values():
                for a in cs:
                    for b in cs:
                        if a != b:
                            out[a][b] += 1
    if len(_CONFLICTS) > 64:
        _CONFLICTS.clear()
    _CONFLICTS[key] = out
    return out


class Trigram:
    """Letter trigram of a language's running letters (words joined without spaces), add-one smoothing."""

    def __init__(self, group: str, alphabet: str) -> None:
        stream = "".join(sg.alphabet_words(group, alphabet))
        self.letters = sorted(set(stream))
        self.v = len(self.letters)
        self.tri: Counter = Counter(stream[i : i + 3] for i in range(len(stream) - 2))
        self.bi: Counter = Counter(stream[i : i + 2] for i in range(len(stream) - 1))
        self.cache: dict[tuple[str, str], float] = {}
        self._table: list[float] | None = None

    def logp(self, history: str, ch: str) -> float:
        h = history[-2:]
        key = (h, ch)
        if key not in self.cache:
            if len(h) < 2:
                self.cache[key] = -math.log(self.v)
            else:
                self.cache[key] = math.log((self.tri[h + ch] + 1) / (self.bi[h] + self.v))
        return self.cache[key]

    def table(self) -> list[float]:
        """logp of every full history a b and letter c at (a * v + b) * v + c, letters by their sorted rank (native code)."""
        if self._table is None:
            ls = self.letters
            self._table = [self.logp(a + b, c) for a in ls for b in ls for c in ls]
        return self._table
