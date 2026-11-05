# 2026-11-04 short_programs_tworot

```toml
jmeno = "short_programs_tworot"
datum = 2026-11-04
co = "Dvě nezávislá natočení proti statickému prstenci 1 jako vlna 4 krátkých programů: rozdělení se dvěma otočnými díly (1|2|34, 1|23|4, 12|3|4, levná varianta q: prstenec 1 proti řadě jen 0 / ±čtvrtina), natočení obou párů zobáčky podle nakreslených úhlů, slučování dvojčat nastavení, programy dvou úhlů, natočení řízené značkou v textu po kvadrantech; počty nastavení, kulatá cesta, praktický test, cena, úlohy."
otazka = "Kolik nastavení na odstavec dají dvě natočení a kolik jich program opravdu rozliší? Najde lamač text psaný se dvěma natočeními čitelně na obrazovce programů s jedním i dvěma natočeními, a zhorší se tím planty s jedním natočením? Kolik stojí vlna?"
mira = "Praktický test: práh practical.py beze změny (až na duplikáty >= 0,85, přesně >= 0,70 napsaných písmen), místo prvního čitelného programu na obrazovce podle V; rezerva pravdy = V plantu pod pravým klíčem a pravými nastaveními minus nejlepší V programu na obrazovce, který plant nečte. Počty: různé tabulky programu přes všechny pozice obou natočení (dvojčata = tatáž tabulka)."
nula = "Praktický test žádná (je to kontrola); vlna: scoring.py (dealt, words, atoms), týž program, týž kód."
kontrola = "Kulatá cesta: plant psaný plnou knihou pod pozicemi obou natočení, VM2 čte sloučenou knihu pod dvojčetem a přečte každé slovo (3 rozložení, řízené natočení slovem, řádkem, šibenicí, písmenem); paprsek steps.Composer proti geometry_vm.thread přes obě natočení ≥ 98 % buněk; dnešních 273 nastavení má posuny bit po bitu stejné; čtení po dávkách nastavení = čtení naráz (tests/bruteforcers/test_short_programs_tworot.py, 28 testů)."
skript = "scripts/bruteforcers/short_programs/tworot_practical.py"
commit = "f07449eb"
verdikt = "platí (kontrola prošla zčásti); vlna doběhla 5. 11., na f58r nic čitelného, dvě natočení nic nepřidají nad volnost (slabé, I280, 2026-11-05_short_programs_w4rot/)"
vysledek = "Dva úhly po odstavci: text čitelně na 1. místě obrazovky 1 587 programů (907 s jedním natočením, 680 se dvěma úhly) v 5 ze 6 plantů, šestý nečte ani s daným programem; varianta q 1 ze 2 (druhý los ztratil 32 % textu). Planty s jedním natočením: místo prvního čitelného beze změny ve 3 ze 3, rezerva u jednoho spadla z 1 303 na 198 bitů. Natočení řízené značkou čitelně 2 ze 3 na vlastní obrazovce, na obrazovce programů po odstavci 0 ze 3. Vlna: 531 úloh, ~491 jádro-hodin, z toho po odstavci 14 úloh ~14 h."
fakta = ["I276"]
soubory = ["list_run.txt", "practical_run.txt", "practical_driven_run.txt", "practical_quarter_run.txt", "practical_rows.jsonl", "cost_run.txt", "cost_quarter_run.txt", "job_para_1-2-34_0000_run.txt", "job_vis_1-23-4_0000_run.txt", "floor_probe_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, dvě natočení, 4. 11. 2026)"
```

**Co se dělalo.** RemoteFox 4. 11.: „na tom pařezu je kolo 1. a pak se na to připíchnou dvě kola. odtud bereme že kruhy rotují vůči sobě tři. jakože jeden je staticky na špalku, dva pod ním rotují. zatím jsme zkoušeli jen rotaci dvou.“ (spodek f66r: dva kruhy a válec). Lamač do teď znal `1234`, `12|34` a `123|4`, tedy nejvýš jeden otočný díl a jedno natočení na odstavec (273 nastavení). Tady dva otočné díly, každý se svým natočením, obě volená na začátku odstavce.

