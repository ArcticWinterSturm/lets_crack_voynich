"""
The brute force over the wheel as a machine (RemoteFox, 12 Oct 2026: "vzít jednu větu a projebat to všema
iteracema kola s detektorama v latince ... funkce co orotuje kolo podle posledního písmene předchozího slova,
funkce co vyzkouší všechny kombinace staticky, ... a na konec narvat detektory všech jazyků").

Every hypothesis is a product of small functions, and every hypothesis turns the text into a stream of letters
that the language detector scores. Dimensions:
  abeceda    the row of seventeen read as an alphabet in order: START (which letter stands at row place 1,
             over the whole alphabet) x SMĚR (with or against the row); alphabets: Latin 23 letters and Italian 21
  nastavení  how the wheel is turned before a word: static; by the row place of the last glyph of the word before
             (the seam); by the place of the word in the line (one step per word, reset per line); by the quarter
             of the line (one step per quarter); by the extra letter at the start of the line (the row place of the
             first glyph of the line's first word, for the whole line). A turn by k steps shifts the letter read
             by k places along the alphabet.
  jednotka   which glyphs of a word are read: all; only those with a row place; the ending only; the core only
             (word_parts)
  čtení      the signs: as written; benches as `e e` and `e y e`; a gallows in a bench as gallows + `e e`
             (RemoteFox); the family of `a` as one sign (aiin/ar as their row places)
Glyphs without a row place are dropped. Score: the language model's bits per letter (scripts/language_model,
fold "medieval") for every language in LANGUAGES, and the lexicon share after cutting the stream into words; the
best language per hypothesis. The null is the field itself: thousands of wrong hypotheses give the distribution
of scores, and a right one has to stand out from it (reported: the top hypotheses with their margin over the
median of the field in standard deviations). Control: a chunk of Old French enciphered by one hypothesis of the
field into Voynich glyphs of the row, run through the same field; the planted hypothesis must come out first.
Text: the paragraph lines of f66r (label_pages); with an argument `ruka 1` the first WINDOW_WORDS words of the
paragraphs of that hand.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_brute.py > wheel_brute_run.txt
                PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_brute.py 'ruka 1' > wheel_brute_ruka1_run.txt
"""

from __future__ import annotations

import random
import statistics
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f57v_index_setting import ring_items, norm  # noqa: E402
from f57v_reading import joined  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from language_model import Language  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402

LANGUAGES = "latin ofr frm oldczech mhg enhg italianmed castilian".split()
ALPHABETS = {"latina 23": "abcdefghiklmnopqrstuxyz", "italština 21": "abcdefghilmnopqrstuvz"}
SETTINGS = ["staticky", "šev", "místo v řádku", "čtvrtina řádku", "písmeno navíc"]
UNITS = ["vše", "jen s místem v řádě", "koncovka", "jádro"]
READINGS = ["jak je psáno", "lavice = ee", "vysoký v lavici = k ee", "rodina a jeden znak"]
BENCH_GALLOWS = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
TOP = 15
WINDOW_WORDS = 3000


def row_places() -> dict:
    items = joined(ring_items())
    row = [t.replace("@", "").replace(";", "") for t, _s, _e in items["prstenec2"]][:17]
    places: dict = {}
    for i, t in enumerate(row):
        places.setdefault({"169v": "aiin"}.get(t, norm(t)), i)
    places["ar"] = places.get("r", 0)
    return places


PLACES = row_places()


