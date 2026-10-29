# 2026-10-16 reverzni_solver_ladder

```toml
jmeno = "reverzni_solver_ladder"
datum = 2026-10-16
datum_zdroj = "git: commit dc5b6ffb, který přidal nejstarší soubor"
rodina = ""
co = "The gate of the reverse solver of the wheel cipher (RemoteFox, 16 Oct 2026, 03:40: \"prvně ten test\")."
otazka = "Does the manuscript's line structure carry the sharing of a turn: do the lines of the book survive the intersection more (or less) often than lines whose words were never written together?"
mira = "per line, the number of surviving turns; per recipe and text: the share of lines with at least one reading, the median, and the distribution 0 / 1 / 2-5 / >5."
nula = "(words) the same lines, the words shuffled across the whole text (keeps the words and the line lengths, breaks which words stand together); (rings) the manuscript against the wheel with the text of every ring shuffled among its arcs (lamac_sito.shuffled_wheel, the sieve's null)."
kontrola = "tests/test_reverzni_solver.py and --plant here: French lines enciphered by lamac_sito.encipher with the turn of every paragraph fixed must give their true turn in the intersection on every line."
skript = "scripts/archive/reverzni_solver.py"
skripty = ["scripts/archive/reverzni_solver.py"]
commit = "dc5b6ffb"
verdikt = ""
vysledek = "nezapsáno"
zdroj_vysledku = ""
fakta = []
soubory = ["reverzni_solver_ladder_run.txt"]
data_v_gitu = true
vyplneno = "auto, výsledek nezapsán"
```

The gate of the reverse solver of the wheel cipher (RemoteFox, 16 Oct 2026, 03:40: "prvně ten test").

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu. Výsledek ve FAKTA ani v zápisu pokusu, který by soubory jmenoval, není.

Soubory: [reverzni_solver_ladder_run.txt](reverzni_solver_ladder_run.txt).
