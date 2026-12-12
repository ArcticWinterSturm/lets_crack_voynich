# 2026-10-06 table_solver_backwards

```toml
jmeno = "table_solver_backwards"
datum = 2026-10-06
datum_zdroj = "git: commit 215f23fb, which added the oldest file"
rodina = "table_solver"
co = "Is the centre of the wheel a guide to rearranging words?"
otazka = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
mira = "nezapsáno"
nula = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
kontrola = "nezapsáno"
skript = "scripts/archive/table_solver.py"
skripty = ["scripts/archive/table_solver.py"]
commit = "215f23fb"
verdikt = ""
vysledek = "A route over 17 positions and 4 quadrants falls; swapping by twos, by fours and the reversed line fall for a table \"letter per word\" at 45 % nulls; free shuffling of words in the line is open and the measurement does not tell it from a memoryless process. What is measured is word order; the reading of the centre as an edit of the word (step 2) is not measured by it. · F30: The cracker after reversing the swapping of words in a line by twos, by fours and backwards (the reading of the centre of f57v as \"swap the strings\") gains nothing in the manuscript over shuffled text (gain of the best key from three starts, whole words, real text / shuffled with a seam; hand 1 Latin; Italian, hand 2, hand 3. By twos: 611 / 640; 656 / 647, 533 / 546; 534 / 545, 730 / 732; 740 / 737. By fours: 652 / 605; 643 / 646, 547 / 564; 531 / 555, 680 / 720; 743 / 717. Backwards: 614 / 608; 626 / 652, 285 / 238; 89 / 224, 704 / 752; 707 / 647. Difference real minus shuffled −135 to +60 nats)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the centre of the wheel a guide to rearranging words?; docs/fakta/fakta.toml F30"
fakta = ["F30"]
soubory = ["table_solver_backwards_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Is the centre of the wheel a guide to rearranging words?

Header filled in by machine when the data were moved (29 Oct 2026, phase D1): question, measure, null and check from the docstring of the script, result and verdict from the FACT lines and the write-ups of experiments that name the files, date and commit from git.

Files: [table_solver_backwards_run.txt](table_solver_backwards_run.txt).
