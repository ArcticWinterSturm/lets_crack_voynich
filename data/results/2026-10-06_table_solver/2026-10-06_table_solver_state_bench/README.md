# 2026-10-06 table_solver_state_bench

```toml
jmeno = "table_solver_state_bench"
datum = 2026-10-06
datum_zdroj = "git: commit 400b0e80, který přidal nejstarší soubor"
rodina = "table_solver"
co = "Otáčí tabulku poslední znak předchozího slova? (stav ze švu)"
otazka = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
mira = "nezapsáno"
nula = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
kontrola = "nezapsáno"
skript = "scripts/archive/table_solver.py"
skripty = ["scripts/archive/table_solver.py"]
commit = "400b0e80"
verdikt = ""
vysledek = "U rukou 2 a 3 padá pro tabulku s nejvýš čtvrtinou nulových slov (rukopis 8,7 tisíciny bitu na trojici, 1,4 odchylky, proti zasazené tabulce 66,1 a 10,1; se čtvrtinou nul 41,8 a 7,5), s polovinou nul padá slabě (21,8 a 3,5). Ruka 3 zvlášť 4,7 (0,6), ruka 2 13,1 (1,5); u ruky 1 test nerozhodne (16,3 až 19,7, 1,7 až 2,6 odchylky, zasazená tabulka tam 13,4 až 40,4). Tabulka se stavem vazbu sousedů schová, takže měření pořadí slov (F25) by ji neviděla; toto počítání ji vidí. Lamač potvrzuje počítání jen pro tabulku bez nul u rukou 2 a 3. · I36: Tabulka otáčená švem (slovo čtené tabulkou, kterou určí poslední znak slova před ním) v textu rukou 2 a 3 není; u ruky 1 nerozhodnuto (co říká poslední znak slova a o slově c při známém slově b mezi nimi, tisíciny bitu na trojici vnitřních slov řádku nad nulou, která stavy prohazuje mezi trojicemi se stejným b (odchylky): ruce 2 a 3 8,7 (1,4), po vyčištění 10,6 (1,7); ruka 2 13,1 (1,5); ruka 3 4,7 (0,6); ruka 1 16,3 (1,7), v pěti podobách textu 16,3 až 19,7 (1,7 až 2,6). Zrcadlově (první znak c o slově a): 9,6 (1,8) / 17,3 (2,1) / 10,4 (1,5) / 18,9 (2,0). Po řezu slitých slov ruce 2 a 3 19,9 až 22,7 (3,8 až 4,9), zrcadlově 14,7 až 22,6)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Otáčí tabulku poslední znak předchozího slova? (stav ze švu); docs/fakta/fakta.toml I36"
fakta = ["I36"]
soubory = ["table_solver_state_bench.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Otáčí tabulku poslední znak předchozího slova? (stav ze švu)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [table_solver_state_bench.txt](table_solver_state_bench.txt).
