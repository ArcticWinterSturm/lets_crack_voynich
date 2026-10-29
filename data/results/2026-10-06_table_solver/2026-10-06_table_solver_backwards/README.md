# 2026-10-06 table_solver_backwards

```toml
jmeno = "table_solver_backwards"
datum = 2026-10-06
datum_zdroj = "git: commit 215f23fb, který přidal nejstarší soubor"
rodina = "table_solver"
co = "Je střed kola návod k přeskládání slov?"
otazka = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
mira = "nezapsáno"
nula = "The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with the words permuted inside the page among places with the same first and last glyph (\"edges\"), and with the same frame (\"frame\", table_cipher_bench.seam_shuffled). Whole words are permuted and the units made after. Only what the true order adds counts."
kontrola = "nezapsáno"
skript = "scripts/archive/table_solver.py"
skripty = ["scripts/archive/table_solver.py"]
commit = "215f23fb"
verdikt = ""
vysledek = "Trasa přes 17 poloh a 4 čtvrtiny padá; prohazování po dvou, po čtyřech a obrácený řádek padají pro tabulku „písmeno na slovo“ do 45 % nul; volné přeházení slov v řádku je otevřené a od postupu bez paměti ho měření neodliší. Měří se pořadí slov, čtení středu jako úpravy slova (krok 2) tím změřené není. · F30: Lamač po vrácení prohození slov v řádku po dvou, po čtyřech a pozpátku (čtení středu f57v jako „prohazuj řetězce“) nezíská v rukopisu nic nad zamíchaný text (zisk nejlepšího klíče ze tří startů, celá slova, skutečný text / zamíchaný se švem; ruka 1 latina; italština, ruka 2, ruka 3. Po dvou: 611 / 640; 656 / 647, 533 / 546; 534 / 545, 730 / 732; 740 / 737. Po čtyřech: 652 / 605; 643 / 646, 547 / 564; 531 / 555, 680 / 720; 743 / 717. Pozpátku: 614 / 608; 626 / 652, 285 / 238; 89 / 224, 704 / 752; 707 / 647. Rozdíl skutečný minus zamíchaný −135 až +60 natů)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Je střed kola návod k přeskládání slov?; docs/fakta/fakta.toml F30"
fakta = ["F30"]
soubory = ["table_solver_backwards_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je střed kola návod k přeskládání slov?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [table_solver_backwards_run.txt](table_solver_backwards_run.txt).
