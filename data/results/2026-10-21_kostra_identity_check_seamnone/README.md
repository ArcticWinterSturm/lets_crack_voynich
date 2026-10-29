# 2026-10-21 kostra_identity_check_seamnone

```toml
jmeno = "kostra_identity_check_seamnone"
datum = 2026-10-21
datum_zdroj = "git: commit 7208487c, který přidal nejstarší soubor"
rodina = ""
co = "Why does floor 2, measure v3, single out k 0 (the wheel does not turn) of k4c23signs2signrnearest and k4c34..."
otazka = "Why does floor 2, measure v3, single out k 0 (the wheel does not turn) of k4c23signs2signrnearest and k4c34... (d -0.33 to -0.39 against null wheels -0.05 to 0.00)? Hypothesis to test: at k 0 the device is nearly the identity (a sign of ring 4 writes the same sign of the row under it), so the unwound text is nearly the manuscript itself and carries its own seam (I90), which the shuffled words break."
mira = "kostra_unwind's v3 on the same text: d = bits per cut letter on the manuscript minus the same on its words shuffled across all lines (texts_v3, bits_cut: every page at the setting that cuts the most of its words, ties by EM), turn vword, step 0, the five SEAMS_PLAIN. Printed per seam: wheel the true device, as the run (reproduces the run's d); in-page the true device, the reference words shuffled only inside every page (the page's words kept): what is left of d when only the place of a word inside its page moves; common the true device, every page at one common setting (all 59 tried; the setting cutting the most words shown, and the range): d without the free setting per page; identity a de…"
nula = "the identity on a shuffled copy of the manuscript (texts_v3 with text shuffled); the run's null wheels are not repeated."
kontrola = "the wheel row must reproduce the run's d (data/lamac_kostra_p2v3_k4c23signs2signrnearest_g2-4_B_s8_nul25_*_run.txt). From the code, before measuring: under seamnone at k 0 a word parses the same wherever it stands on its page, so in-page and common give d = 0 exactly and the identity d = 0 exactly."
skript = "scripts/archive/kostra_identity_check.py"
skripty = ["scripts/archive/kostra_identity_check.py"]
commit = "7208487c"
verdikt = ""
vysledek = "nezapsáno"
zdroj_vysledku = ""
fakta = []
soubory = ["kostra_identity_check_seamnone_run.txt"]
data_v_gitu = true
vyplneno = "auto, výsledek nezapsán"
```

Why does floor 2, measure v3, single out k 0 (the wheel does not turn) of k4c23signs2signrnearest and k4c34...

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu. Výsledek ve FAKTA ani v zápisu pokusu, který by soubory jmenoval, není.

Soubory: [kostra_identity_check_seamnone_run.txt](kostra_identity_check_seamnone_run.txt).
