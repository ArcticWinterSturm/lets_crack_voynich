"""
The information budget of a word (RemoteFox, 14 Oct 2026: "něco co řekne, co tam teda je"): how many bits a word
of hands 2 and 3 carries, where in the word they sit, how much of them the context already gives, and what is left
for content; beside it the same bits for the units of languages (letter, crude syllable, word).

Measure  conditional entropies in bits per word, estimated on held-out words (every fifth) from the other words with
         Witten-Bell backoff down the context (the last element of the context dropped first) to an add-one
         unigram; an unseen test type counts as the unknown type. So every number is "bits a reader needs", not a
         plug-in entropy that rewards rare types, and a sparse context cannot cost more than no context.
Word     prefix, core, ending by word_parts; frame = prefix x ending. Context: the last glyph of the word before
         (the seam), the place of the word in the line (first, inside, last), the frame of the word before.
Rows     H(word), H(frame), H(core), H(core | frame), H(frame | core); H(frame | seam), H(frame | place),
         H(frame | seam, place), H(frame | previous frame); H(core | seam), H(core | frame, seam, place),
         H(core | previous core); the budget: what the context gives, what the frame keeps, what the core keeps.
Languages  for a few groups of data/period, the same held-out estimate of: bits per letter (trigram), bits per
         crude syllable (onset + vowel run + coda; bigram), bits per word (bigram); the entropy of a unit alone
         (unigram) too. A Voynich word's free content is then compared with these unit sizes.

Run from data/:
PYTHONPATH=../scripts python ../scripts/information_budget.py > information_budget_run.txt
"""

from __future__ import annotations

import re
import sys
import math
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402
from language_model import WORD  # noqa: E402
from language_model import strip_diacritics  # noqa: E402

LANGS = ("latin", "ofr", "italianmed", "mhg", "oldczech")
VOWELS = set("aeiouy")


def main() -> None:
    lines = [words for _, words in lamac.lines_with_pages("23")]
    rows = []
    for words in lines:
        prev_last, prev_frame, prev_core = "^", "^", "^"
        n = len(words)
        for i, w in enumerate(words):
            g = tuple(GLYPHS.findall(w))
            p, c, e = parts(g)
            frame = f"{p}·{e}"
            place = "first" if i == 0 else ("last" if i == n - 1 else "inside")
            rows.append({"word": w, "frame": frame, "core": c, "seam": prev_last, "place": place, "pframe": prev_frame, "pcore": prev_core})
            prev_last, prev_frame, prev_core = g[-1], frame, c
    train = [r for k, r in enumerate(rows) if k % 5]
    test = [r for k, r in enumerate(rows) if k % 5 == 0]
    print(f"ruce 2 a 3: {len(lines)} řádků, {len(rows)} slov; odhad na každém pátém slovu z ostatních ({len(train)} učení, {len(test)} zkouška)")

    def H(target, *context) -> float:
        return conditional_entropy(train, test, target, context)

    h_word, h_frame, h_core = H("word"), H("frame"), H("core")
    print("\n== slovo samo (bity na slovo)")
    print(f"   H(slovo) {h_word:.2f} | H(rám) {h_frame:.2f} | H(jádro) {h_core:.2f} | H(jádro | rám) {H('core', 'frame'):.2f} | H(rám | jádro) {H('frame', 'core'):.2f} | rám + jádro | rám = {h_frame + H('core', 'frame'):.2f}")
    print("\n== co o rámu říká kontext")
    print(f"   H(rám | šev) {H('frame', 'seam'):.2f} | H(rám | místo v řádku) {H('frame', 'place'):.2f} | H(rám | šev, místo) {H('frame', 'seam', 'place'):.2f} | H(rám | rám slova před) {H('frame', 'pframe'):.2f} | H(rám | šev, místo, rám před) {H('frame', 'seam', 'place', 'pframe'):.2f}")
    print("\n== co o jádru říká kontext")
    print(f"   H(jádro | šev) {H('core', 'seam'):.2f} | H(jádro | rám, šev, místo) {H('core', 'frame', 'seam', 'place'):.2f} | H(jádro | jádro slova před) {H('core', 'pcore'):.2f} | H(jádro | rám, šev, místo, jádro před) {H('core', 'frame', 'seam', 'place', 'pcore'):.2f}")
    frame_free = min(h_frame, H("frame", "seam"), H("frame", "seam", "place"), H("frame", "seam", "place", "pframe"))
    core_given_frame = H("core", "frame")
    core_free = min(core_given_frame, H("core", "frame", "seam", "place"), H("core", "frame", "seam", "place", "pcore"))
    print("\n== rozpočet (bity na slovo; kontext = nejlepší z výše uvedených, řidší kontext nesmí stát víc než chudší)")
    print(f"   slovo samo {h_word:.2f} = rám {h_frame:.2f} + jádro | rám {core_given_frame:.2f}")
    print(f"   kontext (šev, místo, slovo před) dává: z rámu {h_frame - frame_free:.2f}, z jádra {core_given_frame - core_free:.2f}")
    print(f"   volný obsah po kontextu: rám {frame_free:.2f} + jádro {core_free:.2f} = {frame_free + core_free:.2f} bitu na slovo")

    print("\n== jednotky jazyků (bity na jednotku, odhad na odloženém textu; sám = bez kontextu, v textu = s jednou nebo dvěma jednotkami před)")
    for group in LANGS:
        words = language_words(group)
        if not words:
            continue
        letters = [c for w in words for c in w]
        syllables = [s for w in words for s in syllabify(w)]
        u = {"písmeno": stream_bits(letters, 2), "slabika": stream_bits(syllables, 1), "slovo": stream_bits(words, 1)}
        print(f"   {group:<10} písmeno samo {u['písmeno'][0]:.2f}, v textu {u['písmeno'][1]:.2f} | slabika sama {u['slabika'][0]:.2f}, v textu {u['slabika'][1]:.2f} ({len(letters) / len(syllables):.1f} písmen) | slovo samo {u['slovo'][0]:.2f}, v textu {u['slovo'][1]:.2f} ({len(letters) / len(words):.1f} písmen)")


