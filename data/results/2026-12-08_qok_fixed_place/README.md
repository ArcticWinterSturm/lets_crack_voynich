# 2026-12-08 qok_fixed_place

```toml
jmeno = "qok_fixed_place"
datum = 2026-12-08
co = "`qok-` jako jedno pevné místo kola o dvou discích (`box.wheel.two_discs`): slova na `qok` (a `qo`, `q`) se píšou z paprsků položky `qokar` a mění se jen natočení vnitřního disku, tedy to, co pod paprskem stojí na prstencích 3 a 4. Pro každé slovo všechna natočení, která ho napíšou; natočení slov řádku jako cesta malých kroků. Jen popis, bez čtečky"
otazka = "Jsou konce slov na `qok-` kusy položek prstenců 3 a 4, které se pod paprsek `qokar` dostanou natočením, víc než na kole s rozdanými položkami a víc než u jiných kmenů; drží se natočení sousedních slov, chodí po malých krocích, nebo skáče; určí slovo natočení jednoznačně?"
mira = "podíl slov s aspoň jedním natočením (tokeny, typy); nejmenší vzdálenost natočení dvou po sobě jdoucích q-slov s 1 až 3 natočeními; podíl slov řádku / odstavce na nejlepší cestě, když se disk mezi dvěma slovy pohne nejvýš o 0, 1, 2, 4 místa řady (dynamické programování přes množiny natočení); podíl slov s jediným natočením"
nula = "týmž kódem, 20 losů každá. Kola: `matched`, `slip`, `ring` (jako 2026-12-08_skip_step_two_discs) a tatáž tři s prstencem 1 ponechaným jako nakreslený (`inner matched`, `inner slip`, `inner ring`: `qokar` a jeho řezy stojí, hýbe se jen to, co se pod ně točí). Text: `order` (slova řádku v novém pořadí), `page` (slova stránky rozdaná mezi její řádky), `q places` (q-slova stránky rozdaná mezi místa q-slov)"
kontrola = "`test_qok_common.py` (11 testů): způsoby řezu podle řady souhlasí s tabulkami komponenty při natočení 65 ve čtyřech režimech (tolerance × krok), paprsek `qokar` píše `qokeeody` / `qokeody` / `qokeedy` jako včera, součty cest souhlasí s cestou spočítanou řádek po řádku. Zasazený text se nepouštěl: je to popis, čtečka postavená není"
skript = "workbench/b0/2026-12-08_qok/qok_measure.py (součty), qok_describe.py (tabulky), qok_show.py (řádky slovo po slovu), společné qok_common.py; komponenta scripts/box/wheel/two_discs.py beze změny"
commit = "viz git log"
verdikt = "ne jako postup: že má slovo na `qok-` aspoň jedno natočení, říká jen, že jeho konec je konec některé položky prstence 3 nebo 4 (kolo s rozdaným vnitřním diskem dá na slovo stejný počet, jiné kmeny stejný podíl); natočení sousedních slov se nedrží ani nechodí po malých krocích víc než v zamíchaném textu nebo na rozdaném kole; s tolerancí neurčí natočení jednoznačně žádné slovo. Nad nulami nestojí nic v obou rukou"
vysledek = "slova na `qok-` s aspoň jedním natočením (tolerance, krok vynechání, konec položky): ruka 2 458 ze 706, ruka 3 337 ze 609, f57r + f88v + f66r 31 ze 49; kolo s rozdaným vnitřním diskem (`inner matched`, `inner ring`) 458,0 / 337,0 / 31,0, `inner slip` 373,7 / 290,7 / 23,3 (rozdíl je `qokeedy` a `qokedy` nad `oteeody`). Jiné kmeny týmž testem: `qok` 0,60, `ok` 0,53, `sh` 0,62, `she` 0,85, `sa` 0,75, `ka` 0,69. Z ničeho nejdou `-ain` (174) a `-eey` (149). Sousední q-slova s natočením do 2 míst: ruka 2 0,83 proti 0,79 (`q places`) a 0,80 (`inner matched`); ruka 3 0,70 proti 0,66 a 0,73. Cesta s krokem ≤ 1 po řádku: ruka 2 0,385 slov proti 0,387 (`order`) a 0,384 (`page`); ruka 3 0,296 proti 0,297 a 0,297. Jediné natočení: s tolerancí 0 z 635 q-slov ruky 2, holý paprsek 88 z 381"
fakta = []
soubory = ["describe_run.txt", "show_lines_run.txt", "sums.npz"]
data_v_gitu = true
vyplneno = "stavitelka (větev vynech_1208), 8. 12. 2026"
```

