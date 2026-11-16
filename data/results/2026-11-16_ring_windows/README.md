# 2026-11-16 ring windows

```toml
jmeno = "ring_windows"
datum = 2026-11-16
co = "Slovo jako jedno nebo dvě okna po prstenci: okno je souvislý běh znaků mezi dvěma čarami, který nehledí na konec položky (RemoteFoxův kus mezi nitěmi). Počítají se typy slov, které prstenec napíše jen tehdy, když okno přejde hranici mezi dvěma sousedními položkami."
otazka = "Je v textu vidět pořadí, ve kterém jsou položky na prstenci nakreslené?"
mira = "Počet typů slov psaných jen přes hranici sousedních položek (jedním až dvěma okny uvnitř položek nejdou), po prstencích 1, 3, 4."
nula = "Týž prstenec s položkami v novém pořadí (200 pořadí): běhy uvnitř položek zůstanou, běhy přes hranice se změní."
kontrola = "Zasazená: slova z oken přes hranice tajného pořadí přidaná k textu (`plant_run.txt`); míra je slabá, 133 přidaných typů dá z 1,6. Kalibrace: 40 úseků běžného textu stočených do kruhu a měřených stejně (`text_run.txt`). Testy `tests/box/wheel/test_windows.py`. Hranice jako dvojice znaků (`seams`) proti očekávání ze samotných četností jednotlivých znaků, týmž kódem i pro nová pořadí."
skript = "scripts/analysis/kolo/ring_windows.py count | looks | borders | text | plant | spaces | seams"
commit = "viz git log"
verdikt = "slabé ano pro prstenec 1: jeho pořadí položek je v textu vidět nad vlastní přeházení i mimo čtyři stránky; proti běžnému textu stočenému do kruhu je nejvýš ze 41, ne o řád. Prstence 3 a 4 ne."
vysledek = "Prstenec 1, všechen text: 362 typů proti 233,1 (136 až 331), z 3,0, žádné z 200 pořadí. Čtyři stránky 45 proti 24,2 (0 z 200), jazyk A 187 proti 112,5 (1 z 200), jazyk B 232 proti 148,2 (1 z 200). Prstenec 3 z 1,0, prstenec 4 z −0,3."
fakta = ["I327", "I328"]
soubory = ["count_run.txt", "looks_run.txt", "borders_ring1_run.txt", "plant_run.txt", "text_run.txt", "spaces_run.txt", "seams_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 16. 11. 2026)"
```

## Proč

Všechny dosavadní pohledy řezaly kus slova z jedné položky kola. Kolo s položkami rozdanými znovu pak psalo stejně jako nakreslené, takže geometrie nebyla vidět. RemoteFox mluví od začátku o kusu mezi dvěma nitěmi. Dvě čáry přes prstenec nehledí na to, kde položka končí: okno může vzít konec jedné položky a začátek sousední. Co takové okno přečte, závisí na pořadí položek, a to je první míra, která nakreslené kolo od přeházeného rozliší.

## Co vyšlo

Text: čtyři stránky v jeho čtení (f66r, f58r, f49v, f85r1) a zbytek rukopisu v přepisu ZL po jazycích A a B (bez těch čtyř stránek). Lavice s vysokým znakem je čtená jako holý vysoký znak.

| text | prstenec 1: typy jen přes hranici | nová pořadí položek | z | pořadí s aspoň tolika |
|---|---|---|---|---|
| čtyři stránky (1 135 slov, 722 typů) | 45 | 24,2 (6 až 42) | 2,9 | 0 z 200 |
| jazyk A (10 655 slov, 2 802 typů) | 187 | 112,5 (57 až 198) | 2,4 | 1 z 200 |
| jazyk B (22 424 slov, 4 475 typů) | 232 | 148,2 (85 až 234) | 2,9 | 1 z 200 |
| vše dohromady (6 533 typů) | 362 | 233,1 (136 až 331) | 3,0 | 0 z 200 |

Prstenec 3 na všem textu: 279 proti 231,7, z 1,0, 33 z 200. Prstenec 4: 132 proti 141,7, z −0,3.

Která sousedství to nesou (`borders_ring1_run.txt`, všechen text; počet typů, v závorce slov):

