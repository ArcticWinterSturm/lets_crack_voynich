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
    """
    Sudoku over the words: a one-to-one mapping sign -> letter. At every node the word with the fewest
    candidates consistent with the mapping so far is taken next (most constrained first), so that a mapping that
    exists is found quickly and a mapping that does not exist is refuted quickly. A level allows `skips` words
    outside the lexicon; levels are searched from 0 up, and best() reports the first level with a solution.
    Result of best(): (coverage, found, cut): coverage is the number of words covered when found, otherwise the
    largest coverage that was refuted minus one; found is the number of solutions seen (1, or up to count_cap);
    cut says that a level hit NODE_LIMIT, in which case nothing is proved for that level and the ones above.
    `completed` is the last level searched to the end without a solution (-1 if none).
    """

    def __init__(self, lexicon: Counter):
        self.by_pattern: dict = defaultdict(list)
        for word in lexicon:
            self.by_pattern[pattern(tuple(word))].append(word)
        self.lexicon = lexicon

    def candidates(self, signs: tuple) -> list:
        return self.by_pattern.get(pattern(signs), [])

    @staticmethod
    def consistent(signs: tuple, cand: str, fwd: dict, back: dict) -> bool:
        for s, ch in zip(signs, cand):
            if s in fwd:
                if fwd[s] != ch:
                    return False
            elif ch in back:
                return False
        return True

    def best(self, words: list, count_cap: int = 0, max_skips: int | None = None, signs_given: bool = False):
        items = [((w if signs_given else glyphs(w)), self.candidates(w if signs_given else glyphs(w))) for w in words]
        top = len(words) if max_skips is None else max_skips
        self.completed = -1
        for skips in range(top + 1):
            self.nodes = 0
            self.found = 0
            self.cap = count_cap
            self.maps: set = set()
            self._dfs(items, [], {}, {}, skips)
            if self.found:
                return len(words) - skips, len(self.maps) if count_cap else self.found, self.nodes >= NODE_LIMIT
            if self.nodes >= NODE_LIMIT:
                return len(words) - skips - 1, 0, True
            self.completed = skips
        return len(words) - top - 1, 0, False

    def _stop(self) -> bool:
        return self.nodes >= NODE_LIMIT or (self.found and not self.cap) or (self.cap and self.found >= self.cap)

    def _dfs(self, items, done, fwd, back, skips):
        if self._stop():
            return
        self.nodes += 1
        if len(done) == len(items):
            self.found += 1
            if self.cap:
                self.maps.add(tuple(sorted(fwd.items())))
            return
        # most constrained word next
        best_i, best_c = -1, None
        for i, (signs, cands) in enumerate(items):
            if i in done:
                continue
            c = [x for x in cands if self.consistent(signs, x, fwd, back)]
            if best_c is None or len(c) < len(best_c):
                best_i, best_c = i, c
                if not c:
                    break
        signs = items[best_i][0]
        done.append(best_i)
        for cand in best_c:
            added = []
            for s, ch in zip(signs, cand):
                if s not in fwd:
                    fwd[s] = ch
                    back[ch] = s
                    added.append(s)
            self._dfs(items, done, fwd, back, skips)
            for s in added:
                del back[fwd[s]]
                del fwd[s]
            if self._stop():
                done.pop()
                return
        if skips > 0:
            self._dfs(items, done, fwd, back, skips - 1)
        done.pop()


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
        c, m, cut = search.best(sample, max_skips=2)
        null.append((c if m else (None if cut else 12), m))
    nc = Counter(c for c, _ in null if c)
    print(f"\nnull, {len(null)} sets of book words with the column's lengths, {time.time()-t:.0f}s")
    print("best coverage found (12 = nothing found with up to two words outside, search exhausted):", dict(sorted(nc.items())), "; cut:", sum(c is None for c, _ in null))
    print(f"sets reaching 13 or more of 15: {sum(1 for c, _ in null if c and c >= 13)} / {len(null)}")

    # control: fifteen Latin words of the same lengths, enciphered by a random injective sign mapping
    lex_by_len: dict = defaultdict(list)
    for w in lexicon:
        lex_by_len[len(w)].append(w)
    sign_pool = [f"S{i}" for i in range(60)]  # any distinct signs do: the search sees only the pattern of repetition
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
        enc = [tuple(key[ch] for ch in w) for w in sample]
        c, m, cut = search.best(enc, max_skips=2, signs_given=True)
        control.append((c if m else (None if cut else 12), m))
    cc = Counter(c for c, _ in control if c)
    print(f"\ncontrol, {len(control)} sets of Latin words enciphered, {time.time()-t:.0f}s")
    print("best coverage found:", dict(sorted(cc.items())), "; cut:", sum(c is None for c, _ in control))
    print(f"sets reaching 13 or more of 15: {sum(1 for c, _ in control if c and c >= 13)} / {len(control)}")


if __name__ == "__main__":
    main()