**Odkud zadání.** Hypotéza stavitelky kroku vynechání z konce `2026-12-08_skip_step_two_discs` (`> ??`), do dneška neměřená: `qok-` není kmen jako ostatní, ale jedno pevné místo kola; slova `qok…` se píšou vždy z téhož paprsku a mění se jen to, co pod ním stojí na vnitřním disku, tedy natočení. Není to teze RemoteFoxe. Jeho slova, jako představa a ne tvrzení (25. 11. 2026): „mozna se nejaky kruh toci kazdy pismeno, mozna kazdy slovo. mozna mas nejaky specificky vystupni slova, takze z qokaru opisujes qo nebo qok obcas vickrat, protoze po kruhu 1 neskaces nahodne. idk.“ Všechno ostatní (který paprsek, jaký kus, tolerance, krok vynechání, krok cesty) jsou osy.

**Výsledek:** ne jako postup. Z paprsků `qokar` jde při nějakém natočení napsat 55 až 65 % slov na `qok-`, ale stejný počet dá kolo, na kterém jsou položky prstenců 3 a 4 rozdané jinam: paprsek při 68 natočeních přejede celý vnitřní disk, takže test říká jen „konec slova je konec některé položky prstence 3 nebo 4“. Jiné kmeny prstence 1 vycházejí týmž testem stejně (`ok` 0,53, `sh` 0,62, `sa` 0,75, `qok` 0,60). Natočení po sobě jdoucích slov se nedrží a nechodí po malých krocích víc, než když se slova v řádku nebo na stránce zamíchají, a jako podíl dosažitelných slov je cesta na nakresleném kole kratší než na rozdaných. S tolerancí ± půl místa nemá jediné natočení žádné slovo. Dva nejčastější konce po `-eedy` a `-edy`, `-ain` (174) a `-eey` (149), nejdou z ničeho.

**Meze:** jen kolo `12|34`, značka `drawn`; slovo ze dvou kusů na jednom paprsku (kmen z prstence 1 + kus z prstence 3 nebo 4); první čtení slova z `box.sources`; tolerance jen 0 a 0,5; krok vynechání jen „každé `o` kusu“; nuly po 20 losech; „nad kolika z 20“ je u jedné míry z mnoha slabé (7 úrovní × 3 texty × 2 jednotky × 5 kroků). Cesta dovolí disku pohnout se i u slova, které napsat nejde, takže přes nečitelná slova dojde kamkoli (ukázka `f66r.53`). Zasazený text nebyl. Oddíl 5 výpisu (maska nad `e e o d y`) je počet bez nuly.

## Co se měří

Způsob = slovo složené na jednom paprsku při jednom natočení: kmen (hlava položky prstence 1 po paprsek, řez počtem znaků řady nebo znakem pod paprskem) + kus položky prstence 3 nebo 4 (konec, hlava, celá, nebo vnitřek: znaky v řadě, které drží znak pod paprskem a nedotýkají se kraje položky). Sedm úrovní volnosti od „holý paprsek, řez podle řady, konec položky“ po „všechno“ (`qok_common.LEVELS`). Pevné místo = způsoby, kde je položka prstence 1 `qokar` a kmen `q`, `qo` nebo `qok`.

Paprsky `qokar` (začátek výpisu): místo 52 (`l` čtvrté čtvrtiny) dá řezem podle řady `q`, místo 53 (`d`) `qo`, místo 54 (`r`) `qok`; s tolerancí dá `qok` i místo 52 a 53 (řez znakem pod paprskem).

## 1. Konce slov na `qok-`

Slova s aspoň jedním natočením, tokeny (typy), řez `qok`; nuly: průměr tokenů (nad kolika z 20 losů stojí nakreslené kolo).

