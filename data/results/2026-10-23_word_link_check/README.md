# 2026-10-23 word_link_check

```toml
[rodina]
id = "word_link_check"
datum = 2026-10-23
title = "série skriptu scripts/archive/analysis/word_link_check.py"
description = "The check of word_link.py (the link word -> next word inside a line against the in-line permutation, with the guard of diversity and the band of period languages), its value on the manuscript, and th…"
zdroj = "série běhů téhož skriptu (scripts/archive/analysis/word_link_check.py)"
listy = ["2026-10-23_word_link_check_machines", "2026-10-23_word_link_check_remotefox", "2026-10-23_word_link_check_seeded_remotefox", "2026-10-23_word_link_retro", "2026-10-23_word_link_sieve"]
soubory = ["word_link_check_run.txt"]
verdikt = "platí / slabé / s výhradou"
vysledek = "platí jako míra stavu, ne klíče. Vzájemná informace sousedních slov v řádku (celá slova, vnitřek bez krajních jednotek, jádro bez dvou, délka, top 20 slov, předvídatelnost dalšího slova) nad nulou na témž textu: přeházení slov v řádku, nebo švová nula (každé slovo vyměněné za slovo se stejnými okraji). Pojistka třídí čtení proti pásmu 9 dobových jazyků téhož tvaru: `degenerate` (pod pásmem rozmanitosti, kaše z pár slov), `garbage` (nad pásmem, cyklus), `language`, `none`. Na 23 zasazených strojích síta klesá podíl `language` se správností čtení: plný klíč 21, polovina 9, čtvrtina 8, nic 5; klíč 0 % při pravém stavu dá zase 21 (přejmenování písmen vazbu nemění), stav 0 % při pravém klíči 5. Míra tedy pozná, že stav a otočení sedí, ale klíč ne. Přirozená slova jazyků vyjdou `language` ve 23 z 27, guláš z půlek slov (písmena přeřezaná na délky slov rukopisu) jen v 5 z 27: jazyk rozsekaný jinak než po slovech míra neprozradí. Do síta: M28 (vnitřek proti švové nule) zasazené stroje 23 z 23 ve 100 % tahů, řeže 13 ze 102 náhodných strojů (hlavně jednotka slovo) → do příští kontroly síta ano; M28c (jádro) kontrolou neprošla (30 až 100 %); M28w (celá slova) řeže 2 ze 102 jako M13, nic navíc. · slabé. Pět stránek (f66r, f49v, f58r, f85r1, f85r2) proti švové nule ~0 (slovo −0,034, vnitřek +0,014, jádro +0,035 bitu). Celá kniha (32 819 slov) je nad švovou nulou (slovo +0,039, z 6,4; vnitřek +0,069, z 10,1; délka +0,011, z 15,0), ale jen zlomek dobových jazyků (celá slova +0,09 až +0,65)…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Vazba slovo → slovo (`word_link`) jako míra čteného textu (I162); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Vazba slovo → slovo na rukopisu a zpětně (I163); docs/fakta/fakta.toml I162; docs/fakta/fakta.toml I163"
fakta = ["I162", "I163"]
vyplneno = "auto"
```

Obal rodiny: běhy jedné rodiny úloh nebo série téhož skriptu, každý ve vlastní složce.

| datum | běh | verdikt | FAKTA |
|---|---|---|---|
| 2026-10-23 | [word_link_check_machines](2026-10-23_word_link_check_machines/README.md) | platí | I162 |
| 2026-10-23 | [word_link_check_remotefox](2026-10-23_word_link_check_remotefox/README.md) | — | — |
| 2026-10-23 | [word_link_check_seeded_remotefox](2026-10-23_word_link_check_seeded_remotefox/README.md) | — | — |
| 2026-10-23 | [word_link_retro](2026-10-23_word_link_retro/README.md) | slabé / s výhradou | I163 |
| 2026-10-23 | [word_link_sieve](2026-10-23_word_link_sieve/README.md) | platí | I162 |

Soubory: [word_link_check_run.txt](word_link_check_run.txt).
