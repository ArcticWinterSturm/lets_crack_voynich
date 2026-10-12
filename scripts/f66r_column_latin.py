"""
Could the fifteen words of the left column of f66r be Latin words written with a sign-for-letter substitution,
and would we recognise it? (Question of RemoteFox, 12 Oct 2026: the column as the plain text of a worked example.)

Question: is there a one-to-one mapping sign -> Latin letter under which the column words become words of a
medieval Latin lexicon, and is such a mapping rarer for the column than for fifteen words of the book taken at
random (null) and as common as for fifteen real Latin words enciphered by a random substitution (control)?

Measure: the largest number of the fifteen words that one mapping turns into lexicon words (coverage), and how
many mappings reach it. Signs are the glyphs of lines.GLYPHS (ch, sh, ckh, a run of i as one glyph); the word
`y` may optionally stand for the abbreviation "us" (variant). Lexicon: the 25 Latin texts of data/period,
letters only, u=v, i=j, frequency >= 2, length 2..8. Free variants are not merged (the column is read as written).

Null: 30 sets of fifteen distinct words of the paragraph text with the same lengths as the column words.
Control: 15 sets of fifteen distinct lexicon words with the same lengths, enciphered by a random injective
sign mapping (so the search has to find them back).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f66r_column_latin.py > f66r_column_latin_run.txt
"""

from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lines import GLYPHS  # noqa: E402

COLUMN = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()
NODE_LIMIT = 40_000


def latin_lexicon() -> Counter:
    counts: Counter = Counter()
    for path in sorted(Path("period").glob("latin_*.txt")):
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        text = text.replace("v", "u").replace("j", "i")
        for word in re.findall(r"[a-z]+", text):
            if 2 <= len(word) <= 8:
                counts[word] += 1
    return Counter({w: c for w, c in counts.items() if c >= 2})


def pattern(signs: tuple) -> tuple:
    seen: dict = {}
    return tuple(seen.setdefault(s, len(seen)) for s in signs)


def glyphs(word: str) -> tuple:
    return tuple(GLYPHS.findall(word))


class Search:
    def __init__(self, lexicon: Counter):
        self.by_pattern: dict = defaultdict(list)
        for word in lexicon:
            self.by_pattern[pattern(tuple(word))].append(word)
        self.lexicon = lexicon

    def candidates(self, signs: tuple) -> list:
        return self.by_pattern.get(pattern(signs), [])

    def best(self, words: list, count_cap: int = 0, max_skips: int | None = None):
        """Largest coverage (sudoku: no skips first, then one skip, two ...), and the number of mappings reaching it
        (counted only when count_cap > 0, up to the cap). Returns (coverage, mappings, cut)."""
        items = [(glyphs(w), self.candidates(glyphs(w))) for w in words]
        order = sorted(range(len(items)), key=lambda i: len(items[i][1]))
        top = len(words) if max_skips is None else max_skips
        self.completed = -1
        for skips in range(top + 1):
            self.nodes = 0
            self.found = 0
            self.cap = count_cap
            self.maps: set = set()
            self._dfs(order, 0, {}, {}, skips, items)
            if self.found:
                return len(words) - skips, len(self.maps) if count_cap else self.found, self.nodes >= NODE_LIMIT
            if self.nodes >= NODE_LIMIT:
                return len(words) - skips - 1, 0, True
            self.completed = skips
        return len(words) - top - 1, 0, False

    def _dfs(self, order, k, fwd, back, skips, items):
        if self.nodes >= NODE_LIMIT or (self.found and not self.cap) or (self.cap and self.found >= self.cap):
            return
        self.nodes += 1
        if k == len(order):
            self.found += 1
            if self.cap:
                self.maps.add(tuple(sorted(fwd.items())))
            return
        signs, cands = items[order[k]]
        for cand in cands:
            added = []
            ok = True
            for s, ch in zip(signs, cand):
                if s in fwd:
                    if fwd[s] != ch:
                        ok = False
                        break
                elif ch in back:
                    ok = False
                    break
                else:
                    fwd[s] = ch
                    back[ch] = s
                    added.append(s)
            if ok:
                self._dfs(order, k + 1, fwd, back, skips, items)
            for s in added:
                del back[fwd[s]]
                del fwd[s]
            if self.nodes >= NODE_LIMIT or (self.found and not self.cap) or (self.cap and self.found >= self.cap):
                return
        if skips > 0:
            self._dfs(order, k + 1, fwd, back, skips - 1, items)


