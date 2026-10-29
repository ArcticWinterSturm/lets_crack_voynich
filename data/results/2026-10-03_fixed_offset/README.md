# 2026-10-03 fixed_offset

```toml
jmeno = "fixed_offset"
datum = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, který přidal nejstarší soubor"
rodina = ""
co = "Řídká šifra s pevným odstupem: stojí za platným slovem vždy stejně daleko další platné?"
otazka = "Fixed-offset test for a sparse cipher with chained signal words (design by kralyk, 3 Oct 2026)."
mira = "nezapsáno"
nula = "words shuffled inside every line (N2, the main one: keeps which words are on which line and smears an exact offset) and inside every paragraph (N1). Global statistic: the sum of S(A) over the words; and how many words have S(A) above the 95th percentile of their own N2 values."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/fixed_offset.py"
skripty = ["scripts/archive/analysis/fixed_offset.py"]
commit = "3c3488a4"
verdikt = "slabé"
vysledek = "slabé: kontrola neprošla ani jednou mírou, o hypotéze test nic neříká. Zasazenou šifru bez chyb součet skóre nenajde (−1,5 odchylky). Rukopis: součet +0,9 / +2,9 / +0,1 (ruce 1–3), dvojice +1,4 / +0,1 / −1,8; bez síly nečitelné."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Řídká šifra s pevným odstupem: stojí za platným slovem vždy stejně daleko další platné?"
fakta = []
soubory = ["fixed_offset_run.txt", "fixed_offset_run_first.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Řídká šifra s pevným odstupem: stojí za platným slovem vždy stejně daleko další platné?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [fixed_offset_run.txt](fixed_offset_run.txt), [fixed_offset_run_first.txt](fixed_offset_run_first.txt).
