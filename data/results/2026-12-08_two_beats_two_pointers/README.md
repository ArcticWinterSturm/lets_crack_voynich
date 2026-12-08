# 2026-12-08 two_beats_two_pointers

```toml
jmeno = "two_beats_two_pointers"
datum = 2026-12-08
co = "Složení kusů z 4. až 8. 12., které nepadly, do jednoho postupu se dvěma takty a dvěma ukazateli na kole o dvou discích: takt vnějšího kmene (paprsek písmene řady: kus položky prstence 1 + vnitřní kus pod ním), takt okna (`ch` / `sh` + konec položky vnitřního disku z úzkého okna druhého ukazatele), stav úseku (natočení a vynechání `o`) daný na začátku odstavce nebo bloku f66r, lavice jako přenastavení uvnitř řádku, střídání taktů po slovech. Jen krok 1: popis s nulami, bez čtečky"
otazka = "Napíše složený postup při nejlepším stavu úseku víc slov než totéž hledání na kolech s rozdanými položkami (i těch, která hnou `oteeody`), s posunutými hranicemi úseků a s lavicemi položenými na jiná slova řádku, a to na odložených stranách v ruce 2 i 3? Drží čísla čtenářčiny sondy mimo repo (f57r.1–5: 14 ze 41, s krokem na lavici 17) pod nulou, která hledá stejně?"
mira = "počet slov, která postup napíše při nejlepším stavu každého úseku, sečtený přes text; parametry knihy (kotva okna, krok lavice) naučené na učicích stranách (1., 3., … strana ruky 2 a 3), počet hlášený na odložených (2., 4., …) a na f57r, f88v, f66r; rozdíl = nakreslené kolo minus průměr nuly, a slova, která rozdíl nesou"
nula = "týmž kódem a týmž hledáním, 20 losů každá, každý los si učí svou kotvu a svůj krok a bere své nejlepší stavy úseků: kola `matched`, `slip`, `ring` (`two_discs.Discs.dealt`), `inner matched` a `inner slip` (prstenec 1 nakreslený, vnitřní disk rozdaný); `borders` (slova strany posunutá o jeden náhodný posun proti úsekům, řádkům a prvním řádkům); `benches` (značky lavic řádku na náhodných slovech řádku); `order` (vnitřní slova řádku v novém pořadí)"
kontrola = "komponenta `box.wheel.two_beats` v `tests/box/wheel/test_two_beats.py` (10 testů: okno proti paprsku `two_discs`, pár zápis / čtení, krok na lavici, pořadí taktů); hledání sondy proti komponentě slovo po slovu v pěti kombinacích os, řez `l`-slov proti původní funkci, nuly dávají různé texty a kola (`test_beat_common.py`, 14 testů). Zasazený text nebyl: je to popis, čtečka postavená není"
skript = "workbench/b0/2026-12-08_slozeni/beat_measure.py (počty), beat_describe.py (tabulky), beat_show.py (ukázky, čísla čtenářky, krok, dvojice `-y` `q-`, čtení zpět), společné beat_common.py; komponenta scripts/box/wheel/two_beats.py"
commit = "viz git log"
verdikt = "ne: dva takty v téhle podobě nepíšou víc než kolo s rozdaným vnitřním diskem a lavice jako přenastavení natočení nepřidá nic, na nakresleném kole ani na jediném z 160 losů; čtečka se nestavěla. Tři slova zisku z kroku na lavici v čtenářčině sondě dá stejné hledání i rozdaným kolům a lavicím položeným náhodně"
vysledek = "základní pohled (okno 1 položka, první řádek odstavce ven, pořadí taktů volné): ruka 2 odložené 796 z 1 934 slov proti 734,2 (`matched`, nad 19 z 20), 748,8 (`slip`, 16), 769,4 (`inner matched`, 15), 806,4 (`inner slip`, 10); ruka 3 odložené 642 z 2 180 proti 638,2 (10), 641,6 (10), 650,8 (6), 662,0 (5). Naučený krok lavice je 0 na nakresleném kole i na všech losech; nejlepší nenulový krok píše na učicích stranách 1 025 slov proti 1 191 bez kroku. f57r.1–5 bez taktu okna: staticky 14 ze 41 proti 14,3, s hledaným krokem 16 proti 15,3 až 16,1, s lavicemi na náhodných slovech 16,4"
fakta = ["I435", "I266"]
soubory = ["describe_run.txt", "show_lines_run.txt", "show_reader_run.txt", "show_plain_run.txt", "show_rest_run.txt", "sums_a.jsonl", "sums_b.jsonl", "sums_a.npz", "sums_b.npz"]
data_v_gitu = true
vyplneno = "stavitelka (větev slozeni_1208), 8. 12. 2026"
```

