# 2026-11-05 short_programs_w4rot

```toml
jmeno = "short_programs_w4rot"
datum = 2026-11-05
co = "Vlna 4 lamače krátkých programů na f58r: dvě natočení proti statickému prstenci 1 (`1|2|34`, `1|23|4`, `12|3|4` a varianty `q`), druhy dva úhly po odstavci, jeden úhel ze součtu, pevné řezy, `any`, natočení řízené viditelnou a skrytou značkou (531 úloh, 22 499 programů); floor s latinkou a tolerantním druhým stupněm; srovnání každého programu s jeho dvojčetem s jedním natočením z vlny 1."
otazka = "Je mezi krátkými programy se dvěma natočeními takový, jehož čtení f58r je čitelný text? Přidávají dvě natočení něco nad to, co dá prostě víc tabulek?"
mira = "Floor (short_programs_tworot_floor.py): pořadí podle V (bity nejlepší cesty stránky), gain_order a gain_words se z přes medián / MAD rodiny (rodina vlny 1 · druh úlohy · prostor); kandidát = oba zisky > 0, zisk na písmeno nad kusy i atomy, >= 200 písmen, z >= 3 v obou, ne `any`. Dvojčata (tworot_twins.py): týž program bez `^…` a `%…` ve vlně 1, rozdíl V, words_read, gain_words, gain_order a V všech tří nul."
nula = "scoring.py: tytéž kusy mimo pořadí (dealt), atomy odstavce rozdané mezi slova (atoms), slova vcelku (words); stejný program, stejný kód, stejná volnost."
kontrola = "Praktický test vlny I276 (dva úhly 5 z 6 plantů na 1. místě, bez chyb písaře), floor s --gate a --tolerant (I272)."
skript = "scripts/bruteforcers/short_programs/short_programs_tworot.py"
commit = "e52272ed"
verdikt = "slabé"
vysledek = "Na f58r nic čitelného: ze 22 499 programů floor narovnal 9 123, 149 pod 50 písmen, 13 227 shodil filtr; 15 kandidátů podle čísel (8 skryté natočení, 4 jeden úhel, 3 viditelné; např. `q1+opposite+find4+thread1+sign^1.2.34%place.driven` `uds acesorts odes acoda mit`), nejlepších 10 podle V jsou `any` (`nem cesqs peqcs ememescs`, `bin tiins tintu isintitu tintin`), nic z toho není latina. Dvě natočení nepřidávají nic nad volnost: přes 5 032 dvojčat zvednou V o medián +841 bitů a nuly o +838 / +667 / +859, zisky se nehnou (gain_words −5,6, roste u 47 %), atomy rozdané mezi slova čtou stejně jako text (jako H2 na f66r); kandidáti jsou horní ocas toho rozptylu. Nejlepší V bez `any` (−8 027,0) je pod vlnou 1 (−7 996,9)."
fakta = ["I280"]
soubory = ["floor_w4_summary.txt", "twins_run.txt"]
data_v_gitu = false
vyplneno = "ručně (agentka zapis_w4, zápis vlny 4, 5. 11. 2026)"
```

**Co běželo.** Celá vlna 4 podle `../README.md` (příprava, praktický test, cena, úlohy): 531 úloh `short_programs_w4rot{para,sum,any,cut,vis,hid}_*`, kód úloh `e52272ed`; sedm úloh `cut` spadlo na prázdné knize (program, který pod svými natočeními nic nenapíše) a po opravě `5f2733ce` běželo znovu. Běh 5. 11. 7:06 až 22:50, všech 531 checkpointů má registraci `04b1e2e0…` a otisk čtecí vrstvy `4d68a45d` (čtení před `171'`) a je dokončených. Floor z `data/` kódem `2f8f9c4e`: `short_programs_tworot_floor.py 'checkpoints/short_programs_w4rot*.json' --dropped-names --gate --families --tolerant`. Srovnání dvojčat `tworot_twins.py` čte jen JSON checkpointů.

**Po druhu** (z checkpointů; čas = součet časů v záznamech, odhad přípravy v závorce):

