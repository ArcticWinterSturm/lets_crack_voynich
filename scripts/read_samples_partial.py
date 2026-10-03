"""
Control for the blind reading: would a reader recognize a real text that the solver got only partly right?

For three languages: the real text with a share of its letters SYSTEMATICALLY replaced (a set of letters is
permuted among themselves, as when a solver gives several signs the wrong letter), so that about 40 % and
about 60 % of the letter tokens are wrong; next to them the Voynich B sample decoded by the solver with
several signs per letter (homophone_read/). Order shuffled; the key goes to partial_read_key.txt.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/read_samples_partial.py
"""

from __future__ import annotations

import random
from pathlib import Path
from collections import Counter
from lm_gain import read_text

NAMES = ("latin_aegidius_corboliensis_medicaminum", "judeoarabic_maimonides_guide", "arabic_abu_bakr_baytar_kamil_sinaatayn")
TARGETS = (0.4, 0.6)


def main() -> None:
    out = Path("partial_read")
    out.mkdir(exist_ok=True)
    keys = []
    for name in NAMES:
        rng = random.Random(name)
        words = read_text(name)
        sample = words[len(words) // 2 + 5000 : len(words) // 2 + 5400]
        counts = Counter(c for w in sample for c in w)
        total = sum(counts.values())
        letters = [c for c, _ in counts.most_common()]
        samples = []
        for target in TARGETS:
            order = letters[:]
            rng.shuffle(order)
            chosen, share = [], 0.0
            for letter in order:
                if share >= target:
                    break
                chosen.append(letter)
                share += counts[letter] / total
            rotated = chosen[1:] + chosen[:1]
            table = dict(zip(chosen, rotated))
            samples.append((f"real text, {share:.0%} of letter tokens systematically wrong ({len(chosen)} letters permuted)", " ".join("".join(table.get(c, c) for c in w) for w in sample)))
        voynich = next(line for line in Path("homophone_read_key.txt").read_text().splitlines() if line.startswith(name) and "Voynich" in line).split(":")[0]
        samples.append(("Voynich B decoded", Path(f"homophone_read/{voynich}.txt").read_text().strip()))
        rng.shuffle(samples)
        for letter, (label, body) in zip("abc", samples):
            (out / f"{name}_{letter}.txt").write_text(body + "\n")
            keys.append(f"{name}_{letter}: {label}")
    Path("partial_read_key.txt").write_text("\n".join(keys) + "\n")
    print("\n".join(keys))


if __name__ == "__main__":
    main()
