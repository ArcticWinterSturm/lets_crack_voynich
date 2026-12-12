# 2026-10-03 fixed_offset

```toml
jmeno = "fixed_offset"
datum = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
rodina = ""
co = "Sparse cipher with a fixed offset: is a valid word always followed at the same distance by another valid one?"
otazka = "Fixed-offset test for a sparse cipher with chained signal words (design by kralyk, 3 Oct 2026)."
mira = "nezapsáno"
nula = "words shuffled inside every line (N2, the main one: keeps which words are on which line and smears an exact offset) and inside every paragraph (N1). Global statistic: the sum of S(A) over the words; and how many words have S(A) above the 95th percentile of their own N2 values."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/fixed_offset.py"
skripty = ["scripts/archive/analysis/fixed_offset.py"]
commit = "3c3488a4"
verdikt = "slabé"
vysledek = "slabé: kontrola neprošla with either measure, the test says nothing about the hypothesis. A planted cipher without errors is not found by the sum of scores (−1.5 deviations). Manuscript: sum +0.9 / +2.9 / +0.1 (hands 1–3), pairs +1.4 / +0.1 / −1.8; unreadable without power."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Řídká šifra s pevným odstupem: stojí za platným slovem vždy stejně daleko další platné?"
fakta = []
soubory = ["fixed_offset_run.txt", "fixed_offset_run_first.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Sparse cipher with a fixed offset: is a valid word always followed at the same distance by another valid one?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [fixed_offset_run.txt](fixed_offset_run.txt), [fixed_offset_run_first.txt](fixed_offset_run_first.txt).