**Odkud zadání.** RemoteFox 8. 12. 2026 20:59 vnější čtenářce: „no tak to chce udelat“. Věta patří k jejímu výčtu kusů, které z linie 4. až 8. 12. nepadly a nikdo je nesložil dohromady. Výčet i návrh stavby (dva takty, dva ukazatele, stav úseku, lavice jako přenastavení) jsou její, ne jeho. K lavici jeho věta ze 14. 11. 2026 (`remotefox/loupani_obalky_teorie.toml`): „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“; co lavice dělá tady, je osa. Skládá se: I424 a I425 (kolo o dvou discích, natočení 65, kde `oteeody` leží pod `qokar`), I427 (`ch` / `sh` jako první znak konce), I429 (střídání dvou druhů slov), I417 a I418 (přepnutí `-eody` / `-edy` po odstavcích), I396 (první řádek odstavce), I374 (slepená `l`-slova), I330 a I385 (lavice).

**Výsledek:** ne. Složený postup napíše 41 % slov odložených stran ruky 2 a 29 % ruky 3, což je stejně jako kolo, které má nakreslený prstenec 1 a vnitřní disk rozdaný (ruka 2: 796 proti 806,4; ruka 3: 642 proti 662,0). Nad koly `matched` stojí jen v ruce 2 (+61,8, nad 19 z 20) a ten rozdíl nesou kusy po řezu `l`-slov (`l` 80 proti 29,4, `qol` 60 proti 28,1), ne slova, kvůli kterým se postup skládal. Lavice jako přenastavení natočení ne: nejlepší krok pro knihu je žádný krok, na nakresleném kole, na všech 100 rozdaných kolech i na 60 losech nul textu. Střídání taktů po slovech stojí čtvrtinu napsaných slov a od zamíchaného pořadí slov v řádku se neliší. Krok 2 (čtečka, zasazený text, pool) se podle zadání nestavěl.

**Meze:** jen kolo `12|34` a značka `drawn`; takt vnějšího kmene jen řezem podle řady s tolerancí ± půl místa (tvar, který z jednoho paprsku píše `qokeody` i `qokeeody`), druhý tvar (řez podle znaku pod paprskem) jen v pohledu `plain`; první čtení slova z `box.sources` (na f66r čtení RemoteFoxe); slovo s lavicí se čte bez lavice nebo jako `e` + znak + `e` a nové natočení platí od slova s lavicí včetně (od následujícího slova se nezkoušelo); kotva okna se učí staticky a s volným pořadím, krok až po ní (hledání po krocích, ne naráz; stejné pro každé kolo a los); krok podle znaku stoupáním po jednom znaku, dvě kola; 20 losů na nulu; nula `ring` mění šířky znaků a nakreslené kolo nad ní stojí vždy, hlásí se a neváží. Natočení je volné pro každý úsek, takže posun celého prstence 4 (`slip`) hne jen vztahem prstenců 3 a 4, ne tím, co může ležet pod `qokar`: „`oteeody` pod `qokar`“ umí při některém natočení každé kolo s nakresleným prstencem 1 (oddíl Kde se to láme). Zasazený text nebyl.

## Postup, který se měřil

Komponenta `scripts/box/wheel/two_beats.py` (nový modul nad `two_discs`; `two_discs.py` se neměnil, jeho otisk je v hotových registracích), pár šifrovač / dešifrovač `Cipher.write(beat, symbol, setting)` / `Cipher.read(beat, word, setting)`.

