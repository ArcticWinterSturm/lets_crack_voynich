# 2026-10-05 machines_selfsync

```toml
jmeno = "machines_selfsync"
datum = 2026-10-05
datum_zdroj = "git: commit 586858b2, který přidal nejstarší soubor"
rodina = ""
co = "Padají pravidelnosti rukopisu samy z šifry, která se srovnává podle posledního znaku?"
otazka = "A cipher that sets itself by the last glyph on the page: do the regularities of the manuscript fall out of the procedure by themselves? (RemoteFox, 5 Oct 2026)"
mira = "metrics.measured on the text taken through the layers of each of the four corpora (metrics.in_stack), the number of the 36 measures inside the range of B and the list of those outside, per text and by medians. Compared with the stored rows of O2, O10, S1, Naibbe, the recipe and the shuffled letters (metrics/machines_<corpus>.tsv). Reading back: the written text alone is read with the table (the row from the last glyph of the word before); the share of the letters of the input that return, the share of units whose \"opens a word\" mark returns, and the units lost for one damaged glyph (one glyph in every ERRORS-th word replaced). The edge of the line (docs/FAKTA.md A25): the share of words wit…"
nula = "nezapsáno"
kontrola = "N0 (no state: no seam), P1x (no rest: seam across the break), P1s (shuffled input)."
skript = "scripts/archive/machines_selfsync.py"
skripty = ["scripts/archive/machines_selfsync.py"]
commit = "586858b2"
verdikt = ""
vysledek = "šev z postupu padá sám, pořadí řeči ne; nesedí žádná varianta. Šev uvnitř řádku vzroste z 0,02 na 0,35 bitu (rukopis B 0,245) a vznikne, jen když stav mění samotný začátek slova (kotouč celých slov 0,012). Nepadá pořadí řeči (návaznost slov 1,19 bitu, po přeskáčku 0,036 proti 0,005), podíl slov jednou (nejvýš 52 % proti 65 %) ani obliba koncovek po arších (36 milibitů proti 169). · obliba archu z postupu padá, ale nejde dohromady s četnostmi slov; okraje řádku a slova psaná jednou nepadají. List seznamu na arch dá oblibu přesně (176 milibitů proti 169), ale čtyři nejčastější jádra spadnou ze 40 na 25 až 30 % (rukopis 54 %) a počet měr z 19 na 10 až 14. Slova jednou nejvýš 56,9 % proti 65,8 %."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Padají pravidelnosti rukopisu samy z šifry, která se srovnává podle posledního znaku?; docs/archiv/EXPERIMENTY_do_2026-10-29.md: Dá stroj se samosrovnáním začátek řádku, oblibu archu a slova psaná jednou jako vedlejší účinek? (druhé kolo)"
fakta = []
soubory = ["machines_selfsync_run.txt", "machines_selfsync_run2.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Padají pravidelnosti rukopisu samy z šifry, která se srovnává podle posledního znaku?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [machines_selfsync_run.txt](machines_selfsync_run.txt), [machines_selfsync_run2.txt](machines_selfsync_run2.txt).