class Backoff:
    """Witten-Bell interpolation down a chain of ever shorter contexts (the last element dropped first), ending
    in an add-one unigram over the training types; an unseen test type counts as the unknown type."""

    def __init__(self, pairs: list[tuple[tuple, str]]):
        self.types = {t for _, t in pairs}
        self.v = len(self.types) + 1
        self.n = len(pairs)
        self.uni: Counter = Counter(t for _, t in pairs)
        self.joint: Counter = Counter()
        self.ctx: Counter = Counter()
        self.distinct: dict = {}
        for key, t in pairs:
            for k in range(len(key), 0, -1):
                sub = key[:k]
                self.joint[sub + (t,)] += 1
                self.ctx[sub] += 1
                self.distinct.setdefault(sub, set()).add(t)

    def prob(self, key: tuple, t) -> float:
        t = t if t in self.types else None
        p = (self.uni[t] + 1) / (self.n + self.v)
        for k in range(1, len(key) + 1):
            sub = key[:k]
            n = self.ctx.get(sub, 0)
            if not n:
                break
            d = len(self.distinct[sub])
            p = (self.joint[sub + (t,)] + d * p) / (n + d)
        return p


def conditional_entropy(train: list[dict], test: list[dict], target: str, context: tuple[str, ...]) -> float:
    """Bits of the target given the context on the test rows, Witten-Bell backoff from the training rows."""
    model = Backoff([(tuple(r[c] for c in context), r[target]) for r in train])
    return -sum(math.log2(model.prob(tuple(r[c] for c in context), r[target])) for r in test) / len(test)


def language_words(group: str) -> list[str]:
    words = []
    for path in sorted(Path("period").glob(f"{group}_*.txt")):
        text = strip_diacritics(path.read_text(encoding="utf-8", errors="replace").lower())
        words.extend(WORD.findall(text))
    return words[:300000]


def syllabify(word: str) -> list[str]:
    """Crude syllables: a run of consonants, a run of vowels, and the consonants up to the next vowel run go with
    the vowel run before them except the last consonant, which opens the next syllable (ma-gis-ter)."""
    chunks = re.findall(r"[^aeiouy]*[aeiouy]+|[^aeiouy]+$", word)
    out = []
    for i, ch in enumerate(chunks):
        if i and not (set(ch) & VOWELS):
            out[-1] += ch
            continue
        out.append(ch)
    fixed = []
    for i, s in enumerate(out):
        if i + 1 < len(out):
            m = re.match(r"(.*?[aeiouy]+)([^aeiouy]{2,})$", s)
            if m:
                fixed.append(m.group(1) + m.group(2)[:-1])
                out[i + 1] = m.group(2)[-1] + out[i + 1]
                continue
        fixed.append(s)
    return fixed or [word]


def stream_bits(stream: list[str], order: int) -> tuple[float, float]:
    """(unigram bits, bits with `order` units of context) on every fifth unit from the rest, Witten-Bell backoff."""
    train_idx = [i for i in range(order, len(stream)) if i % 5]
    test_idx = [i for i in range(order, len(stream)) if i % 5 == 0]
    model = Backoff([(tuple(reversed(stream[i - order:i])), stream[i]) for i in train_idx])
    b0 = -sum(math.log2(model.prob((), stream[i])) for i in test_idx) / len(test_idx)
    b1 = -sum(math.log2(model.prob(tuple(reversed(stream[i - order:i])), stream[i])) for i in test_idx) / len(test_idx)
    return b0, b1


if __name__ == "__main__":
    main()
