# 2026-11-16 ring windows

```toml
jmeno = "ring_windows"
datum = 2026-11-16
co = "Slovo jako jedno nebo dvě okna po prstenci: okno je souvislý běh znaků mezi dvěma čarami, který nehledí na konec položky (RemoteFoxův kus mezi nitěmi). Počítají se typy slov, které prstenec napíše jen tehdy, když okno přejde hranici mezi dvěma sousedními položkami."
otazka = "Je v textu vidět pořadí, ve kterém jsou položky na prstenci nakreslené?"
mira = "Počet typů slov psaných jen přes hranici sousedních položek (jedním až dvěma okny uvnitř položek nejdou), po prstencích 1, 3, 4."
nula = "Týž prstenec s položkami v novém pořadí (200 pořadí): běhy uvnitř položek zůstanou, běhy přes hranice se změní."
kontrola = "Zasazená: slova z oken přes hranice tajného pořadí přidaná k textu (`plant_run.txt`); míra je slabá, 133 přidaných typů dá z 1,6. Kalibrace: 40 úseků běžného textu stočených do kruhu a měřených stejně (`text_run.txt`). Testy `tests/box/wheel/test_windows.py`."
skript = "scripts/analysis/kolo/ring_windows.py count | looks | borders | text | plant"
commit = "viz git log"
verdikt = "slabé ano pro prstenec 1: jeho pořadí položek je v textu vidět nad vlastní přeházení i mimo čtyři stránky; proti běžnému textu stočenému do kruhu je nejvýš ze 41, ne o řád. Prstence 3 a 4 ne."
vysledek = "Prstenec 1, všechen text: 362 typů proti 233,1 (136 až 331), z 3,0, žádné z 200 pořadí. Čtyři stránky 45 proti 24,2 (0 z 200), jazyk A 187 proti 112,5 (1 z 200), jazyk B 232 proti 148,2 (1 z 200). Prstenec 3 z 1,0, prstenec 4 z −0,3."
fakta = ["I327"]
soubory = ["count_run.txt", "looks_run.txt", "borders_ring1_run.txt", "plant_run.txt", "text_run.txt"]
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