| text (slov na `qok-`) | úroveň | nakreslené | z prstence 3 / 4 | `inner matched` | `inner slip` | `inner ring` | `matched` | `ring` |
|---|---|---|---|---|---|---|---|---|
| ruka 2 (706) | holý, konec | 241 (11) | 240 / 192 | 240,9 (2) | 227,7 (17) | 242,2 (0) | 31,9 (19) | 16,0 (20) |
| | holý, konec, krok | 352 (14) | 249 / 297 | 352,9 (2) | 297,2 (17) | 457,2 (0) | 40,0 (19) | 17,2 (20) |
| | tolerance, konec | 243 (12) | 240 / 194 | 243,0 (0) | 242,7 (5) | 243,0 (0) | 32,1 (19) | 16,4 (19) |
| | tolerance, konec, krok | 458 (17) | 249 / 402 | 458,0 (0) | 373,7 (18) | 458,0 (0) | 45,4 (19) | 22,9 (20) |
| | + hlava, celá, vnitřek | 460 (19) | 251 / 411 | 460,0 (0) | 377,4 (14) | 460,0 (0) | 48,5 (19) | 24,8 (20) |
| | všechno (i kmen znakem) | 460 (19) | 251 / 411 | 460,0 (0) | 434,2 (4) | 460,0 (0) | 439,5 (1) | 293,6 (15) |
| ruka 3 (609) | holý, konec | 201 (15) | 200 / 145 | 203,3 (2) | 184,8 (20) | 204,0 (5) | 18,4 (19) | 11,7 (20) |
| | tolerance, konec, krok | 335 (23) | 212 / 267 | 337,0 (0) | 290,7 (19) | 337,0 (0) | 28,4 (19) | 15,9 (20) |
| | všechno | 349 (28) | 226 / 290 | 351,0 (0) | 338,2 (9) | 351,0 (0) | 335,1 (3) | 236,1 (15) |
| f57r + f88v + f66r (49) | holý, konec | 18 (9) | 14 / 14 | 17,9 (2) | 16,2 (17) | 27,9 (0) | 4,4 (19) | 1,4 (20) |
| | tolerance, konec, krok | 31 (12) | 14 / 27 | 31,0 (0) | 23,3 (16) | 31,0 (0) | 5,0 (19) | 2,0 (20) |
| | všechno | 34 (14) | 17 / 29 | 34,0 (0) | 31,5 (4) | 34,0 (0) | 32,6 (1) | 21,0 (13) |

(Sloupce nul jsou pro libovolný řez `q` / `qo` / `qok`; u nakresleného kola se od řezu `qok` liší nejvýš o 3 slova.)

- **Proti kolu s rozdaným vnitřním diskem rozdíl není.** `inner matched` a `inner ring` dají s tolerancí na slovo totéž co nakreslené kolo. Kam položka na disku padne, je jedno, natočení ji pod paprsek přivede vždycky.
- **`inner slip`** (prstenec 4 jako celek posunutý o náhodný úhel) dá míň: 373,7 proti 458 (ruka 2), 290,7 proti 337 (ruka 3). Celý rozdíl jsou `qokeedy` a `qokedy`: řez `oteeody` počtem znaků řady za `ot` vyjde jen při některých fázích prstence 4 proti řadě. Je to tatáž položka jako včera.
- **`matched`, `ring`, `slip` s rozdaným prstencem 1** dají desetinu, protože `qokar` tam leží jinde a řez podle řady z něj `qok` neudělá (na 1 kole z 20, `stems_run.txt` včerejší složky). Jakmile se kmen smí řezat i znakem pod paprskem, rozdíl zmizí (460 proti 439,5, nad 1 z 20).
- Slova na `qo-` bez `qok-` (`qot-`, `qol-` …): ruka 2 170 z 364, ruka 3 104 z 355, `inner matched` 170,0 a 104,0. Slova na `q-` bez `qo-`: 7 z 24 a 3 z 21.

**Jiné kmeny týmž testem** (ruka 2 + ruka 3 + 507 slov; slova, která kmenem začínají a jdou napsat z položky, která ho dává; úroveň tolerance, konec, krok; vpravo všechno):

