# 2026-10-26 bifolio_page_memory

```toml
jmeno = "bifolio_page_memory"
datum = 2026-10-26
datum_zdroj = "git: commit d2637175, který přidal nejstarší soubor"
rodina = ""
co = "Paměť stránky po dvojlistech (I209)"
otazka = "I202 by bifolia: is the page's number of e at the gallows (and bare / k-t) set per bifolium, per page, or does it follow the order of reading? (RemoteFox 26 Oct 2026: the pages were rebound, Layfield & Davis 2026b see the bifolium as the unit; I202 measured its memory on the neighbouring page in today's foliation.)"
mira = "page_turn_jump.page_values (the I202 measure: per page the mean over the words with a high sign, core of lamac_ramstav.core_span: e = the number of e in the core capped at 4, bare = the share of cores without e, k/t = the share of k among cores with k or t first); D = the squared difference of two pages' means. raw z of a category = (null mean - mean D) / null sd (positive: more alike than two random pages). matched (the rule's statistic, z Bn): for every pair of the category the mean D of the hand's pairs of DIFFERENT bifolia at the same distance in today's order (+-1, +-2 ... up to MAX_WIDEN pages when none), minus its own D, averaged: a bifolium alike beyond what the order of reading giv…"
nula = "the page means permuted among the hand's pages (NULL_DRAWS), the categories fixed."
kontrola = "box.control, plants on the lines and pages of each hand (plant W, Latin of every latin_* text of data/period long enough to cover the whole hand, 4 % local errors), in a share SHARE of the words with a high sign the e of the core set per bifolium, per page (gallows_e_setting.set_core_e), drifting along the lines in writing order (page_turn_jump.drifted), or not at all (base). Checks per hand: the bifolium plant z Bn >= 3 in at least 0.9 of the texts; page, drift and base in at most 0.1."
skript = "scripts/analysis/stranka/bifolio_page_memory.py"
skripty = ["scripts/analysis/stranka/bifolio_page_memory.py"]
commit = "d2637175"
verdikt = "ne"
vysledek = "ne pro ruce 1 a 2, ruka 3 nerozhodnuto. z +0,5 / +1,3 / +0,1, síla 1,00 (kontrola: plant po dvojlistu 19 a 18 z 20, stránka a drift 0 z 20); ruka 3 kontrolou neprošla (12 z 20, 16 párů). Jednotka nastavení je stránka nebo pořadí psaní, ne list; podpora driftu v pořadí psaní (RemoteFox 6. 10.: „otáčeli stránkovým kolem o malý počet“). Předpověď voynich-24 (strany dvojlistu podobné jako sousední stránky) nesplněna. · I209: Paměť stránky není po dvojlistech: nesousedící strany téhož dvojlistu nejsou v počtu `e` u vysokého znaku podobnější než páry jiných dvojlistů ve stejné vzdálenosti (ruce 1 a 2); jednotka je stránka nebo pořadí psaní. Ruka 3 nerozhodnuto. (z Bn ruce +0,5 / +1,3 / +0,1, síla 1,00; průměrná D týž list 0,152 / 0,092 / 0,129, týž dvojlist nesousedící 0,185 / 0,087 / 0,158, sousední stránky jiných dvojlistů 0,171 / 0,135 / 0,060)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Paměť stránky po dvojlistech (I209); docs/fakta/fakta.toml I209"
fakta = ["I209"]
soubory = ["bifolio_page_memory_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Paměť stránky po dvojlistech (I209)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [bifolio_page_memory_run.txt](bifolio_page_memory_run.txt).
