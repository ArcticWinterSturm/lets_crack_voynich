# 2026-10-26 i_state_mark

```toml
jmeno = "i_state_mark"
datum = 2026-10-26
datum_zdroj = "git: commit 4f17fa87, který přidal nejstarší soubor"
rodina = ""
co = "Is the number of i in the a family (ain / aiin / aiiin) a property of the page?"
otazka = "Is the number of i in the a family (ain / aiin / aiiin) a property of the page?"
mira = "e_state_mark.measure: plug-in I(number of i; page | word without the number of i) in bits, only keys with >= 2 values and >= 2 pages in the hand. (a) the verdict A. (b) the cross-word correlation of the page on the same tokens (I202 / I218): the verdict B. (d) e_state_mark.neighbours: Pearson r of the shifts from the key's mean between a word of the family and the NEXT word of the family in the same line (the words of the family next to each other are too few: 94 / 140 / 255 inner pairs), words first or last in the line left out; the verdict D."
nula = "(a), (b) pages permuted among the tokens of every key in the hand; (d) the values permuted inside every cell key x page x first line of a paragraph. NULL_DRAWS draws (e_state_mark)."
kontrola = "box.control, free flow, e_state_mark.controls on the manuscript itself: values dealt inside every key, then \"page 0.2\" / \"page 0.4\" (every page prefers a number of i, taken where the key has it and it is not its dominant one), \"skeleton 0.4\" (every word without the number of i prefers one: bound to the word, no page) and \"0 dealt\" as negatives; (d) \"line 0.8\" positive (\"line 0.4\" printed, not a check: under resolution in a calibration before the run), \"page 0.4\", \"skeleton 0.4\", \"0 dealt\" negative; 4 % scribal slips. REPLICATES per hand. What is merged nothing beyond the key: the rest of the word as written (e material, benches, sh as they stand); i runs of 4 (one in hand 2) kept as 4."
skript = "scripts/analysis/stranka/i_state_mark.py"
skripty = ["scripts/analysis/stranka/i_state_mark.py"]
commit = "4f17fa87"
verdikt = "platí"
vysledek = "I220: Počet `i` v rodině `a` jde po stránkách v rukou 2 a 3, relativně silněji než `e`; na sousedy se neváže. Platí u rukou 2 a 3 (test vidí nastavení od síly 0,4), ruka 1 nerozhodnuto. ZL počítá čárky `i` spolehlivě (proti jeho čtení f49v a f66r 2 rozdíly z 415 kusů, v rodině `a` 0 z 41). (korelace stránky z 3,1 / 31,8 / 49,1 (kontrola prošla); I(počet `i`; stránka | slovo) z 1,8 / 11,8 / 12,8 (K1 přesunuto na 0,4 po pohledu, prošla; 0,2 zůstává jako mez síly); normovaný efekt 0,137 / 0,119 (ruce 2, 3) proti `e` 0,036 / 0,051)"
zdroj_vysledku = "docs/fakta/fakta.toml I220"
fakta = ["I220"]
soubory = ["i_state_mark_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Is the number of i in the a family (ain / aiin / aiiin) a property of the page?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [i_state_mark_run.txt](i_state_mark_run.txt).
