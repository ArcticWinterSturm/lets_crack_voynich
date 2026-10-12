"""
Is any text that stands apart in the manuscript (a ring, a radial text, the labels of a page, f66r, the wheel of
f57v) a European language written sign for letter, with no cipher at all? (RemoteFox, 12 Oct 2026: "naděje, že
nějaký random nápis nezašifrovali, jen přepsali latinku do voynichštiny".)

Units: every line of kind C (circle) or R (radial) with at least MIN_GLYPHS glyphs; the labels (kind L) of a page
taken together when they reach that; all circles of a page together; the paragraphs of f66r; everything on f57v.
For every unit and language a mapping sign -> letter is searched by simulated annealing (a sign changes its
letter, the move is kept when the trigram bits per letter fall, or with a small probability otherwise; RESTARTS
restarts, ITERS moves each; many signs may share a letter). Score: mean bits per letter of the mapped stream under
the language's trigram model (scripts/language_model.py, alphabet fold "medieval"). Null: the same unit with its
glyphs shuffled, NULL_DRAWS draws, climbed the same way (the climb fits noise too, so the null is what it reaches
on noise of the same length and glyph counts). z = (null mean - real) / null sd. Control: for every language,
CONTROL_CHUNKS windows of its held-out text of the median unit length, each glyph renamed by a random one-to-one
key, climbed with the same language; those must come out far below their own null.
Languages: the European groups of data/period (LANGUAGES).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/substitution_climb.py > substitution_climb_run.txt
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from language_model import Language, shuffled  # noqa: E402
from lines import GLYPHS  # noqa: E402

LANGUAGES = "latin ofr frm oldczech mhg enhg italianmed italian occitan castilian aragonese portuguese catalan venetian northitalian francoitalian me mdu hungarian croatian".split()
MIN_GLYPHS = 60
ITERS = 6000
RESTARTS = 2
NULL_DRAWS = 3
CONTROL_CHUNKS = 3
WORKERS = 3

_LANGS: dict = {}


def units() -> list[tuple[str, list[str]]]:
    pages = read_pages()
    out = []
    for page in pages.values():
        per_kind: dict = {}
        for line in page.lines:
            glyphs = [g for w in line.words if "?" not in "".join(w) for g in GLYPHS.findall("".join(w))]
            per_kind.setdefault(line.kind[0], []).extend(glyphs)
            if line.kind[0] in "CR" and len(glyphs) >= MIN_GLYPHS:
                out.append((line.locus, glyphs))
        for kind in "LC":
            g = per_kind.get(kind, [])
            if len(g) >= MIN_GLYPHS:
                out.append((f"{page.name} {kind} dohromady", g))
        if page.name == "f66r":
            out.append(("f66r odstavce", per_kind.get("P", [])))
        if page.name == "f57v":
            out.append(("f57v celý", [g for gs in per_kind.values() for g in gs]))
    seen, uniq = set(), []
    for name, g in out:
        key = tuple(g)
        if key not in seen and len(g) >= MIN_GLYPHS:
            seen.add(key)
            uniq.append((name, g))
    return uniq


def climb(stream: list, lang: Language, rng: random.Random) -> tuple[float, dict]:
    """Mapping sign -> letter, one to one; when there are more signs than letters, a letter may take
    ceil(signs / letters) signs. Moves: a sign takes a free letter, or two signs swap letters."""
    signs = sorted(set(stream))
    letters = [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]
    cap = max(1, math.ceil(len(signs) / len(letters)))
    best_bits, best_map = math.inf, {}
    for _ in range(RESTARTS):
        pool = [c for c in letters for _ in range(cap)]
        rng.shuffle(pool)
        m = dict(zip(signs, pool))
        used = Counter(m.values())
        cur = lang.bits([m[s] for s in stream])
        for i in range(ITERS):
            t = 0.08 * (1 - i / ITERS) + 0.002
            cand = dict(m)
            s = rng.choice(signs)
            if rng.random() < 0.5:
                free = [c for c in letters if used[c] < cap]
                if not free:
                    continue
                cand[s] = rng.choice(free)
            else:
                s2 = rng.choice(signs)
                if s2 == s:
                    continue
                cand[s], cand[s2] = cand[s2], cand[s]
            new = lang.bits([cand[x] for x in stream])
            if new <= cur or rng.random() < math.exp((cur - new) / t):
                cur, m = new, cand
                used = Counter(m.values())
        if cur < best_bits:
            best_bits, best_map = cur, dict(m)
    return best_bits, best_map


def _init():
    for g in LANGUAGES:
        _LANGS[g] = Language(g, "medieval")


def _unit_job(args):
    name, stream, seed = args
    rng = random.Random(seed)
    rows = []
    for g in LANGUAGES:
        lang = _LANGS[g]
        real, mapping = climb(stream, lang, rng)
        nulls = [climb(shuffled(stream, rng), lang, rng)[0] for _ in range(NULL_DRAWS)]
        mean = sum(nulls) / len(nulls)
        sd = (sum((v - mean) ** 2 for v in nulls) / len(nulls)) ** 0.5
        rows.append((g, real, mean, sd, (mean - real) / sd if sd else 0.0, mapping))
    return name, len(stream), rows


def _control_job(args):
    g, length, seed = args
    rng = random.Random(seed)
    lang = _LANGS[g]
    out = []
    for _ in range(CONTROL_CHUNKS):
        plain = lang.control(length, rng)
        letters = sorted(set(plain))
        names = [f"S{i}" for i in range(len(letters))]
        rng.shuffle(names)
        key = dict(zip(letters, names))
        stream = [key[c] for c in plain]
        real, _m = climb(stream, lang, rng)
        nulls = [climb(shuffled(stream, rng), lang, rng)[0] for _ in range(NULL_DRAWS)]
        mean = sum(nulls) / len(nulls)
        sd = (sum((v - mean) ** 2 for v in nulls) / len(nulls)) ** 0.5
        out.append((real, mean, (mean - real) / sd if sd else 0.0, lang.bits(list(plain))))
    return g, out


def main() -> None:
    us = units()
    lengths = sorted(len(g) for _, g in us)
    median = lengths[len(lengths) // 2]
    print(f"{len(us)} units of {MIN_GLYPHS}+ glyphs (median {median}, longest {lengths[-1]}); {len(LANGUAGES)} languages; "
          f"annealing {RESTARTS} x {ITERS} moves; null {NULL_DRAWS} shuffles per unit and language; control {CONTROL_CHUNKS} chunks of {median} per language\n")
    sys.stdout.flush()
    with Pool(WORKERS, initializer=_init) as pool:
        print("== control: language text under a random key, climbed with its own model (bits real | null mean | z | bits of the plain text)")
        for g, rows in pool.imap_unordered(_control_job, [(g, median, 100 + i) for i, g in enumerate(LANGUAGES)]):
            print(f"   {g:<13} " + "   ".join(f"{r:.2f} | {m:.2f} | z {z:+.1f} | plain {p:.2f}" for r, m, z, p in rows))
            sys.stdout.flush()
        print("\n== units (best language first; z = (null mean - real) / null sd)")
        summary = []
        for name, n, rows in pool.imap_unordered(_unit_job, [(name, g, i) for i, (name, g) in enumerate(us)]):
            rows.sort(key=lambda r: -r[4])
            g, real, mean, sd, z, mapping = rows[0]
            summary.append((z, name, n, g, real, mean))
            print(f"-- {name} ({n} glyphs, {len(set(mapping))} signs)")
            for g, real, mean, sd, z, _m in rows[:5]:
                print(f"     {g:<13} real {real:.2f}  null {mean:.2f} ± {sd:.2f}  z {z:+.1f}")
            top = rows[0]
            print("     best mapping: " + " ".join(f"{s}={l}" for s, l in sorted(top[5].items())))
            sys.stdout.flush()
    print("\n== summary, units by z of their best language")
    for z, name, n, g, real, mean in sorted(summary, reverse=True):
        print(f"   z {z:+5.1f}  {name:<28} {n:4d} glyphs  {g:<13} real {real:.2f} null {mean:.2f}")


if __name__ == "__main__":
    main()
