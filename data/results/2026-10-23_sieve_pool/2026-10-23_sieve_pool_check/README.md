# 2026-10-23 sieve_pool_check

```toml
jmeno = "sieve_pool_check"
datum = 2026-10-23
datum_zdroj = "git: commit b1736327, který přidal nejstarší soubor"
rodina = "sieve_pool"
co = "Síto strojů v poolu: kontrola a pilot `l2` (I168)"
otazka = "which values of which axes can the mechanism have, per hand: which cores (program x rule x cell x quarter automaton) survive floor 1, the readback and floors 2+3 for hand 1, 2, 3, and with which scribe."
mira = "(24 Oct 2026, sieve_axes.MEASURE 2: readback on letters, neutral nulls) every record carries \"mv\"; records and checkpoints of another measure never merge or resume; the l2xd jobs of measure 2 are sieve_pool_l2xd2_. The plants are readable under it: a key of 19 letters needs >= 19 cells, so no input of ring 2 and no sign input can be a plant (they fold letters, the readback cuts them). Measure 3 (24 Oct 2026, RemoteFox \"asi to udělej\"): the readback by a reader with the language (sieve_lmreader, lmcer <= TAU, every key read; the record keeps lm, lmk and rb), the key an axis (--key drawn / designed, Core.key; designed only where the input has as many cells as letters), the text and floors 2+3…"
nula = "nezapsáno"
kontrola = "(check) planted machines over every value of every new axis (cell, graph, trigger, control, in and out ring, out mode arc, every driver incl. those of 23 Oct, every marker setting, null, state, q, unit C), each a readable machine; a plant of a new driver (sieve_axes.NEW_DRIVERS) also has its text read with the turns of its twin without the axis (sieve_axes.twin_of): that must fail, or the sieve does not see the axis: floor 1 against its own M19/M22; readback in >= 95 % of SEEDS seeds; floors 2+3 against the plant's OWN text (its hand's shape, its scribe, F drawn in [0.14, 0.5], a language drawn) +- tol: per condition P(pass) over DRAWS draws (a fresh key in each of the 9 languages x 5 F, as…"
skript = "scripts/archive/sieve_pool.py"
skripty = ["scripts/archive/sieve_pool.py"]
commit = "b1736327"
verdikt = "kontrola prošla, cena je známá / rozhodnutí remotefoxe 23. 10 / kontrola prošla / platí"
vysledek = "kontrola prošla, cena je známá. Síto strojů se všemi osami (program, pravidlo otočení, pravidlo buňky, automat čtvrtin, osy písaře) po rukách 1, 2, 3. Kontrola (9 jazyků v losu, 23 zasazených strojů přes všechny hodnoty nových os): patro 1 projdou všechny, patra 2+3 drží 13 podmínek (M2 M3y M4 M6 M7 M8 M9e M9a M11 M13 M15 M27h M27x) se společnou propustností ≥ 95 %; M1 sám 95 %, ze společné sady vypadl; čtení zpět 22 z 23 (jen značka, ne patro). Pilot `l2` (240 jader): patro 1 vyřadí 14,6 %, čtení zpět by vyřízlo 91,2 % zbytku, patra 2+3 vyřadí po rukách 95,1 / 99,5 / 97,1 % (ruka 2 hlavně M11). Cena `l2`: bez řezu 139,7 jádro-s na jádro, ~50 dní poolu, pro nějakou ruku zbude 5,83 % jader; se čtením zpět jako řezem 11,0 jádro-s, ~4 dny, 1,67 %. Ve frontě (RemoteFox 23. 10.): napřed řez (`sieve_pool_l2_cut`, 17 323 úloh), za ním doplněk (`sieve_pool_l2_compl`, 143 912 úloh, jen jádra, která řez vyřízl; řez + doplněk = síto bez řezu). · kolo `ee` od `e` nerozliší; síto bere obojí a kontrola s tím prošla. Pět stránek (čtení RemoteFoxe f49v a f66r, jinde ZL; 418 lavic): zisk jednotek na kus kola nad nulou A (`ee`) +0,343, B (`e`) +0,287, C (vlastní jednotka) +0,296 (z 5,2 / 5,5 / 5,8), ale kontrola míry kola neprošla: pravé čtení vyjde navrch v 9 z 18 zasazených textů (v ZL 11 z 18, pod pevnou náhodou na stránku 11 a 10). Lavice stojí na začátku běhu `e`: v knize (ZL, 34 863 slov odstavců) 9 981 na začátku proti 158 dál v běhu (63 : 1), na pěti stránkách 412 : 5 (82 : 1). Volbu…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Síto strojů v poolu: kontrola a pilot `l2` (I168); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Holá lavice (ZL `ch`) jako `ee`, nebo `e` (I173); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Síto: M11 u ruky 2 jen značka (I175); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kontrola síta, měření 2 (I181); docs/fakta/fakta.toml I168; docs/fakta/fakta.toml I181"
fakta = ["I168", "I181"]
soubory = ["sieve_pool_check_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Síto strojů v poolu: kontrola a pilot `l2` (I168)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_pool_check_run.txt](sieve_pool_check_run.txt).