| kmen | položky prstence 1 | začíná jím slov | napsáno | podíl | všechno | podíl |
|---|---|---|---|---|---|---|
| `qok` | `qokar` | 1 362 | 824 | 0,60 | 843 | 0,62 |
| `qo` | `qokar` | 2 093 | 340 | 0,16 | 366 | 0,17 |
| `ok` | `okal` (2×) `okees` `okeey` `okey` | 652 | 346 | 0,53 | 353 | 0,54 |
| `ot` | `otey` `oty` | 628 | řez podle řady ho nedá | | 379 | 0,60 |
| `sh` | `sh` `sher` `shkeal` | 1 006 | 628 | 0,62 | 652 | 0,65 |
| `she` | `sher` | 745 | 630 | 0,85 | 636 | 0,85 |
| `sa` | `saly` `sar` | 159 | 119 | 0,75 | 119 | 0,75 |
| `ka` | `karody` | 115 | 79 | 0,69 | 79 | 0,69 |
| `pch` | `pchchy` | 77 | 53 | 0,69 | 55 | 0,71 |
| `d` | `d` `dal` `daiir` … | 651 | 349 | 0,54 | 351 | 0,54 |
| `a` | `a` `ar` | 590 | 376 | 0,64 | 376 | 0,64 |

`ch-` na prstenci 1 položku nemá (jen uvnitř `pchchy`), takže `ch-` slova tenhle tvar nepíše vůbec. `qok` mezi ostatními nevyčnívá; i tady dá `inner matched` u všech kmenů totéž co nakreslené kolo (celá tabulka: oddíl 1b výpisu).

**Konec → položka a řez → natočení** (řez `qok`; tokeny f57r + f88v + f66r / ruka 2 / ruka 3; první úroveň, která konec napíše; `o−` = `o` kusu vynecháno; celá tabulka i pro `qo-`: oddíl 1c výpisu):

| konec | tokenů | položka (prstenec) | natočení |
|---|---|---|---|
| `-eedy` | 2 / 103 / 80 | `oteeody` (4) `o−` | 64, 65 |
| `-edy` | 1 / 103 / 40 | `oteeody` (4) `o−`, jen s tolerancí | 63, 64, 65 |
| `-aiin` | 0 / 52 / 74 | `aiin` (4); `chedaiin` (3); `daiin` (3) | 47; 22, 23; 54, 66 |
| `-al` | 2 / 64 / 30 | `dal` (3); `otodal` (4); `deeodal` (3); `otal` (3) | 1; 3; 12; 61 |
| `-y` | 7 / 38 / 13 | `chety` (3); `ofchey` (3); `otey` (3); `oteeody` (4); `sheky` (4) | 16; 47; 50; 62; 67 |
| `-ar` | 1 / 34 / 20 | `kedar` (3); `teodar` (4); `dkedar` (3) | 3, 4; 8; 31 |
| `-ey` | 1 / 29 / 24 | `otey` (3) | 51 |
| `-ol` | 1 / 16 / 10 | `lkeeol` (3) | 35 |
| `-eody` | 10 / 0 / 1 | `oteeody` (4), jen s tolerancí | 63, 64, 65 |
| `-chey` | 1 / 1 / 8 | `ofchey` (3) | 48, 49 |
| `-eed`, `-ed` | 0 / 8 / 9 | `okeeod` (3) `o−` | 40, 41 |
| `-or` | 1 / 1 / 7 | `tchor` (3) | 8 |
| `-eeody` | 3 / 0 / 3 | `oteeody` (4) | 64, 65 |
| `-eeo`, `-eo` | 2 / 1 / 11 | jen vnitřek: `deeodal` `lkeeol` `okeeod` `oteeody` | 12, 13; 34, 35; 40, 41; 63, 64 |

Napsat jde 32 konců ze 120 (843 tokenů z 1 364). **Konce, které pod paprsky `qokar` nejdou z ničeho, při žádném natočení a žádné úrovni** (88 konců, 521 tokenů):

| konec | f57r + f88v + f66r / ruka 2 / ruka 3 | proč |
|---|---|---|
| `-ain` | 0 / 132 / 42 | na prstencích 3 a 4 je jen `aiin` (`daiin` 2×, `aiin` 2×, `chedaiin`), `ain` nikde |
| `-eey` | 4 / 50 / 95 | `e e y` není v žádné položce prstenců 3 a 4; `okeey` je na prstenci 1 |
| `-chdy`, `-chedy`, `-chy` | 1 / 11 / 25 | `ch` před `dy` / `y` jen v `ofchey`, `chety` |
| `-am` | 0 / 5 / 7 | `am` na vnitřním disku není (`rkedam`, `daram` jsou na prstenci 1) |
| `-eeey` | 0 / 1 / 10 | |
| `-air` | 0 / 2 / 7 | |
| `-aly`, `-eor`, `-eedar`, `-shy`, `-aldy`, `-an`, `-shedy` | po 5 až 8 | |

