# 2026-10-21 seam_table_canon

```toml
jmeno = "seam_table_canon"
datum = 2026-10-21
datum_zdroj = "git: commit a8325a35, který přidal nejstarší soubor"
rodina = ""
co = "Tabulka švu v abecedě kola (I145)"
otazka = "The seam table in the alphabet of the wheel: what the last unit of a word says of the first unit, the beginning and the ending of the next word, and the groups of marks of rings 1 and 3 of f57v read against it (I90 again)."
mira = "nezapsáno"
nula = "the words dealt anew inside each line (same code, same filter), DEALS times; z of a cell = (lift - mean lift of the null) / its standard deviation (on the lift, not the count: dealing moves words off the line end and so changes the row sums, e.g. -am). Bits = mutual information of the table minus the mean of the null."
kontrola = "none planted: the table is a description of the text; the check against chance is the z."
skript = "scripts/analysis/sev/seam_table_canon.py"
skripty = ["scripts/analysis/sev/seam_table_canon.py"]
commit = "a8325a35"
verdikt = "platí / s výhradou"
vysledek = "platí. Poslední rozdělení, ruce 1 až 3: první jednotka nese 0,212 bitu, nula 0,021, nad nulou 0,190. Nejsilnější `-s`>`aiin` 7,53× (z 16,2), dál `-air`>`al` 5,88×, `-ar`>`am` 5,28×, `-e`>`k` 4,87×, `-o`>`r` 3,66×, `-o`>`l` 2,95×. Ruce 2 a 3: z 15 nejsilnějších švů v EVA drží 13 (pryč `-d`>`a`, `-y`>`r`), sloučené buňky se rozpadnou a zostří (`-s`>`a` 4,72 → `-s`>`aiin` 9,57, `-r`>`a` 3,28 → `-r`>`aiin` 5,84, `-e`>`k` 4,48 → 5,32, `-l`>`k` 2,61 → 4,07); v ruce 1 nově `-o`>`l` 6,54× a `-o`>`r` 4,42×. Skupiny značek prstenců 1 a 3 (I90) sedí 12 ze 14 (ruka 1 12 ze 13), s háčkem 13 z 15 (ruka 1 10 z 12). · I145: Tabulka švu v abecedě kola (rodina `a` jedna jednotka, `ee`, lavice `e`+X+`e`, `k` ≠ `t`, čtení po výskytu): silné švy drží a zostří se, skupiny značek prstenců 1 a 3 (I90) sedí 12 ze 14 (poslední rozdělení, ruce 1 až 3, 28 393 dvojic: první jednotka 0,212 bitu, nula 0,021, nad nulou 0,190; nejsilnější `-s`>`aiin` 7,53× (z 16,2), `-air`>`al` 5,88×, `-ar`>`am` 5,28×, `-e`>`k` 4,87× (z 10,2), `-o`>`r` 3,66× (z 12,2), `-o`>`l` 2,95× (z 11,9); ruce 2 a 3: z 15 nejsilnějších švů v EVA drží 13 (pryč `-d`>`a`, `-y`>`r`), `-s`>`a` 4,72 → `-s`>`aiin` 9,57, `-e`>`k` 4,48 → 5,32, `-l`>`k` 2,61 → 4,07; I90 12 ze 14 (ruka 1 12 ze 13), s háčkem `r`/`s` 13 z 15 (ruka 1 10 z 12))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Tabulka švu v abecedě kola (I145); docs/fakta/fakta.toml I145"
fakta = ["I145"]
soubory = ["seam_table_canon_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Tabulka švu v abecedě kola (I145)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [seam_table_canon_run.txt](seam_table_canon_run.txt).
