# Plaintext: `box.plaintext`

The plaintext side of the cipher: the language model the plaintext is in, the texts planted into the checks, and the plaintext folded into the letters of a wheel row. Phase 1b of the refactoring brought here the names that live code outside wave 1 takes from `geo_readback.py`; phase 2 will add whole modules (`period_battery`, `real_scripts`, `forward`, `self_citation`).

## How to call it

```python
from box.plaintext import latin17

model = latin17.LatinModel.trained(held_out=latin17.PLANT_TEXT)   # bigrams and trigrams of Latin in the 17 letters of the row, without the planted text
word = latin17.fold("secretum")                                    # indices into LETTERS17 (j y -> i, v w -> u, k q -> c, x z -> s, p -> f)
share = latin17.letters_back(decoded, plain)                       # share of the plaintext letters that the reading returns
```

## Modules

| module | what | from |
|---|---|---|
| `latin17` | `LETTERS17`, `FOLD17`, `fold`, `LatinModel`, `LM_LETTERS`, `PLANT_TEXT`, `letters_back`, `edit_distance`, `NPLACE` (17 places of the row), `MAX_LETTERS`, `SLIP_LETTERS` | `geo_readback.py`, verbatim |

| `folded17` | another seventeen letters, with all five vowels: `a b c d e f g i l m n o p r s t u` (`j y` → `i`, `v w` → `u`, `k q` → `c`, `x z` → `s`, without `h`); `fold`, `unfold`, `trained(language, held_out)` = unigram, bigram and trigram (a table 18 × 18 × 18 with the start of the chain), `plain(language, n)` = letters of the held-out text of the language | new 5 Dec 2026; the folding was taken as an idea from another agent's probe and written anew (tests `tests/box/battery/test_many_to_one.py`) |

`LatinModel` takes its data from `box.sources.corpora` (period texts without the planted one). `folded17` is not the alphabet of the row (`latin17` keeps `h` and reads `p` as `f`): it is for a reader that folds the units of the manuscript many-to-one into letters (`box.battery.many_to_one`).
