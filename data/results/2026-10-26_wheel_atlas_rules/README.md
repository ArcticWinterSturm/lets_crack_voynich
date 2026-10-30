# 2026-10-26 wheel_atlas_rules

```toml
jmeno = "wheel_atlas_rules"
datum = 2026-10-26
datum_zdroj = "git: commit 9e03e3d1, který přidal nejstarší soubor"
rodina = ""
co = "Sdílené pravidlo skládání nad atlasem kola (I197)"
otazka = "The atlas (wheel_atlas.py) says where on the wheel the pieces of every word can be taken. Every sign stands on the wheel five times and more, so that a word CAN be composed says nothing (I188); the information is in a rule shared by many words: the pieces of a word lie to each other in the same way (neighbours on a ring, the same ray, a fixed number of places of the row apart, a frame from a pair of marks around a core). This script counts, for every such rule, the words whose pieces can be taken that way, and asks whether the real wheel gives more of them than a shuffled one."
mira = "Words covered by each rule: distinct words (types) and their occurrences (tokens), for f66r (RemoteFox's reading) and the 200 commonest words of the book; greedy cover: how many rules for 50 / 80 / 95 % of the tokens with two pieces or more."
nula = "The same wheel with the texts of its items dealt anew among the items' places, within each ring (rings 1, 3, 4 and the centre's inscriptions among themselves; a mark stays a mark where its text goes): the same pieces, the same composability (single-piece words come out identical by construction), the geometry broken. Null (b) also deals the seventeen signs of the row anew, the same order in all four copies. DRAWS draws each; verdict per rule: the real wheel against the mean and spread of the draws (z) and against the best draw."
kontrola = "The words of the wheel's own rings (ring 3's words taken as a text) must come out whole items on the real wheel and must satisfy \"same item\" trivially; the frame rule must find `okeeod` after `o d` and `lkeeol` after `l o` on the real wheel. Prediction (written before the run) Pieces from items carry nothing over the shuffled wheel (I182, I188): the coverage of the relation rules on the real wheel lies inside the draws. If anything stands out it is on the frame rule or a fixed row delta, and on f66r rather than the book."
skript = "scripts/analysis/kolo/wheel_atlas_rules.py"
skripty = ["scripts/analysis/kolo/wheel_atlas_rules.py"]
commit = "9e03e3d1"
verdikt = "ne"
vysledek = "ne. Nejlepší z 3,1 v jedné nule ze 184 testů, žádné pravidlo nad z 3 v obou nulách (položky rozdané v prstenci; a k tomu řada v náhodném pořadí; 20 losů); rám z dvojice značek 4 až 7 slov proti 2 až 3 náhodně; hladové pokrytí v rozpětí nul. · I197: Sdílené pravidlo skládání slov z kusů f57v nad atlasem kola (23 vztahů: stejná položka, sousední, stejný paprsek, stejné místo řady v jiné čtvrtině, posun po řadě ±1 až ±8, jeden prstenec, jen celé položky, rám z dvojice značek): ne (slova f66r ve čtení RemoteFoxe a 200 nejčastějších slov knihy: žádné pravidlo nad z 3 v obou nulách (položky rozdané znovu v prstenci; a k tomu řada v náhodném pořadí; 20 losů), nejlepší z 3,1 v jedné nule ze 184 testů; rám z dvojice značek 4 až 7 slov proti 2 až 3 náhodně; hladové pokrytí v rozpětí nul; předpověď předem: nic)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sdílené pravidlo skládání nad atlasem kola (I197); docs/fakta/fakta.toml I197"
fakta = ["I197"]
soubory = ["wheel_atlas_rules_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Sdílené pravidlo skládání nad atlasem kola (I197)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_atlas_rules_run.txt](wheel_atlas_rules_run.txt).
