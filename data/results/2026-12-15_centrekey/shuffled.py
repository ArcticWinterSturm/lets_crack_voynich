"""Exploratory one matched deal per subset, shared by every vocabulary and letter fold."""

import random
from centre import CENTRE, Search, folded17, latin17, lexicon_of, models, units, wheel

rng = random.Random(53201)
items = {i.text: units(i) for i in wheel.centre()}
deals = {}
for group, keys in [
    ("legacy8", CENTRE),
    ("nine", list(items)),
    ("omit_uncertain", [k for k in items if k != "aralarar"]),
]:
    lengths = [len(items[k]) for k in keys]
    pool = [s for k in keys for s in items[k]]
    rng.shuffle(pool)
    it = iter(pool)
    deals[group] = [tuple(next(it) for _ in range(n)) for n in lengths]
    assert list(it) == []

print("lexicon fold subset key_found cutoff")
for name in ["battery", "latin", "italianmed", "italian"]:
    lex = models.latin().forms if name == "battery" else lexicon_of(name)
    for scheme in [latin17, folded17]:
        folded = sorted({tuple(map(int, scheme.fold(w))) for w in lex})
        search = Search(folded)
        for group, words in deals.items():
            _, found, cut = search.best(words, max_skips=2, signs_given=True)
            print(name, scheme.__name__.split(".")[-1], group, int(bool(found)), int(cut), flush=True)