- **Stav úseku** (`Setting`): natočení vnitřního disku (0 až 67, značka na znaku řady) a jestli se `o` vnitřního kusu vynechává. Platí pro odstavec, na f66r pro blok u okrajového slova. Každý úsek si bere stav, který napíše nejvíc jeho slov.
- **Takt vnějšího kmene:** tabulka `two_discs` při daném natočení: paprsek znaku řady, hlava položky prstence 1 podle počtu znaků řady + konec položky prstence 3 nebo 4 pod ním. Symbol je písmeno řady.
- **Takt okna:** druhý ukazatel stojí na místě řady (`anchor`, jedno pro knihu) a vidí položku vnitřního disku, která tam při natočení úseku leží (šířka 1, 2 nebo 3 sousední položky, prstence 3 i 4). Slovo je `ch` nebo `sh` + konec položky řezaný kdekoli; symbol je řez. Při natočení 65 a kotvě na paprsku `qokar` (místo 54, `r` čtvrté čtvrtiny) je v okně `oteeody` a takt píše `cheody sheody cheeody`, s vynechaným `o` `chedy sheedy`; vedle toho týž paprsek píše taktem vnějšího kmene `qokeody qokeeody` / `qokedy qokeedy`.
- **Osy:** šířka okna 1 / 2 / 3; první řádek odstavce se počítá / nepočítá; lavice nic / jeden krok natočení pro knihu / krok podle vysokého znaku / přepne vynechání `o`; lavice ve slově vynechaná / rozepsaná `e` + znak + `e`; pořadí taktů volné / střídání s hledanou fází řádku / fáze daná třídou prvního slova, lavice fázi drží / otáčí; slova třetí třídy (`daiin`, `ol`, `dal`) jako holý konec položky v okně (berou takt) / stranou (takt neberou); celá položka prstence 1 jako slovo (`qokar`); kotva naučená / 54 / 0.
- **Text:** f57r a f88v po odstavcích, f66r.50–81 po 15 blocích, 12 stran ruky 2 (f75r–f80v) a ruky 3 (f103r–f108v) po odstavcích; slepená `l`-slova rozříznutá kanonicky (dvojice znaků uvnitř položek kola; test proti původní funkci). 11 571 slov, z toho na prvních řádcích odstavců 2 577.

## Pokrytí proti nulám

`describe_run.txt`. Rozdíl = nakreslené kolo minus průměr nuly, v závorce nad kolika z 20 losů nakreslené kolo stojí. Pohledy bez kroku lavice; s krokem jsou čísla stejná, protože naučený krok je 0.

Odložené strany ruky 2:

| pohled | slov | nakreslené | `matched` | `slip` | `ring` | `inner matched` | `inner slip` | hranice | pořadí slov |
|---|---|---|---|---|---|---|---|---|---|
| základní (okno 1, volné pořadí) | 1 934 | 796 | +61,8 (19) | +47,2 (16) | +137,5 (20) | +26,6 (15) | −10,4 (10) | +26,8 (20) | 0 |
| střídání, fáze hledaná | 1 934 | 579 | +31,3 (18) | +20,3 (14) | +82,1 (19) | +3,5 (10) | −20,5 (8) | +14,8 (20) | +3,2 (13) |
| střídání, fáze daná prvním slovem | 1 934 | 429 | +22,9 (18) | +12,4 (13) | +63,4 (18) | −0,1 (11) | −25,2 (8) | +2,4 (11) | −6,9 (5) |
| lavice přepne vynechání `o` | 1 934 | 746 | +54,0 (18) | +39,9 (16) | +125,1 (20) | +21,6 (15) | −9,7 (9) | +20,5 (20) | +1,2 (14) |
| okno 3 položky | 1 934 | 876 | +35,9 (14) | +53,5 (18) | +114,5 (20) | −11,2 (5) | −8,5 (11) | +25,5 (20) | 0 |
| první řádek se počítá | 2 314 | 917 | +71,8 (19) | +57,0 (16) | +158,9 (20) | +29,5 (15) | −5,2 (10) | −1,9 (2) | 0 |
| lavice rozepsaná `e` + znak + `e` | 1 934 | 751 | +65,9 (18) | +47,3 (16) | +132,6 (20) | +28,5 (16) | −12,0 (11) | +25,2 (20) | 0 |
| třetí třída stranou | 1 934 | 695 | −1,7 (10) | +7,5 (14) | +76,2 (20) | −35,5 (1) | −43,1 (1) | +27,4 (20) | 0 |
| kotva 54 (paprsek `qokar`) | 1 934 | 737 | +47,8 (19) | +25,7 (16) | +119,0 (20) | −18,7 (5) | −49,0 (4) | +21,1 (20) | 0 |
| kotva 54, okno 3, celé položky | 1 934 | 935 | +44,2 (19) | +55,4 (18) | +111,1 (20) | −7,3 (9) | −11,1 (10) | +34,2 (20) | 0 |

