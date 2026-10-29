"""
Samples for blind reading after the solver with several signs per letter (homophone_solver.py): for the three
closest languages three files each: Voynich B (spaces regular, line forms undone, free variants merged)
solved, the content-free recipe gen_e solved the same way, and the real text with 8 % of its letters wrong.
Order shuffled; the key with scores and sign -> letter tables goes to homophone_read_key.txt.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/read_samples_variants.py
"""

import random
from pathlib import Path
from collections import Counter
import homophone_solver as H
from lm_gain import read_text
from substitution_solver import Model, LETTERS, WORDS

H.RESTARTS = 5
variants = H.texts()
out = Path("homophone_read"); out.mkdir(exist_ok=True)
keys = []
for name in ("judeoarabic_maimonides_guide", "latin_aegidius_corboliensis_medicaminum", "arabic_abu_bakr_baytar_kamil_sinaatayn"):
    rng = random.Random(name)
    words = read_text(name); half = len(words) // 2
    alphabet = [c for c, _ in Counter(c for w in words[:half] for c in w).most_common(LETTERS)]
    model = Model(words[:half], alphabet)
    samples = []
    for label in ("Voynich B, + spaces regular, first line undone", "recipe without content"):
        text = variants[label]
        score, key = H.solve(model, text, rng)
        used = Counter(key.values())
        samples.append((label, " ".join("".join(key[g] for g in w) for w in text[:400]), f"{score:.2f}; {len(key)} signs -> {len(used)} letters: " + " ".join(f"{g}>{l}" for g, l in key.items())))
    real = ["".join(rng.choice(alphabet[:20]) if rng.random() < 0.08 else c for c in w) for w in words[half + 3000 : half + 3400]]
    samples.append(("real text, 8 % letters wrong", " ".join(real), ""))
    rng.shuffle(samples)
    for letter, (label, body, note) in zip("abc", samples):
        (out / f"{name}_{letter}.txt").write_text(body + "\n")
        keys.append(f"{name}_{letter}: {label} {note}")
Path("homophone_read_key.txt").write_text("\n".join(keys) + "\n")
print("\n".join(k[:330] for k in keys))