U `qo-`: nejdou `-tedy` (42), `-tain` (32), `-taiin` (30), `-tar` (24), `-pchedy` (16); jdou `-l` (86, `dal`, `otodal`, `l` …), `-teedy` (47, `oteeody` `o−` při 64), `-ty` (32, `chety` při 16), `-tal` (26, `otal` při 61).

**Ze kterých položek slova na `qok-` jdou** (oddíl 1d; tolerance, konec, krok; slovo se počítá u každé položky, která ho píše): `oteeody` 24 / 245 / 138 (natočení 62 až 65: `qokeedy qokedy qokeody qokeeody qokdy qoky qokody`), `aiin` a `daiin` a `chedaiin` 0 / 52 / 74 (`qokaiin`), `otey` a `ofchey` 8 až 9 / 67 až 68 / 37 až 45 (`qokey`, `qoky`, `qokchey`), `dal` `otal` `otodal` `deeodal` 2 / 67 / 32 až 35 (`qokal`), `kedar` `dkedar` `teodar` 1 / 36 / 21 (`qokar`). Polovina napsaných slov ruky 2 stojí na jedné položce a čtyřech sousedních natočeních.

## 2. Natočení jako zpráva, nebo jako stav

**Po sobě jdoucí q-slova** s 1 až 3 natočeními v řádku: nejmenší vzdálenost jejich natočení po obvodu, v místech řady (oddíl 2a). Úroveň tolerance, konec, krok:

| text | dvojice | 0 | 1–2 | 3–4 | 5+ | do 2 míst | `q places` | `inner matched` | `inner ring` |
|---|---|---|---|---|---|---|---|---|---|
| ruka 2, řádek | všechny | 70 | 4 | 0 | 15 | 0,83 | 0,79 (18) | 0,80 (17) | 0,65 (18) |
| | dvě různá slova | 32 | 4 | 0 | 15 | 0,71 | 0,69 (15) | 0,65 (17) | 0,41 (19) |
| ruka 2, odstavec | všechny | 175 | 19 | 0 | 48 | 0,80 | 0,79 (17) | 0,75 (16) | 0,58 (20) |
| ruka 3, řádek | všechny | 39 | 1 | 0 | 17 | 0,70 | 0,66 (14) | 0,73 (3) | 0,62 (13) |
| | dvě různá slova | 21 | 1 | 0 | 17 | 0,56 | 0,56 (11) | 0,60 (2) | 0,44 (16) |
| ruka 3, odstavec | všechny | 81 | 5 | 2 | 41 | 0,67 | 0,65 (15) | 0,66 (11) | 0,52 (19) |
| f57r + f88v + f66r, řádek | všechny | 6 | 1 | 0 | 0 | 1,00 | 0,64 (18) | 0,89 (16) | 0,82 (11) |

Natočení se „drží“ u čtyř pětin dvojic, ale stejně se drží, když se q-slova na stránce rozdají na jiná místa, i na kole s rozdaným vnitřním diskem. Drží se proto, že slova s málo natočeními jsou skoro všechna nad `oteeody` (62 až 65); kdo sousedí s kým, v tom není. Rozdělení je dvouvrcholové (0 nebo 5 a víc míst), malé kroky 1 až 4 skoro nejsou: buď totéž místo, nebo skok. Na 507 slovech je dvojic 7.

**Cesta přes všechna slova** (oddíl 2b a 2c; kmen z kterékoli položky prstence 1; podíl všech slov textu na nejlepší cestě; krok = o kolik míst se disk smí pohnout mezi dvěma slovy; „volný“ = slova, která mají aspoň jedno natočení). Úroveň tolerance, konec, krok, po řádcích:

