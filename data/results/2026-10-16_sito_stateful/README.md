# 2026-10-16 sito_stateful

```toml
[rodina]
id = "sito_stateful"
datum = 2026-10-16
title = "série skriptu scripts/archive/sito_stateful.py"
description = "The sieve with state (RemoteFox, 16 Oct 2026): can a wheel that TURNS while the scribe writes make Old French into a text of the manuscript's shape, where the stateless sieve could not (data/results/…"
zdroj = "série běhů téhož skriptu (scripts/archive/sito_stateful.py)"
listy = ["2026-10-16_fingerprint", "2026-10-16_fingerprints"]
soubory = ["sito_stateful_jobs.txt", "sito_stateful_run.txt"]
verdikt = "slabé / s výhradou"
vysledek = "slabé. Kontrola neprošla: zasazená stavová šifra `k2 below whole | char+17` 27/36 a její nula také 27/36, zasazený program mezi programy pod `char+17` první ze 117, ale zasazené pravidlo 126. ze 145 → 36 měr najdou program, otáčení nevidí. Zasazená šifra proti rukopisu ve všech 30 kombinacích (bez stavu / se stavem × slovo / slabika / kus × 5 přepisů) 1 až 6/36. Zkušební střípek 15 konfigurací (4 vyřazeny počty, 6 s nulou): nejlepší 10/36 při nule 5 (`k4 above next whole + facing above half2 | quarter/word`, slovo, `end_rev`); rukopis sám 35/36. · I128: Síto se stavem (145 pravidel otáčení × slovo/slabika/kus × 5 přepisů koncovek) je slabé: kontrola neprošla, zasazená `k2 below whole | char+17` 27/36 a její nula 27/36, zasazené pravidlo 126. ze 145 (program první ze 117) (zasazená šifra proti rukopisu ve 30 kombinacích 1 až 6/36; zkušební střípek 15 konfigurací, nejlepší 10/36 při nule 5 (`quarter/word`, `end_rev`); rukopis 35/36)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Síto se stavem (I128); docs/fakta/fakta.toml I128"
fakta = ["I128"]
vyplneno = "auto"
```

Obal rodiny: běhy jedné rodiny úloh nebo série téhož skriptu, každý ve vlastní složce.

| datum | běh | verdikt | FAKTA |
|---|---|---|---|
| 2026-10-16 | [fingerprint](2026-10-16_fingerprint/README.md) | — | — |
| 2026-10-16 | [fingerprints](2026-10-16_fingerprints/README.md) | — | — |

Soubory: [sito_stateful_jobs.txt](sito_stateful_jobs.txt), [sito_stateful_run.txt](sito_stateful_run.txt).
