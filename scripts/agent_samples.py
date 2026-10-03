"""
Blind samples for "let a language model read the whole text and derive the grammar" (RemoteFox, 2 Oct 2026).

Four texts in the same shape (paragraphs and lines of Voynich B), each in its own random alphabet so that
the reader cannot recognize EVA or Latin by sight:
- Voynich B as written,
- Voynich B with the words shuffled inside every line (a grammar of word order found here is invented),
- the output of gen_d (no content by construction),
- a Latin herbal poured into the same lines (a grammar exists and should be found).
Which file is which is decided by the seed and written to agent_grammar_key.txt.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/agent_samples.py
"""

from __future__ import annotations

import random
import string
from pathlib import Path
from gen_d import BEST
from gen_d import generate
from lines import voynich_paragraphs
from lm_gain import read_text

SYMBOLS = string.ascii_lowercase + "0123456789"
LATIN = "latin_herbarium_egerton747"


def main() -> None:
    rng = random.Random(53)
    template = voynich_paragraphs("B")
    shuffled = [[rng.sample(line, len(line)) for line in p] for p in template]
    generated = generate(template, random.Random(101), *BEST)
    latin_words = iter(tuple(w) for w in read_text(LATIN))
    latin = [[[next(latin_words) for _ in line] for line in p] for p in template]

    samples = [("voynich B", template), ("voynich B shuffled inside lines", shuffled), ("gen_d", generated), ("latin herbal", latin)]
    rng.shuffle(samples)
    out = Path("agent_grammar")
    out.mkdir(exist_ok=True)
    key = []
    for letter, (name, text) in zip("abcd", samples):
        glyphs = sorted({g for p in text for line in p for w in line for g in w})
        table = dict(zip(glyphs, rng.sample(SYMBOLS, len(glyphs))))
        body = "\n\n".join("\n".join(" ".join("".join(table[g] for g in w) for w in line) for line in p) for p in text)
        (out / f"sample_{letter}.txt").write_text(body + "\n")
        key.append(f"sample_{letter}: {name}; {sum(len(line) for p in text for line in p)} words, {len(glyphs)} symbols")
    Path("agent_grammar_key.txt").write_text("\n".join(key) + "\n")
    print("\n".join(key))


if __name__ == "__main__":
    main()
