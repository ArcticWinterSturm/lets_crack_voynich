# 2026-12-08 qok_fixed_place

```toml
jmeno = "qok_fixed_place"
datum = 2026-12-08
co = "`qok-` jako jedno pevné místo kola o dvou discích (`box.wheel.two_discs`): slova na `qok` (a `qo`, `q`) se píšou z paprsků položky `qokar` a mění se jen natočení vnitřního disku, tedy to, co pod paprskem stojí na prstencích 3 a 4. Pro každé slovo všechna natočení, která ho napíšou; natočení slov řádku jako cesta malých kroků. Jen popis, bez čtečky"
otazka = "Jsou konce slov na `qok-` kusy položek prstenců 3 a 4, které se pod paprsek `qokar` dostanou natočením, víc než na kole s rozdanými položkami a víc než u jiných kmenů; drží se natočení sousedních slov, chodí po malých krocích, nebo skáče; určí slovo natočení jednoznačně?"
mira = "podíl slov s aspoň jedním natočením (tokeny, typy); nejmenší vzdálenost natočení dvou po sobě jdoucích q-slov s 1 až 3 natočeními; podíl slov řádku / odstavce na nejlepší cestě, když se disk mezi dvěma slovy pohne nejvýš o 0, 1, 2, 4 místa řady (dynamické programování přes množiny natočení); podíl slov s jediným natočením"
nula = "týmž kódem, 20 losů každá. Kola: `matched`, `slip`, `ring` (jako 2026-12-08_skip_step_two_discs) a tatáž tři s prstencem 1 ponechaným jako nakreslený (`inner matched`, `inner slip`, `inner ring`: `qokar` a jeho řezy stojí, hýbe se jen to, co se pod ně točí). Text: `order` (slova řádku v novém pořadí), `page` (slova stránky rozdaná mezi její řádky), `q places` (q-slova stránky rozdaná mezi místa q-slov)"
kontrola = "`test_qok_common.py` (11 testů): způsoby řezu podle řady souhlasí s tabulkami komponenty při natočení 65 ve čtyřech režimech (tolerance × krok), paprsek `qokar` píše `qokeeody` / `qokeody` / `qokeedy` jako včera, součty cest souhlasí s cestou spočítanou řádek po řádku. Zasazený text se nepouštěl: je to popis, čtečka postavená není"
skript = "workbench/b0/2026-12-08_qok/qok_measure.py (součty), qok_describe.py (tabulky), qok_show.py (řádky slovo po slovu), qok_mask.py (dodatek: maska nad položkou, cesta u nenapsatelného slova), společné qok_common.py; komponenta scripts/box/wheel/two_discs.py beze změny"
commit = "viz git log"
verdikt = "ne jako postup: že má slovo na `qok-` aspoň jedno natočení, říká jen, že jeho konec je konec některé položky prstence 3 nebo 4 (kolo s rozdaným vnitřním diskem dá na slovo stejný počet, jiné kmeny stejný podíl); natočení sousedních slov se nedrží ani nechodí po malých krocích víc než v zamíchaném textu nebo na rozdaném kole; s tolerancí neurčí natočení jednoznačně žádné slovo. Nad nulami nestojí nic v obou rukou"
vysledek = "slova na `qok-` s aspoň jedním natočením (tolerance, krok vynechání, konec položky): ruka 2 458 ze 706, ruka 3 337 ze 609, f57r + f88v + f66r 31 ze 49; kolo s rozdaným vnitřním diskem (`inner matched`, `inner ring`) 458,0 / 337,0 / 31,0, `inner slip` 373,7 / 290,7 / 23,3 (rozdíl je `qokeedy` a `qokedy` nad `oteeody`). Jiné kmeny týmž testem: `qok` 0,60, `ok` 0,53, `sh` 0,62, `she` 0,85, `sa` 0,75, `ka` 0,69. Z ničeho nejdou `-ain` (174) a `-eey` (149). Sousední q-slova s natočením do 2 míst: ruka 2 0,83 proti 0,79 (`q places`) a 0,80 (`inner matched`); ruka 3 0,70 proti 0,66 a 0,73. Cesta s krokem ≤ 1 po řádku: ruka 2 0,385 slov proti 0,387 (`order`) a 0,384 (`page`); ruka 3 0,296 proti 0,297 a 0,297. Jediné natočení: s tolerancí 0 z 635 q-slov ruky 2, holý paprsek 88 z 381"
fakta = ["I426", "I427"]
soubory = ["describe_run.txt", "show_lines_run.txt", "sums.npz", "mask_run.txt", "paths_unwritten_run.txt"]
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

**Ze kterých položek slova na `qok-` jdou** (oddíl 1d; tolerance, konec, krok; slovo se počítá u každé položky, která ho píše): `oteeody` 24 / 245 / 138 (natočení 62 až 65: `qokeedy qokedy qokeody qokeeody qokdy qoky qokody`), `aiin` a `daiin` 0 / 52 / 74 (`qokaiin`), `chedaiin` 0 / 52 / 75 (i `qokedaiin`), `otey` a `ofchey` 8 až 9 / 67 až 68 / 37 až 45 (`qokey`, `qoky`, `qokchey`), `dal` `otal` `otodal` `deeodal` 2 / 67 / 32 až 35 (`qokal`), `kedar` `dkedar` `teodar` 1 / 36 / 21 (`qokar`). Polovina napsaných slov ruky 2 stojí na jedné položce a čtyřech sousedních natočeních.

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

## Dodatek: konec slova jako maska nad `oteeody`

`mask_run.txt`, `paths_unwritten_run.txt`, skript `qok_mask.py`, testy `test_qok_mask.py` (8). Měří hypotézu z oddílu výš (stavitelky, ne RemoteFoxe): konec slova po kmeni je to, které z pěti znaků `e e o d y` položky `oteeody` se opíšou, nebo jeden znak rodiny `a`, nezávisle na kmeni. Popis s nulami, bez čtečky.

**Výsledek dodatku:** zčásti. `oteeody` je mezi položkami kola pro takovou masku první s odstupem a nakreslené pořadí pěti znaků je z 60 pořadí nejlepší; maska a rodina `a` ale dohromady píšou jen 35 až 48 % konců všech slov (u kmenů s vysokým znakem v rukou 2 a 3 65 až 87 %, na f57r + f88v + f66r 56 až 65 %, `lk` tam má 4 slova), žádná sada položek kola nedojde na 0,9 (všechny položky prstenců 3 a 4 dohromady 0,63) a kmen a konec nezávislé nejsou: jsou to tři třídy kmenů.

**Jak se dělí slovo** (osa stavitelky): slovo po jednotkách prvního čtení (`ch`, `sh`, `ain`, lavice = jedna jednotka), kmen = nejdelší z 24 začátků (`qok qot qop qof qo ok ot op of lk lt ch sh d s l r y k t p f q o`), konec = zbytek. Slovo bez kmene je celé konec; slovo, které je jen kmen, má konec prázdný a maska ho nepíše. Maska „s `y`“: znaky v pořadí, poslední vždy ponechán (12 tvarů); „volná“: aspoň jeden znak (23 tvarů).

**Čím se to liší od I416 až I418.** Ty měřily jediný znak masky, `o` mezi během `e` a `d`: I416 jestli je `o` nastavení úseku přes různá těla (ne), I417 a I418 počty `o` po odstavcích a slovník `-eody`. Tady se neměří `o` v čase, ale celý konec proti inventáři kola (je to právě `oteeody`? v tomhle pořadí?), kolik konců knihy takový tvar vůbec nese, vazba konce na kmen a jestli se mezi úseky mění i jiné znaky masky než `o`. Řádek „drží `o`“ v tabulce úseků níž opakuje I417 jinou mírou a nic k němu nepřidává.

### 1. Kolik konců maska píše a je to `oteeody`?

Podíl slov (tokeny), maska s `y` / rodina `a` / obojí; v závorce kolik z 12 tvarů text použije:

| kmen | ruka 2 | ruka 3 | f57r + f88v + f66r |
|---|---|---|---|
| všechna slova (4 481 / 5 589 / 507) | 0,277 / 0,205 / 0,482 (7) | 0,214 / 0,235 / 0,449 (12) | 0,235 / 0,112 / 0,347 (10) |
| `qok` | 0,459 / 0,409 / 0,868 | 0,425 / 0,296 / 0,721 | 0,592 / 0,061 / 0,653 |
| `qot` | 0,474 / 0,322 / 0,795 | 0,332 / 0,316 / 0,648 | |
| `ok` | 0,337 / 0,406 / 0,743 | 0,295 / 0,354 / 0,649 | 0,417 / 0,167 / 0,583 |
| `ot` | 0,432 / 0,302 / 0,734 | 0,325 / 0,346 / 0,671 | |
| `lk` | 0,344 / 0,438 / 0,781 | 0,314 / 0,384 / 0,698 | |
| `ch` | 0,475 / 0,019 / 0,494 | 0,336 / 0,045 / 0,380 | 0,271 / 0,000 / 0,271 |
| `sh` | 0,571 / 0,024 / 0,595 | 0,416 / 0,037 / 0,453 | |
| `d` | 0,128 / 0,480 / 0,608 | 0,029 / 0,591 / 0,620 | |

Volná maska (23 tvarů) přidá u všech slov 0,7 až 3,3 bodu (0,284 / 0,237 / 0,268). Volnost: maska umí 12 (23) konců, kniha má 594 (ruka 2) a 1 053 (ruka 3) různých konců a z tvarů masky používá 7 a 12 (15 a 23); čtvrtinu slov nese šest tvarů: ruka 2 `-edy` 482, `-eedy` 254, `-ey` 177, `-y` 154, `-eey` 141, `-dy` 30; ruka 3 `-edy` 305, `-eey` 292, `-eedy` 215, `-ey` 175, `-y` 77, `-dy` 40, `-eody` 39.

Nuly (všechna slova, maska s `y`):

| nula | ruka 2 | ruka 3 | 507 slov |
|---|---|---|---|
| `e e o d y` | 0,277 | 0,214 | 0,235 |
| (a) nejlepší pětice znaků v řadě z jiné položky prstenců 3 a 4 o 5 až 8 znacích (11 položek) | `deeodal` [`e o d a l`] 0,139 | `daiin` / `chedaiin` [`d a i i n`] 0,133 | `deeodal` 0,079 |
| (b) 200 náhodných pětic z jednotek konců podle četnosti: průměr / nejvýš (nad kolika) | 0,030 / 0,276 (200) | 0,024 / 0,207 (200) | 0,017 / 0,140 (200) |
| (c) jiné pořadí pěti znaků: kolik z 59 píše víc; nejlepší jiné | 0; `e o e d y` 0,277 (shoda) | 0; `e o e d y` 0,209 | 0; `e o e d y` 0,221 |
| (d) konce rozdané mezi slovy téhož kmene | totéž (kontrola kódu) | totéž | totéž |

- `oteeody` je první ve všech třech textech a píše dvakrát až třikrát víc než druhá položka. U kmene `d` první není: tam vede `d a i i n` (0,227 a 0,355 proti 0,128 a 0,029).
- Nakreslené pořadí není horší než žádné z 59 jiných. V ruce 2 je to shoda, ne výhra: `o` tam maska skoro nebere (10 slov), takže kde `o` v pětici stojí, je jedno; rozhoduje pořadí `e e d y`. V ruce 3 a na 507 slovech, kde `-eody` je, vyhrává nakreslené pořadí těsně (0,214 proti 0,209; 0,235 proti 0,221).
- Mez: že konce slov jdou `e`, `e`, (`o`), `d`, `y`, je stejně dobře gramatika slova jako položka kola; `oteeody` je samo typické slovo. Nula, která by gramatiku slova držela a položku ne, tu není, takže (a) až (c) říkají „je to tahle položka a tohle pořadí, jestli vůbec nějaká“, ne „je to opis z kola“.

### 2. Co maska neumí

Mimo masku (volnou) a rodinu `a` je 2 289 ze 4 481 slov ruky 2, 2 949 z 5 589 ruky 3, 314 z 507. `-ain`, `-aiin`, `-al`, `-ar`, `-am` jsou rodina `a` (uvnitř); z položky by šly `ain` a `aiin` z `d a i i n` vynecháním (`daiin`, `chedaiin`), `al` z `dal`, `otal`, `otodal`, `deeodal`, `ar` z `kedar`, `teodar`; `am` na vnitřním disku není. Nejčastější konce mimo (f57r + f88v + f66r / ruka 2 / ruka 3) a položky, ze kterých by šly touž maskou:

| konec | tokenů | položky |
|---|---|---|
| `-l` | 6 / 246 / 97 | `dal`, `otal`, `deeodal`, `lkeeol` (3), `otodal` (4) |
| prázdný (slovo = kmen) | 10 / 126 / 130 | nic |
| `-ol` | 10 / 127 / 101 | `lkeeol`, `deeodal`, `otal` (3), `otodal` (4) |
| `-chedy` | 7 / 104 / 116 | žádná položka kola |
| `-eol` | 8 / 37 / 77 | `lkeeol`, `deeodal` |
| `-r` | 0 / 61 / 49 | `kedar`, `dkedar`, `tchor`, `daro`, `aros` (3), `teodar`, `ar` (4) |
| `-chey` | 6 / 46 / 49 | `ofchey`, `chety` |
| `-or` | 9 / 44 / 41 | `tchor`, `teodar` |
| `-ckhy`, `-cthy`, `-eckhy`, `-ecthy`, `-ckhey` | 11 / 139 / 82 | žádná (lavice na kole není) |
| `-chdy`, `-shedy`, `-eeey`, `-cheol`, `-aiiin`, `-cheey` | po 27 až 77 | žádná |
| `-eor` | 8 / 18 / 23 | `teodar` |

**Sada položek** (maska volná nad celou položkou, hladově, všechny tři texty dohromady): `oteeody` 0,263 → + `chedaiin` 0,395 → + `deeodal` 0,515 → + `teodar` 0,589 → + `chety` 0,605; všech 25 položek prstenců 3 a 4 dohromady 0,626, s prstencem 1 (53 položek) 0,676. Na 0,9 nedojde žádná sada: chybí konce s `ch` / `sh` před `edy` (`-chedy`, `-shedy`, `-chdy`), lavice a prázdné konce. Nuly (100 kol téhož počtu položek a délek): znaky položek rozdané mezi položky: první položka 0,125 (nejvýš 0,217), 14 položek 0,262 (nejvýš 0,404), nakreslené nad 100 ze 100; každý znak losovaný z jednotek konců: první položka 0,217 (nejvýš 0,333, nakreslené nad 83 ze 100), 14 položek 0,491 (nejvýš 0,617, nad 100 ze 100). S volnou maskou nad sedmi znaky tedy `oteeody` jako jedna položka nad náhodnou řadou z jednotek konců jistě nestojí (83 ze 100; maska nad 7 znaky má 91 tvarů); sada čtyř položek ano.

### 3. Kmen a konec nejsou nezávislé

Vzájemná informace kmen × konec (bity; slova s kmenem, jejichž konec píše maska nebo rodina `a`; nuly: konce těch slov rozdané uvnitř řádku / stránky, 200 losů, průměr a nad kolika):

| text | slov | všechny kmeny | řádek | stránka | jen `qok qot ok ot lk` | řádek | stránka |
|---|---|---|---|---|---|---|---|
| ruka 2 | 2 108 | 0,513 | 0,108 (200) | 0,089 (200) | 0,055 (1 083 slov) | 0,039 (200) | 0,040 (197) |
| ruka 3 | 2 347 | 0,514 | 0,166 (200) | 0,136 (200) | 0,082 (1 275 slov) | 0,061 (200) | 0,053 (200) |
| 507 slov | 183 | 1,222 | 0,869 (200) | 0,808 (200) | 0,561 (71 slov) | 0,559 (108) | 0,551 (110) |

Půl bitu z 3,3 až 3,8 bitu entropie konce. Nese ho dělení kmenů na tři třídy (ruka 2, podíl slov kmene s daným koncem):

| kmen | `-edy` | `-eedy` | `-ey` | `-eey` | `-y` | `-ain` | `-aiin` | `-al` | `-ar` |
|---|---|---|---|---|---|---|---|---|---|
| `qok` | 0,17 | 0,17 | 0,05 | 0,08 | 0,06 | 0,21 | 0,08 | 0,10 | 0,05 |
| `qot` | 0,18 | 0,22 | 0,03 | 0,02 | 0,14 | 0,13 | 0,07 | 0,10 | 0,08 |
| `ok` | 0,13 | 0,16 | 0,03 | 0,07 | 0,05 | 0,19 | 0,14 | 0,09 | 0,11 |
| `ot` | 0,20 | 0,14 | 0,08 | 0,05 | 0,11 | 0,12 | 0,05 | 0,10 | 0,12 |
| `ch` | 0,49 | 0,07 | 0,21 | 0,10 | 0,03 | 0,00 | 0,00 | 0,02 | 0,01 |
| `sh` | 0,48 | 0,09 | 0,22 | 0,09 | 0,03 | 0,00 | 0,00 | 0,02 | 0,02 |
| `d` | 0,01 | 0,01 | 0,00 | 0,00 | 0,19 | 0,17 | 0,20 | 0,20 | 0,20 |

Kmeny s vysokým znakem (`qok qot ok ot lk`) berou masku i rodinu `a` a mezi sebou se liší málo (0,055 bitu proti 0,039, nad nulou, ale o 0,02 bitu); `ch` a `sh` berou jen masku a rodinu `a` skoro vůbec (2 až 5 %); `d` jen rodinu `a` a z masky `-y`. „Kmen a konec jsou dvě nezávislé volby“ tedy neplatí přes celou knihu; skoro platí uvnitř kmenů s vysokým znakem.

**Co se přepíná mezi úseky stránky** (chí-kvadrát znaku přes úseky stránky, součet přes stránky; nula: konce rozdané mezi slovy stránky, 200 losů, průměr a nad kolika):

| znak masky | ruka 2 | ruka 3 | f57r + f88v + f66r |
|---|---|---|---|
| bere `o` | 19,1 proti 14,3 (173); jen 10 slov | 205,5 proti 146,8 (200) | 25,2 proti 17,0 (187) |
| bere `d` | 108,0 proti 49,6 (200) | 209,5 proti 145,8 (200) | 15,0 proti 17,3 (67) |
| bere obě `e` | 55,1 proti 49,2 (146) | 212,6 proti 145,5 (200) | 25,6 proti 17,2 (190) |
| bere aspoň jedno `e` | 69,2 proti 48,4 (192) | 191,0 proti 145,2 (199) | 11,9 proti 17,2 (31) |
| rodina `a` místo masky | 104,5 proti 50,3 (200) | 250,9 proti 145,4 (200) | 29,6 proti 16,3 (197) |

V rukou 2 a 3 se mezi odstavci nepřepíná jen `o`: stejně silně nebo silněji se mění, jestli konec bere `d` (`-edy` proti `-ey`) a jestli je to maska, nebo rodina `a`; v ruce 3 všech pět znaků. Na f57r, f88v a f66r je nad nulou nejvíc rodina `a` a `o`, `d` ne, ale je tam 136 slov s maskou. Na místě: `f57r.1–5` 15 slov s maskou, 12 s `o`, 11 s `d`, 5 s `ee`; `f57r.6–11` 10 slov, 2 / 8 / 5; `f88v.15–20` 22 slov, 17 / 16 / 3; blok `qor` (`f66r.54–56`) 7 slov, 5 / 6 / 3; blok `rary` 4 slova, 0 / 4 / 2 (celá tabulka na konci `mask_run.txt`).

### 4. Cesta natočení, když se disk u nenapsatelného slova nehýbe zadarmo

`paths_unwritten_run.txt`; úroveň tolerance, konec, krok; po řádcích; krok ≤ 1 místo; podíl všech slov na nejlepší cestě:

| co disk dělá u slova bez natočení | text | nakreslené | `order` | `page` | `matched` | podíl dosažitelných: nakreslené / `matched` |
|---|---|---|---|---|---|---|
| hýbe se jako jindy (výš) | ruka 2 | 0,385 | 0,387 (4) | 0,384 (15) | 0,323 (20) | 0,834 / 0,895 (0) |
| | ruka 3 | 0,296 | 0,297 (6) | 0,297 (8) | 0,264 (20) | 0,843 / 0,900 (0) |
| stojí (krok jen u slova s natočením) | ruka 2 | 0,375 | 0,375 (11) | 0,371 (19) | 0,315 (20) | 0,812 / 0,874 (0) |
| | ruka 3 | 0,286 | 0,285 (14) | 0,284 (16) | 0,257 (20) | 0,813 / 0,875 (0) |
| cesta se přetrhne a jde dál odkudkoli | ruka 2 | 0,414 | 0,418 (0) | 0,417 (1) | 0,341 (20) | 0,896 / 0,946 (0) |
| | ruka 3 | 0,322 | 0,325 (1) | 0,324 (0) | 0,280 (20) | 0,916 / 0,954 (0) |

Obraz se nemění. Když disk u nenapsatelného slova stojí, je nakreslené pořadí na úrovni zamíchaného (ruka 2 nad 11 z 20 `order`, nad 19 z 20 `page`, rozdíl 0,4 % slov; ruka 3 nad 14 a 16); když se cesta přetrhne, je skutečné pořadí slov **pod** zamíchaným (nad 0 a 1 z 20). Jako podíl dosažitelných slov je nakreslené kolo ve všech třech podobách pod všemi rozdanými.

### Kde se láme dodatek a co z něj plyne (hypotéza stavitelky, neměřeno)

- Maska nad jednou položkou nese čtvrtinu slov; s rodinou `a` necelou polovinu. Druhá půlka má konce, které na kole nejsou vůbec (`ch` / `sh` uvnitř konce: `-chedy` 227, `-shedy` 77, `-chdy` 77; lavice; holý kmen).
- Kmen konec váže: `ch` / `sh` → maska, `d` → rodina `a`, vysoké znaky → obojí.

> ?? `-chedy`, `-shedy`, `-chey`, `-chdy` jsou tytéž tvary masky (`edy`, `ey`, `dy`) s `ch` / `sh` před nimi, a `ch` / `sh` jako kmen bere tutéž masku a rodinu `a` ne. `ch` / `sh` tedy nevypadá jako kmen vedle `qok`, `ok`, `ot`, ale jako první znak konce: slovo by bylo [kmen s vysokým znakem nebo nic] + [`ch` / `sh` nebo nic] + [maska `e e o d y`], a rodina `a` by stála na místě dvojice [`ch` / `sh`] + [maska], ne vedle ní. Zkusit na místě: po vyjmutí `ch` / `sh` z konce (`qokchedy` → `qok` + `ch` + `edy`) má maska u slov s `ch` / `sh` uprostřed stejné rozdělení tvarů jako u slov na `ch-` / `sh-`, a jiné než u holých `qok-`, `ok-`; a rodina `a` po `ch` / `sh` uprostřed chybí stejně jako po `ch-` (2 až 5 %). `ch` a `sh` na kole jako znaky jsou (`ofchey`, `chety`, `sheky`, `tchor`, `chedaiin`), před `e d y` ne.

**Soubory dodatku:** `mask_run.txt` (1 podíly a nuly po textech a kmenech; 2 konce mimo masku; 2b sada položek; 3 vzájemná informace a tabulky kmen × konec; 3b úseky), `paths_unwritten_run.txt` (cesta ve třech podobách, kroky 0 až 4, všechny tři texty).