**Rozdělení.** Souvislá rozložení z `box.wheel.LAYOUTS` se třemi disky, prstenec 1 vždy na vnějším (statickém): `1|2|34`, `1|23|4`, `12|3|4`. `1|2|3|4` má otočné díly tři; s jedním párem jak nakresleno je to jedno z těch tří. Nasazené a nezávislé uspořádání (disk nese disky uvnitř) mění pohyb ruky, ne množinu vzájemných natočení, protože natočení dává zobáček mezi sousedními disky. `1|234` má jeden otočný díl a mezi dnešními 273 nastaveními chybí (357 natočení zobáčky 2, 3, 4 na položky prstence 1; spočítané, nepostavené).

**Natočení.** Jako dnes: zobáček (`geometry_vm.ANCHORS`) vnitřního disku páru míří na vnější disk, nakreslené úhly (`geometry_vm.aim`). Cíl: místa řady, kde vnější disk řadu nese, jinak položky sousedního prstence vnějšího disku (prstenec 1 pod disky 2 a 23, prstenec 3 pod diskem 4). Jen položky, ne běhy. Oba páry otočené (pár jak nakreslen = rozložení s jedním natočením). Varianta `q` (controller 4. 11. podle čtení f66r jinou agentkou: `saiin` v prstenci 1 nad 172, `saly` nad `l d`, hypotéza): u `1|2|34` a `1|23|4` má prstenec 1 proti řadě jen tři hodnoty, jak nakresleno a posun řady o 17 míst na obě strany (od `o` místa 1 k `o` míst 18 a 52, −97,85° a +88,58°; čtvrtiny nejsou stejně dlouhé).

| prostor | pár 1 | pár 2 | pozic na odstavec | různých vektorů posunů (0,1°) |
|---|---|---|---|---|
| `1|2|34` | 204 (4 zobáčky řady → prstenec 1) | 204 (zobáčky prstenců 3, 4 → řada) | 41 616 | 40 198 |
| `1|23|4` | 306 (zobáčky řady a prstence 3 → prstenec 1) | 68 (zobáček prstence 4 → řada) | 20 808 | 20 196 |
| `12|3|4` | 136 (zobáčky prstence 3 → řada) | 31 (zobáček prstence 4 → prstenec 3) | 4 216 | 4 216 |
| `1|2|34q` | 3 (0, ±čtvrtina) | 204 | 612 | 606 |
| `1|23|4q` | 3 | 68 | 204 | 204 |

**Úhly a dvojčata.** Natočení páru se zaokrouhlí na buňku jednou a natočení disku je součet párů vně (`steps.shifts_of`; dřív se zaokrouhlovalo každé natočení proti prstenci 1 zvlášť, což u dvou otočných dílů posouvalo prstenec o buňku podle cizího páru; u jednoho otočného dílu je výsledek bit po bitu stejný). Paprsek pak drží úhel přes prstence: řetěz `below`, `above`, `thread` vidí jen natočení prstence, na kterém skončí (jeden pár, nebo u `12|3|4` součet obou). Dva úhly vidí jen program, který na mezilehlém prstenci něco hledá (`find`) a jde na prstenec jiného disku. Vlna proto bere jen programy, jejichž tabulky jsou funkcí obou úhlů (`two_turns.angles_of`); jeden úhel ze součtu dvou natočení je zvlášť (rodina `sum`: program jednoho natočení s hustou sadou úhlů). Dvojčata nastavení (táž tabulka) jsou pro čtení jedno nastavení (`two_turns.Distinct`); nastavení ukázané ve výpisu je první z dvojčat.

**Kolik nastavení program opravdu rozliší** (`list_run.txt`; programy seznamu vlny 1, pevný kvadrant; „tabulek“ = různé tabulky po sloučení dvojčat):