Odložené strany ruky 3:

| pohled | slov | nakreslené | `matched` | `slip` | `ring` | `inner matched` | `inner slip` | hranice | pořadí slov |
|---|---|---|---|---|---|---|---|---|---|
| základní | 2 180 | 642 | +3,8 (10) | +0,4 (10) | +72,3 (20) | −8,8 (6) | −20,0 (5) | +36,1 (20) | 0 |
| střídání, fáze hledaná | 2 180 | 495 | −3,4 (7) | −0,6 (9) | +50,9 (20) | −9,8 (4) | −15,6 (2) | +25,9 (20) | −3,3 (6) |
| střídání, fáze daná prvním slovem | 2 180 | 411 | +16,7 (18) | +14,0 (15) | +59,1 (20) | +5,4 (16) | −1,2 (10) | +33,1 (20) | +20,8 (20) |
| okno 3 položky | 2 180 | 752 | +4,6 (10) | +13,5 (15) | +69,5 (19) | −17,9 (2) | −4,9 (10) | +39,0 (20) | 0 |
| první řádek se počítá | 3 041 | 810 | +0,5 (11) | −3,1 (10) | +90,8 (20) | −12,8 (7) | −29,8 (2) | −6,2 (0) | 0 |
| kotva 54 | 2 180 | 634 | +23,7 (19) | +14,9 (14) | +90,9 (20) | −11,3 (2) | −15,2 (5) | +48,4 (20) | 0 |

f57r, f88v, f66r (základní pohled; po řádcích v `describe_run.txt`, oddíl „the tutorial line by line“):

| text | slov | nakreslené | `matched` | `slip` | `inner matched` | `inner slip` | hranice |
|---|---|---|---|---|---|---|---|
| f57r.1–11 | 70 | 20 | +0,9 (10) | +0,7 (12) | +0,1 (8) | −0,3 (6) | +2,4 (14) |
| f88v | 113 | 29 | −2,4 (1) | −2,0 (2) | −2,4 (3) | −2,9 (0) | −2,3 (2) |
| f66r.50–81 | 265 | 96 | +7,3 (19) | +5,5 (18) | +3,0 (14) | +1,7 (13) | +5,9 (20) |

Co z tabulek plyne:

