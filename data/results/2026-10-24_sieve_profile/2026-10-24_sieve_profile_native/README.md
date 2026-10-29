# 2026-10-24 sieve_profile_native

```toml
jmeno = "sieve_profile_native"
datum = 2026-10-24
datum_zdroj = "git: commit d848327e, který přidal nejstarší soubor"
rodina = "sieve_profile"
co = "Síto zrychlené, verdikty bit po bitu (I177)"
otazka = "which parts of a core's run cost what: floor 1, the readback, and in floors 2+3 the walk (the text of the machine with the scribe, sieve_axes.generate), every measure step of sieve_targets.Lazy (its own time without the burns), the burns (draws of steps not measured, sieve_targets.burn), the free groups."
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/sieve_profile.py"
skripty = ["scripts/archive/sieve_profile.py"]
commit = "d848327e"
verdikt = "platí"
vysledek = "platí. (1) Jádra slepá k řidiči otočení (`sieve_axes.rule_blind`: 6 108 z 21 504 tříd program × buňka × automat, 28,4 % jader, 76 % jádro-sekund řezu `l2x`) píšou pod každým pravidlem týž text, takže se třída počítá jednou (prostor `l2xd`). (2) Patra 2+3 měří text jen do první padlé podmínky a přeskočené losy „spálí“, takže verdikt, pády a značky jsou jako plné měření; na 8 jádrech 2 258 → 958 s (−58 %). (3) Dvojčata programů (výstup obloukem na týž prstenec = paprsek, na sousední = projekce; 42 ze 192 programů délky 2) se nepouštějí, berou záznam dvojčete; přejmenování znaků jako symetrie neplatí. (4) Nativní jádro v C (chůze, čtení zpět, spálení losů, M1 M2 M3a M3y M9e M9a M14 M28; generátor = MT19937 Pythonu, `-ffp-contract=off`, `log2` z libm) pro x86_64 i aarch64, shodné s Pythonem bit po bitu; patra 2+3 221 → 28 ms na text (×7,9), přehrané úlohy ×5,7 až ×7,1. Profil v Pythonu: chůze 39 %, M1 27 %, spálení 14 %, M14 5 %."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Síto zrychlené, verdikty bit po bitu (I177)"
fakta = []
soubory = ["sieve_profile_native.json", "sieve_profile_native_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Síto zrychlené, verdikty bit po bitu (I177)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_profile_native.json](sieve_profile_native.json), [sieve_profile_native_run.txt](sieve_profile_native_run.txt).
