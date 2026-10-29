# 2026-10-05 label_first_glyph

```toml
jmeno = "label_first_glyph"
datum = 2026-10-05
datum_zdroj = "git: commit ede8a2f5, který přidal nejstarší soubor"
rodina = ""
co = "Jsou popisky běžná slova s jedním nebo dvěma znaky navíc vpředu?"
otazka = "Are labels ordinary words with an extra glyph or two in front? (RemoteFox, 5 Oct 2026)"
mira = "(the one the corpus uses for the first word of a line): a glyph is taken off when the rest stands inside lines at least FLOOR times and at least TIMES as often as the whole word. Counted with one glyph taken off, and with two (only where one does not do). Words of the labels (loci of kind L), against the first word of a line (where the effect is known), the second word, the words inside lines, inside words of the same lengths as the labels, and inside words written once (labels are rare words, so the rare words are the fair comparison)."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/label_first_glyph.py"
skripty = ["scripts/archive/analysis/label_first_glyph.py"]
commit = "ede8a2f5"
verdikt = "ne"
vysledek = "ne. popisky znak navíc vpředu nemají. Po sejmutí jednoho znaku zbyde běžné slovo u 7,9 % popisků (1 038), u slov uvnitř řádku 7,3 %, u prvního slova řádku 33,1 %; po sejmutí dvou 19,1 % proti 10,9 %, ale slova psaná jednou mají 24,4 %, takže je to vlastnost vzácných slov."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Jsou popisky běžná slova s jedním nebo dvěma znaky navíc vpředu?"
fakta = []
soubory = ["label_first_glyph_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Jsou popisky běžná slova s jedním nebo dvěma znaky navíc vpředu?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [label_first_glyph_run.txt](label_first_glyph_run.txt).