| druh | úloh | programů | narovnáno | pod 50 písmen | shozeno (degenerované / čte málo) | kandidátů | jádro-hodin | nejlepší podle V |
|---|---|---|---|---|---|---|---|---|
| `para` (dva úhly po odstavci) | 14 | 1 001 | 389 | 1 | 611 (70 / 541) | 0 | 22,3 (14,2) | `q1+opposite+find4+thread1+sign^1.2.34` −8 361,4 `pen ecenorta dera ecora mor` |
| `sum` (jeden úhel ze součtu) | 12 | 489 | 212 | 2 | 275 (14 / 261) | 4 | 8,2 (11,0) | `q1+find4+opposite+thread1+sign^12.3.4` −8 979,1 `lon cusa res rcores un` |
| `cut` (pevné řezy) | 198 | 8 434 | 5 480 | 75 | 2 879 (721 / 2 158) | 0 | 194,7 (160,9) | `q1+find4+opposite+thread1+unit^1.2.34` −8 387,4 `pera enia mi mpemi ertus` |
| `vis` (řízené viditelnou značkou) | 103 | 7 007 | 1 545 | 15 | 5 447 (170 / 5 277) | 3 | 122,6 (103,2) | `q3+find4+thread1+sign^1.23.4%gallows.driven` −8 027,0 `eas urasenti uaci tia n` |
| `hid` (řízené skrytě) | 116 | 5 005 | 1 186 | 32 | 3 787 (449 / 3 338) | 8 | 106,5 (115,1) | `q3+find4+thread1+sign^1.2.34%place.driven` −8 081,7 `sad amarentu iore urire ser` |
| `any` | 88 | 563 | 311 | 24 | 228 (6 / 222) | 0 (`any` kandidáta nedává) | 37,2 (86,9) | `any+find3+opposite+thread1+sign^1.2.34` −6 938,3 `nem cesqs peqcs ememescs` |
| celkem | 531 | 22 499 | 9 123 | 149 | 13 227 (1 430 / 11 797) | 15 | 491,5 (~491) | |

Nejlepší V bez `any` (−8 027,0) je pod vlnou 1 (−7 996,9, `place.driven+below+opposite+bench2+sign`, I268); nejlepší `any` (−6 938,3) pod nejlepším `any` vlny 1 (−5 629,0, `any+opposite2+above+bench2+unit`). Předpověď registrace („dvě natočení čtou víc slov, protože mají víc tabulek, takže V je vyšší už jen proto; žádný kandidát“) vyšla v první půlce, v druhé ne: kandidátů je 15, latinsky žádný.

**Kandidáti podle čísel a jejich dvojčata** (`twins_run.txt`; floor formálně „nerozhodnuto, kandidát musí přečíst druhou stránku“; dvojče = týž program s jedním natočením, 273 nastavení, vlna 1; tabulek = různé tabulky programu vlny 4; slova = words_read textu, v závorce atomy rozdané mezi slova; latinka = první přečtená slova odstavce 1):

| program | druh | tabulek | V dvě / jedno | slova dvě / jedno | gain_words dvě / jedno | latinka |
|---|---|---|---|---|---|---|
| `q1+opposite+find4+thread1+sign^1.2.34%place.driven` | hid | 7 719 | −8 104,5 / −10 736,5 | 0,601 (0,563) / 0,405 (0,472) | 276,6 / −52,2 | `uds acesorts odes acoda mit` |
| `q1+opposite+find4+thread1+sign^1.23.4%place.driven` | hid | 3 886 | −8 145,8 / −10 736,5 | 0,595 (0,566) / 0,405 (0,472) | 149,3 / −52,2 | `ren uean ecute dit buedit` |
| `q2+find4+opposite+thread1+sign^1.2.34%place.driven` | hid | 7 777 | −8 164,1 / −10 179,7 | 0,571 (0,550) / 0,485 (0,531) | 357,5 / −54,3 | `tan ruedston mita ruanu lin` |
| `q1+find4+thread1+bench2+sign^1.2.34q%place.driven` | hid | 139 | −8 772,5 / −11 788,0 | 0,453 (0,456) / 0,292 (0,375) | 161,3 / −14,1 | `cui rues mde orural at` |
| `q3+find4+opposite+thread1+sign^1.2.34q%prev.letter` | hid | 122 | −9 048,7 / −11 774,9 | 0,402 (0,437) / 0,284 (0,319) | 194,9 / 91,7 | `cat cume s at uice` |
| `q3+find4+thread1+sign^12.3.4` | sum | 571 | −9 112,1 / −10 954,0 | 0,528 (0,536) / 0,381 (0,413) | 231,4 / 15,8 | `ecenorta pera ecora mor` |
| `q2+find4+thread1+sign^1.2.34q%place.driven` | hid | 130 | −9 211,0 / −10 613,5 | 0,373 (0,391) / 0,445 (0,458) | 198,3 / −178,8 | `ndi e pe ase eri` |
| `q2+opposite+find4+thread1+sign^12.3.4` | sum | 668 | −9 269,8 / −11 571,7 | 0,485 (0,542) / 0,327 (0,429) | 156,2 / 226,1 | `res dema con cdecum es` |
| `q1+find4+thread1+sign^12.3.4` | sum | 586 | −9 284,2 / −11 700,8 | 0,504 (0,544) / 0,306 (0,362) | 188,1 / 63,0 | `cen terxa texter pos` |
| `q1+find4+opposite+thread1+sign^1.23.4q%next.letter` | hid | 38 | −9 340,0 / −10 648,8 | 0,354 (0,357) / 0,405 (0,483) | 169,7 / 107,6 | `ban esteu c lliuit ia` |
| `q4+find3+opposite+thread1+sign^1.2.34q%opp.letter` | hid | 53 | −9 708,3 / −12 732,0 | 0,298 (0,306) / 0,188 (0,335) | 168,9 / 4,9 | `ios llla tin aris trin` |
| `q1+thread4+sign^12.3.4` | sum | 507 | −9 968,0 / −10 994,2 | 0,400 (0,442) / 0,383 (0,432) | 146,5 / 62,0 | `pone rmine tin tprtin` |
| `q3+find4+above+sign^12.3.4%opp.line` | vis | 579 | −10 096,5 / −12 021,7 | 0,391 (0,424) / 0,263 (0,332) | 327,9 / −160,8 | `pen terxa ecenorta texter ecora` |
| `q3+find4+thread1+bench2+sign^1.23.4q%opp.line` | vis | 50 | −10 619,9 / −10 945,1 | 0,316 (0,343) / 0,381 (0,405) | 310,3 / 16,0 | `cen pema ue s gpue` |
| `q2+find4+opposite+thread1+sign^1.2.34%prev.line` | vis | 7 777 | −10 744,1 / −10 179,7 | 0,300 (0,306) / 0,485 (0,531) | 488,5 / −54,3 | `ind agrano ri uni eno` |

