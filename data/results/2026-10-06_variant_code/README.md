# 2026-10-06 variant_code

```toml
jmeno = "variant_code"
datum = 2026-10-06
datum_zdroj = "git: commit bf736773, který přidal nejstarší soubor"
rodina = ""
co = "Je ve volných tvarech zpráva, když se čte bez zarovnání?"
otazka = "Is there a message in the free variants (k/t, ch/sh, ain/aiin, e/ee), read without any alignment?"
mira = "The stream of a variant over the words that have it, in reading order inside the page; plug-in H(bit | k bits before) for k up to ORDER; gain(k) = H(bit | 1 before) - H(bit | k before)."
nula = "(a) chains of the first order (the inertia of the hand, FAKTA B3) with the transitions of each page; pages with few bits use the transitions of the hand. (b) The bits of every line in random order: what the make-up of the line gives (a line has its own share of t, of aiin) without any order."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/variant_code.py"
skripty = ["scripts/archive/analysis/variant_code.py"]
commit = "bf736773"
verdikt = ""
vysledek = "padlo spolehlivě pro kód písmen v bitech v osmi dlouhých proudech, i se skluzy; ve čtyřech kratších jen slabě; nahrazuje slabý výsledek B8. Rukopis má proti řádkům s přeházenými bity −0,006 až +0,006 bitu (−2,4 až +1,4 odchylky); zasazený kód tam +0,073 až +0,085 (27–46 odchylek). Zisk dělá složení řádku, ne pořadí bitů. · B9: Ve volných tvarech není kód písmen v bitech, ani když se čte bez zarovnání: zisk z delšího kontextu dělá složení řádku, ne pořadí. Spolehlivě v osmi dlouhých proudech, slabě ve čtyřech kratších (zisk(k) = H(bit | 1 před) − H(bit | k před), čtyři volby (`k`/`t`, `ch`/`sh`, `ain`/`aiin`, `e`/`ee`) × ruce 1 až 3, syrový přepis. Nad řetězy prvního řádu při šesti předchozích bitech: `k`/`t` +0,029 / +0,012 / +0,008 (9,0 / 4,9 / 3,6 odchylky), `ain`/`aiin` u ruky 2 +0,059 (6,6), `ch`/`sh` nejvýš +0,009, `e`/`ee` nejvýš +0,008. Proti řádkům s bity v náhodném pořadí ve 48 srovnáních −2,4 až +1,8 odchylky; v osmi dlouhých proudech (3 896 až 5 633 bitů) −0,006 až +0,006 bitu)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Je ve volných tvarech zpráva, když se čte bez zarovnání?; docs/fakta/fakta.toml B9"
fakta = ["B9"]
soubory = ["variant_code_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je ve volných tvarech zpráva, když se čte bez zarovnání?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [variant_code_run.txt](variant_code_run.txt).
