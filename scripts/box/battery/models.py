"""
The models of the decryption battery (README.md beside this file), built from box.sources.corpora and bundled as JSON
for the pool (data/ beside this file; `python -m box.battery build` from data/).

languages17   every period language with at least readback.LANG_MIN_LETTERS letters after the fold into the 17
              classes of the row (latin17.fold), its first readback.LANG_LETTERS letters, the loop of the blind
              reading's language models (bruteforcers/f58r_blind/languages.py) with a trigram counted in the same
              loop (as scripts/analysis/lang_power.py); counts + 0.5, stored as log2. Loaded for a set of languages
              (MEDIEVAL by default, RemoteFox 2 Nov 2026: only the medieval European ones) as log2 ratios against
              their pooled model (the mean of their probabilities), so a string's log-likelihood ratio is a sum of
              lookups.
latin         the Latin of the period over the full alphabet LATIN (j -> i, v and w -> u), every Latin text but the
              held-out one, letters running across words and lines: log2 unigram, bigram and trigram (counts + 0.5),
              and the word forms (each form's count), the dictionary of the tests d1-d3.
Held out      HELD_OUT: the plant texts (latin17.PLANT_TEXT; the second plant's German text), as the blind reading's
              models hold them out, so a plant is never read by a model that has seen it.
"""

from __future__ import annotations

import json
import functools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

import numpy as np

from box import job
from box import sources
from box.wheel import readback
from box.plaintext import latin17

NP = latin17.NPLACE
LATIN = "abcdefghiklmnopqrstuxyz"
LATIN_FOLD = {"j": "i", "v": "u", "w": "u"}
LATIN_LETTERS = 3_000_000
DICTIONARY_MIN = 2
MEDIEVAL = (
    "latin",
    "italian",
    "italianmed",
    "northitalian",
    "venetian",
    "lombard",
    "lombardapoc",
    "ligurianapoc",
    "piedmontese",
    "sicilian",
    "sardinian",
    "friulian",
    "romansh",
    "francoitalian",
    "occitan",
    "catalan",
    "castilian",
    "aragonese",
    "leonese",
    "navarro",
    "portuguese",
    "ofr",
    "frm",
    "mhg",
    "enhg",
    "mnd",
    "mdu",
)
HELD_OUT = {"latin": latin17.PLANT_TEXT, "enhg": "enhg_bergrecht_johann_von_gelnhausen_ubersetzer"}
DATA = Path(__file__).resolve().parent / "data"
LANGUAGES_FILE = "languages17.json"
LATIN_FILE = "latin.json"
ROUND = 4


@dataclass
class Languages17:
    """Rows = languages; log2 ratios against the pooled model: unigram [L, 17], bigram [L, 289], trigram [L, 4913]."""

    names: list[str]
    d_uni: np.ndarray
    d_bi: np.ndarray
    d_tri: np.ndarray
    pooled_uni: np.ndarray
    pooled_bi: np.ndarray

    def index(self, name: str) -> int:
        return self.names.index(name)


@dataclass
class Latin:
    """log2 unigram [A], bigram [A, A], trigram [A, A, A] over LATIN; the word forms with their counts."""

    uni: np.ndarray
    bi: np.ndarray
    tri: np.ndarray
    forms: dict[str, int]


