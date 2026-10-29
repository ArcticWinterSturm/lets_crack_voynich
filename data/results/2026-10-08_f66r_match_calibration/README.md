# 2026-10-08 f66r_match_calibration

```toml
jmeno = "f66r_match_calibration"
datum = 2026-10-08
datum_zdroj = "git: commit 5be0c3b1, který přidal nejstarší soubor"
rodina = ""
co = "Jdou sloupce listu f66r po některém prstenci kola?"
otazka = "How often does the search of f66r_wheel_match.py find a match as good as the one of leaf f66r where there is none to find? (independent check of I70, 8 Oct 2026)"
mira = "For every control run the rarest comparison of the whole search and the most words of the column that fit under any array. The answer is the share of control runs whose rarest comparison is at least as rare as that of the real leaf (the share of deals of the real leaf's rarest comparison counted with REFERENCE deals), and the share with at least 8 words of 15."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/f66r_match_calibration.py"
skripty = ["scripts/archive/analysis/f66r_match_calibration.py"]
commit = "5be0c3b1"
verdikt = ""
vysledek = "nález to není, poctivě nerozhodnuto. Sloupec slov položený na čtvrtý prstenec proti směru hodin dá 8 slov z 15, která začínají nebo končí svou položkou (při přeházení v průměru 4,5; 0,03 %, po vynásobení 388 porovnáními 11,9 %). Kalibrace ale najde stejně vzácnou shodu na 4,3 % náhodných listů (2,5 až 7,3 %) a zasazená shoda osmi slov vypadá jako skutečný list. Dvě z osmi shod stojí na tom, že se týž tvar čte jednou `r`, jednou `s`; při jednotném čtení sedí 7 z 15 (0,28 % a 0,76 %), tedy běžně. · I70: Sloupec slov na f66r položený na čtvrtý prstenec kola proti směru hodin: nález to není: háčky čtvrtého prstence, na kterých stojí dvě shody, jsou jeden tvar (I79), a při jednom čtení je shoda běžná (15 slov proti 15 položkám od 70° k 315°: 8 začíná nebo končí svou položkou (`rary` `r`, `ykeol` `l`, `saly` `y`, `salf` `s`, `fary` `f`, `doly` `d`, `saiin` `aiin`, `raral` `l`), při přeházení slov 4,5, stejně nebo víc 0,03 %; nejvzácnější z 388 porovnání polí z kola a z listu. Kalibrace: totéž hledání na 300 náhodných listech dá aspoň tak vzácné nejlepší porovnání ve 13 (4,3 %; 2,5 až 7,3 %), medián nejvzácnějšího 0,49 %; zasazenou shodu najde od 8 slov z 15 (94 %), a zasazených 8 z 15 dá medián 0,020 %, tedy totéž co list. Položky na 70° a 24° mají týž tvar (jako dalších tři háčky prstence a jako `r` v řadě): při jednom čtení 7 z 15 a 0,48 % (`r`) nebo 0,77 % (`s`), s `r`≡`s` na kole i na listu 8 z 15 a 0,23 %. Jen začátky 4 z 15 (11,6 %), jen konce 4 z 15 (34,6 %). Slova začínají…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Jdou sloupce listu f66r po některém prstenci kola?; docs/fakta/fakta.toml I70"
fakta = ["I70"]
soubory = ["f66r_match_calibration_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Jdou sloupce listu f66r po některém prstenci kola?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [f66r_match_calibration_run.txt](f66r_match_calibration_run.txt).
