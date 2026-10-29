# 2026-10-06 tie_by_distance

```toml
jmeno = "tie_by_distance"
datum = 2026-10-06
datum_zdroj = "git: commit bf736773, který přidal nejstarší soubor"
rodina = ""
co = "Je pořadí slov v řádku něčím víc než švem?"
otazka = "Are the words of a line written in another order than they were composed? The tie of words by distance, seam out."
mira = "The tie of the TOP commonest types to the word at distance d inside the line, per pair: excess of G over the null divided by the number of pairs, thousandths of a bit (type_neighbours.py). Only the inner words of a line are taken (the first and the last word left out): the two ends of a line have words of their own, and pairs of them look like a tie that grows with distance. The order is what the true line has above the same line with its inner words in random order (SCRAMBLES times): what a line is made of is in both, the order only in the first."
nula = "seam whole words permuted among places with the same first and last glyph inside the paragraph shape the same inside the page with the frame of the word and its number of e kept: what the word itself adds to its shape"
kontrola = "Language: a Latin and an Italian text, word for word, laid into the lines of the manuscript. Table: a Latin text one letter per word with the types of the manuscript (table_cipher_bench), in order with 0, 30, 50 and 70 % of null words, swapped in twos (2 1 4 3) and in fours (3 4 1 2); and the same table laid into the lines of hand 1 and of hand 3 apart, to show what the measure sees in each of them."
skript = "scripts/archive/analysis/tie_by_distance.py"
skripty = ["scripts/archive/analysis/tie_by_distance.py"]
commit = "bf736773"
verdikt = ""
vysledek = "nad šev nese pořadí vnitřních slov řádku málo a u každé ruky něco jiného; pevné přeskládání do vzdálenosti 24 slov v textu není; volné přeházení slov v řádku vyloučit nejde a stará námitka proti němu (E7) neplatí. Ruka 3: pořadí pod rozlišením testu (7,6 tisíciny bitu, 0,7 odchylky; po padesáti přeházeních 0,9). Ruka 2: stejná vazba u souseda i o slovo dál (29,8 a 33,8; 3,6 a 2,5 odchylky po dopočtu), jde o opakování typu `chedy qokain chedy` (F6). Ruka 1: asi 20 tisícin bitu jen u souseda (2,2 odchylky). · Trasa přes 17 poloh a 4 čtvrtiny padá; prohazování po dvou, po čtyřech a obrácený řádek padají pro tabulku „písmeno na slovo“ do 45 % nul; volné přeházení slov v řádku je otevřené a od postupu bez paměti ho měření neodliší. Měří se pořadí slov, čtení středu jako úpravy slova (krok 2) tím změřené není. · F25: Nad šev nese pořadí vnitřních slov řádku málo: ruka 3 pod rozlišením testu, ruka 2 stejně u souseda i o slovo dál (opakování), ruka 1 asi 20 tisícin bitu jen u souseda (vazba 150 nejčastějších tvarů na slovo o 1 / 2 / 3 místa dál, tisíciny bitu na pár, jen vnitřní slova řádku, nula drží šev uvnitř odstavce; v závorce rozdíl proti týmž řádkům přeházeným v odchylkách. Ruce 2 a 3: 20,8 / 15,7 / 4,1 (5,3 / 1,9 / −0,4); ruka 2: 29,8 / 33,8 / 5,5 (3,1 / 2,7 / −1,0); ruka 3: 7,6 / 10,2 / 2,9 (0,7 / 0,9 / −0,2); ruka 1: 18,1 / 2,6 / −0,9 (2,0 / −0,8 / −0,2), v pěti podobách textu u souseda 18,1 až 23,4 (2,0 až 3,6). S padesáti přeházeními místo deseti: ruce 2 a 3 21,8 / 17,0…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Je pořadí slov v řádku něčím víc než švem?; remotefox/remotefox_analyza_kola_pokusy.md: Je střed kola návod k přeskládání slov?; docs/fakta/fakta.toml F25"
fakta = ["F25"]
soubory = ["tie_by_distance_run.txt", "tie_by_distance_run_first.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je pořadí slov v řádku něčím víc než švem?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [tie_by_distance_run.txt](tie_by_distance_run.txt), [tie_by_distance_run_first.txt](tie_by_distance_run_first.txt).
