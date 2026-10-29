# 2026-10-06 table_solver

```toml
[rodina]
id = "table_solver"
datum = 2026-10-06
title = "série skriptu scripts/archive/table_solver.py"
description = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
zdroj = "série běhů téhož skriptu (scripts/archive/table_solver.py)"
listy = ["2026-10-06_table_solver_backwards", "2026-10-06_table_solver_backwards_bench", "2026-10-06_table_solver_bench", "2026-10-06_table_solver_bench_first", "2026-10-06_table_solver_careful", "2026-10-06_table_solver_careful_bench", "2026-10-06_table_solver_cleaned", "2026-10-06_table_solver_cleaned_bench", "2026-10-06_table_solver_fours", "2026-10-06_table_solver_fours_bench", "2026-10-06_table_solver_loose", "2026-10-06_table_solver_loose_bench", "2026-10-06_table_solver_standing", "2026-10-06_table_solver_standing_bench", "2026-10-06_table_solver_state", "2026-10-06_table_solver_state_bench", "2026-10-06_table_solver_tail", "2026-10-06_table_solver_tail_bench", "2026-10-06_table_solver_twos", "2026-10-06_table_solver_twos_bench"]
soubory = ["table_solver_run.txt", "table_solver_run_23.txt", "table_solver_run_first.txt"]
verdikt = ""
vysledek = "Zisk na skutečném textu se od zisků na zamíchaném neliší (z dvanácti případů je jednou nad všemi třemi zamíchanými a čtyřikrát pod všemi třemi) a starty se na klíči neshodnou (44 až 69 %, u zasazené tabulky 73 až 99 %). Zasazenou tabulku lamač najde až do 45 % nulových slov (u ruky 3 do 30 %); její zisk 1 542 až 7 329 je 2,4 až 4,7krát víc než u rukopisu. Totéž v pěti podobách textu (11 případů z 48 nad všemi zamíchanými, 16 pod), u slov bez začátku (F29; 363 až 575 proti 359 až 599) a po vrácených prohozeních (F30; rozdíl −135 až +60 natů): nic. · F27: Lamač tabulky „písmeno na slovo“ nezíská v rukopisu nic nad zamíchaný text, u žádné ruky a v žádném ze tří jazyků (zisk nejlepšího klíče ze tří startů nad klíčem, který nečte nic, v natech; text, jak je psán; skutečný text / zamíchaný se švem (2×) / s rámem. Ruka 1: latina 589 / 637, 636 / 640; italština 653 / 647, 678 / 639; němčina 637 / 653, 631 / 679. Ruka 2: 398 / 194, 137 / 532; 220 / 288, 236 / 129; 306 / 528, 573 / 529. Ruka 3: 675 / 714, 689 / 695; 641 / 780, 606 / 749; 747 / 762, 788 / 747. Ruce 2 a 3 dohromady: 184 / 557, 867 / 948; 415 / 353, 324 / 137; 1 011 / 1 012, 992 / 744. Skutečný text neleží nad všemi třemi zamíchanými ani jednou z devíti u rukou zvlášť a jednou ze tří u rukou 2 a 3 dohromady (italština, o 62 natů); starty se shodnou na 44 až 69 % skutečného textu (zamíchaný 37 až 68 %); v klíči 55 až 73 % nulových slov)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Najde lamač v rukopisu tabulku „písmeno na slovo“?; docs/fakta/fakta.toml F27"
fakta = ["F27"]
vyplneno = "auto"
```

Obal rodiny: běhy jedné rodiny úloh nebo série téhož skriptu, každý ve vlastní složce.

| datum | běh | verdikt | FAKTA |
|---|---|---|---|
| 2026-10-06 | [table_solver_backwards](2026-10-06_table_solver_backwards/README.md) | — | F30 |
| 2026-10-06 | [table_solver_backwards_bench](2026-10-06_table_solver_backwards_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_bench](2026-10-06_table_solver_bench/README.md) | — | F27 |
| 2026-10-06 | [table_solver_bench_first](2026-10-06_table_solver_bench_first/README.md) | — | — |
| 2026-10-06 | [table_solver_careful](2026-10-06_table_solver_careful/README.md) | — | — |
| 2026-10-06 | [table_solver_careful_bench](2026-10-06_table_solver_careful_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_cleaned](2026-10-06_table_solver_cleaned/README.md) | — | — |
| 2026-10-06 | [table_solver_cleaned_bench](2026-10-06_table_solver_cleaned_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_fours](2026-10-06_table_solver_fours/README.md) | — | F30 |
| 2026-10-06 | [table_solver_fours_bench](2026-10-06_table_solver_fours_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_loose](2026-10-06_table_solver_loose/README.md) | — | — |
| 2026-10-06 | [table_solver_loose_bench](2026-10-06_table_solver_loose_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_standing](2026-10-06_table_solver_standing/README.md) | — | — |
| 2026-10-06 | [table_solver_standing_bench](2026-10-06_table_solver_standing_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_state](2026-10-06_table_solver_state/README.md) | — | I36 |
| 2026-10-06 | [table_solver_state_bench](2026-10-06_table_solver_state_bench/README.md) | — | I36 |
| 2026-10-06 | [table_solver_tail](2026-10-06_table_solver_tail/README.md) | — | F29 |
| 2026-10-06 | [table_solver_tail_bench](2026-10-06_table_solver_tail_bench/README.md) | — | F29 |
| 2026-10-06 | [table_solver_twos](2026-10-06_table_solver_twos/README.md) | — | F30 |
| 2026-10-06 | [table_solver_twos_bench](2026-10-06_table_solver_twos_bench/README.md) | — | — |

Soubory: [table_solver_run.txt](table_solver_run.txt), [table_solver_run_23.txt](table_solver_run_23.txt), [table_solver_run_first.txt](table_solver_run_first.txt).
