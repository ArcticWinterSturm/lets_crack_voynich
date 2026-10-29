# 2026-10-06 table_solver_tail

```toml
jmeno = "table_solver_tail"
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
vysledek = "Zisk na skutečném textu se od zisků na zamíchaném neliší (z dvanácti případů je jednou nad všemi třemi zamíchanými a čtyřikrát pod všemi třemi) a starty se na klíči neshodnou (44 až 69 %, u zasazené tabulky 73 až 99 %). Zasazenou tabulku lamač najde až do 45 % nulových slov (u ruky 3 do 30 %); její zisk 1 542 až 7 329 je 2,4 až 4,7krát víc než u rukopisu. Totéž v pěti podobách textu (11 případů z 48 nad všemi zamíchanými, 16 pod), u slov bez začátku (F29; 363 až 575 proti 359 až 599) a po vrácených prohozeních (F30; rozdíl −135 až +60 natů): nic. · F29: Lamač nad slovy bez začátku (jádro s koncovkou jako jednotka, začátek slova jako znak navíc) nezíská v rukopisu nic nad zamíchaný text, u žádné ruky (zisk nejlepšího klíče ze tří startů, skutečný text / zamíchaný se švem (2×) / s rámem. Ruka 1: latina 445 / 433, 468 / 441; italština 436 / 437, 468 / 477; němčina 457 / 467, 444 / 447. Ruka 2: 382 / 382, 367 / 359; 363 / 376, 377 / 394; 369 / 397, 390 / 397. Ruka 3: 419 / 553, 561 / 536; 364 / 406, 591 / 544; 575 / 599, 588 / 540. Ruce 2 a 3 dohromady: 714 / 776, 779 / 687; 738 / 762, 760 / 724; 760 / 786, 783 / 699. Skutečný text neleží nad všemi třemi zamíchanými ani jednou z dvanácti; v klíči 66 až 84 % nulových slov)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Najde lamač v rukopisu tabulku „písmeno na slovo“?; docs/fakta/fakta.toml F29"
fakta = ["F29"]
soubory = ["table_solver_tail_run.txt", "table_solver_tail_run_23.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Najde lamač v rukopisu tabulku „písmeno na slovo“?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [table_solver_tail_run.txt](table_solver_tail_run.txt), [table_solver_tail_run_23.txt](table_solver_tail_run_23.txt).
