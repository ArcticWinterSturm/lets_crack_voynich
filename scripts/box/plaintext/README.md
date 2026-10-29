# Otevřený text: `box.plaintext`

Strana otevřeného textu šifry: model jazyka, ve kterém je otevřený text, texty zasazené do kontrol a otevřený text složený do písmen řady kola. Fáze 1b refaktoringu sem přenesla jména, která ze `geo_readback.py` bere živý kód mimo vlnu 1; fáze 2 přidá celé moduly (`period_battery`, `real_scripts`, `forward`, `self_citation`).

## Jak to zavolat

```python
from box.plaintext import latin17

model = latin17.LatinModel.trained(held_out=latin17.PLANT_TEXT)   # bigramy a trigramy latiny v 17 písmenech řady, bez zasazeného textu
word = latin17.fold("secretum")                                    # indexy do LETTERS17 (j y -> i, v w -> u, k q -> c, x z -> s, p -> f)
share = latin17.letters_back(decoded, plain)                       # podíl písmen otevřeného textu, který čtení vrátí
```

## Moduly

| modul | co | odkud |
|---|---|---|
| `latin17` | `LETTERS17`, `FOLD17`, `fold`, `LatinModel`, `LM_LETTERS`, `PLANT_TEXT`, `letters_back`, `edit_distance`, `NPLACE` (17 míst řady), `MAX_LETTERS`, `SLIP_LETTERS` | `geo_readback.py`, doslova |

Data bere `LatinModel` z `box.sources.corpora` (dobové texty bez zasazeného).
