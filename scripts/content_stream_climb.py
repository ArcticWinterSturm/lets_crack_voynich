"""
Does the part of the word that the state does not bind carry a language, one letter per word? (RemoteFox,
12 Oct 2026: the key of a word is its start and gallows, bound to the seam and the place in the line (I103);
the last glyph, the ending and the count of `e` are the least bound, so if the text is a cipher with one letter
per word, the plaintext is there.)

Streams: for every hand (1, 2, 3) and for all together, the paragraph lines in order, one symbol per word:
  poslední glyf   the last glyph of the word
  koncovka        the ending of the word (word_parts), "-" when it has none
  počet e         the number of `e` with a bench as two and a gallows in a bench as a gallows and two `e`
                  (RemoteFox: `ch` = `ee`, `ckh` = `k` + `ee`), capped at 5
  jádro           the first glyph of the core (word_parts), a key part, as a control that should NOT be language
A window of WINDOW symbols is taken from the stream (contiguous, from a random start). For every window and
language a one-to-one key symbol -> letter is searched by annealing (scripts/substitution_climb.climb) and the
window is judged by the lexicon share after the best key (scripts/language_model.Language.segment), against the
same for the window shuffled (NULL_DRAWS). Control: a chunk of the language's held-out text of WINDOW letters under
a random key (what a real language gives). Languages: LANGUAGES.

Second round (argument `skupiny`; RemoteFox: the cipher changes with every line, so take lines with the same
first sign): the lines grouped by the first glyph of their first word, groups of MIN_GROUP lines and more, the
streams "koncovka" and "poslední glyf" of each group (all of it, up to WINDOW), hands 2, 3 and all.

Environment: WORKERS (3), NULL_DRAWS (2), HANDS (1,2,3,all).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/content_stream_climb.py > content_stream_climb_run.txt
                PYTHONPATH=../scripts uv run --project .. python ../scripts/content_stream_climb.py skupiny > content_stream_climb_skupiny_run.txt
"""

from __future__ import annotations

import os
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import substitution_climb as sc  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from language_model import Language, shuffled  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402

LANGUAGES = "latin ofr frm oldczech mhg enhg italianmed castilian".split()
WINDOW = 3000
NULL_DRAWS = int(os.environ.get("NULL_DRAWS", 2))
WORKERS = int(os.environ.get("WORKERS", 3))
HANDS = os.environ.get("HANDS", "1,2,3,all").split(",")
MIN_WORD = 4
MIN_GROUP = 150
BENCH_GALLOWS = {"ckh", "cth", "cph", "cfh"}

_LANGS: dict = {}


def e_count(g: list) -> str:
    n = 0
    for x in g:
        if x == "e":
            n += 1
        elif x in ("ch", "sh"):
            n += 2
        elif x in BENCH_GALLOWS:
            n += 2
    return str(min(n, 5))


def symbols(word: str) -> dict:
    g = GLYPHS.findall(word)
    start, core, ending = parts(tuple(g))
    cg = GLYPHS.findall(core) if core != "-" else []
    return {"poslední glyf": g[-1], "koncovka": ending, "počet e": e_count(g), "jádro": cg[0] if cg else "-"}


def streams() -> dict:
    by_hand: dict = defaultdict(lambda: defaultdict(list))
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                for w in line.words:
                    word = "".join(w)
                    if "?" in word or not GLYPHS.findall(word):
                        continue
                    s = symbols(word)
                    for feat, sym in s.items():
                        by_hand[page.hand][feat].append(sym)
                        by_hand["all"][feat].append(sym)
    return by_hand


def grouped_streams() -> dict:
    out: dict = defaultdict(lambda: defaultdict(list))
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if not line.kind.startswith("P"):
                continue
            words = ["".join(w) for w in line.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))]
            if len(words) < 3:
                continue
            first = GLYPHS.findall(words[0])[0]
            for hand in (page.hand, "all"):
                if hand not in ("2", "3", "all"):
                    continue
                for w in words:
                    sym = symbols(w)
                    for feat in ("koncovka", "poslední glyf"):
                        out[(hand, first, feat)]["s"].append(sym[feat])
                out[(hand, first, "lines")]["n"].append(1)
    return out