- **Nuly, které nechají prstenec 1 a rozdají vnitřní disk, nakreslené kolo nepřekoná.** Přes všech 20 pohledů bez kroku stojí nakreslené kolo nad `inner slip` nejvýš ve 12 z 20 losů (ruka 2) a 14 z 20 (ruka 3), nad `inner matched` nejvýš v 16 a 18; nad všemi 20 losy nestojí na odložených stranách rukou v žádném pohledu proti žádné nule kol kromě `ring` (na f66r stojí nad `matched` ve 20 z 20 ve čtyřech pohledech: okno 3 položky, první řádek započtený, kotva 0, kotva 54 s oknem 3 a celými položkami; s oknem 3 i nad `slip`; nad `inner` nulami v žádném). Nejblíž je okno o 2 položkách proti `slip`: ruka 2 +54,7 (nad 19), ruka 3 +15,0 (nad 18); totéž okno proti `inner slip` −1,7 a −6,0 (nad 10 a 10). Co nakreslené kolo umí nad `matched` a `slip`, je tedy prstenec 1 (kde leží `qokar` a kolik znaků řady ho řeže), jako v I425.
- **Hranice úseků:** nakreslený text stojí nad posunutými hranicemi ve všech pohledech, kde první řádek odstavce nepočítám (+26,8 a +36,1), a s prvním řádkem započteným ne (−1,9 a −6,2). Rozdíl dělá to, že posun pošle do těla slova prvních řádků (jiný režim, I396), která postup píše hůř; úsek jako jednotka stavu v tom vidět není. Nula `borders` je poctivá jen s prvním řádkem započteným.
- **Střídání taktů** (I429 jako dva takty): fáze hledaná po řádku stojí 27 % napsaných slov ruky 2 (579 místo 796) a od zamíchaného pořadí vnitřních slov řádku se neliší (+3,2, nad 13 z 20; ruka 3 −3,3). Fáze daná třídou prvního slova se od zamíchaného pořadí liší v ruce 3 (+20,8, nad 20 z 20) a v ruce 2 má opačné znaménko (−6,9, nad 5). Mezi rukama to nesouhlasí; střídání tříd, které je v textu vidět, tyhle dva takty nenesou.
- **f66r.54** (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`): nakreslené kolo napíše 4 slova, kola `matched` 0,5, kola s nakresleným prstencem 1 a rozdaným vnitřním diskem 3,9 a 3,3.

### Co nese rozdíly

Základní pohled, kolikrát je slovo napsané na nakresleném kole / v průměru nuly:

| text, nula | rozdíl | víc na nakresleném kole | míň na nakresleném kole |
|---|---|---|---|
| ruka 2, `matched` | +61,8 | `l` 80 / 29,4; `qol` 60 / 28,1; `chedy` 95 / 86,6; `sol` 8 / 3,2 | `chey` 0 / 14,6; `daiin` 2 / 13,3; `dain` 0 / 6,1 |
| ruka 2, `slip` | +47,3 | `l` 80 / 49,3; `qol` 60 / 31,4; `shey` 35 / 29,5 | `daiin` 2 / 14,7; `dain` 0 / 7,1; `chey` 0 / 5,9 |
| ruka 2, `inner slip` | −10,4 | `l` 80 / 49,0; `qol` 60 / 46,2 | `qokedy` 0 / 22,1; `qokeedy` 0 / 18,3; `qokal` 0 / 10,1 |
| ruka 3, `matched` | +3,8 | `qokeedy` 20 / 1,2; `l` 76 / 61,2; `qokedy` 6 / 0,3 | `chey` 15 / 31,4; `chedy` 17 / 25,7; `aiin` 36 / 42,4 |
| ruka 3, `inner slip` | −20,1 | `qokeedy` 20 / 13,4; `l` 76 / 70,3 | `chedy` 17 / 28,7; `aiin` 36 / 43,3; `ain` 6 / 11,6 |
| f66r, `matched` | +7,3 | `chedy` 6 / 3,5; `l` 14 / 11,6; `qokeody` 2 / 0,1; `qokeeody` 2 / 0,1 | `daiin` 4 / 6,2; `okedy` 0 / 2,2 |

Rozdíl v ruce 2 je `l` a `qol`: jednoznakový kus po rozříznutí slepeného `l`-slova, psaný jako holý konec položky v okně, a `q` + `ol`. Slova, kvůli kterým se postup skládal (`chedy`, `shedy`, `sheedy`), píše nakreslené kolo i rozdaná skoro stejně často (95 proti 86,6 až 90,8), protože `ch` / `sh` + konec `oteeody` umí každé kolo, které má `oteeody` v okně. S naučenou kotvou (48) nakreslené kolo v ruce 2 `qokedy` a `qokeedy` vůbec nepíše; s kotvou 54 je píše (`qokeedy` 29, `qokal` 14), a pak ztrácí `l` a `qol` (9 a 19 proti 48,4 a 37,5).

### Naučené parametry knihy

Kotva okna: nakreslené kolo 48 (`y` třetí čtvrtiny; okno 2: 56, okno 3: 50; s třetí třídou stranou 8). Součet na učicích stranách se s kotvou mění málo (1 345 až 1 561 z 4 432; kotva 54: 1 476, kotva 0: 1 453), kotva tedy z textu určená není. Kola s nakresleným prstencem 1 se učí kotvu 54 častěji než jinou (`inner slip` 8 z 20, `inner matched` 4 z 20).

Krok lavice (jeden pro knihu): 0 na nakresleném kole a na všech 160 losech, ve všech 15 pohledech s krokem. Učicí strany mají 57 úseků s lavicí (3 215 slov, 172 s lavicí); bez kroku 1 191 napsaných slov, nejlepší jiné kroky 67: 1 025, 1: 1 007, 66: 992, 34: 989; průměr přes 67 kroků 952,8 (`show_rest_run.txt`). Slova před lavicí a za ní chtějí totéž natočení. Krok podle vysokého znaku: nakreslené kolo (0, 0, 0, 0); na rozdaných kolech vyjde nenulový u 3 až 12 losů z 20 (v nulách textu u 0 až 8: `borders` 8 a 7, `order` 2 a 6, `benches` 0), se ziskem 1 až 8 slov na učicích stranách, který se na odložené strany nepřenese (−5 až +1 slovo). Lavice přepne vynechání `o`: 746 proti 796 (ruka 2), 626 proti 642 (ruka 3), míň než nic. Lavice na náhodných slovech řádku: u pohledů bez kroku totéž co text (značky nic nedělají), u „lavice přepne `o`“ +0,2 (9 z 20).

## Čísla čtenářčiny sondy

`show_reader_run.txt`, `show_plain_run.txt`. Sonda sama v repu není; reprodukuje se tvarem, který dá její statický počet.

**f57r.1–5 (41 slov, 6 s lavicí), bez taktu okna** (`two_discs` sám: hnízdo dvou položek na každou stranu, řez podle řady, řez podle znaku pod paprskem, celá položka prstence 1, celá položka vnitřního disku; lavice ve slově vynechaná). Každé kolo hledá svůj začátek a svůj krok (68 × 68 × 2):

| | staticky | s krokem na lavici | zisk |
|---|---|---|---|
| nakreslené kolo | 14 | 16 (začátek 65, krok 16) | +2 |
| čtenářčin pár (začátek 4, krok 66) | | 12 | |
| `matched` | 14,3 (nejvýš 16) | 15,4 | +1,1 (nejvýš +2) |
| `slip` | 14,2 | 15,3 | +1,1 |
| `inner matched` | 14,8 | 15,9 | +1,2 |
| `inner slip` | 14,6 | 16,1 | +1,4 |
| lavice na náhodných slovech řádku | 14,0 | 16,4 (nejvýš 18) | +2,4 (nejvýš +4) |

Statických 14 proti 14,3 odpovídá jejím 14 proti 13,8. Zisk z kroku (její 17 proti 14,5) pod nulou, která hledá stejně, nestojí: dva až tři body dá hledání začátku a kroku každému kolu a šest značek položených kamkoli do odstavce dá víc než šest lavic tam, kde jsou. Její pár (4, 66) v tomhle tvaru nevyjde (12 slov); nejlepší krok je jiný v každém tvaru, který jsem při hledání její sondy prošla (16, 17, 32, 33; průzkum mimo výpisy), což je znak dohledaného parametru.

**Totéž se složeným postupem** (okno na paprsku `qokar`): staticky 12 (okno 3 položky a celé položky prstence 1: 16) proti 10,5 / 10,3 (`matched`, `slip`) a 12,6 / 11,6 (`inner`); nejlepší krok je 0, zisk 0, nuly +0,0 až +0,2.

**f66r.54–56 při natočení 65** (19 slov): 4 (`qokeeody qokeody qokeody qokeeody`); s oknem 3 položek a celými položkami prstence 1 6 (přibude `qokar` a `sheky`, která leží na prstenci 4 před `oteeody`). Jejích 8 z 19 nedostanu; nenapsaná zůstávají `okedy kodary` a celé řádky 55 a 56. Kola `inner slip` při svém nejlepším stavu 3,5 a 5,1.

**`cheody sheody` (ř. 1–5) a `chedy sheedy` (ř. 6–11)** takt okna při natočení 65 píše, první bez vynechání `o`, druhé s ním: to je to, co složení přidalo. Píše je ale každé kolo.

## Ukázka slovo po slovu

`show_lines_run.txt`: f57r.3–6, f66r.50–56, f88v.15–16 ve třech pohledech (kotva 54, první řádek započtený, aby byl vidět): slovo, třída, takt, stav úseku, z čeho je opsané, nebo proč nejde. Výřez, volné pořadí:

```
f57r.3 | stretch f57r.1-5 | turn 65 (dial on y q4), o kept | window shows daiin oteeody | written 4 of 8
    qokeeody   T | outer  | qok<qokar + eeody<oteeody r4 on r q4
    cheooky    C | -      | in no table
    qokeody    T | outer  | qok<qokar + eody<oteeody r4 on r q4
    sheey      C | -      | not here; outer at turns 61,62,64
    okeody     T | -      | in no table
    cheody     C | window | ch + eody<oteeody r4
    cheeody    C | window | ch + eeody<oteeody r4
    cheekeody  C | -      | in no table
f66r.53 | stretch f66r.52-53 sals | turn 62 (dial on s q4), o left out | window shows oteeody | written 5 of 11
    shdy       C | window | sh + dy<oteeody r4
    qotedy     T | -      | in no table
    chdy       C | window | ch + dy<oteeody r4
    chedy      C | window | ch + edy<oteeody r4
```

Přes hranici odstavce f57r (ř. 5 → 6) se natočení nemění (65), jen vynechání `o`; ř. 6 je první řádek odstavce a postup z něj napíše 1 slovo z 9 (`dy`). Se střídáním taktů řádek `f66r.54` nejde: `qokeeody qokeody qokeody` jsou tři slova taktu vnějšího kmene za sebou z téhož paprsku, takže blok `qor` si při střídání vezme jiné natočení (8) a napíše 1 slovo z 8.

## Čtení zpět

Podíl slov tabulky jednoho stavu, která padnou na víc symbolů (nakreslené kolo, průměr přes 68 natočení; `describe_run.txt`, konec):

| osa | takt vnějšího kmene (písmena) | takt okna (řezy) | slovo v obou tabulkách |
|---|---|---|---|
| okno 1, jen `ch` / `sh` | 0,396 | 0,006 | 0,004 |
| okno 1, i holé konce (třetí třída) | 0,396 | 0,020 | 0,008 |
| okno 2 | 0,396 | 0,045 až 0,059 | 0,009 až 0,016 |
| okno 3 | 0,396 | 0,101 až 0,119 | 0,012 až 0,021 |

Rozpětí v tabulce jsou pro kotvy 48 a 54; kotva 0 dává u taktu okna 0,010 až 0,121 a u slov v obou tabulkách 0,007 až 0,027, obraz se nemění. Takt vnějšího kmene je dvojznačný tolerancí paprsku (I425: bez ní `qokeody` a `qokeeody` z jednoho paprsku nejdou). Na slovech textu (`show_rest_run.txt`, odložené strany, základní pohled): ruka 2 z 1 934 slov napsáno 796; takt vnějšího kmene píše 437, z nich na jedno písmeno padne 165 (13 různých písmen, 2,62 bitu na slovo); takt okna 413, na jeden řez 362 (19 řezů, 3,10 bitu); 54 slov píšou oba takty. Ruka 3: 642 z 2 180; 390 / 204 (3,36 bitu), 294 / 265 (4,25 bitu). Jednoznačně čitelné je tedy asi 27 % slov ruky 2 a 22 % ruky 3, každé nese jeden symbol o 2,6 až 4,3 bitu. To je pod jedním písmenem na slovo a hluboko pod tím, co RemoteFox předpokládá (2 až 4 písmena na slovo).

## Čtečka

Nepostavená. Podmínka zadání (pokrytí nad nulami, které hnou i `oteeody`, na odložených stranách v obou rukách) splněná není: v základním pohledu `slip` 16 a 10 z 20, `inner slip` 10 a 5 z 20; v nejlepším ze 37 pohledů (okno 2) `slip` 19 a 18, `inner slip` 10 a 10. Zasazený text, sonda síly, brána, registrace ani rukopis neběžely; z 250 jádro-hodin kroku 2 nic.

## Kde se to láme

- **Volné natočení spolkne polohu `oteeody`.** Úsek si bere natočení sám, takže to, co se složením mělo vázat (`oteeody` pod `qokar` a zároveň v okně), umí každé kolo, které má `qokar` řezaný za `qok` a někde `oteeody`. Geometrie nakresleného kola by se projevila až ve vazbě DVOU vnitřních položek na DVA kmeny při jednom natočení, a tu postup nemá: v jednom úseku píše z vnitřního disku skoro jen jednu položku.
- **Lavice natočení nemění.** Slova před lavicí a za ní se nejlíp píšou při tomtéž natočení; každý pevný krok ubere 14 až 23 % slov úseků s lavicí. Po nulovém výsledku „nové volné natočení od lavice“ (I425, 983 proti 998,5) je to druhé „ne“ pro lavici jako přenastavení, tentokrát na rozříznutých `l`-slovech, se třemi tvary toho, co lavice dělá, a s oběma čteními lavice.
- **Dva takty nejsou střídání.** Návodový řádek `f66r.54` má tři slova téhož taktu za sebou. Třídy slov se v textu střídají (I429), ale takt, který by slovo třídy `ch` / `sh` psal z okna a slovo s vysokým znakem z paprsku, s pořadím slov nesouvisí víc než zamíchaný řádek.
- **Dvojice „slovo na `-y`, po něm slovo na `q-`“** (ruka 2 po řezu `l`-slov: 855 dvojic z 2 079 po `-y`, 1,91× nad součinem podílů; `show_rest_run.txt`): postup ji nevyrobí. Slovo vybírá písmeno a takt, na konci předchozího slova nezáleží. V textu ji ale nese právě konec předchozího slova, v každé třídě: po `ch` / `sh` slově na `-y` následuje `q-` v 0,467 (bez `-y` 0,156), po slově s vysokým znakem 0,372 (0,044), po ostatních 0,330 (0,029).
- **Co postup nepíše vůbec:** slova s kmenem `ok` / `ot` nad koncem `oteeody` (`okeody okeeody qoteeody okedy`: `ok` a `ot` nad `oteeody` neleží, když tam leží `qok`), slova s `ch` uprostřed (`okchdy opchey dchos`), slova s `e` + vysoký znak za `ch` (`cheekeody chekeody`), první řádky odstavců (z 9 slov `f57r.6` jedno).

> ?? Dvojici `-y` → `q-` nese konec předchozího slova, ne takt. Čtu to tak, že začátek slova není volba písmene, ale stav po slově předchozím: kdo dopsal konec `…y` z `oteeody`, stojí ukazatelem na konci té položky, a nad ním při natočení úseku leží položka prstence 1, kterou začne další slovo; při natočení, které píše `qokeody`, je to `qokar`. Předpověď, kterou jde změřit bez čtečky a kterou rozdané kolo nemá: v úseku, kde po slovech na `-y` chodí `q-`, musí po slovech na `-n`, `-l`, `-r` (konce `daiin`, `aiin`, `dal`, `otodal`) chodit kmen té položky prstence 1, která při TÉMŽE natočení leží nad jejich položkou vnitřního disku. Dvě vnitřní položky a dva kmeny při jednom natočení je vazba, kterou volné natočení nespolkne (hne jí `matched` i `inner matched`), a je to pravidlo švu (I330: lavice na začátku slova podle konce předchozího) řečené polohami na kole. Hypotéza stavitelky, neměřeno.

**Soubory:** `describe_run.txt` (velikosti, rozdíly proti nulám pro 37 pohledů a 6 textů, naučené kotvy a kroky, slova nesoucí rozdíl, f57r + f88v + f66r po řádcích, čtení zpět), `show_lines_run.txt` (ukázka slovo po slovu), `show_reader_run.txt` (f57r.1–5 a f66r.54–56 se složeným postupem), `show_plain_run.txt` (f57r.1–5 tvarem čtenářčiny sondy), `show_rest_run.txt` (krok lavice na učicích stranách, dvojice `-y` `q-`, čtení zpět na slovech), `sums_a.jsonl` + `sums_b.jsonl` (řádek na pohled a los: kotva, krok, počty, stavy úseků f57r + f88v + f66r), `sums_a.npz` + `sums_b.npz` (součty po slovech a po místech). Běh `beat_measure.py` 2 × 35 min, `beat_show.py reader` a `plain` po 10 min, dohromady asi 1,6 jádro-hodiny lokálně.
