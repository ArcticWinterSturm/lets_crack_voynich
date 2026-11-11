# Autoklíč: značka na znaku, kterým končí slovo před (11. 11. 2026)

```toml
jmeno = "autokey"
datum = 2026-11-11
co = "Nastavení kola se mění slovo od slova: značka jednoho prstence kola `12|3|4` leží na znaku, kterým končí (nebo začíná) slovo před, a slovo se musí napsat při tom nastavení (jeden až tři kusy, znak pod značkou se vynechá). Zkoušeno pro zbytek slova za `q`, za `ch` a pro celá slova bez pokynu, každý ze čtyř prstenců zvlášť."
otazka = "Určuje poslední znak předchozího slova, kde kolo stojí, když se píše další slovo?"
mira = "Pro každý prstenec počet slov, která se napíšou se značkou toho prstence na klíčovém znaku (na kterémkoli jeho výskytu na prstenci)."
nula = "Stejným kódem: tytéž klíče rozdané znovu mezi tatáž slova (20 losů, u tří běhů 200). Slova i počty klíčů zůstávají, ztratí se jen, kdo stojí před kým. Vedle toho nejlepší jeden znak držený pro všechna slova."
kontrola = "Zasazený text ne. `tests/box/wheel/test_ways.py` (`dial_of` proti skutečnému kolu), `tests/analysis/test_line_ways.py`."
skript = "scripts/analysis/kolo/line_ways.py autokey, modul scripts/box/wheel/ways.py"
commit = "e8cc66cb"
verdikt = "ne pro tenhle tvar (slabé: bez zasazené kontroly; 80 ze 112 klíčů před `q` je `y`)"
vysledek = "f66r, f58r, f49v, f85r1 v jeho čtení. `q`, klíč poslední znak: podle prstence 67 / 71 / 61 / 81 slov ze 112, klíče rozdané znovu 64,0 / 71,5 / 63,4 / 79,4. Celá slova: 489 / 473 / 437 / 565 z 988 proti 488,9 / 457,4 / 424,4 / 550,6 (200 losů, vše uvnitř rozsahu). Jeden znak držený pro všechna slova napíše vždy víc než klíč."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

Skript `scripts/analysis/kolo/line_ways.py autokey`, nad `box.wheel.ways` (`Wired.dial_of`, `set_at`). Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Otázka

RemoteFox 10. 11.: „ty patterny můžou být asi složitější, speciálně pokud se tam používá nějaký autokey ala nastavím disk na poslední písmeno předchozího slova, nebo tak něco.“ Dopolední běh (`../2026-11-11_orders/`) zkoušel `q` jako pokyn na jedno pevné místo a nevyšel. Tady se cíl mění slovo od slova: je to znak, kterým končí slovo před.

## Míra a nula

- Značka, která řeže prstenec, leží na znaku s textem klíče, na kterémkoli jeho výskytu na tom prstenci (klíč jmenuje znak, ne místo). To drží jednu vzájemnou polohu dvou disků, třetí disk je volný.
- Slovo (nebo jeho zbytek za `q` / `ch`, po první lavici) se musí při tom napsat z jednoho až tří kusů.
- První slovo řádku klíč nemá a nepočítá se.
- Nula stejným kódem: tytéž klíče rozdané znovu mezi tatáž slova.
- Vedle toho „jeden znak pro všechny“: kolik slov napíše nejlepší pevný znak na tomtéž prstenci. Klíč, který nepřekoná ani jeden držený znak, nic nenese.

## Výsledek: ne pro tenhle tvar

Zapojení 1,2,2,0, klíč poslední znak slova před. Napsáno | klíče rozdané znovu (rozsah) | jeden znak pro všechny.

| | slov | prstenec 1 | prstenec 2 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|
| `q`, čtyři stránky | 112 | 67 \| 64,0 (57–69) \| 84 | 71 \| 71,5 (66–76) \| 81 | 61 \| 63,4 (58–67) \| 88 | 81 \| 79,4 (76–83) \| 85 |
| `q`, bez f66r (200 losů) | 72 | 38 \| 34,2 (30–39) \| 41 | 41 \| 41,3 (36–47) \| 49 | 36 \| 38,7 (34–43) \| 48 | 46 \| 45,2 (42–51) \| 48 |
| `ch`, čtyři stránky | 186 | 128 \| 130,9 (124–137) \| 149 | 94 \| 95,0 (91–99) \| 144 | 129 \| 128,8 (125–138) \| 151 | 130 \| 128,0 (123–132) \| 150 |
| celá slova, čtyři stránky (200 losů) | 988 | 489 \| 488,9 (474–505) \| 620 | 473 \| 457,4 (430–477) \| 543 | 437 \| 424,4 (406–444) \| 634 | 565 \| 550,6 (527–571) \| 597 |
| celá slova, bez f66r (200 losů) | 736 | 361 \| 361,3 (342–377) \| 460 | 345 \| 334,7 (316–355) \| 401 | 320 \| 312,3 (297–331) \| 469 | 413 \| 405,3 (387–424) \| 444 |

Další běhy (výpisy vedle): `q` se zapojením 2,2,2,0: 48 / 60 / 49 / 57 proti 51,6 / 56,5 / 48,5 / 57,0. Klíč první znak slova před, `q`: 57 / 31 / 55 / 46 proti 56,2 / 31,2 / 54,6 / 47,5; celá slova: 475 / 243 / 407 / 350 proti 477,8 / 255,2 / 399,6 / 353,7.

Všechno leží uvnitř rozsahu rozdaných klíčů. U celých slov jsou prstence 2, 3 a 4 v horní části rozsahu (asi o 3 %); přes maximum 200 losů nejde žádný.

## Ukázka na slovech

`q`, čtyři stránky, prstenec 4 (nejvíc napsaných). Před `q` končí slovo 80× na `y`, 14× na `l`, 6× na `n`, 4× na `r`, 3× na `d`, 3× na `m`, jednou na `o` a `s`.

- Klíč `y`: z 80 slov napíše 59. Značka na `y` ale napíše 82 ze všech 112 zbytků, tedy stejný podíl (74 % proti 73 %).
- Klíč `l`: 11 ze 14; značka na `l` napíše 76 ze 112.
- Ř. 5 f66r: `qokeeody` → `qokeody` → `qokeody` → `qokar` se klíčem `y` napíše na prstencích 1, 2 i 4. Totéž ale dělá `y` u většiny slov.

## Co to neříká

- Síla je malá: klíčem je ze 71 % `y`, takže rozdané klíče jsou skoro tytéž jako pravé. Test by viděl jen silnou vazbu u ostatních klíčů (32 slov u `q`).
- Zasazená kontrola neproběhla.
- Zkoušen jeden tvar: značka jednoho prstence na znaku, slovo z nejvýš tří kusů při tom nastavení, rozvržení `12|3|4`. Klíč, který nastavuje jiný díl, klíč z otevřeného textu, klíč ze dvou znaků nebo jiné rozvržení to nezasahuje.
- Rozvržení `12|3|4` je předpoklad solveru, ne jeho slovo; viz `../2026-11-11_layouts/`.

## Výpisy

- `autokey_q_last_four_pages_run.txt`, `autokey_q_last_without_f66r_run.txt`, `autokey_q_last_without_f66r_200_draws_run.txt`
- `autokey_q_last_four_pages_wiring_2220_run.txt`, `autokey_q_first_four_pages_run.txt`
- `autokey_ch_last_four_pages_run.txt`
- `autokey_all_last_four_pages_run.txt`, `autokey_all_last_four_pages_200_draws_run.txt`
- `autokey_all_last_without_f66r_run.txt`, `autokey_all_last_without_f66r_200_draws_run.txt`
- `autokey_all_first_four_pages_run.txt`
