# 2026-10-06 table_solver_tail_bench

```toml
jmeno = "table_solver_tail_bench"
datum = 2026-10-06
datum_zdroj = "git: commit 215f23fb, který přidal nejstarší soubor"
rodina = "table_solver"
co = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
otazka = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
mira = "nezapsáno"
nula = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
kontrola = "nezapsáno"
skript = "scripts/archive/table_solver.py"
skripty = ["scripts/archive/table_solver.py"]
commit = "215f23fb"
verdikt = ""
vysledek = "F29: Lamač nad slovy bez začátku (jádro s koncovkou jako jednotka, začátek slova jako znak navíc) nezíská v rukopisu nic nad zamíchaný text, u žádné ruky (zisk nejlepšího klíče ze tří startů, skutečný text / zamíchaný se švem (2×) / s rámem. Ruka 1: latina 445 / 433, 468 / 441; italština 436 / 437, 468 / 477; němčina 457 / 467, 444 / 447. Ruka 2: 382 / 382, 367 / 359; 363 / 376, 377 / 394; 369 / 397, 390 / 397. Ruka 3: 419 / 553, 561 / 536; 364 / 406, 591 / 544; 575 / 599, 588 / 540. Ruce 2 a 3 dohromady: 714 / 776, 779 / 687; 738 / 762, 760 / 724; 760 / 786, 783 / 699. Skutečný text neleží nad všemi třemi zamíchanými ani jednou z dvanácti; v klíči 66 až 84 % nulových slov)"
zdroj_vysledku = "docs/fakta/fakta.toml F29"
fakta = ["F29"]
soubory = ["table_solver_tail_bench.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Solver of a table cipher: is the manuscript "one letter per word, read from a table", written in the order of speech?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [table_solver_tail_bench.txt](table_solver_tail_bench.txt).
