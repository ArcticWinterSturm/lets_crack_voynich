# Slova, která nenapíše žádné rozvržení kola (11. 11. 2026)

```toml
jmeno = "never"
datum = 2026-11-11
co = "Seznam členů řad, pro které nemá způsob žádná z 240 kombinací rozvržení o třech discích, pravidla pro znak pod značkou a zapojení (slovo z jednoho až tří kusů při jedné poloze). U každého, co by ho napsalo: kus navíc, jeden vynechaný znak, dva prohozené sousední znaky, a v kolika kombinacích."
otazka = "Která slova nejdou napsat nikdy a co mají společného?"
mira = "Počet kombinací, pod kterými člen nemá způsob; pro členy bez způsobu ve všech 240 druh úpravy, která pomůže aspoň v polovině kombinací."
nula = "Žádná; je to seznam míst k prohlédnutí. Srovnání se slovy, která se napíšou, je v `../2026-11-11_left_out/`."
kontrola = "Zasazený text ne. `tests/analysis/test_line_ways.py`."
skript = "scripts/analysis/kolo/line_ways.py never"
commit = "4e17b3f2"
verdikt = "seznam: 161 členů z 1 175 nenapíše žádná kombinace; společné mají hlavně `ch` nebo `sh` uvnitř slova (čtení)"
vysledek = "Z 1 175 členů řad: 559 napíše každá kombinace, 310 většina, 145 menšina, 161 žádná (153 různých, skoro všechna jednou v textu). Z těch 161 má `ch` nebo `sh` jinde než na začátku 58 % (ostatní slova 14 %), 7 a víc znaků 48 % (ostatní 9 %). Nejčastější jediná úprava, která pomůže: vypustit `ch` uvnitř (29 slov), `ch` na začátku (19), `e` uvnitř (15), `sh` uvnitř (14), `q` na začátku (12)."
fakta = ["I307"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026)"
```

Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Proč

RemoteFox 11. 11. ~15:20: „pokud slova nejdou napsat nikdy, neco nechapeme na zpusobu jak se to kolo pouziva a musime se nejak dostat k tomu jak to ma fungovat“. Po `../2026-11-11_layouts/` je jasné, že pětinu slov nenapíše žádné rozvržení; tady je jejich seznam.

## Co mají společného

Tabulka je po slovech textu (1 135: 160 nikdy nenapsaných a 975 ostatních), ne po členech řad (1 175, z toho 161 nikdy); spočítaná 11. 11. mimo výpis.

| | nikdy nenapsaná (160) | ostatní (975) |
|---|---|---|
| `ch` nebo `sh` jinde než na začátku | 58 % | 14 % |
| `ch` kdekoli | 56 % | 27 % |
| začíná `q` | 18 % | 10 % |
| 7 a víc znaků | 48 % | 9 % |
| průměrná délka ve znacích | 6,6 | 4,4 |

- Kus navíc pomůže jen devíti slovům, takže samotná délka to není.
- 52 slovům nepomůže žádná jedna úprava. Jsou to hlavně dlouhá slova, která vypadají jako dvě slova za sebou (`dolarshydor`, `sholfosdaiin`, `chokchodaiin`, `qsakshodaiin`, `ypchdyldo`).
- Jen 23 z nich nemá `ch`, `sh` ani `q`.

## Kolo `ch` skoro nenabízí

- V textu čtyř stránek je `ch` sedmý nejčastější znak: 382 z 5 348. `sh` 188, `q` 128.
- Na kole stojí `ch` na 7 místech z 386: prstenec 1 `soefchees`, `pchchy` (dvakrát); prstenec 3 `ofchey`, `chedaiin`, `chety`, `tchor`. `sh` na 7 místech, `q` na jednom (`qokar`).
- Řada sedmnácti (prstenec 2) nemá `ch`, `sh` ani `q` vůbec. Ostatní častá písmena (`o`, `l`, `d`, `r`, `k`, `t`, `y`, `e`) v ní stojí čtyřikrát dokola a jdou vzít jako jeden znak odkudkoli.

## Výpisy

- `never_four_pages_run.txt`: všech 153 různých slov s tím, co by je napsalo.