| text | krok | nakreslené | `order` | `page` | `matched` | `slip` | jako podíl dosažitelných: nakreslené | `matched` |
|---|---|---|---|---|---|---|---|---|
| ruka 2 | 0 | 0,348 | totéž | 0,344 (19) | 0,300 (20) | 0,298 (20) | 0,754 | 0,832 (0) |
| | 1 | 0,385 | 0,387 (4) | 0,384 (15) | 0,323 (20) | 0,322 (19) | 0,834 | 0,895 (0) |
| | 2 | 0,404 | 0,406 (3) | 0,404 (7) | 0,333 (20) | 0,332 (20) | 0,875 | 0,922 (0) |
| | 4 | 0,427 | 0,428 (3) | 0,427 (8) | 0,344 (20) | 0,343 (20) | 0,925 | 0,952 (1) |
| | volný | 0,462 | | | 0,361 (20) | 0,361 (20) | | |
| ruka 3 | 0 | 0,264 | totéž | 0,264 (10) | 0,242 (20) | 0,241 (20) | 0,751 | 0,824 (0) |
| | 1 | 0,296 | 0,297 (6) | 0,297 (8) | 0,264 (20) | 0,264 (20) | 0,843 | 0,900 (0) |
| | 2 | 0,312 | 0,312 (18) | 0,311 (17) | 0,272 (20) | 0,273 (20) | 0,889 | 0,929 (0) |
| | 4 | 0,326 | 0,327 (4) | 0,327 (3) | 0,281 (20) | 0,281 (20) | 0,927 | 0,958 (0) |
| | volný | 0,352 | | | 0,293 (20) | 0,293 (20) | | |
| 507 slov | 0 | 0,258 | totéž | 0,263 (2) | 0,244 (17) | 0,244 (18) | | |
| | 1 | 0,290 | 0,289 (9) | 0,290 (11) | 0,265 (20) | 0,265 (20) | | |
| | 2 | 0,304 | 0,305 (4) | 0,303 (8) | 0,275 (19) | 0,273 (19) | | |

- Nakreslené kolo stojí nad rozdanými ve všech krocích, ale stejně už ve sloupci „volný“: je to počet slov, která vůbec mají natočení (kmeny `qok` a `she` řezu podle řady, jako včera), ne cesta. Jako podíl dosažitelných slov je cesta na nakresleném kole **kratší** než na rozdaných (0,754 proti 0,832, pod všemi 20).
- Proti zamíchanému pořadí slov v řádku (`order`) a proti slovům rozdaným mezi řádky stránky (`page`) cesta malých kroků nepíše nic navíc v žádné ruce. Jediný řádek nad nulou textu je krok 0 po řádcích v ruce 2 (0,348 proti 0,344, nad 19 z 20) a krok 0 po odstavcích v ruce 3 (0,214 proti 0,210, nad 20 z 20); to je „stojí po celý úsek“, měřené 7. 12., o 0,4 % slov. Nese ho shluk `qokeedy` / `qokedy` v řádku.
- Na nejširší úrovni (všechno) nakreslené kolo nestojí ani nad rozdanými koly (ruka 2, krok 1: 0,468 proti 0,464, nad 12 z 20).
- Po odstavcích totéž (ruka 2, krok 1: 0,357 proti 0,358 `order`, 0,355 `page` nad 18).

Obraz „disk se pootočí po každém slově o málo“ tedy v textu vidět není, a obraz „stojí po řádek“ jen na hraně.

## 3. Jednoznačnost

Slova s natočením a z nich s jediným (oddíl 3):

| text | úroveň | q-slova s pevným natočením | s jediným | slova s jakýmkoli způsobem | s jediným natočením |
|---|---|---|---|---|---|
| ruka 2 | holý, konec | 381 | 88 | 1 657 | 135 |
| | holý, konec, krok | 528 | 121 | 1 953 | 215 |
| | tolerance, konec, krok | 635 | 0 | 2 069 | 29 |
| | všechno | 640 | 0 | 2 447 | 1 |
| ruka 3 | holý, konec | 287 | 99 | 1 648 | 160 |
| | tolerance, konec, krok | 444 | 3 | 1 965 | 46 |
| | všechno | 465 | 0 | 2 489 | 0 |

