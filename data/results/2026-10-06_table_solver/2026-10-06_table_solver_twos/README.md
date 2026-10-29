# 2026-10-06 table_solver_twos

```toml
jmeno = "table_solver_twos"
datum = 2026-10-06
datum_zdroj = "git: commit 215f23fb, který přidal nejstarší soubor"
rodina = "table_solver"
co = "Najde lamač v rukopisu tabulku „písmeno na slovo“?"
otazka = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
mira = "nezapsáno"
nula = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
kontrola = "nezapsáno"
skript = "scripts/archive/table_solver.py"
skripty = ["scripts/archive/table_solver.py"]
commit = "215f23fb"
verdikt = ""
vysledek = "Zisk na skutečném textu se od zisků na zamíchaném neliší (z dvanácti případů je jednou nad všemi třemi zamíchanými a čtyřikrát pod všemi třemi) a starty se na klíči neshodnou (44 až 69 %, u zasazené tabulky 73 až 99 %). Zasazenou tabulku lamač najde až do 45 % nulových slov (u ruky 3 do 30 %); její zisk 1 542 až 7 329 je 2,4 až 4,7krát víc než u rukopisu. Totéž v pěti podobách textu (11 případů z 48 nad všemi zamíchanými, 16 pod), u slov bez začátku (F29; 363 až 575 proti 359 až 599) a po vrácených prohozeních (F30; rozdíl −135 až +60 natů): nic. · Trasa přes 17 poloh a 4 čtvrtiny padá; prohazování po dvou, po čtyřech a obrácený řádek padají pro tabulku „písmeno na slovo“ do 45 % nul; volné přeházení slov v řádku je otevřené a od postupu bez paměti ho měření neodliší. Měří se pořadí slov, čtení středu jako úpravy slova (krok 2) tím změřené není. · F30: Lamač po vrácení prohození slov v řádku po dvou, po čtyřech a pozpátku (čtení středu f57v jako „prohazuj řetězce“) nezíská v rukopisu nic nad zamíchaný text (zisk nejlepšího klíče ze tří startů, celá slova, skutečný text / zamíchaný se švem; ruka 1 latina; italština, ruka 2, ruka 3. Po dvou: 611 / 640; 656 / 647, 533 / 546; 534 / 545, 730 / 732; 740 / 737. Po čtyřech: 652 / 605; 643 / 646, 547 / 564; 531 / 555, 680 / 720; 743 / 717. Pozpátku: 614 / 608; 626 / 652, 285 / 238; 89 / 224, 704 / 752; 707 / 647. Rozdíl skutečný minus zamíchaný −135 až +60 natů)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Najde lamač v rukopisu tabulku „písmeno na slovo“?; remotefox/remotefox_analyza_kola_pokusy.md: Je střed kola návod k přeskládání slov?; docs/fakta/fakta.toml F30"
fakta = ["F30"]
soubory = ["table_solver_twos_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Najde lamač v rukopisu tabulku „písmeno na slovo“?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [table_solver_twos_run.txt](table_solver_twos_run.txt).