| sousedé na prstenci 1 | typů (slov) | slova |
|---|---|---|
| `o` · `rkedam` | 66 (1 030) | `chor`, `shor`, `cheor`, `tor`, `dor`, `sheor`, `lor`, `kor` |
| `sh` · `ofol` | 41 (186) | `sholdy`, `ksho`, `shoin`, `oksho`, `tsho`, `shom` |
| `shkeal` · `dydas` | 41 (71) | `qokaldy`, `sholdy`, `ldaiin`, `otaldy`, `olaldy` |
| `okal` · `okal` | 33 (98) | `lor`, `alor`, `loin`, `loly`, `alom` |
| `dal` · `karody` | 31 (165) | `lkaiin`, `lkain`, `lky`, `lkl`, `alkain`, `lkam` |
| `d` · `o` · `l` | 23 (37) | `chedol`, `shodol`, `doly`, `doldy`, `pchdol` |
| `l` · `shkeal` | 17 (43) | `lshey`, `lsheey`, `lshy`, `lshed`, `lshor` |
| `oty` · `pchchy` | 16 (33) | `ypar`, `ypchey`, `ypchdy`, `ypchol`, `ypchy` |
| `k` · `sher` | 16 (51) | `ksho`, `kshy`, `kshey`, `kshedy`, `ksheody` |
| `o` · `k` · `sher` | 11 (34) | `okshy`, `okshey`, `oksho`, `okshedy` |
| `o` · `l` · `shkeal` | 11 (33) | `olshey`, `olsheey`, `olshy`, `olshed` |
| `d` · `o` · `l` · `shkeal` | 3 (3) | `dolshy`, `dolsheey`, `dolshed` |

Okna `lsh`, `olsh`, `dolsh` končí na témž místě (za `sh` položky `shkeal`) a začínají o jeden, dva a tři znaky dřív; stejně `ksh` a `oksh` před `sher`.

**Směr a jednoznakové položky** (`looks_run.txt`, všechen text, prstenec 1):

| jak se prstenec čte | typy jen přes hranici | nová pořadí | z | pořadí s aspoň tolika |
|---|---|---|---|---|
| jak je nakreslený | 362 | 233,1 (136 až 331) | 3,0 | 0 z 200 |
| položky v opačném směru | 190 | 227,7 (117 až 382) | −0,9 | 160 z 200 |
| i znaky v opačném směru | 197 | 217,5 (106 až 360) | −0,4 | 131 z 200 |
| bez položek o jednom znaku | 250 | 157,7 (81 až 257) | 3,4 | 1 z 200 |
| jen položky o jednom znaku | 108 | 69,0 (27 až 129) | 2,0 | 8 z 200 |

Prstenec 1 se čte jedním směrem, tím, kterým jsou psané jeho položky; pozpátku je na úrovni přeházeného pořadí. Bez jednoznakových položek to drží stejně, nestojí to tedy na `o`, `d`, `l`, `k`.

**Mezera mezi slovy** (`spaces_run.txt`; proti četnostem jednotlivých znaků tyhle počty kontrolované nejsou, viz hranice jako dvojice znaků níž; všechen text čtený jako proud znaků bez mezer; počítají se místa, kde běh tří znaků textu stojí na prstenci jen přes hranici položek):

| prstenec | běh textu | míst | nová pořadí položek | z | pořadí s aspoň tolika |
|---|---|---|---|---|---|
| 1 | uvnitř slova | 1 796 | 1 187,4 (396 až 2 600) | 1,5 | 17 z 200 |
| 1 | přes mezeru | 5 207 | 8 262,5 (4 276 až 13 952) | −1,6 | 195 z 200 |
| 4 | uvnitř slova | 471 | 914,2 (116 až 6 445) | −0,5 | 131 z 200 |
| 4 | přes mezeru | 4 755 | 2 189,9 (414 až 5 075) | 2,8 | 3 z 200 |

Na prstenci 1 se hranice sousedních položek chová jako vnitřek slova: okno přes ni píše kusy slov, a přes mezeru mezi dvěma slovy textu neběží (nakreslené pořadí je tu pod 195 z 200 přeházených). Na prstenci 4 je to prostým počtem obráceně; kontrola proti četnostem znaků níž ale ukazuje, že to není vazba švu, jen poloha koncových a počátečních znaků na prstenci. Nesou to `d`·`y`·`d`·`as` (`-dy da-`, 938 a 520 míst), `sheky`·`oteeody` (`-y ot-`, 775), `ar`·`o` (656), `aiin`·`d` (431), `otodal`·`sheky` (`-l she-`, 390), `teodar`·`otodal` (287), `y`·`l`·`k` (242). U čtyř znaků prstenec 4 drží slaběji (1 629 proti 688,0, 15 z 200), u pěti a šesti ne. Míra počítá místa v textu, ne typy, a nese ji pár častých běhů, proto je rozsah nuly široký; prstenec 3 nemá nic ani jedním směrem.

Znaky `d`·`y`·`d`·`as` jsou na prstenci 4 samostatné položky; na prstenci 1 stojí totéž jako jedna položka `dydas`.