def read_signs(word: str, reading: str) -> list[str]:
    g = GLYPHS.findall(word)
    if reading == "rodina a jeden znak":
        import re
        g = re.findall(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.", word)
    out = []
    for x in g:
        if reading == "lavice = ee" and x == "ch":
            out += ["e", "e"]
        elif reading == "lavice = ee" and x == "sh":
            out += ["e", "y", "e"]
        elif reading == "vysoký v lavici = k ee" and x in BENCH_GALLOWS:
            out += [BENCH_GALLOWS[x], "e", "e"]
        else:
            out.append(norm(x) if reading != "rodina a jeden znak" else (norm(x) if x not in ("ain", "aiin", "aiiin", "ar", "air", "aiir") else ("aiin" if x.endswith("n") else "ar")))
    return out


def unit_signs(word: str, unit: str, reading: str) -> list[str]:
    if unit in ("koncovka", "jádro"):
        g = GLYPHS.findall(word)
        start, core, ending = parts(tuple(g))
        part = ending if unit == "koncovka" else core
        return [] if part == "-" else read_signs(part, reading)
    signs = read_signs(word, reading)
    return [s for s in signs if s in PLACES] if unit == "jen s místem v řádě" else signs


def encode(lines: list, alphabet: str, start: int, direction: int, setting: str, unit: str, reading: str) -> list[str]:
    n = len(alphabet)
    out = []
    for words in lines:
        turn = 0
        line_turn = 0
        if setting == "písmeno navíc":
            first = GLYPHS.findall(words[0])
            line_turn = PLACES.get(norm(first[0]), 0) if first else 0
        prev_last = None
        for i, w in enumerate(words):
            if setting == "šev":
                turn = PLACES.get(prev_last, 0) if prev_last else 0
            elif setting == "místo v řádku":
                turn = i
            elif setting == "čtvrtina řádku":
                turn = int(i * 4 / len(words))
            elif setting == "písmeno navíc":
                turn = line_turn
            for s in unit_signs(w, unit, reading):
                p = PLACES.get(s)
                if p is None:
                    continue
                k = (start + direction * p + turn) % n
                out.append(alphabet[k])
            g = GLYPHS.findall(w)
            prev_last = norm(g[-1]) if g else None
    return out


def field(lines: list) -> list[tuple]:
    hyps = []
    for (aname, alphabet), start, direction, setting, unit, reading in product(ALPHABETS.items(), range(23), (1, -1), SETTINGS, UNITS, READINGS):
        if start >= len(alphabet):
            continue
        hyps.append((aname, start, direction, setting, unit, reading))
    return hyps


def score_all(lines: list, hyps: list, langs: dict, label: str) -> list[tuple]:
    rows = []
    for h in hyps:
        aname, start, direction, setting, unit, reading = h
        stream = encode(lines, ALPHABETS[aname], start, direction, setting, unit, reading)
        if len(stream) < 200:
            continue
        best = None
        for g, lang in langs.items():
            b = lang.bits(stream)
            if best is None or b < best[1]:
                best = (g, b)
        rows.append((best[1], best[0], len(stream), h))
    bits = [r[0] for r in rows]
    med, sd = statistics.median(bits), statistics.pstdev(bits)
    print(f"== {label}: {len(rows)} hypotéz; bity nejlepšího jazyka: medián {med:.3f}, sd {sd:.3f}, min {min(bits):.3f}")
    rows.sort()
    for b, g, n, h in rows[:TOP]:
        aname, start, direction, setting, unit, reading = h
        stream = encode(lines, ALPHABETS[aname], start, direction, setting, unit, reading)
        pieces, share = langs[g].segment(stream, min_len=4)
        words = " ".join(p for p in pieces if len(p) >= 4 and p in langs[g].lexicon)[:80]
        print(f"   {b:.3f} ({(med - b) / sd if sd else 0:+.1f} sd) {g:<10} n {n:5d} | {aname}, start {start}, směr {'+' if direction > 0 else '-'}, {setting}, {unit}, {reading} | slovník {share:.2f} | {words}")
    return rows


def control(langs: dict, hyp: tuple, rng: random.Random) -> list:
    """Old French under a hypothesis of the field: letters -> row signs, laid out as 30 lines of 10 words of 4..7 signs."""
    aname, start, direction, setting, unit, reading = hyp
    alphabet = ALPHABETS[aname]
    plain = [c for c in langs["ofr"].control(1500, rng) if c in alphabet]
    inverse = {}
    for sign, p in PLACES.items():
        inverse.setdefault(p, sign)
    lines, i = [], 0
    while i < len(plain) and len(lines) < 30:
        words, prev_last = [], None
        for wi in range(10):
            turn = 0
            if setting == "šev":
                turn = PLACES.get(prev_last, 0) if prev_last else 0
            elif setting == "místo v řádku":
                turn = wi
            elif setting == "čtvrtina řádku":
                turn = int(wi * 4 / 10)
            signs = []
            for _ in range(rng.randint(4, 7)):
                if i >= len(plain):
                    break
                k = alphabet.index(plain[i])
                p = (direction * (k - start - turn)) % len(alphabet)
                if p >= 17 or p not in inverse:
                    i += 1
                    continue
                signs.append(inverse[p])
                i += 1
            if signs:
                words.append("".join(signs))
                prev_last = norm(GLYPHS.findall(words[-1])[-1])
        lines.append(words)
    return lines


def main() -> None:
    rng = random.Random(1)
    langs = {g: Language(g, "medieval") for g in LANGUAGES}
    pages = read_pages()
    which = sys.argv[1] if len(sys.argv) > 1 else "f66r"
    if which.startswith("ruka"):
        hand = which.split()[1]
        lines = [["".join(w) for w in l.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))] for pg in pages.values() if pg.hand == hand and pg.name != "f57v" for l in pg.lines if l.kind.startswith("P")]
        lines = [l for l in lines if l]
        total, kept = 0, []
        for l in lines:
            if total >= WINDOW_WORDS:
                break
            kept.append(l)
            total += len(l)
        lines = kept
    else:
        page = pages[which]
        lines = [["".join(w) for w in l.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))] for l in page.lines if l.kind.startswith("P")]
        lines = [l for l in lines if l]
    hyps = field(lines)
    print(f"{which}: {len(lines)} řádků, {sum(len(l) for l in lines)} slov; řada: " + " ".join(f"{s}:{p + 1}" for s, p in sorted(PLACES.items(), key=lambda kv: kv[1])))
    print(f"pole hypotéz: {len(hyps)} (abeceda × start × směr × nastavení × jednotka × čtení); jazyky {LANGUAGES}\n")
    planted = ("latina 23", 5, 1, "šev", "vše", "jak je psáno")
    ctl_lines = control(langs, planted, rng)
    print("== kontrola: stará francouzština zašifrovaná hypotézou " + str(planted) + f", {sum(len(l) for l in ctl_lines)} slov")
    rows = score_all(ctl_lines, hyps, langs, "kontrola, pole nad zašifrovaným textem")
    rank = next((i for i, r in enumerate(rows) if r[3] == planted), None)
    print(f"   zasazená hypotéza je na místě {rank + 1 if rank is not None else 'nenalezena'} z {len(rows)}\n")
    score_all(lines, hyps, langs, which)


if __name__ == "__main__":
    main()