| prostor | dva úhly | jeden úhel (součet) | jen pár 1 / jen pár 2 / nic | tabulek, medián / 90 % / max | `any` medián / max | řízené natočení (základy × 4 kvadranty), medián / max |
|---|---|---|---|---|---|---|
| `1|2|34` | 419 (274 + 145 `any`) | 0 | 195 / 791 / 75 | 610 / 7 002 / 15 469 | 25 410 / 37 888 | 2 238 / 9 145 |
| `1|23|4` | 300 (198 + 102) | 0 | 319 / 561 / 300 | 402 / 5 250 / 8 362 | 10 445 / 19 275 | 1 074 / 4 474 |
| `12|3|4` | 310 (208 + 102) | 576 | 389 / 0 / 205 | 288 / 745 / 1 273 | 2 269 / 3 399 | 530 / 944 |
| `1|2|34q` | 337 (208 + 129) | 82 | 195 / 791 / 75 | 82 / 281 / 313 | 440 / 584 | 100 / 152 |
| `1|23|4q` | 198 (113 + 85) | 89 | 264 / 561 / 368 | 81 / 180 / 185 | 176 / 204 | 46 / 51 |

Pevné řezy (34 pravidel) s hlavou (vstup + kroky) dvou úhlů: 2 257 / 1 643 / 1 651 / 1 821 / 1 062.

**Čtení.** Nastavení je volný stav Viterbiho volený jednou na odstavec, takže nejlepší cesta přes všechna nastavení je po odstavcích nejlepší z nejlepších cest jednotlivých tabulek. Lamač proto čte každou různou tabulku zvlášť (`straighten.Tables`, jako dnes) a cena plochého čtení roste lineárně s počtem různých tabulek (ms na tabulku a odstavec); rovnák pracuje jen s 16 kandidáty na odstavec (`CANDIDATES`), jeho cena nastavení nezvyšuje. Čtení celé knihy naráz má ve VM strop 4 096 stavů; nad 2 048 nastavení ho `reading.read` čte po dávkách a bere nejlepší dávku na odstavec (totéž jako naráz, test). Kaskáda praktického testu drží jen ploché čtení kandidátů (jinak se 60 programů s tisíci tabulkami nevešlo do 6 GB). Plný záznam programu dvou úhlů 60 až 510 s (dnes 110 až 200 s), `any` u `1|2|34` až ~1 950 s; paměť úlohy ~0,3 GB, proces s kontextem všech pěti prostorů 1,2 až 1,9 GB.

**Řízené natočení** (doplnění 4. 11., `kolo.md` „Co musí pomůcka umět“: přechod stavu musí být v textu vidět). Disk, který míří na řadu, posune zobáček na totéž místo dalšího kvadrantu; kvadrant natočení je registr čtení VM2 jako cesta po kvadrantech, jen se netočí vstup, ale disk (kniha `[základ, 17, 4 × volby]`, `two_turns.driven_book`). Druhé natočení zůstává na odstavec. Viditelné (`vis`): nové slovo, nový řádek (+1, −1, +2) a šibenice v napsaném kusu; skryté, méně pravděpodobné (`hid`): počet písmen, místo řady, délka kusu.

**Praktický test** (`practical_run.txt`, `practical_driven_run.txt`, `practical_quarter_run.txt`, `practical_rows.jsonl`; lamač nezná program, klíč ani nastavení; kaskáda: pokrytí slov všech programů, ploché čtení 60, rychlý rovnák 16, plný 2, obrazovka podle V; bez chyb písaře):

| plant | los | program dán | obrazovka dvou úhlů | společná obrazovka | rezerva (bitů) |
|---|---|---|---|---|---|
| `q1+find1+thread4^1.2.34` | příznivý | 0,973 / 0,973 | 1. | 1. | 975 |
| | platný | 0,932 / 0,859 | 1. | 1. | 1 624 |
| `q1+find1+thread4^1.23.4` | příznivý | 0,972 / 0,956 | 1. (dvojče z `1|2|34`) | 1. | 1 812 |
| | platný | 0,586 / 0,465 | nečte | nečte | −55 |
| `q1+find3+thread4^12.3.4` | příznivý | 0,942 / 0,940 | 1. | 1. | 988 |
| | platný | 0,937 / 0,786 | 1. | 1. | 49 |
| `q1+find1+thread4^1.2.34q` | platný | 0,930 / 0,768 | 1. (vlastní) | 1. (dvojče z `1|2|34`) | 4 110 / −29 |
| | příznivý (ztráta 0,32) | 0,759 / 0,671 | nečte | nečte | −141 |

