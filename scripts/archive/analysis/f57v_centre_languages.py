"""
Are the eight inscriptions in the centre of the wheel on f57v words of a European language written sign for
letter? (RemoteFox, 12 Oct 2026: the words on the rings may be cipher words without meaning, but the centre may
be the instruction; test it on its own.)

The eight inscriptions of the transition graph (remotefox_analyza_kola.md, the centre): otodaram, oparairdly,
otardaly, aralarar, okeely, ocfhor, arkaldy, olkeedal. Six readings of the signs: as written; `sh` = `ch`; the
family of `a` one sign per form (`a`, `ai*n`, `ai*r`, `al`, `am`) with and without `sh` = `ch`; benches as `e`
(`ch` -> `e e`, `sh` -> `e y e`, `cth` -> `e t e`) with and without the family of `a` as one sign. For each
reading and language a one-to-one mapping sign -> letter is searched (sudoku, scripts/f66r_column_latin.py) that
makes the most of the eight lexicon words, at most two outside. Null: 100 sets of eight distinct paragraph words
of the book with the same numbers of signs under the reading (the lengths are matched after the reading, not in
glyphs: a word rich in the family of `a` shrinks under that reading and short words fit any lexicon). Control:
10 sets of eight lexicon words of the same letter lengths under a random one-to-one mapping.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_centre_languages.py latin ofr frm oldczech mhg enhg italianmed italian occitan castilian > f57v_centre_languages_run.txt
"""

from __future__ import annotations

import random
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f66r_column_languages import lexicon_of  # noqa: E402
from f66r_column_latin import NODE_LIMIT, book_words  # noqa: E402
from f66r_wheel_languages import ReadSearch, read_a_family, read_as_written, read_benches_as_ee, read_sh_as_ch  # noqa: E402

CENTRE = "otodaram oparairdly otardaly aralarar okeely ocfhor arkaldy olkeedal".split()
ALLOWED = 2
NULL_SETS = 100
CONTROL_SETS = 10

A_FAMILY_RAW = re.compile(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.")


def read_a_family_raw(word: str) -> tuple:
    return tuple(A_FAMILY_RAW.findall(word))


def read_benches_a_family(word: str) -> tuple:
    out = []
    for g in read_a_family_raw(word):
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
    "rodina a jeden znak": read_a_family_raw,
    "rodina a jeden znak, sh = ch": read_a_family,
    "lavice ch = ee, sh = eye": read_benches_as_ee,
    "lavice ch = ee, sh = eye, rodina a jeden znak": read_benches_a_family,
}


def main() -> None:
    groups = sys.argv[1:]
    words = [w for w in book_words() if "?" not in w]
    rng = random.Random(1)
    print(f"centre: {CENTRE}; at most {ALLOWED} of 8 outside the lexicon; node limit {NODE_LIMIT} per level")
    print(f"null: {NULL_SETS} sets of 8 distinct book words with the same sign lengths under the reading; control: {CONTROL_SETS} sets of 8 lexicon words under a random mapping\n")
    nulls_by_reading = {}
    for rname, reader in READINGS.items():
        by_len: dict = defaultdict(set)
        for w in words:
            by_len[len(reader(w))].add(w)
        by_len = {k: sorted(v) for k, v in by_len.items()}
        lengths = [len(reader(w)) for w in CENTRE]
        sets = []
        while len(sets) < NULL_SETS:
            sample = [rng.choice(by_len[k]) for k in lengths]
            if len(set(sample)) == 8:
                sets.append(sample)
        nulls_by_reading[rname] = (lengths, sets)
    for group in groups:
        lexicon = lexicon_of(group)
        by_letters: dict = defaultdict(list)
        for w in lexicon:
            by_letters[len(w)].append(w)
        print(f"== {group}: {len(lexicon)} lexicon words")
        for rname, reader in READINGS.items():
            t = time.time()
            search = ReadSearch(lexicon, reader)
            lengths, sets = nulls_by_reading[rname]
            cov, maps, cut = search.best(CENTRE, count_cap=50, max_skips=ALLOWED)
            completed = search.completed
            found = sorted(search.maps)[:3] if maps else []
            null_hits = sum(1 for s in sets if search.best(s, max_skips=ALLOWED)[1])
            ctl_hits = 0
            for _ in range(CONTROL_SETS):
                plain = [rng.choice(by_letters[min(k, 8)]) for k in lengths]
                letters = sorted({c for w in plain for c in w})
                signs = [f"S{i}" for i in range(len(letters))]
                rng.shuffle(signs)
                key = dict(zip(letters, signs))
                enc = [tuple(key[c] for c in w) for w in plain]
                if super(ReadSearch, search).best(enc, max_skips=ALLOWED, signs_given=True)[1]:
                    ctl_hits += 1
            verdict = f"ANO: {cov} z 8 ve slovníku ({maps} záměn{', seříznuto' if cut else ''})" if maps else f"ne: ani 6 z 8 (prošlo 0..{completed} mimo slovník{', seříznuto' if cut else ''})"
            print(f"   -- čtení: {rname} ({time.time()-t:.0f}s); délky {lengths}")
            print(f"      {verdict}; nula {null_hits}/{NULL_SETS} dosáhne 6; kontrola {ctl_hits}/{CONTROL_SETS}")
            for m in found:
                d = dict(m)
                print("      " + " ".join("".join(d.get(g, "?") for g in reader(w)) for w in CENTRE) + "   [" + " ".join(f"{g}={l}" for g, l in m) + "]")
            sys.stdout.flush()
        print()


if __name__ == "__main__":
    main()
