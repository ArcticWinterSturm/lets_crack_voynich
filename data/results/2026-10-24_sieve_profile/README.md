# 2026-10-24 sieve_profile

```toml
[rodina]
id = "sieve_profile"
datum = 2026-10-24
title = "série skriptu scripts/archive/sieve_profile.py"
description = "Where the time of the sieve (sieve_pool.py, l2x / l2xd) goes, on real cores."
zdroj = "série běhů téhož skriptu (scripts/archive/sieve_profile.py)"
listy = ["2026-10-24_sieve_profile_native", "2026-10-24_sieve_profile_python"]
soubory = ["sieve_profile_run.txt"]
verdikt = "platí"
vysledek = "platí. (1) Jádra slepá k řidiči otočení (`sieve_axes.rule_blind`: 6 108 z 21 504 tříd program × buňka × automat, 28,4 % jader, 76 % jádro-sekund řezu `l2x`) píšou pod každým pravidlem týž text, takže se třída počítá jednou (prostor `l2xd`). (2) Patra 2+3 měří text jen do první padlé podmínky a přeskočené losy „spálí“, takže verdikt, pády a značky jsou jako plné měření; na 8 jádrech 2 258 → 958 s (−58 %). (3) Dvojčata programů (výstup obloukem na týž prstenec = paprsek, na sousední = projekce; 42 ze 192 programů délky 2) se nepouštějí, berou záznam dvojčete; přejmenování znaků jako symetrie neplatí. (4) Nativní jádro v C (chůze, čtení zpět, spálení losů, M1 M2 M3a M3y M9e M9a M14 M28; generátor = MT19937 Pythonu, `-ffp-contract=off`, `log2` z libm) pro x86_64 i aarch64, shodné s Pythonem bit po bitu; patra 2+3 221 → 28 ms na text (×7,9), přehrané úlohy ×5,7 až ×7,1. Profil v Pythonu: chůze 39 %, M1 27 %, spálení 14 %, M14 5 %."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Síto zrychlené, verdikty bit po bitu (I177)"
fakta = []
vyplneno = "auto"
```

Obal rodiny: běhy jedné rodiny úloh nebo série téhož skriptu, každý ve vlastní složce.

| datum | běh | verdikt | FAKTA |
|---|---|---|---|
| 2026-10-24 | [sieve_profile_native](2026-10-24_sieve_profile_native/README.md) | platí | — |
| 2026-10-24 | [sieve_profile_python](2026-10-24_sieve_profile_python/README.md) | — | — |

Soubory: [sieve_profile_run.txt](sieve_profile_run.txt).