Společná obrazovka = 907 programů s jedním natočením + 680 dvou úhlů (+ 321 `q` u plantů `q`). Planty s jedním natočením na obrazovce jen s jedním natočením a na společné:

| plant | los | jen jedno natočení | společná | rezerva jen jedno / společná |
|---|---|---|---|---|
| `q1+next2+thread4+item` | příznivý | 1. (pravý 1.) | 1. (pravý 1.) | 1 119 / 1 119 |
| | platný | nečte (ani s daným programem) | nečte | −65 / −65 |
| `q1+opposite+find4+thread1+item` | příznivý | 1. (pravý 3.) | 1. (pravý 5.) | 1 303 / 198 |

Řízené natočení (`q1+find4+above+opposite+item^12.3.4`, prstenec 4 hustý): slovem platný los 1. na obrazovce řízených programů (1,000 / 0,955, rezerva 1 281), šibenicí příznivý 1. (0,902 / 0,828, rezerva 67), slovem příznivý nečte ani s daným programem (0,715 / 0,621). Na společné obrazovce programů po odstavci ani jeden (0,80 slov, nejlíp 0,53). `q1+find1+thread4^1.2.34` a `q1+find3+thread4^12.3.4` řízené los nemají (přes čtyři kvadranty natočení padá do mezer přes 20 % textu); na vzorku 25 programů na prostor má nastavení se ztrátou ≤ 0,2 (nejlepší záměna) 12 / 17 / 14, po odstavci 25 / 25 / 25.

**Cena** (`cost_run.txt`, `cost_quarter_run.txt`; jedno jádro x86; levný stupeň na 6 programech každé rodiny a prostoru, plné čtení na 1 až 2; `scripts/short_programs_w4rot_seconds.json`). Jádro-hodin:

| druh | `1|2|34` | `1|23|4` | `12|3|4` | `1|2|34q` | `1|23|4q` | celkem | úloh |
|---|---|---|---|---|---|---|---|
| `para` (dva úhly po odstavci) | 8,6 | 1,2 | 1,0 | 2,1 | 1,3 | 14,2 | 14 |
| `vis` (řízené viditelnou značkou) | 48,1 | 29,3 | 2,2* | 7,0 | 16,6 | 103,2 | 103 |
| `cut` (pevné řezy, dva úhly) | 68,9 | 33,5 | 20,3 | 8,4 | 29,8 | 160,9 | 198 |
| `any` | 70,5 | 10,7 | 2,6 | 2,1 | 1,0 | 86,9 | 88 |
| `hid` (řízené skrytě) | 66,7 | 29,3 | 13,2 | 0,3* | 5,6 | 115,1 | 116 |
| `sum` (jeden úhel, součet) | – | – | 10,2 | 0,5 | 0,3 | 11,0 | 12 |

\* filtrem v levném vzorku neprošel žádný (0 ze 6), odhad je spodní mez. Celkem ~491 jádro-hodin, 531 úloh (`data/short_programs_w4rot{para,sum,any,cut,vis,hid}_jobs.txt`). Varianta `q` stojí u `1|2|34` po odstavci 2,1 místo 8,6 h a řízená 7,0 místo 48,1 h (tabulek ~7× méně), u `1|23|4` po odstavci skoro totéž (1,3 / 1,2: programů je méně, ale v levném vzorku jich prošlo filtrem víc), řízená 16,6 místo 29,3 h.