S tolerancí ± půl místa, bez které paprsek nenapíše `qokeody` vedle `qokeeody`, neurčí natočení jednoznačně žádné slovo ruky 2: každý konec vyjde při dvou až čtyřech sousedních natočeních a `-aiin`, `-al`, `-ar`, `-y` navíc ze tří až pěti položek rozhozených po disku. S holým paprskem má jediné natočení čtvrtina až třetina napsaných q-slov (88 z 381, 99 z 287), tedy 8 a 10 % všech q-slov ruky. Postup, který čtenář přečte zpět, to není v žádné podobě.

## 4. Ukázka slovo po slovu

`show_lines_run.txt`, úroveň tolerance, konec, krok; krok cesty nejvýš 2 místa. „Pevná“ = natočení, při kterých slovo píše paprsek `qokar`; „jakákoli“ = z kterékoli položky prstence 1.

```
f66r.54   slovo      pevná natočení             jakákoli            cesta krok  jak
          qokeeody   64,65                      64,65                 64        qok<qokar + eeody<oteeody r4, r q4
          qokeody    63,64,65                   63,64,65              64   +0   qok<qokar + eody<oteeody r4, r q4, posunutý paprsek
          qokeody    63,64,65                   63,64,65              64   +0   totéž
          qokar      3,4,8,9,26,27,31,32,59,60  totéž                 64   +0   nenapíše (kedar 3,4; teodar 8,9; ar 26,27; dkedar 31,32; daro 59,60)
          sheky      -                          4–8,10–12,32–34       64   +0   nenapíše
          qokeeody   64,65                      64,65                 64   +0   qok<qokar + eeody<oteeody r4
          okedy      -                          16                    64   +0   nenapíše (ok<okees + edy<oteeody bez o, f q1, při 16)
          kodary     -                          -                     64   +0

f66r.51   sair shekey qokeedar   -                                    14        nenapíše
          okal       -                          13,14,22–27,33–36     14   +0   ok<okees + al<otal r3, f q1
          okedy      -                          16                    16   +2   ok<okees + edy<oteeody r4 bez o, f q1
          qokeedy    64,65                      64,65                 16   +0   nenapíše
          qokal      1,2,3,12,13,61,62          totéž                 16   +0   nenapíše
          okedy      -                          16                    16   +0   ok<okees + edy<oteeody r4 bez o
          qokshd     -                          -                     16   +0

f66r.53   shdy 0–9,28,29…; qotedy chdy chedy qotedal chcpheor ykady bez natočení; dar (64 natočení); qotey 50,51,52
          cesta 0 → 66 → 64 → … → 52 po dvou místech přes šest slov, která napsat nejdou

f66r.50, 52, 55   z 26 slov mají natočení 4 (pdaiin, oteedy, okeody při 16, dyky); qokees, qokeey nemají žádné

f57r.3    qokeeody   64,65        64    qok<qokar + eeody<oteeody
          cheooky    -            64
          qokeody    63,64,65     64    qok<qokar + eody<oteeody
          sheey      61–64 (jakákoli)   64    she<sher + ey<otey r3, e q4
          okeody     16 (jakákoli)      64    nenapíše
          cheody cheeody cheekeody  -
f57r.4    dchos cheocthy cheody -; qoteeody 63,64,65; octhody -; okeeody 16,17; chteody cheody s -
          cesta stojí na 16 (píše okeeody), qoteeody nenapíše
f57r.5–6  qokcho -; daiin (65 natočení); z 9 slov f57r.6 mají natočení dy a kedaiin (13,14,15)
```

Kde to drží: `f66r.54` a `f57r.3`, slova na `qok-` + konec `oteeody`, natočení 64. Tam stojí disk celý řádek a je to včerejší nález. Všude jinde má natočení třetina slov a jsou to natočení rozházená.

## 5. Kde se to láme

