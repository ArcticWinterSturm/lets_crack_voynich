# 2026-10-06 state_from_seam

```toml
jmeno = "state_from_seam"
datum = 2026-10-06
datum_zdroj = "git: commit 400b0e80, který přidal nejstarší soubor"
rodina = ""
co = "Otáčí tabulku poslední znak předchozího slova? (stav ze švu)"
otazka = "Is the table turned by the seam: does the last glyph of the word before decide how a word is read?"
mira = "Triples a b c of neighbouring inner words of a line. X is the class of the last glyph of a (the STATES commonest last glyphs and \"other\"), Y the type of b (one of the TOP commonest), Z the type of c (the TOP commonest and \"other\"). G of the table X x Z inside every stratum of Y, summed: what the last glyph of a tells of c once b is known. Thousandths of a bit per triple above the null. Mirrored: the lines read from the end and the state made by the first glyph, \"what the first glyph of c tells of a once b is known\"; which side of the seam is the one that changes is not known (FAKTA D6)."
nula = "The states permuted among the triples of the same b: the tables X x Y (the seam) and Y x Z (the tie of neighbours) stay exactly as they are, so does the sparseness of the counts. What is left in the measure besides the cipher is what a line is made of (the colour of the line: the last glyph of a and the word c come from the same line), so the same is measured on the same lines with their inner words in random order (SCRAMBLES times); the order is the difference. The repetition of hand 2 at distance 2 is order too and counts: for hand 2 a difference is not yet a table."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/state_from_seam.py"
skripty = ["scripts/archive/analysis/state_from_seam.py"]
commit = "400b0e80"
verdikt = ""
vysledek = "U rukou 2 a 3 padá pro tabulku s nejvýš čtvrtinou nulových slov (rukopis 8,7 tisíciny bitu na trojici, 1,4 odchylky, proti zasazené tabulce 66,1 a 10,1; se čtvrtinou nul 41,8 a 7,5), s polovinou nul padá slabě (21,8 a 3,5). Ruka 3 zvlášť 4,7 (0,6), ruka 2 13,1 (1,5); u ruky 1 test nerozhodne (16,3 až 19,7, 1,7 až 2,6 odchylky, zasazená tabulka tam 13,4 až 40,4). Tabulka se stavem vazbu sousedů schová, takže měření pořadí slov (F25) by ji neviděla; toto počítání ji vidí. Lamač potvrzuje počítání jen pro tabulku bez nul u rukou 2 a 3. · I36: Tabulka otáčená švem (slovo čtené tabulkou, kterou určí poslední znak slova před ním) v textu rukou 2 a 3 není; u ruky 1 nerozhodnuto (co říká poslední znak slova a o slově c při známém slově b mezi nimi, tisíciny bitu na trojici vnitřních slov řádku nad nulou, která stavy prohazuje mezi trojicemi se stejným b (odchylky): ruce 2 a 3 8,7 (1,4), po vyčištění 10,6 (1,7); ruka 2 13,1 (1,5); ruka 3 4,7 (0,6); ruka 1 16,3 (1,7), v pěti podobách textu 16,3 až 19,7 (1,7 až 2,6). Zrcadlově (první znak c o slově a): 9,6 (1,8) / 17,3 (2,1) / 10,4 (1,5) / 18,9 (2,0). Po řezu slitých slov ruce 2 a 3 19,9 až 22,7 (3,8 až 4,9), zrcadlově 14,7 až 22,6)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Otáčí tabulku poslední znak předchozího slova? (stav ze švu); docs/fakta/fakta.toml I36"
fakta = ["I36"]
soubory = ["state_from_seam_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Otáčí tabulku poslední znak předchozího slova? (stav ze švu)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [state_from_seam_run.txt](state_from_seam_run.txt).