**Úlohy.** Vstupní bod `short_programs_tworot.py` s vlastní registrací (vlny 1 až 3 beze změny), prefix fronty `short_programs_tworot:` (potřebuje deploy), jméno `short_programs_w4rot<druh>_<prostor>[_<pravidlo>]_NNNN`, úloha bere prokládaně každý N-tý program rodiny (`--part k --parts N`), cíl hodina jádra. Změřené dvě úlohy, jedno vlákno, x86, souběžně s dalšími dvěma procesy: `para:1-2-34` díl 0/9, 31 programů, 3 991 s (1,11 h; odhad 1,0 h), 17 shozeno levným stupněm; `vis:1-23-4` díl 0/29, 48 programů, 4 109 s (1,14 h; odhad 1,0 h), 41 shozeno; paměť za běhu ~0,3 GB.

**Floor.** `short_programs_tworot_floor.py 'checkpoints/short_programs_w4rot*.json' --dropped-names --gate --families` (jako floor vlny 3: rodina = rodina programu bez natočení · druh úlohy · prostor, z přes ni; nastavení odstavce jako dvě natočení, první z dvojčat). Ověřený na záznamech sondy (`floor_probe_run.txt`: 1 narovnaný, 9 shozených, hodnota čtení sedí se záznamem úlohy, nastavení `q` se jménem čtvrtiny).

**Návrh první vlny.** Napřed rozložení s prstencem 1 samotným (`1|2|34`, `1|23|4`; pod `12|34` jsou `thread1` a `find1` na nastavení slepé a vodítko z f66r mluví pro ně) a viditelný stav: `para` všech pěti prostorů (14 úloh, ~14 jádro-hodin) a `vis` prostorů `q` (24 úloh, ~24 h), dohromady ~38 jádro-hodin. Pak `cut` prostorů `q` (56 úloh, ~38 h) a `vis` plných `1|2|34`, `1|23|4` (77 úloh, ~77 h). `12|3|4`, `sum`, `any` a `hid` nakonec.

**Proti staré geometrické vlně** (`geo_readback2.py`, I238, I244, I246): tam stroj otáčel vždy jen jedním diskem (stav = zobáček na řadě posouvaný klíčem; „a second state for a third disc“ v „Not built“), na f66r, ve staré VM, se starým čtením a abecedou kola pokládanou na řadu. Nové tady: dvě nezávislá natočení z nakreslených zobáčků na odstavec, krátké programy nad VM2 bez abecedy, f58r jeho čtením, čtení kola od 2. 11., kvadranty, pevné řezy, opravený rovnák. „Ne“ staré vlny (86 z 306 tříd) platí pro jiný stroj a jinou stránku; z tohoto prostoru nic rozumně nevylučuje. Obálka rozdělení disků nezužuje (I273).

**Meze.** Seznam programů je seznam vlny 1 (aliasy sloučené pod 273 nastaveními, kde je prstenec 1 s řadou na jednom disku; dva programy, které se liší jen tam, kde se prstenec 1 proti řadě pohne, mohly splynout). Cíle zobáčků jen položky, ne běhy; pár jak nakreslen ve dvou natočeních není. Planty bez chyb písaře; praktický test nad 2 až 3 programy na rozložení, řízené natočení nad jediným programem `12|3|4`; obrazovka řízených jen viditelných programů. Kaskáda testu čte plně 2 programy, vlna každý, který projde filtrem. Cena ze vzorku 6 + 1 až 2 programů na rodinu. Řízený pohyb jen zobáčkem po kvadrantech řady (ne po místech), jen pevný kvadrant a celé položky / znak / běh.

**Soubory.** `list_run.txt`, `practical_run.txt`, `practical_driven_run.txt`, `practical_quarter_run.txt`, `practical_rows.jsonl`, `cost_run.txt`, `cost_quarter_run.txt`, `job_para_1-2-34_0000_run.txt`, `job_vis_1-23-4_0000_run.txt`, `floor_probe_run.txt`; skripty `scripts/bruteforcers/short_programs/two_turns.py`, `short_programs_tworot.py`, `tworot_practical.py`.