- **Pokrytí je inventář, ne geometrie.** Paprsek při 68 natočeních přejede celý vnitřní disk; „slovo má natočení“ znamená „konec slova je konec položky prstence 3 nebo 4“ a to platí na každém kole se stejnými položkami. `qok-` v tom není jiné než `ok-`, `sh-`, `sa-`, `d-`.
- **Čtvrtina slov na `qok-` má konec, který na vnitřním disku není**: `-ain` (174) a `-eey` (149). `ain` není na kole nikde, `eey` jen v `okeey` na prstenci 1. Další pětina (`-chdy`, `-chedy`, `-am`, `-eeey` …) taky ne.
- **Stejný konec po jiném kmeni chce jiné natočení.** `qokedy` chce 63 až 65, `okedy` 16 (`okees` nad `oteeody`), a v řádku se střídají po slově: `f66r.51` `okal okedy qokeedy qokal okedy`, `f66r.54` `qokeeody okedy`, `f57r.3–4` `qokeody … okeody`, `qoteeody … okeeody`. Disk by mezi sousedními slovy skákal o 19 až 20 míst tam a zpět. Položka `oteeody` může být v jednu chvíli jen pod jedním kmenem.
- **Natočení se drží jen tam, kde se opakuje jedna položka.** Polovina napsaných `qok-` slov stojí na `oteeody` při 62 až 65; ostatní konce chtějí 1, 3, 8, 12, 22, 35, 47, 51, 61 a v textu po sobě nejdou v žádném pořadí disku (dvojice mají vzdálenost 0, nebo 5 a víc).
- **S tolerancí není natočení ze slova poznat**, bez tolerance se `qokeody` vedle `qokeeody` nenapíše.

## Co z toho plyne (hypotéza stavitelky, neměřeno)

> ?? Pevné není jen místo na vnějším disku, pevné je celé postavení: při natočení 64 leží pod paprsky `qokar` zároveň `oteeody` (prstenec 4) a `aiin` (prstenec 3) a disk se nehýbe. Mění se, **které z pěti znaků `e e o d y` se opíšou** (maska: `eeody`, `eedy`, `eey`, `eody`, `edy`, `ey`, `dy`, `y` …, 12 tvarů s ponechaným `y`), nebo se místo nich vezme jeden znak rodiny `a` z prstence 3 (`aiin`, `ain`, `al`, `ar`, `am`, `air`; podle abecedy kola jeden znak). To je vynechání z včerejška dotažené: ne „vynech `o`“, ale „z konce `oteeody` opiš jen některé znaky“, a `-eey`, které dnes nejde z ničeho, je `eeody` bez `o d`. Počet bez nuly (oddíl 5 výpisu): takový konec má 1 084 z 1 362 slov na `qok-` (0,80; 612 maska, 472 rodina `a`). Jenže totéž platí pro `qot-` 0,71, `ok-` 0,68, `ot-` 0,69, `lk-` 0,70 (`ch-` 0,42, `sh-` 0,52), a `ok` ani `ot` při natočení 64 nad `oteeody` neleží. Konec tedy na paprsku kmene nezávisí: kmen a konec jsou dvě nezávislé volby a konec má vlastní pevné místo (`oteeody` + `aiin`), ne `qok`. Zkusit na místě: (a) maska drží pořadí `e e o d y` bez výjimky (`-dey`, `-yd` by ji vyvrátily) a zbylá pětina konců (`-ol`, `-chdy`, `-chedy`, `-or`) je jeden další krok (`ch` vložené před `dy`, `ol` z `lkeeol`), ne volná sbírka; (b) která maska přijde, není dána kmenem ani sousedem, jinak nenese nic; (c) 12 tvarů masky a 6 znaků rodiny `a` je na krátké konce hodně volnosti, takže napřed nula: tatáž maska nad jinou sedmiznakovou položkou a nad zamíchanými konci.

**Co patří RemoteFoxovi k rozhodnutí:** jestli se má maska nad `oteeody` zkoušet dál (je to návrat k „jeden konec, z něhož se vynechává“, tedy k I416 až I418 z jiné strany); a jestli se `-ain` a `-aiin` po kmeni mají pro tenhle účel brát jako tentýž znak rodiny `a`, nebo jako dva.

**Soubory:** `describe_run.txt` (paprsky `qokar`; 1 pokrytí; 1b jiné kmeny; 1c konec → položka → natočení pro `qok-` a `qo-` a konce z ničeho; 1d položky; 2a sousední q-slova; 2b cesty; 2c cesty jako podíl dosažitelných; 3 jednoznačnost; 5 počet k hypotéze), `show_lines_run.txt` (`f66r.50–55`, `f57r.3–6` slovo po slovu, dvě úrovně), `sums.npz` (součty nakresleného kola a všech losů, z `qok_measure.py`, ~13 min).
