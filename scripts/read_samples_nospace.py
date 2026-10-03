"""
The same without spaces, in case the spaces of the manuscript are not word spaces: letter trigram model of the
language without spaces, sign stream without spaces, solver with several signs per letter. For six languages:
a check that the language's own text without spaces is recovered, then Voynich B and the content-free recipe
solved, and three files for blind reading (2,400 letters each, cut every 80). Key: nospace_read_key.txt.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/read_samples_nospace.py
"""

import random
from pathlib import Path
from collections import Counter
from multiprocessing import Pool
import homophone_solver as H
from lm_gain import read_text
from substitution_solver import Model, LETTERS

H.RESTARTS = 4
NAMES = ("latin_platearius_practica", "italian_anonimo_romano_cronica", "hebrew_rashi_torah", "arabic_damiri_hayat_hayawan", "mhg_admonter_benediktinerregel", "judeoarabic_maimonides_guide")
SIZE = 30_000


def one(name):
    rng = random.Random(name)
    variants = H.texts()
    words = read_text(name); half = len(words) // 2
    letters = [c for w in words[:half] for c in w]
    alphabet = [c for c, _ in Counter(letters).most_common(LETTERS)]
    model = Model([tuple(c for c in letters if c in set(alphabet))], alphabet)
    own = [c for w in words[half:] for c in w if c in model.index][:SIZE]
    names = dict(zip(sorted(set(own)), rng.sample(range(1000), len(set(own)))))
    score, key = H.solve(model, [tuple(f"#{names[c]}" for c in own)], rng)
    recovered = sum(key[f"#{names[c]}"] == c for c in own) / len(own)
    plain = model.score_plain([tuple(own)])
    out = [f"{name}: plain {plain:.2f}; own text without spaces enciphered and solved: {recovered:.0%} of letters, {score:.2f}"]
    samples = []
    for label in ("Voynich B, free variants merged", "recipe without content"):
        glyphs = [g for w in variants[label] for g in w][:SIZE]
        score, key = H.solve(model, [tuple(glyphs)], rng)
        decoded = "".join(key[g] for g in glyphs[:2400])
        samples.append((label, decoded))
        out.append(f"   {label}: {score:.2f}; {len(key)} signs -> {len(set(key.values()))} letters")
    real = "".join(rng.choice(alphabet[:20]) if rng.random() < 0.08 else c for c in own[6000:8400])
    samples.append(("real text without spaces, 8 % letters wrong", real))
    rng.shuffle(samples)
    folder = Path("nospace_read"); folder.mkdir(exist_ok=True)
    for letter, (label, body) in zip("abc", samples):
        (folder / f"{name}_{letter}.txt").write_text("\n".join(body[i : i + 80] for i in range(0, len(body), 80)) + "\n")
        out.append(f"   {name}_{letter}: {label}")
    return "\n".join(out)


if __name__ == "__main__":
    with Pool(3) as pool:
        result = pool.map(one, NAMES)
    Path("nospace_read_key.txt").write_text("\n".join(result) + "\n")
    print("\n".join(result))
