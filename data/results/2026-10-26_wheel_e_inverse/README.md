# 2026-10-26 wheel_e_inverse

```toml
jmeno = "wheel_e_inverse"
datum = 2026-10-26
datum_zdroj = "git: commit 73036b9b, který přidal nejstarší soubor"
rodina = ""
co = "Které použití kola vyrobí stránkový počet `e` a `i` (I224)"
otazka = "Which setting of the wheel writes how many e (and i) per word on a page, and does that fit the manuscript?"
mira = "exactly the measure of I219 / I220 (f66r_column_e): e = e_state_mark.parse(written).total, key = its skeleton; i = the number of i of the a family (ai+n) as i_state_mark, key = the word with the run blanked. The machine's units are joined into a string (ch is e e in the canon, a bench e X e; parse counts them as it counts the manuscript's ch / bench). sigma = f66r_column_e.page_sigma: the sd of the true page means of the excess per word over the key's mean, sqrt(var of the page means - mean sampling variance); for the machine a \"page\" is a setting. Beside: the same without a key (the raw number per word), for both. Manuscript: hands 2 and 3 (I220 holds there), hand 1 beside; his reading whe…"
nula = "the pages' excesses permuted among the pages of the hand (NULL_DRAWS); f66r: the signs permuted."
kontrola = "box.control, registered before anything is measured: plant walk = hand-shaped pages written by the machine at settings walking +-2 positions a page (every page its own Latin chunk), plant random = the same pages at settings drawn uniformly. K1 plant walk median z >= 3; K2 plant random z >= 3 in at most 0.1; K3 plant walk recovery (mean distance of the estimated to the true setting against the truth permuted) median rz >= 3. What is merged bench orders and s / r / d of sh (e_state_mark.parse counts the e of every reading alike); the plain letters into the 17 classes of the row (geo_readback)."
skript = "scripts/analysis/stranka/wheel_e_inverse.py"
skripty = ["scripts/analysis/stranka/wheel_e_inverse.py"]
commit = "73036b9b"
verdikt = "platí"
vysledek = "žádný stroj vlny 1 to nezopakuje (0 z 544 pro `e` i `i`); opis kusů kola počet `i` měnit nemůže. Kolo zná rodinu `a` s `n` jen jako `aiin` (`opaiin`, `saiin`, `aiin`, `chedaiin`, `daiin`), takže opis nikdy nedá `ain` ani `aiiin`: σ_i = 0 u všech strojů ze stavby kola. Počet `e` vzhledem ke kostře opis celé položky taky nemění (σ_e = 0 přesně); nenulové jen při useknuté půlce, jednom znaku nebo `e` z prstence 4 (v pásmu rukopisu 36 strojů, hlavně krok „žádný“). Obrácení na nastavení po stránkách je pod rozlišením (kontrola neprošla: jedno číslo na stránku nastavení neurčí). · I224: Opis kusů kola stránkový počet `i` vyrobit nemůže a počet `e` jen useknutím položky: kolo zná rodinu `a` s `n` jen jako `aiin`, takže σ_i = 0 u všech strojů vlny 1; opis celé položky má σ_e vzhledem ke kostře 0. Žádný z 544 strojů nezopakuje stránkové kolísání `e` a `i` rukopisu. (σ_i = 0 u 544 / 544; σ_e: 507 pod pásmem, 36 v pásmu, 0 nad (rukopis σ_e 0,143 / 0,164, σ_i 0,155 / 0,149); `e`+`i` v pásmu 0 / 544)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Které použití kola vyrobí stránkový počet `e` a `i` (I224); docs/fakta/fakta.toml I224"
fakta = ["I224"]
soubory = ["wheel_e_inverse_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Které použití kola vyrobí stránkový počet `e` a `i` (I224)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_e_inverse_run.txt](wheel_e_inverse_run.txt).