def _init():
    sc.ITERS, sc.RESTARTS = 6000, 2
    for g in LANGUAGES:
        _LANGS[g] = Language(g, "medieval")


def _job(args):
    name, stream, seed = args
    rng = random.Random(seed)
    rows = []
    for g in LANGUAGES:
        lang = _LANGS[g]
        bits, m = sc.climb(stream, lang, rng)
        pieces, share = lang.segment([m[x] for x in stream], min_len=MIN_WORD)
        null_shares, null_bits = [], []
        for _ in range(NULL_DRAWS):
            sh = shuffled(stream, rng)
            nb, nm = sc.climb(sh, lang, rng)
            null_bits.append(nb)
            null_shares.append(lang.segment([nm[x] for x in sh], min_len=MIN_WORD)[1])
        words = " ".join(p for p in pieces if len(p) >= MIN_WORD and p in lang.lexicon)[:100]
        rows.append((g, share, sum(null_shares) / NULL_DRAWS, bits, sum(null_bits) / NULL_DRAWS, m, words))
    return name, len(stream), len(set(stream)), rows


def _control(args):
    g, seed = args
    rng = random.Random(seed)
    lang = _LANGS[g]
    plain = lang.control(WINDOW, rng)
    letters = sorted(set(plain))
    names = [f"S{i}" for i in range(len(letters))]
    rng.shuffle(names)
    key = dict(zip(letters, names))
    stream = [key[c] for c in plain]
    bits, m = sc.climb(stream, lang, rng)
    share = lang.segment([m[x] for x in stream], min_len=MIN_WORD)[1]
    sh = shuffled(stream, rng)
    nb, nm = sc.climb(sh, lang, rng)
    return g, bits, share, nb, lang.segment([nm[x] for x in sh], min_len=MIN_WORD)[1]


def main() -> None:
    rng = random.Random(5)
    jobs = []
    if len(sys.argv) > 1 and sys.argv[1] == "skupiny":
        grouped = grouped_streams()
        for (hand, first, feat), d in sorted(grouped.items()):
            if feat == "lines":
                continue
            n_lines = len(grouped[(hand, first, "lines")]["n"])
            if n_lines < MIN_GROUP:
                continue
            full = d["s"]
            start = rng.randrange(max(1, len(full) - WINDOW))
            jobs.append((f"ruka {hand}, řádky na {first} ({n_lines} řádků), {feat}", full[start:start + WINDOW], len(jobs)))
    else:
        by_hand = streams()
        for hand in HANDS:
            for feat in ("poslední glyf", "koncovka", "počet e", "jádro"):
                full = by_hand[hand][feat]
                start = rng.randrange(max(1, len(full) - WINDOW))
                jobs.append((f"ruka {hand}, {feat}", full[start:start + WINDOW], len(jobs)))
    print(f"{len(jobs)} proudů (okno {WINDOW} slov), {len(LANGUAGES)} jazyků, žíhání 2 x 6000, nula {NULL_DRAWS} přeházení, kontrola jazyk pod klíčem\n")
    sys.stdout.flush()
    with Pool(WORKERS, initializer=_init) as pool:
        print("== kontrola: jazyk pod náhodným klíčem: bity po výstupu | podíl ve slovech 4+ || přeházený: bity | podíl")
        for g, b, s, nb, ns in pool.imap_unordered(_control, [(g, 100 + i) for i, g in enumerate(LANGUAGES)]):
            print(f"   {g:<11} {b:.2f} | {s:.2f} || {nb:.2f} | {ns:.2f}")
            sys.stdout.flush()
        print("\n== proudy: jazyk, podíl ve slovech 4+ po nejlepší záměně (přeházený proud), bity (přeházený)")
        for name, n, k, rows in pool.imap_unordered(_job, jobs):
            rows.sort(key=lambda r: -(r[1] - r[2]))
            print(f"-- {name} ({n} slov, {k} symbolů)")
            for g, share, nshare, bits, nbits, m, words in rows[:4]:
                print(f"     {g:<11} words {share:.2f} (shuffled {nshare:.2f})  bits {bits:.2f} (shuffled {nbits:.2f})  {words}")
            top = rows[0]
            print("     záměna: " + " ".join(f"{s}={l}" for s, l in sorted(top[5].items())))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