def build() -> None:
    DATA.mkdir(exist_ok=True)
    names, counts = train_languages17()
    (DATA / LANGUAGES_FILE).write_text(json.dumps(languages17_json(names, counts), separators=(",", ":")) + "\n")
    latin = train_latin()
    (DATA / LATIN_FILE).write_text(json.dumps(latin, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(f"{len(names)} languages -> {DATA / LANGUAGES_FILE}; Latin {len(latin['forms'])} forms -> {DATA / LATIN_FILE}")


def train_languages17() -> tuple[list[str], list[tuple[np.ndarray, np.ndarray, np.ndarray]]]:
    names, out = [], []
    for language in sources.corpora.languages():
        uni = np.full(NP, 0.5)
        bi = np.full((NP, NP), 0.5)
        tri = np.full((NP, NP, NP), 0.5)
        before, last, taken, read = None, None, 0, 0
        for line in sources.corpora.words(language, tokenizer="model", held_out=HELD_OUT.get(language)):
            text = "".join(line)
            read += len(text)
            for letter in latin17.fold(text):
                uni[letter] += 1
                if last is not None:
                    bi[last, letter] += 1
                    if before is not None:
                        tri[before, last, letter] += 1
                before, last = last, letter
                taken += 1
            if taken >= readback.LANG_LETTERS or read >= readback.LANG_CHARACTERS:
                break
        if taken < readback.LANG_MIN_LETTERS:
            continue
        names.append(language)
        out.append((uni, bi, tri))
    return names, out


def languages17_json(names: list[str], counts: list) -> dict:
    size = len(names)
    return {
        "held_out": HELD_OUT,
        "letters": readback.LANG_LETTERS,
        "names": names,
        "log_uni": np.round([np.log2(u / u.sum()) for u, _, _ in counts], ROUND).tolist(),
        "log_bi": np.round([np.log2(b / b.sum(1, keepdims=True)).reshape(-1) for _, b, _ in counts], ROUND).tolist(),
        "log_tri": np.round([np.log2(t / t.sum(2, keepdims=True)).reshape(-1) for _, _, t in counts], ROUND).tolist(),
    }


def latin_letters(word: str) -> str:
    return "".join(c for c in (LATIN_FOLD.get(c, c) for c in word) if c in LATIN)


def train_latin() -> dict:
    a = len(LATIN)
    index = {c: k for k, c in enumerate(LATIN)}
    uni = np.full(a, 0.5)
    bi = np.full((a, a), 0.5)
    tri = np.full((a, a, a), 0.5)
    forms: Counter = Counter()
    before, last, taken = None, None, 0
    for line in sources.corpora.words("latin", tokenizer="model", held_out=HELD_OUT["latin"]):
        for word in line:
            letters = latin_letters(word)
            if not letters:
                continue
            forms[letters] += 1
            for c in letters:
                x = index[c]
                uni[x] += 1
                if last is not None:
                    bi[last, x] += 1
                    if before is not None:
                        tri[before, last, x] += 1
                before, last = last, x
                taken += 1
        if taken >= LATIN_LETTERS:
            break
    return {
        "held_out": HELD_OUT["latin"],
        "alphabet": LATIN,
        "letters": taken,
        "uni": np.round(np.log2(uni / uni.sum()), ROUND).tolist(),
        "bi": np.round(np.log2(bi / bi.sum(1, keepdims=True)), ROUND).tolist(),
        "tri": np.round(np.log2(tri / tri.sum(2, keepdims=True)), ROUND).tolist(),
        "forms": {w: n for w, n in sorted(forms.items()) if n >= DICTIONARY_MIN},
    }


@functools.cache
def languages17(names: tuple[str, ...] | None = MEDIEVAL) -> Languages17:
    """
    The bundled 17-class models of `names` (None: every language of the bundle) against their pooled model.

    Raises:
        ValueError: A file built with other held-out texts, or a language it does not have.
    """
    data = json.loads(bundled(LANGUAGES_FILE).read_text())
    if data["held_out"] != HELD_OUT:
        raise ValueError(f"{LANGUAGES_FILE}: held out {data['held_out']}, expected {HELD_OUT}: rebuild it")
    chosen = list(names) if names is not None else data["names"]
    missing = [name for name in chosen if name not in data["names"]]
    if missing:
        raise ValueError(f"{LANGUAGES_FILE} has no {missing}")
    rows = [data["names"].index(name) for name in chosen]
    uni = np.array(data["log_uni"])[rows]
    bi = np.array(data["log_bi"])[rows].reshape(len(rows), NP, NP)
    tri = np.array(data["log_tri"])[rows].reshape(len(rows), NP, NP, NP)
    pooled_uni = np.log2(np.exp2(uni).mean(0))
    pooled_uni -= np.log2(np.exp2(pooled_uni).sum())
    pooled_bi = np.exp2(bi).mean(0)
    pooled_bi = np.log2(pooled_bi / pooled_bi.sum(1, keepdims=True))
    pooled_tri = np.exp2(tri).mean(0)
    pooled_tri = np.log2(pooled_tri / pooled_tri.sum(2, keepdims=True))
    size = len(rows)
    return Languages17(
        chosen,
        uni - pooled_uni,
        (bi - pooled_bi).reshape(size, NP * NP),
        (tri - pooled_tri).reshape(size, NP**3),
        pooled_uni,
        pooled_bi,
    )


@functools.cache
def latin() -> Latin:
    """
    The bundled Latin model and dictionary.

    Raises:
        ValueError: A file built with another held-out text or alphabet.
    """
    data = json.loads(bundled(LATIN_FILE).read_text())
    if data["held_out"] != HELD_OUT["latin"] or data["alphabet"] != LATIN:
        raise ValueError(f"{LATIN_FILE}: held out {data['held_out']}, alphabet {data['alphabet']}: rebuild it")
    return Latin(np.array(data["uni"]), np.array(data["bi"]), np.array(data["tri"]), data["forms"])


def bundled(name: str) -> Path:
    """The file beside this module where it is (the repo, the pool's bundle of box/), else through box.job."""
    local = DATA / name
    return local if local.exists() else job.bundle_file(name)