**Hranice položek jako dvojice znaků** (`seams_run.txt`, všechen text, 1 000 nových pořadí): hranice je poslední znak položky a první znak sousední položky. Kolikrát text takovou dvojici píše jako dva sousední znaky uvnitř slova a kolikrát jako šev (poslední znak slova, první znak dalšího). Vedle toho stojí, kolik by vyšlo ze samotných četností jednotlivých znaků: u švu slov končících na x krát slov začínajících na y, děleno počtem slov; uvnitř slova totéž s levými a pravými znaky všech vnitřních dvojic. Poměr napsáno / očekáváno říká, jestli text ty dva znaky váže k sobě.

| prstenec | dvojice v textu | napsáno | ze samotných četností | poměr | poměr u nových pořadí | pořadí s aspoň takovým poměrem |
|---|---|---|---|---|---|---|
| 1 | uvnitř slova | 23 975 | 11 033 | 2,17 | 0,91 (0,28 až 2,47) | 3 z 1 000 |
| 4 | uvnitř slova | 13 518 | 5 115 | 2,64 | 1,20 (0,21 až 2,94) | 4 z 1 000 |
| 3 | uvnitř slova | 13 969 | 8 225 | 1,70 | 1,06 (0,28 až 2,56) | 86 z 1 000 |
| 1 | šev dvou slov | 9 129 | 8 718 | 1,05 | 0,99 (0,80 až 1,22) | 221 z 1 000 |
| 4 | šev dvou slov | 9 762 | 9 344 | 1,04 | 0,99 (0,70 až 1,38) | 299 z 1 000 |
| 3 | šev dvou slov | 10 548 | 11 481 | 0,92 | 1,00 (0,78 až 1,29) | 870 z 1 000 |

**Uvnitř slova je to vazba dvojic, na prstenci 1 i 4.** Dvojice z hranic prstence 1 text píše uvnitř slova 2,17krát častěji, než dají četnosti jednotlivých znaků, dvojice z hranic prstence 4 2,64krát. U prstence 4 to prostým počtem vidět nebylo (13 518 proti 10 128 u nových pořadí, 232 z 1 000), protože jeho hranice jsou z málo častých znaků. Nesou to hranice `d|y` (6 350) a `d|a` (3 625) ve skupině `d`·`y`·`d`·`as`; u prstence 1 `o|k` 5 671, `o|l` 5 067, `a|r` 2 809, `o|r` 2 440, `o|d` 1 946, `l|k` 1 019, `sh|o` 918.

Po částech textu a po podmnožinách položek (poměr; v závorce pořadí s aspoň takovým poměrem z 1 000):

| hranice uvnitř slova | vše | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|---|
| prstenec 1 | 2,17 (3) | 1,99 (2) | 2,37 (4) | 2,12 (7) |
| prstenec 1 bez položek o jednom znaku | 1,84 (42) | 1,54 (84) | 2,08 (50) | 1,71 (56) |
| prstenec 1, jen položky o jednom znaku | 1,99 (52) | 1,80 (60) | 2,05 (66) | 2,04 (57) |
| prstenec 4 | 2,64 (4) | 2,26 (3) | 2,10 (61) | 2,90 (4) |
| prstenec 4 bez položek o jednom znaku | 1,59 (572) | 1,36 (606) | 0,68 (871) | 2,21 (249) |
| prstenec 4, jen položky o jednom znaku | 2,56 (14) | 2,13 (16) | 1,52 (331) | 3,03 (4) |

Prstenec 1 drží v každé části textu. Prstenec 4 drží na čtyřech stránkách a v jazyce B, v jazyce A slabě (61 z 1 000), a jen v položkách o jednom znaku.

**Šev vazba není.** Hranice prstence 4 text píše jako švy právě tolikrát, kolik dají samotné četnosti: 9 762 proti 9 344, poměr 1,04, 299 z 1 000 (čtyři stránky 1,04, jazyk A 1,01, jazyk B 1,06). Že prstenec 4 prostým počtem vyčníval (9 762 proti 6 601 u nových pořadí, 13 z 1 000), dělá to, kde na něm které znaky stojí: znaky, kterými slova končí (`y`, `r`, `l`, `n`), stojí na něm před znaky, kterými slova začínají (`o`, `d`), častěji než při jiném pořadí položek. Samotné očekávání z četností je 9 344 proti 6 675 u nových pořadí, 30 z 1 000 (čtyři stránky 42, jazyk A 13, jazyk B 50). Na prstenci 1 je to obráceně: 8 718 proti 12 642, víc má 996 z 1 000 pořadí. Hranice prstence 4 psané jako šev: `y|o` 2 503, `y|d` 1 445, `r|o` 1 299, `l|o` 996, `y|l` 821, `y|t` 668, `l|sh` 618, `n|d` 445.

O dvě položky dál vazba uvnitř slova není (prstenec 1 poměr 0,41, prstenec 4 0,88). Pozpátku (poslední znak položky a první znak položky před ní) u prstence 1 taky ne (0,66); u prstence 4 poměr 2,05, 39 z 1 000.