def book_words() -> list:
    from lines import voynich_paragraphs

    words = []
    for lang in ("A", "B"):
        for paragraph in voynich_paragraphs(lang):
            for line in paragraph:
                words.extend("".join(w) for w in line)
    return words


def main() -> None:
    rng = random.Random(1)
    lexicon = latin_lexicon()
    search = Search(lexicon)
    print(f"lexicon: {len(lexicon)} Latin words (freq >= 2) from {len(list(Path('period').glob('latin_*.txt')))} texts")
    lengths = [len(glyphs(w)) for w in COLUMN]
    print(f"column: {COLUMN}\nglyph lengths: {lengths}; distinct signs: {len({s for w in COLUMN for s in glyphs(w)})}")

    t = time.time()
    cov, maps, cut = search.best(COLUMN, count_cap=20000, max_skips=2)
    if maps:
        print(f"\ncolumn, one-to-one: best coverage {cov}/15 reached by {maps} mappings{' (cut)' if cut else ''}, {time.time()-t:.1f}s")
    else:
        print(f"\ncolumn, one-to-one: no mapping makes {15 - search.completed} or more of the 15 words Latin words (searches with 0..{search.completed} words outside the lexicon exhausted), {time.time()-t:.1f}s")
    if search.maps:
        for fwd in list(search.maps)[:3]:
            fwd = dict(fwd)
            print("  reading:", " ".join("".join(fwd.get(s, "?") for s in glyphs(w)) for w in COLUMN))

    # null: fifteen words of the book with the same lengths
    words = book_words()
    by_len: dict = defaultdict(set)
    for w in words:
        if "?" not in w:
            by_len[len(glyphs(w))].add(w)
    by_len = {k: sorted(v) for k, v in by_len.items()}
    null = []
    t = time.time()
    for _ in range(30):
        sample = [rng.choice(by_len[n]) for n in lengths]
        if len(set(sample)) < 15:
            continue
        c, m, _ = search.best(sample, max_skips=2)
        null.append((c, m))
    nc = Counter(c for c, _ in null)
    print(f"\nnull, {len(null)} sets of book words with the column's lengths, {time.time()-t:.0f}s")
    print("best coverage (a value of 12 means: 13 was not reached; searches stop at two words outside the lexicon):", dict(sorted(nc.items())))
    print(f"sets reaching 13 or more of 15: {sum(1 for c, _ in null if c >= 13)} / {len(null)}")

    # control: fifteen Latin words of the same lengths, enciphered by a random injective sign mapping
    lex_by_len: dict = defaultdict(list)
    for w in lexicon:
        lex_by_len[len(w)].append(w)
    sign_pool = ["o", "a", "y", "d", "l", "k", "r", "t", "s", "e", "ch", "sh", "n", "q", "f", "p", "m", "ii", "i", "x"]
    control = []
    t = time.time()
    for _ in range(15):
        sample = [rng.choice(lex_by_len[n]) for n in lengths]
        if len(set(sample)) < 15:
            continue
        letters = sorted({ch for w in sample for ch in w})
        if len(letters) > len(sign_pool):
            continue
        key = dict(zip(letters, rng.sample(sign_pool, len(letters))))
        enc = ["".join(key[ch] for ch in w) for w in sample]
        c, m, _ = search.best(enc, max_skips=2)
        control.append((c, m))
    cc = Counter(c for c, _ in control)
    print(f"\ncontrol, {len(control)} sets of Latin words enciphered, {time.time()-t:.0f}s")
    print("coverage distribution:", dict(sorted(cc.items())))
    print(f"sets reaching 13 or more of 15: {sum(1 for c, _ in control if c >= 13)} / {len(control)}")


if __name__ == "__main__":
    main()
