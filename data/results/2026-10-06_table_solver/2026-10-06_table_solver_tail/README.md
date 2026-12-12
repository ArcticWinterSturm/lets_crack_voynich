# 2026-10-06 table_solver_tail

```toml
jmeno = "table_solver_tail"
datum = 2026-10-06
datum_zdroj = "git: commit 215f23fb, which added the oldest file"
rodina = "table_solver"
co = "Does the cracker find a table \"letter per word\" in the manuscript?"
otazka = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
mira = "nezapsáno"
nula = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
kontrola = "nezapsáno"
skript = "scripts/archive/table_solver.py"
skripty = ["scripts/archive/table_solver.py"]
commit = "215f23fb"
verdikt = ""
vysledek = "The gain on the real text does not differ from the gains on shuffled ones (of twelve cases it is once above all three shuffled and four times below all three) and the starts do not agree on the key (44 to 69 %, for a planted table 73 to 99 %). A planted table is found by the cracker up to 45 % null words (for hand 3 up to 30 %); its gain 1,542 to 7,329 is 2.4 to 4.7 times more than for the manuscript. The same in five forms of the text (11 cases of 48 above all shuffled, 16 below), for words without start (F29; 363 to 575 against 359 to 599) and after reversed swaps (F30; difference −135 to +60 nats): nothing. · F29: The cracker over words without a start (core with ending as the unit, the start of the word as an extra sign) gains nothing in the manuscript over shuffled text, in any hand (gain of the best key from three starts, real text / shuffled with a seam (2×) / with a frame. Hand 1: Latin 445 / 433, 468 / 441; Italian 436 / 437, 468 / 477; German 457 / 467, 444 / 447. Hand 2: 382 / 382, 367 / 359; 363 / 376, 377 / 394; 369 / 397, 390 / 397. Hand 3: 419 / 553, 561 / 536; 364 / 406, 591 / 544; 575 / 599, 588 / 540. Hands 2 and 3 together: 714 / 776, 779 / 687; 738 / 762, 760 / 724; 760 / 786, 783 / 699. The real text does not lie above all three shuffled ones in any of twelve; in the key 66 to 84 % null words)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does the cracker find a table \"letter per word\" in the manuscript?; docs/fakta/fakta.toml F29"
fakta = ["F29"]
soubory = ["table_solver_tail_run.txt", "table_solver_tail_run_23.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Does the cracker find a table "letter per word" in the manuscript?

Header filled in by machine when the data were moved (29 Oct 2026, phase D1): question, measure, null and check from the docstring of the script, result and verdict from the FACT lines and the write-ups of experiments that name the files, date and commit from git.

Files: [table_solver_tail_run.txt](table_solver_tail_run.txt), [table_solver_tail_run_23.txt](table_solver_tail_run_23.txt).
