"""
Are the words of the wheel on f57v (and, again, the column of f66r) words of some European language written sign
for letter, when we allow misreadings and do not insist on one reading of the signs?
(RemoteFox, 12 Oct 2026: "s tím, že dovolujeme nějakou chybovost ... nevíme, jestli aiin je jeden znak nebo víc,
nevíme ch a sh".)

Sets of words, each about the size of the column: the column of f66r (15), the first ring of the wheel in two
halves (15 and 14, `okal` once), the third ring (17) and the fourth ring with the centre and `dairal` (17), all in
our reading of the wheel (remotefox_analyza_kola.md, 12 Oct: `chety`, `kedar`, `aralarar`).

Four readings of the signs: as written (glyphs of lines.GLYPHS); `sh` the same sign as `ch`; the family of `a`
(`a`, 0..3 strokes, `n`/`r`/`l`/`m`) one sign per form and `sh` = `ch`; benches as `e` (`ch` -> `e e`, `sh` -> `e y e`, RemoteFox 12 Oct;
`cth` -> `e t e`). Under each reading and for each language a one-to-one mapping sign -> letter is searched
(sudoku, as scripts/f66r_column_latin.py) that makes the most words lexicon words, allowing up to a fifth of the
set outside the lexicon (3 of 14..17). Null: 10 sets of distinct paragraph words with the same lengths, per
reading, language and set size; a null set is drawn once and read the four ways. No control here: the column
run showed that enciphered lexicon words are found back (14..15 of 15) whenever they are there.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f66r_wheel_languages.py oldczech mhg italianmed latin > f66r_wheel_languages_run.txt
"""

from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f66r_column_languages import lexicon_of  # noqa: E402
from f66r_column_latin import COLUMN, NODE_LIMIT, Search, book_words  # noqa: E402
from lines import GLYPHS  # noqa: E402

RING1 = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal shkeal dydas sher saiin".split()
RING3 = "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin chety deeodal tchor kedar dal aiin otal daro".split()
RING4_CENTRE = "aiin ar dar teodar otodal sheky oteeody otodaram oparairdly otardaly aralarar okeely ocfhor okear olkeedal arkaldy dairal".split()
SETS = {
    "sloupec f66r": COLUMN,
    "prstenec 1, první půlka": RING1[:15],
    "prstenec 1, druhá půlka": RING1[15:],
    "prstenec 3": RING3,
    "prstenec 4 a střed": RING4_CENTRE,
}

A_FAMILY = re.compile(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.")


def read_as_written(word: str) -> tuple:
    return tuple(GLYPHS.findall(word))


def read_sh_as_ch(word: str) -> tuple:
    return tuple("ch" if g == "sh" else g for g in GLYPHS.findall(word))


def read_a_family(word: str) -> tuple:
    return tuple("ch" if g == "sh" else g for g in A_FAMILY.findall(word))


def read_benches_as_ee(word: str) -> tuple:
    out = []
    for g in GLYPHS.findall(word):
        if g == "ch":
            out += ["e", "e"]
        elif g == "sh":
            out += ["e", "y", "e"]
        elif len(g) == 3 and g[0] == "c" and g[2] == "h":
            out += ["e", g[1], "e"]
        else:
            out.append(g)
    return tuple(out)


READINGS = {
    "jak je psáno": read_as_written,
    "sh = ch": read_sh_as_ch,
    "rodina a jeden znak, sh = ch": read_a_family,
    "lavice ch = ee, sh = eye": read_benches_as_ee,
}


class ReadSearch(Search):
    def __init__(self, lexicon: Counter, reader):
        super().__init__(lexicon)
        self.reader = reader

    def best(self, words: list, count_cap: int = 0, max_skips: int | None = None):
        import f66r_column_latin as base

        saved = base.glyphs
        base.glyphs = self.reader
        try:
            return super().best(words, count_cap, max_skips)
        finally:
            base.glyphs = saved


def allowed(n: int) -> int:
    return max(2, round(n / 5))


def main() -> None:
    groups = sys.argv[1:]
    words = book_words()
    by_len: dict = defaultdict(set)
    for w in words:
        if "?" not in w:
            by_len[len(GLYPHS.findall(w))].add(w)
    by_len = {k: sorted(v) for k, v in by_len.items()}
    rng = random.Random(1)
    sizes = sorted({len(s) for s in SETS.values()})
    null_sets = {n: [] for n in sizes}
    lengths_of = {name: [len(GLYPHS.findall(w)) for w in s] for name, s in SETS.items()}
    for name, s in SETS.items():
        n = len(s)
        while len(null_sets[n]) < 10:
            sample = [rng.choice(by_len[k]) for k in lengths_of[name]]
            if len(set(sample)) == n:
                null_sets[n].append(sample)

    print("sets:", {k: len(v) for k, v in SETS.items()})
    print("allowed outside the lexicon:", {n: allowed(n) for n in sizes}, f"; node limit {NODE_LIMIT} per level\n")
    for group in groups:
        lexicon = lexicon_of(group)
        print(f"== {group}: {len(lexicon)} lexicon words")
        for rname, reader in READINGS.items():
            search = ReadSearch(lexicon, reader)
            t = time.time()
            results = []
            for name, s in SETS.items():
                n = len(s)
                cov, maps, cut = search.best(s, max_skips=allowed(n))
                reached = cov if maps else None
                results.append((name, n, reached, search.completed, cut))
            nulls = {}
            for n in sizes:
                hits = []
                for sample in null_sets[n]:
                    cov, maps, cut = search.best(sample, max_skips=allowed(n))
                    hits.append(cov if maps else None)
                nulls[n] = hits
            print(f"   -- čtení: {rname} ({time.time()-t:.0f}s)")
            for name, n, reached, completed, cut in results:
                if reached is None:
                    verdict = f"ne: ani {n - allowed(n)} z {n} žádná záměna nedá (prošlo 0..{completed} slov mimo slovník{', seříznuto' if cut else ''})"
                else:
                    verdict = f"ANO: {reached} z {n} slov ve slovníku"
                null_hits = sum(1 for h in nulls[n] if h is not None)
                print(f"      {name:<26} {verdict}; nula téže velikosti: {null_hits}/10 dosáhne {n - allowed(n)}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
