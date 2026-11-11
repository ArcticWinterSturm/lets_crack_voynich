# `q` jako pokyn na pevné místo kola (11. 11. 2026)

```toml
jmeno = "orders"
datum = 2026-11-11
co = "Znak na začátku slova (`q`, `ch`) jako pokyn, ne kus: postaví značku jednoho prstence na jeden znak kola `12|3|4` a zbytek slova po první lavici se musí napsat při tom nastavení (jeden až tři kusy, znak pod značkou se vynechá). Jako cíl se zkouší každý znak každého prstence (386)."
otazka = "Mají zbytky slov za `q` společné místo kola, které jiná slova nemají? Je to `qokar`?"
mira = "Pro každý cíl počet slov, jejichž zbytek se při něm napíše; nejlepší cíl a cíle na `qokar`."
nula = "Stejným kódem: za každý zbytek jiné slovo stránek se stejným prvním znakem a stejnou délkou, 20 losů, každý los se svým nejlepším cílem."
kontrola = "Zasazený text ne. `tests/box/wheel/test_ways.py` (cíl proti skutečnému kolu), `tests/analysis/test_line_ways.py`."
skript = "scripts/analysis/kolo/line_ways.py orders, modul scripts/box/wheel/ways.py"
commit = "3aa0fae6"
verdikt = "ne pro pevný cíl (slabé: bez zasazené kontroly, 127 slov)"
vysledek = "f66r, f58r, f49v, f85r1 v jeho čtení: `q` začíná 127 slov, nejlepší cíl napíše 78 zbytků, nejlepší cíl losů 78,7 (68 až 86); bez f66r 47 proti 50,4 (46 až 56). `ch`: 143 proti 144,3 (134 až 149). Cíl na `qokar` napíše 18 až 51 zbytků ze 127 podle znaku a zapojení."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

Skript `scripts/analysis/kolo/line_ways.py orders`, nad `box.wheel.ways` (`Wired.dials`, `set_at`). Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Otázka

RemoteFox 28. 10.: `q` je skok na `qokar`. 10. 11.: „jo, určitě se nenastavují na uhel, ale na znak.“ Včerejší uvolnění (`q` jako kus s vlastní polohou, ke zbytku slova se smí otočit jeden disk) napsalo 86 slov navíc, ale nic neurčilo. Tady je `q` pokyn, ne kus: postaví značku jednoho prstence na jeden znak kola a zbytek slova (po první lavici) se musí napsat při tom nastavení. Jako cíl se zkouší každý znak každého prstence (386 cílů).

## Míra a nula

- Pro každý cíl počet slov začínajících `q`, jejichž zbytek se při něm napíše (jeden až tři kusy, znak pod značkou se vynechává, kolo `12|3|4`).
- Nula stejným kódem: za každý zbytek jiné slovo stránek se stejným prvním znakem a stejnou délkou (když takové není, se stejnou délkou), 20 losů, každý los se svým nejlepším cílem.
- Pokyn na jedno místo by dal zbytkům cíl, který jiná slova nemají.
- První podoba nuly hlídala jen první znak a u `ch` dala falešný přebytek (143 proti 116 až 130): zbytky za `ch` jsou krátké a krátké slovo napíše skoro každé nastavení. Proto se losuje i podle délky.

## Výsledek: ne pro tenhle tvar

| | slov | zbytek jde napsat někde | nejlepší cíl | nejlepší cíl losů |
|---|---|---|---|---|
| `q`, čtyři stránky | 127 | 114 | 78 (`e` v `teodar`, r4) | 78,7 (68 až 86) |
| `q`, bez f66r | 83 | 70 | 47 (`k` řady) | 50,4 (46 až 56) |
| `ch`, čtyři stránky | 191 | 170 | 143 (`k` r4) | 144,3 (134 až 149) |
| `ch`, bez f66r | 153 | 137 | 113 (`k` r4) | 111,9 (106 až 118) |
| `q`, zapojení 2,2,2,0 | 127 | 108 | 71 (171 řady) | 72,4 (60 až 82) |

Zbytky za `q` ani za `ch` nemají společné místo: jejich nejlepší cíl je stejně dobrý jako nejlepší cíl stejně dlouhých obyčejných slov.

**Cíl na `qokar`** (značka prstence 1 na jednom z jeho znaků; zbytky | losy):

| znak | zapojení 1,2,2,0 | bez f66r | zapojení 2,2,2,0 |
|---|---|---|---|
| `q` | 26 \| 33,9 (26 až 43) | 18 \| 22,3 (13 až 28) | 39 \| 30,5 (25 až 36) |
| `o` | 23 \| 30,5 (26 až 39) | 15 \| 19,2 (14 až 26) | 39 \| 30,4 (24 až 36) |
| `k` | 31 \| 44,2 (38 až 55) | 21 \| 29,4 (24 až 37) | 51 \| 53,7 (47 až 59) |
| `a` | 22 \| 40,5 (31 až 49) | 14 \| 25,8 (23 až 31) | 19 \| 25,4 (20 až 33) |
| `r` | 25 \| 39,6 (31 až 48) | 14 \| 24,9 (21 až 30) | 18 \| 27,4 (21 až 33) |

S kolem nastaveným na `qokar` se napíše nejvýš 51 zbytků ze 127. Když značku nese disk 1, je to míň než u obyčejných slov; když disk 2, je to na `q` a `o` těsně nad losy a na `a` a `r` pod nimi. Skok na `qokar`, po kterém se zbytek napíše z téhož nastavení, text nepíše.

## Co to neříká

- Zkoušel se cíl, který drží jednu vzájemnou polohu dvou disků; třetí disk je volný. Pokyn, který nastaví celé kolo, je přísnější a vyjde hůř.
- Cíl je pro všechna `q` týž. Cíl, který závisí na tom, co stálo před `q` (jeho autoklíč: „nastavím disk na poslední písmeno předchozího slova“), zkoušený není.
- Platí pro rozvržení `12|3|4`, dvě zapojení a tvar „zbytek z jednoho až tří kusů při jedné poloze“.
- 127 slov, z toho 44 na f66r. Rozdíl několika slov tu nic neznamená.

## Hypotéza dál (agentka kola)

`q` nestaví kolo na místo dané předem. Jestli je pokyn, pak cíl určuje něco, co se mění slovo od slova: poslední znak slova před ním, nebo znak otevřeného textu. První se dá zkusit týmž příkazem (cíl = znak, kterým končí předchozí slovo, nula = znak, kterým končí jiné slovo).

## Soubory

- `orders_q_four_pages_run.txt`, `orders_q_without_f66r_run.txt`, `orders_q_four_pages_wiring_2220_run.txt`
- `orders_ch_four_pages_run.txt`, `orders_ch_without_f66r_run.txt`
- Pustit (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py orders --order q --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0`
