# 2026-11-16 ring windows

```toml
jmeno = "ring_windows"
datum = 2026-11-16
co = "Slovo jako jedno nebo dvě okna po prstenci: okno je souvislý běh znaků mezi dvěma čarami, který nehledí na konec položky (RemoteFoxův kus mezi nitěmi). Počítají se typy slov, které prstenec napíše jen tehdy, když okno přejde hranici mezi dvěma sousedními položkami."
otazka = "Je v textu vidět pořadí, ve kterém jsou položky na prstenci nakreslené?"
mira = "Počet typů slov psaných jen přes hranici sousedních položek (jedním až dvěma okny uvnitř položek nejdou), po prstencích 1, 3, 4."
nula = "Týž prstenec s položkami v novém pořadí (200 pořadí): běhy uvnitř položek zůstanou, běhy přes hranice se změní."
kontrola = "Zasazená: slova z oken přes hranice tajného pořadí přidaná k textu (`plant_run.txt`); míra je slabá, 133 přidaných typů dá z 1,6. Kalibrace: 40 úseků běžného textu stočených do kruhu a měřených stejně (`text_run.txt`). Testy `tests/box/wheel/test_windows.py`."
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

**Mezera mezi slovy** (`spaces_run.txt`, všechen text čtený jako proud znaků bez mezer; počítají se místa, kde běh tří znaků textu stojí na prstenci jen přes hranici položek):

| prstenec | běh textu | míst | nová pořadí položek | z | pořadí s aspoň tolika |
|---|---|---|---|---|---|
| 1 | uvnitř slova | 1 796 | 1 187,4 (396 až 2 600) | 1,5 | 17 z 200 |
| 1 | přes mezeru | 5 207 | 8 262,5 (4 276 až 13 952) | −1,6 | 195 z 200 |
| 4 | uvnitř slova | 471 | 914,2 (116 až 6 445) | −0,5 | 131 z 200 |
| 4 | přes mezeru | 4 755 | 2 189,9 (414 až 5 075) | 2,8 | 3 z 200 |

Na prstenci 1 se hranice sousedních položek chová jako vnitřek slova: okno přes ni píše kusy slov, a přes mezeru mezi dvěma slovy textu neběží (nakreslené pořadí je tu pod 195 z 200 přeházených). Na prstenci 4 je to obráceně: sousední položky se čtou jako konec jednoho slova a začátek dalšího. Nesou to `d`·`y`·`d`·`as` (`-dy da-`, 938 a 520 míst), `sheky`·`oteeody` (`-y ot-`, 775), `ar`·`o` (656), `aiin`·`d` (431), `otodal`·`sheky` (`-l she-`, 390), `teodar`·`otodal` (287), `y`·`l`·`k` (242). U čtyř znaků prstenec 4 drží slaběji (1 629 proti 688,0, 15 z 200), u pěti a šesti ne. Míra počítá místa v textu, ne typy, a nese ji pár častých běhů, proto je rozsah nuly široký; prstenec 3 nemá nic ani jedním směrem.

Znaky `d`·`y`·`d`·`as` jsou na prstenci 4 samostatné položky; na prstenci 1 stojí totéž jako jedna položka `dydas`.

**Hranice položek jako dvojice znaků** (`seams_run.txt`, všechen text, 1 000 nových pořadí): hranice je poslední znak položky a první znak sousední položky. Kolikrát text takovou dvojici píše jako šev (poslední znak slova, první znak dalšího) a kolikrát jako dva sousední znaky uvnitř slova:

| prstenec | dvojice v textu | kolikrát | nová pořadí položek | z | pořadí s aspoň tolika |
|---|---|---|---|---|---|
| 1 | uvnitř slova | 23 975 | 9 643 (3 208 až 25 420) | 3,7 | 2 z 1 000 |
| 1 | šev dvou slov | 9 129 | 12 588 (7 354 až 18 662) | −1,9 | 988 z 1 000 |
| 3 | uvnitř slova | 13 969 | 9 542 | 1,1 | 134 z 1 000 |
| 3 | šev dvou slov | 10 548 | 9 646 | 0,6 | 274 z 1 000 |
| 4 | uvnitř slova | 13 518 | 10 128 (1 772 až 24 610) | 0,8 | 232 z 1 000 |
| 4 | šev dvou slov | 9 762 | 6 601 (3 001 až 11 553) | 2,2 | 13 z 1 000 |

Po částech textu a po podmnožinách položek (kolik z 1 000 pořadí má aspoň tolik co nakreslený prstenec):

| | vše | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|---|
| prstenec 1, hranice uvnitř slova | 2 | 1 | 0 | 6 |
| prstenec 1 bez položek o jednom znaku | 36 | 42 | 7 | 36 |
| prstenec 1, jen položky o jednom znaku | 31 | 37 | 57 | 48 |
| prstenec 4, hranice jako šev | 13 | 40 | 24 | 16 |
| prstenec 4, položky do tří znaků (bez `teodar`, `otodal`, `sheky`, `oteeody`) | 41 | 103 | 37 | 53 |
| prstenec 4, jen položky o jednom znaku | 146 | 263 | 172 | 160 |

Prstenec 1 drží v každé části textu zvlášť a v obou půlkách svých položek. Prstenec 4 drží v obou jazycích, ale jen jako celek: samotné jednoznakové položky šev nenesou, stojí to na `ar`, `aiin`, `as` a čtyřech slovech mezi jednotlivými znaky.

Platí jen pro sousední položky ve směru čtení: o dvě položky dál a pozpátku nevyčnívá nic (prstenec 1 uvnitř slova o dvě dál 3 269 proti 9 830, pozpátku 6 273 proti 9 690). Hranice prstence 1, které text píše uvnitř slova: `o|k` 5 671, `o|l` 5 067, `a|r` 2 809, `o|r` 2 440, `o|d` 1 946, `l|k` 1 019, `sh|o` 918. Hranice prstence 4, které text píše jako šev: `y|o` 2 503, `y|d` 1 445, `r|o` 1 299, `l|o` 996, `y|l` 821, `y|t` 668, `l|sh` 618, `n|d` 445.

## Co to říká

> ?? Hypotéza agentky kola, RemoteFox ji neschválil: slova s přilepeným glyfem vpředu (`lsheody`, `ykshedy`, `ypchey`; „praskliny“) nejsou slovo s písmenem navíc, ale okno na prstenci 1 začaté o znak dřív, takže vzalo konec sousední položky. Jednoznakové položky prstence 1 (`d`, `o`, `l`, `k`, `s`, `y`, `a`, `r`) by pak nebyly samostatné kusy, ale znaky, přes které okno běží.

Konec `-edy` tohle nevysvětluje: `e`, `d`, `y` na prstenci 1 nikde nesousedí.

**Meze:**

- Míra je slabá. Zasazená kontrola: 133 slov z oken přes hranice tajného pořadí, přidaných k textu, zvedne tajné pořadí jen na z 1,6 (nakreslené při tom zůstane na 2,4 až 2,9). Krátká okna jdou totiž číst i při jiném pořadí (`o` před položkou na `r` vyjde často), a proto je rozsah nuly široký.
- Nese to málo sousedství; `o` · `rkedam` samo dává 66 typů.
- Běžný text stočený do kruhu stojí nad vlastním přeházením taky: 40 úseků, průměr z 0,6, medián 0,6, pět nad 2, jeden nad 3 (3,4). Prstenec 1 má touž měrou 3,9 (se 40 pořadími), tedy nejvíc ze 41, ne o řád. Může to tedy říkat jen „prstenec 1 se čte přes hranice položek jako souvislý text, víc než běžný úsek textu“, ne mechanismus.
- Mezi sousedními slovy řádku návaznost po prstenci není (sonda mimo repo: druhé slovo nebere kus z položky těsně za položkou prvního častěji než při přeházeném pořadí). Mezery prstence 1 neleží nad zvláštními znaky řady častěji než při pootočení řady.
- Jen jedno a dvě okna, jen okna do deseti znaků, jen jeden prstenec naráz. Polohu druhého okna to neurčuje.

**Soubory:** `count_run.txt` (počty po textech a prstencích), `looks_run.txt` (směr čtení, jednoznakové položky), `borders_ring1_run.txt` (sousedství prstence 1 a slova, která je potřebují), `plant_run.txt` (zasazená kontrola), `text_run.txt` (běžný text jako kruh).
