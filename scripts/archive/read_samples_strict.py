"""
Samples for blind reading after the strict solver (substitution_solver.py): for six languages three files of
about 400 words each: Voynich B solved under the language's model, a foreign text enciphered and solved under
the same model, and the real text with 8 % of its letters wrong. Order shuffled; the key goes to
substitution_read_key.txt. Needs the solved Voynich samples in substitution/ (written by substitution_solver.py).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/read_samples_strict.py
"""

import random
from pathlib import Path
from collections import Counter
from lm_gain import read_text
from substitution_solver import Model, solve, scramble, WORDS, LETTERS, FOREIGN

TEXTS = ["hebrew_rashi_torah", "arabic_damiri_hayat_hayawan", "persian_nizami_arudi_chahar_maqala", "latin_platearius_practica", "italian_anonimo_romano_cronica", "mhg_admonter_benediktinerregel"]
out = Path("substitution_read")
out.mkdir(exist_ok=True)
keys = []
for name in TEXTS:
    rng = random.Random(name)
    words = read_text(name)
    half = len(words) // 2
    alphabet = [c for c, _ in Counter(c for w in words[:half] for c in w).most_common(LETTERS)]
    model = Model(words[:half], alphabet)
    foreign_name = FOREIGN[1] if name.startswith("latin") else FOREIGN[0]
    foreign = [tuple(w) for w in read_text(foreign_name)[:WORDS]]
    cipher = scramble(foreign, rng)
    _, key = solve(model, cipher, rng)
    gibberish = " ".join("".join(key.get(c, "?") for c in w) for w in cipher[:400])
    real = []
    for w in words[half + 3000 : half + 3400]:
        real.append("".join(rng.choice(alphabet[:20]) if rng.random() < 0.08 else c for c in w))
    samples = [("voynich B solved", Path(f"substitution/{name}.txt").read_text().strip()), ("foreign text solved", gibberish), ("real text, 8 % letters wrong", " ".join(real))]
    rng.shuffle(samples)
    for letter, (label, body) in zip("abc", samples):
        (out / f"{name}_{letter}.txt").write_text(body + "\n")
        keys.append(f"{name}_{letter}: {label}")
Path("substitution_read_key.txt").write_text("\n".join(keys) + "\n")
print("\n".join(keys))
