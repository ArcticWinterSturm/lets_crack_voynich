# 2026-10-06 table_solver_bench

```toml
jmeno = "table_solver_bench"
datum = 2026-10-06
datum_zdroj = "git: commit 400b0e80, který přidal nejstarší soubor"
rodina = "table_solver"
co = "Najde lamač v rukopisu tabulku „písmeno na slovo“?"
otazka = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
mira = "nezapsáno"
nula = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
kontrola = "nezapsáno"
skript = "scripts/archive/table_solver.py"
skripty = ["scripts/archive/table_solver.py"]
commit = "400b0e80"
verdikt = ""
vysledek = "Zisk na skutečném textu se od zisků na zamíchaném neliší (z dvanácti případů je jednou nad všemi třemi zamíchanými a čtyřikrát pod všemi třemi) a starty se na klíči neshodnou (44 až 69 %, u zasazené tabulky 73 až 99 %). Zasazenou tabulku lamač najde až do 45 % nulových slov (u ruky 3 do 30 %); její zisk 1 542 až 7 329 je 2,4 až 4,7krát víc než u rukopisu. Totéž v pěti podobách textu (11 případů z 48 nad všemi zamíchanými, 16 pod), u slov bez začátku (F29; 363 až 575 proti 359 až 599) a po vrácených prohozeních (F30; rozdíl −135 až +60 natů): nic. · F27: Lamač tabulky „písmeno na slovo“ nezíská v rukopisu nic nad zamíchaný text, u žádné ruky a v žádném ze tří jazyků (zisk nejlepšího klíče ze tří startů nad klíčem, který nečte nic, v natech; text, jak je psán; skutečný text / zamíchaný se švem (2×) / s rámem. Ruka 1: latina 589 / 637, 636 / 640; italština 653 / 647, 678 / 639; němčina 637 / 653, 631 / 679. Ruka 2: 398 / 194, 137 / 532; 220 / 288, 236 / 129; 306 / 528, 573 / 529. Ruka 3: 675 / 714, 689 / 695; 641 / 780, 606 / 749; 747 / 762, 788 / 747. Ruce 2 a 3 dohromady: 184 / 557, 867 / 948; 415 / 353, 324 / 137; 1 011 / 1 012, 992 / 744. Skutečný text neleží nad všemi třemi zamíchanými ani jednou z devíti u rukou zvlášť a jednou ze tří u rukou 2 a 3 dohromady (italština, o 62 natů); starty se shodnou na 44 až 69 % skutečného textu (zamíchaný 37 až 68 %); v klíči 55 až 73 % nulových slov)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Najde lamač v rukopisu tabulku „písmeno na slovo“?; docs/fakta/fakta.toml F27"
fakta = ["F27"]
soubory = ["table_solver_bench.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Najde lamač v rukopisu tabulku „písmeno na slovo“?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [table_solver_bench.txt](table_solver_bench.txt).
