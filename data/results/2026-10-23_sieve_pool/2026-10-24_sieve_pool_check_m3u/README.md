# 2026-10-24 sieve_pool_check_m3u

```toml
jmeno = "sieve_pool_check_m3u"
datum = 2026-10-24
datum_zdroj = "git: commit 7651e564, který přidal nejstarší soubor"
rodina = "sieve_pool"
co = "Kontrola síta, měření 3 (I187)"
otazka = "which values of which axes can the mechanism have, per hand: which cores (program x rule x cell x quarter automaton) survive floor 1, the readback and floors 2+3 for hand 1, 2, 3, and with which scribe."
mira = "(24 Oct 2026, sieve_axes.MEASURE 2: readback on letters, neutral nulls) every record carries \"mv\"; records and checkpoints of another measure never merge or resume; the l2xd jobs of measure 2 are sieve_pool_l2xd2_. The plants are readable under it: a key of 19 letters needs >= 19 cells, so no input of ring 2 and no sign input can be a plant (they fold letters, the readback cuts them). Measure 3 (24 Oct 2026, RemoteFox \"asi to udělej\"): the readback by a reader with the language (sieve_lmreader, lmcer <= TAU, every key read; the record keeps lm, lmk and rb), the key an axis (--key drawn / designed, Core.key; designed only where the input has as many cells as letters), the text and floors 2+3…"
nula = "nezapsáno"
kontrola = "(check) planted machines over every value of every new axis (cell, graph, trigger, control, in and out ring, out mode arc, every driver incl. those of 23 Oct, every marker setting, null, state, q, unit C), each a readable machine; a plant of a new driver (sieve_axes.NEW_DRIVERS) also has its text read with the turns of its twin without the axis (sieve_axes.twin_of): that must fail, or the sieve does not see the axis: floor 1 against its own M19/M22; readback in >= 95 % of SEEDS seeds; floors 2+3 against the plant's OWN text (its hand's shape, its scribe, F drawn in [0.14, 0.5], a language drawn) +- tol: per condition P(pass) over DRAWS draws (a fresh key in each of the 9 languages x 5 F, as…"
skript = "scripts/archive/sieve_pool.py"
skripty = ["scripts/archive/sieve_pool.py"]
commit = "7651e564"
verdikt = "kontrola prošla / platí"
vysledek = "kontrola prošla. Čtení zpět čtenářem s jazykem (lmcer ≤ 0,10, hodnota v záznamu, práh jde dolů bez přepočtu), klíč náhodný nebo navržený a abeceda fold / merge / drop jako osy. 88 variant 29 plantů: čtení zpět ve 100 % losů, tytéž texty s chybným klíčem padají ve 100 %, rozházený a slepý stroj padají; drží 15 podmínek (bez M2, která společně s ostatními nedosáhla 95 %); fold s náhodným klíčem dá text měření 2 bit po bitu. Osa výstupu vztaženého k jednotce, kterou se vstoupilo (RemoteFox: „napiš od `aiin` dál“; prostor `l2u`): 40 variant 16 plantů, čtení zpět 100 %, čtenář bez osy (celá položka) padá ve 100 %, patra 2+3 ≥ 95 %. · I187: Kontrola síta, měření 3 (čtení zpět čtenářem s jazykem, lmcer ≤ 0,10; klíč náhodný / navržený, abeceda fold / merge / drop) a osy výstupu od vstupní jednotky (`l2u`): obě prošly (88 variant 29 plantů: čtení zpět 100 %, s chybným klíčem padá 100 %, 15 podmínek (M1 M4 M6 M7 M8 M9e M9a M11 M13 M15 M16 M21 M27h M27x M28; M2 vypadla, společně pod 95 %); fold s náhodným klíčem = text měření 2 bit po bitu; osa `l2u`: 40 variant 16 plantů, čtení zpět 100 %, čtenář bez osy (celá položka) padá 100 %, patra 2+3 ≥ 95 %)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kontrola síta, měření 3 (I187); docs/fakta/fakta.toml I187"
fakta = ["I187"]
soubory = ["sieve_pool_check_m3u_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kontrola síta, měření 3 (I187)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_pool_check_m3u_run.txt](sieve_pool_check_m3u_run.txt).
