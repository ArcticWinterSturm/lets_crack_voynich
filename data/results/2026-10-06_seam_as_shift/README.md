# 2026-10-06 seam_as_shift

```toml
jmeno = "seam_as_shift"
datum = 2026-10-06
datum_zdroj = "git: commit 026d6f0c, který přidal nejstarší soubor"
rodina = ""
co = "Je šev pootočení kola? (jedno rozdělení začátků posunuté po kruhu)"
otazka = "Is the seam a wheel being turned: are the starts of words after different endings one distribution, shifted?"
mira = "For every common last glyph of a word (at least FLOOR pairs) the entropy of the first glyph of the next word inside the line, with its spread over RESAMPLES resamplings; and for every two endings the distance of their sorted shares (half the sum of absolute differences), against the same distance for two samples of those sizes drawn from one sorted distribution (their pooled one): the share of draws at least as far apart. A small share means the two endings cannot be one distribution shifted."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/seam_as_shift.py"
skripty = ["scripts/archive/analysis/seam_as_shift.py"]
commit = "026d6f0c"
verdikt = ""
vysledek = "padá spolehlivě: šev není jedno rozdělení posunuté po kruhu. Po různých koncích slova jsou začátky dalšího slova různě nerovné: entropie od 2,21 (`-n`, 3 487 dvojic) do 3,19 bitu (`-o`, 302 dvojic), při nejistotě kolem ±0,05 u častých konců; zasazený posun dá 2,83 až 2,97. Rozpětí je 0,3 až 1,3 bitu ve všech podobách a u všech rukou. Nejbližší dvojice konců `-y` a `-l` (vzdálenost 0,03 až 0,09) jedno rozdělení není ani tam. Každé nastavení má tedy vlastní tabulku, ne tutéž pootočenou. · I43: Šev není jedno rozdělení začátků posunuté po kruhu (entropie prvního znaku dalšího slova po konci slova, ruce 2 a 3, jak je psán: `-n` 2,21, `-s` 2,29, `-r` 2,39, `-l` 2,77, `-y` 2,78, `-d` 2,83, `-o` 3,19 (rozptyl od ±0,03 u `-y` po −0,20 / +0,11 u `-d`); rozpětí v ostatních podobách a u ostatních rukou 0,28 až 1,32 bitu. `-y` a `-l`: vzdálenost seřazených podílů 0,03 až 0,09 u rukou 2 a 3, nejmírnější zamítnutí v textu na samostatná slova a v bucket korpusu (1,5 až 3 %), jedno rozdělení to není ani tam; u ruky 1 0,18 až 0,21)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Je šev pootočení kola? (jedno rozdělení začátků posunuté po kruhu); docs/fakta/fakta.toml I43"
fakta = ["I43"]
soubory = ["seam_as_shift_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je šev pootočení kola? (jedno rozdělení začátků posunuté po kruhu)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [seam_as_shift_run.txt](seam_as_shift_run.txt).
