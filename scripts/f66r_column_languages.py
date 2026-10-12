"""
Could the fifteen words of the left column of f66r be words of some European language written in Latin
script and transcribed sign for letter into the script of the book, and would we recognise it?
(RemoteFox, 12 Oct 2026: "latinka" meant the script, not the language; try medieval Italian, German, Czech.)

Same search as scripts/f66r_column_latin.py, for every language group given on the command line: a one-to-one
mapping sign -> letter under which the column words are words of that language's lexicon. Lexicon: all texts
of the group in data/period (the group is the file name before the first underscore), lowercase, letters of
the language kept as they are (no stripping of diacritics), frequency >= 2, length 2..8; for latin u=v and i=j.

Measure: does some mapping make 13 or more of the 15 words lexicon words (at most two words outside the
lexicon), and the best coverage found. Null: 20 sets of fifteen distinct words of the paragraph text with the
column's lengths. Control: 10 sets of fifteen lexicon words of the same lengths enciphered by a random
injective sign mapping. Signs are the glyphs of lines.GLYPHS; the column is read as the ZL transcription has it.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f66r_column_languages.py oldczech mhg > f66r_column_languages_run.txt
"""

from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f66r_column_latin import COLUMN, Search, book_words, glyphs  # noqa: E402

WORD = re.compile(r"[^\W\d_]+")


def lexicon_of(group: str) -> Counter:
    counts: Counter = Counter()
    for path in sorted(Path("period").glob(f"{group}_*.txt")):
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        if group == "latin":
            text = text.replace("v", "u").replace("j", "i")
        for word in WORD.findall(text):
            if 2 <= len(word) <= 8:
                counts[word] += 1
    return Counter({w: c for w, c in counts.items() if c >= 2})


def main() -> None:
    groups = sys.argv[1:]
    lengths = [len(glyphs(w)) for w in COLUMN]
    words = book_words()
    by_len: dict = defaultdict(set)
    for w in words:
        if "?" not in w:
            by_len[len(glyphs(w))].add(w)
    by_len = {k: sorted(v) for k, v in by_len.items()}
    sign_pool = [f"S{i}" for i in range(60)]  # any distinct signs do: the search sees only the pattern of repetition

    print(f"column: {COLUMN}; glyph lengths {lengths}; 14 distinct signs")
    print("searches allow up to two words outside the lexicon; a null or control value of 12 means nothing was found and the search was exhausted\n")
    for group in groups:
        rng = random.Random(1)
        lexicon = lexicon_of(group)
        texts = len(list(Path("period").glob(f"{group}_*.txt")))
        search = Search(lexicon)
        t = time.time()
        cov, maps, cut = search.best(COLUMN, max_skips=2)
        if maps:
            verdict = f"column reaches {cov}/15{' (cut)' if cut else ''}"
        else:
            verdict = f"column: no mapping makes {15 - search.completed} or more of 15 lexicon words{' (cut)' if cut else ''}"
        t_col = time.time() - t

        null = []
        t = time.time()
        for _ in range(20):
            sample = [rng.choice(by_len[n]) for n in lengths]
            if len(set(sample)) < 15:
                continue
            c, f, cut = search.best(sample, max_skips=2)
            null.append(c if f else (None if cut else 12))
        t_null = time.time() - t

        lex_by_len: dict = defaultdict(list)
        for w in lexicon:
            lex_by_len[len(w)].append(w)
        control = []
        t = time.time()
        for _ in range(10):
            if any(not lex_by_len[n] for n in lengths):
                break
            sample = [rng.choice(lex_by_len[n]) for n in lengths]
            if len(set(sample)) < 15:
                continue
            letters = sorted({ch for w in sample for ch in w})
            if len(letters) > len(sign_pool):
                continue
            key = dict(zip(letters, rng.sample(sign_pool, len(letters))))
            enc = [tuple(key[ch] for ch in w) for w in sample]
            c, f, cut = search.best(enc, max_skips=2, signs_given=True)
            control.append(c if f else (None if cut else 12))
        t_ctl = time.time() - t

        print(f"== {group}: {len(lexicon)} lexicon words from {texts} texts")
        print(f"   {verdict} ({t_col:.1f}s)")
        def summary(values):
            found = Counter(v for v in values if v)
            return f"found {dict(sorted(found.items()))} (12 = levels with 0..2 words outside exhausted, nothing found); cut {sum(v is None for v in values)}; reaching 13+: {sum(1 for v in values if v and v >= 13)}/{len(values)}"
        print(f"   null, {len(null)} sets of book words: {summary(null)} ({t_null:.0f}s)")
        print(f"   control, {len(control)} sets of enciphered lexicon words: {summary(control)} ({t_ctl:.0f}s)")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