Ani jeden není latina; `ecenorta … ecora mor` čte i vlna 3 řezů a vlna hodin e/i (I274, I279). Žádné z 13 různých dvojčat nebylo kandidátem vlny 1. Kandidáti mají V o +325 až +3 024 bitů nad dvojčetem (jeden −564), ale nuly téhož programu stoupnou skoro stejně (u prvního +2 632 proti +2 255 / +2 416 / +2 303 u `dealt` / `atoms` / `words`). Tolerantní druhý stupeň: kandidáti 0,30 až 0,60 → 0,55 až 0,85 slov, latinka se nezlepší.

**Nejlepších 10 podle V** jsou všechno `any` (−6 938,3 až −7 508,2; 562 až 37 888 tabulek, čtou 0,81 až 1,00 slov, atomy 0,77 až 0,94): `nem cesqs peqcs ememescs` (#1), `osu mstua mpuma tatumuma` (#2), `bin tiins tintu isintitu tintin` (#3), `pan ianbi fabib aeanenib` (#4). Dvojčata −8 771,0 až −14 117,3, slova 0,43 až 0,78. Floor vln 1 až 3 dává `any` do vlastní tabulky („nafouknutá čísla“), floor vlny 4 ne; kandidáty to nemění (pravidlo `any` vylučuje). **Nejlepších 10 bez `any`** (−8 027,0 až −8 164,1) jsou řízená natočení plných prostorů `1|2|34` a `1|23|4` (3 818 až 9 112 tabulek), dvojčata −10 179,7 až −10 954,0; V +2 016 až +2 927, nuly +1 604 až +3 218, gain_words 73,8 až 357,5 proti −54,3 až 107,6.

**Přidávají dvě natočení něco nad víc tabulek? Ne.** Všech 5 032 programů vlny 4, které mají narovnané dvojče ve vlně 1 (dvojče nemá 4 091: 2 727 pevných řezů `first`, `last`, `dropfirst`, které v checkpointech vln 1 a 3 nejsou, řezy vlny 3 jsou řízené stavem a jménem nesedí; 1 364 dvojčat vlna 1 shodila filtrem nebo přečetla pod 50 písmen), rozdíly dvě natočení minus jedno, mediány:

| druh | dvojic | V | V `dealt` | V `atoms` | V `words` | gain_order (roste / p90) | gain_words (roste / p90) | slova textu / atomů | slova − atomy, dvě / jedno |
|---|---|---|---|---|---|---|---|---|---|
| `para` | 285 | +1 501,6 | +1 555,1 | +1 348,0 | +1 547,2 | +33,9 (57 % / +407,7) | +5,0 (52 % / +232,9) | +0,080 / +0,080 | −0,051 / −0,059 |
| `sum` | 181 | +1 184,6 | +1 242,4 | +1 001,8 | +1 210,4 | −21,7 (43 % / +173,6) | −4,8 (46 % / +145,6) | +0,003 / +0,016 | −0,064 / −0,062 |
| `cut` | 1 957 | +266,1 | +260,3 | +299,8 | +269,7 | +17,2 (57 % / +186,1) | +3,2 (52 % / +127,5) | +0,032 / +0,035 | −0,024 / −0,027 |
| `vis` | 1 386 | +857,2 | +889,3 | +437,9 | +873,3 | −79,7 (36 % / +177,8) | −35,7 (39 % / +171,6) | −0,023 / −0,048 | −0,062 / −0,067 |
| `hid` | 1 010 | +2 239,9 | +2 217,5 | +2 310,5 | +2 237,0 | −21,4 (45 % / +261,0) | −0,9 (50 % / +151,2) | +0,008 / −0,022 | −0,048 / −0,067 |
| `any` | 213 | +1 594,5 | +1 177,8 | +1 246,6 | +1 693,3 | +658,8 (61 % / +3 029,6) | −87,1 (43 % / +1 344,4) | +0,059 / +0,064 | −0,040 / −0,035 |
| celkem | 5 032 | +841,4 | +838,4 | +666,6 | +859,0 | −6,0 (48 % / +244,5) | −5,6 (47 % / +163,0) | +0,011 / +0,011 | −0,046 / −0,051 |

Druhé natočení zvedne V textu a všech tří nul o totéž, zisky stojí na nule a rostou zhruba u poloviny dvojic. Kandidáti (gain_words nad dvojčetem o +62 až +543 bitů, jeden o −70) leží na p90 rozptylu svého druhu a nad ním: to, co floor vybírá z ≥ 3, je horní ocas symetrického šumu, ne programy, kterým druhé natočení pomohlo. Volnost přitom není jen počet tabulek: řízená natočení s 38 až 139 tabulkami (méně než 273 nastavení jednoho natočení) zvednou V o +325 až +3 024, protože tabulku mění uvnitř odstavce.

**Totéž co H2 na f66r** (`../../2026-11-05_h2_tworot/`: dvě natočení čtou f66r z 53 %, text s jednotkami rozházenými mezi slova stejně). Tady pole `atoms` (atomy odstavce rozdané mezi jeho slova, týž program a volnost): atomy čtou o medián 0,046 slov víc než text se dvěma natočeními a o 0,051 víc s jedním; druhé natočení přidá textu i atomům po +0,011. U kandidátů čtou atomy víc než text ve 12 z 15; text vede jen u tří `place.driven` plných prostorů (o 0,02 až 0,04). Čtení f58r na stavbě slov nestojí, ani s jedním, ani se dvěma natočeními.

**Slova na `q-`** (28 na f58r): ze 195 vypsaných čte aspoň jedno 47 (22 bez `any`), z kandidátů 4 (`…^1.2.34%place.driven` 12 slov, `…bench2+sign^1.23.4q%opp.line` 11), vždy jedním nebo dvěma písmeny. Přes vlnu (pole `qo`): aspoň jedno 1 193 z 9 123, z toho 1 074 týmž písmenem, 14 a víc 44 (25 `any`), bez `any` nejvíc 18 (`q3+find4+opposite+thread1+sign^1.2.34`).

**Meze.** Jedna stránka (f58r, jeho čtení; rukopis ve výpisu ještě s `sh` jako lavicí `s|r|d|y`, T139), čtení kola před `171'` (otisk `4d68a45d`; od `7b062d55` checkpointy vln 1 až 4 čte jen kód před ním). Seznam programů vlny 1 (aliasy pod 273 nastaveními), cíle zobáčků jen položky, pár jak nakreslen ve dvou natočeních není. Kontrola I276 bez chyb písaře; praktický test nad 2 až 3 programy na rozložení, řízené natočení nad jediným programem. Dvojče je jen jménem; dvojice bez dvojčete (4 091, hlavně pevné řezy od okraje) srovnání nemají. Proto „nic“ = slabé, ne ne; „dvě natočení nic nepřidají“ platí pro tuhle stránku a tenhle seznam.

**Soubory.** `floor_w4_summary.txt` (výtah výpisu floor: registrace, shozené po rodinách a důvodu, rodiny, tabulky podle V, gain_order a gain_words, čtení #1 až #10 a 15 kandidátů s nastavením, latinkou, slovy na `q-` a tolerantním čtením, verdikt), `twins_run.txt` (dvojčata kandidátů, nejlepších 10 podle V s `any` i bez, všechny dvojice po druzích). Celý výpis `floor_w4_run.txt` (2,1 MB, 18 782 řádků: navíc shozené programy jménem, čtení #11 až #60 a nejlepší z rodin #73 až #195) je jen v synchronizované složce, ne v gitu (`.gitignore`). Skript srovnání `scripts/bruteforcers/short_programs/tworot_twins.py`.