## Co to říká

> ?? Hypotéza agentky kola, RemoteFox ji neschválil: slova s přilepeným glyfem vpředu (`lsheody`, `ykshedy`, `ypchey`; „praskliny“) nejsou slovo s písmenem navíc, ale okno na prstenci 1 začaté o znak dřív, takže vzalo konec sousední položky. Jednoznakové položky prstence 1 (`d`, `o`, `l`, `k`, `s`, `y`, `a`, `r`) by pak nebyly samostatné kusy, ale znaky, přes které okno běží.

Konec `-edy` tohle nevysvětluje: `e`, `d`, `y` na prstenci 1 nikde nesousedí.

Hypotéza agentky kola „prstenec 4 nese šev“ kontrolou proti četnostem znaků neprošla: text píše hranice prstence 4 jako švy tolikrát, kolik dají četnosti konců a začátků slov.

**Meze:**

- Míra je slabá. Zasazená kontrola: 133 slov z oken přes hranice tajného pořadí, přidaných k textu, zvedne tajné pořadí jen na z 1,6 (nakreslené při tom zůstane na 2,4 až 2,9). Krátká okna jdou totiž číst i při jiném pořadí (`o` před položkou na `r` vyjde často), a proto je rozsah nuly široký.
- Nese to málo sousedství; `o` · `rkedam` samo dává 66 typů.
- Sonda mimo repo (agentka kola 16. 11.): po sloučení nejsilnějších sousedství prstence 1 do jedné položky počet typů psaných jen přes hranici slábne (všechen text, 200 pořadí): jak je nakreslený 362 proti 233,1, 0 z 200; bez `o`·`rkedam` 305 proti 220,0, 2 z 200; bez `sh`·`ofol` navíc 270 proti 207,9, 4 z 200; bez `shkeal`·`dydas` navíc 235 proti 188,5, 15 z 200; bez `okal`·`okal` a `dal`·`karody` navíc 176 proti 145,2, 33 z 200. Drží po odebrání dvou sousedství, po třech už slabě.
- Běžný text stočený do kruhu stojí nad vlastním přeházením taky: 40 úseků, průměr z 0,6, medián 0,6, pět nad 2, jeden nad 3 (3,4). Prstenec 1 má touž měrou 3,9 (se 40 pořadími), tedy nejvíc ze 41, ne o řád. Může to tedy říkat jen „prstenec 1 se čte přes hranice položek jako souvislý text, víc než běžný úsek textu“, ne mechanismus.
- Mezi sousedními slovy řádku návaznost po prstenci není (sonda mimo repo: druhé slovo nebere kus z položky těsně za položkou prvního častěji než při přeházeném pořadí). Mezery prstence 1 neleží nad zvláštními znaky řady častěji než při pootočení řady.
- Jen jedno a dvě okna, jen okna do deseti znaků, jen jeden prstenec naráz. Polohu druhého okna to neurčuje.
- Vazbu dvojic uvnitř slova nese pár hranic s velmi častou dvojicí, protože míra počítá místa v textu (sonda mimo repo, agentka kola 16. 11.: nejčastější hranice sloučené do jedné položky, takže dvojice přestane být hranicí; poměr napsáno / očekáváno a pořadí s aspoň takovým poměrem z 1 000). Prstenec 4: jak je nakreslený 2,64 (4); bez `d|y` 1,89 (85); bez `d|y` a `d|as` 1,28 (396); bez tří 1,02 (498). U prstence 4 to tedy stojí celé na skupině `d`·`y`·`d`·`as`, tedy na `dy` a `da`, a není to vlastnost celého prstence. Prstenec 1: jak je nakreslený 2,17 (3); bez `o|k` 1,92 (5); bez `o|k` a `o|l` 1,63 (31); bez tří (`a|r`) 1,39 (105); bez pěti 1,22 (190). U prstence 1 to nesou samostatné položky `o` a `a` před `k`, `l`, `r`, `d` (`ok`, `ol`, `ar`, `or`, `od` jsou nejčastější dvojice textu vůbec); drží po odebrání dvou hranic, po třech už ne.
- Na tři znaky vazba přes hranici nesahá (sonda mimo repo, agentka kola 16. 11.): trojice znaků přes hranici text píše pod tím, co dávají dvojice, a proti přeházenému pořadí nevyčnívá (prstenec 1 57 z 1 000, prstenec 4 850 z 1 000; `dyd` 18krát proti 2 305 očekávaným z dvojic).

**Soubory:** `count_run.txt` (počty po textech a prstencích), `looks_run.txt` (směr čtení, jednoznakové položky), `borders_ring1_run.txt` (sousedství prstence 1 a slova, která je potřebují), `plant_run.txt` (zasazená kontrola), `text_run.txt` (běžný text jako kruh).
