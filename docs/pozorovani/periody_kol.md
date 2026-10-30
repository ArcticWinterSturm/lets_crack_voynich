# Periody kol: je v textu vidět kolo?

> !! **Kolo v textu vidět není.** V žádné ruce, v žádné části slova (přední kus, počet `e`, zadní kus) a v žádné skupině (slova, první slova řádků, řádky se stejným písmenem, archy) nevyšla perioda od 2 do 40: nejvyšší skóre je 4,1 při prahu 5 a kontroly bez kola dávají až 4,5. Test by přitom našel kolo krokované po slově nebo po řádku, které působí aspoň na polovinu slov, s P = 4, 6, 12 i 17 pokaždé a dvě kola naráz taky; kolo krokované po archu nebo jen na řádcích s jedním písmenem test neuvidí, na to je v rukopisu málo kroků.

*Pozorování, 3. 10. 2026. Otázka RemoteFox: kolo, které se pootočí o krok po každém slově, po řádku nebo po archu, nechá v textu periodu; je v rukopisu vidět? Skript `scripts/archive/analysis/wheel_periods.py`, výpis `data/results/2026-10-03_wheel_periods/wheel_periods_run.txt`. Měřeno na textu odstavců [rukou 1, 2 a 3](../../PISARI.md) v přepisu `data/ZL3b-n.txt`; slovo rozdělené na přední kus, počet `e` a zadní kus jako v `docs/pozorovani/krouzky.md`. Test navazuje na [test periody u otočné mřížky](../hypotezy_agenti/mechanismus.md#test-periody-jde-mrizka-poznat) (`docs/hypotezy_agenti/mechanismus.md`, skupina (f)).*

## Jak se hledá

Kolo s P polohami, které se po každém slově (řádku, archu) pootočí o krok, je po P krocích zpátky. Slovo na místě t a slovo na místě t + P se tedy píšou ze stejné polohy kola. Posčítám, co padne na stejné místo kola: pro každý posun L spočítám, jak často má slovo na místě t stejný kus jako slovo o L dál. Při správném počtu poloh svítí posuny P, 2P, 3P, při ostatních se nic nezvedne.

**Řady.** Pro ruce 1, 2 a 3 zvlášť, z textu odstavců. Slovo se rozdělí na přední kus, počet `e` a zadní kus (`cut` ve `scripts/archive/analysis/slot_rings.py`; slova, která do vzorce nepadnou, asi čtvrtina, se vynechají, ale drží místo). Z toho vzniknou řady:

- **slova:** každé slovo v pořadí čtení (kolo krokované po slově);
- **řádky:** jen první slovo každého řádku, řádek po řádku (kolo krokované po řádku);
- **písmeno:** jen první slova řádků, které začínají týmž znakem (`y`, `d`, `s`, `o`, `q`, `ch`, `sh`), každý znak zvlášť (kolo krokované jen na takovém řádku);
- **archy:** [každý arch](../archiv/EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu) jako podíly patnácti nejčastějších kusů (kolo krokované po archu).

Řady slov, řádků a písmen začínají na každém archu znovu; dvojice přes hranici archu se nepočítají.

**Tři způsoby hledání.**

1. *Skládání.* Pro každý posun L od 1 do 120: podíl dvojic (t, t + L) uvnitř archu se stejnou hodnotou. Od něj se odečte průměr sousedních posunů L − 2, L − 1, L + 1, L + 2, aby se nepočítalo pomalé slábnutí ozvěny (stejné jádro se vrací do tří čtyř slov). Výsledek se vyjádří ve směrodatných odchylkách téže veličiny v textu zamíchaném uvnitř archu (20 míchání). Když jsou hodnoty přes všechny posuny rozházené víc než u zamíchaného textu, vydělí se ještě tím rozptylem, aby se slovo, které se v textu shlukuje, nepočítalo jako kolo. Skóre počtu poloh P je součet přes násobky P do 120 dělený odmocninou jejich počtu. U archů totéž s podobností podílů archu s a archu s + L proti archům v náhodném pořadí (300 pořadí).
2. *Spektrum.* Každá hodnota nad 2 % (nejvýš dvanáct) jako řada 0 a 1, periodogram (`numpy.fft`) po kusech archu do 512 slov, průměr přes hodnoty a kusy, proti zamíchanému textu. Skóre P je výkon na 1/P, 2/P a 3/P. Jen pro řadu slov; řady řádků a písmen jsou na to krátké.
3. *Kruh.* Jako test T6 v `docs/hypotezy_agenti/mechanismus.md`, jen na sousedních slovech: osm nejčastějších hodnot kusu, všech 5 040 kruhových pořadí, vybrat to, ve kterém sousední slova nejčastěji jdou o jedno nebo dvě místa dál, na každém druhém archu, a změřit na ostatních. Je to na kolo, které se neposouvá pevně, ale podle obsahu.

**Nález** je, když nejvyšší skóre přes P od 2 do 40 stojí na správném P a je aspoň 5. Práh je nad vším, co daly kontroly bez kola (oddíl níž). Je to stejná stavba jako u mřížky (`scripts/archive/analysis/grille_test.py`), jen místo vazby sousedů se počítá shoda a P je malé.

**Zasazené kolo.** Do textu ruky (nebo do srovnávacího textu zapsaného šifrou „slabiky, dva kotouče“ z `scripts/archive/cipher_family.py`, řádky po 10 slovech, archy po 300 slovech) se vloží kolo: zadní kus slova se posune o tolik míst po kotouči sedmnácti nejčastějších zadních kusů, kolik ukazuje kolo; kolo má P poloh a pootočí se o krok po každém slově, po řádku, po archu, nebo po řádku začínajícím nejčastějším písmenem ruky. Slabší kolo působí jen na část slov (polovinu, čtvrtinu, desetinu); ostatní zůstanou, jak jsou. Šest srovnávacích textů a tři ruce, každý dvakrát s jinou výchozí polohou kola.

## Kontroly bez kola

Nejvyšší skóre přes P od 2 do 40 v řadách, kde kolo není (výpis `data/results/2026-10-03_wheel_periods/wheel_periods_run.txt`, nahoře):

| řada | text zamíchaný uvnitř archu (ruce i šifra) | srovnávací texty zapsané šifrou, jak jsou |
|---|---|---|
| slova, skládání | nejvýš 3,7 (27 řad) | nejvýš 3,3 (18 řad) |
| slova, spektrum | nejvýš 4,5 | nejvýš 3,3 |
| první slova řádků | nejvýš 3,6 | nejvýš 2,9 |
| archy | nejvýš 3,1 | nejvýš 3,3 |
| řádky se stejným písmenem (jen ruce) | nejvýš 3,8 (42 řad) | |

Práh 5 je nad všemi. Šifra „slabiky, dva kotouče“ má kotouč pootočený jednou za arch a návaznost slov ze zdrojového textu; ani jedno periodu nevyrobí.

## Síla testu: najde zasazené kolo?

Kolo zasazené do zadního kusu. Čísla: v kolika procentech zasazených textů je nejvyšší skóre na správném P a aspoň 5. Devět textů (ruce 1, 2, 3 a šest srovnávacích textů zapsaných šifrou), každý dvakrát; v závorce jen ruce. Podíl slov je to, na kolik slov kolo působí.

**Krok po každém slově** (řada slov):

| P | skládání: všechna slova | polovina | čtvrtina | desetina | spektrum: všechna | polovina | čtvrtina | desetina |
|---|---|---|---|---|---|---|---|---|
| 4 | 100 % (100 %) | 100 % (100 %) | 50 % (33 %) | 0 % | 100 % | 100 % | 61 % (50 %) | 0 % |
| 6 | 100 % (100 %) | 100 % (100 %) | 50 % (33 %) | 0 % | 100 % | 100 % | 67 % (50 %) | 0 % |
| 12 | 100 % (100 %) | 100 % (100 %) | 17 % (0 %) | 0 % | 89 % (100 %) | 83 % (100 %) | 11 % (33 %) | 0 % |
| 17 | 100 % (100 %) | 100 % (100 %) | 0 % | 0 % | 100 % | 100 % | 6 % (17 %) | 0 % |

**Krok po řádku** (řada prvních slov řádků, skládání):

| P | všechny řádky | polovina | čtvrtina |
|---|---|---|---|
| 4 | 78 % (100 %) | 6 % (17 %) | 0 % |
| 6 | 67 % (100 %) | 6 % (17 %) | 0 % |
| 12 | 67 % (100 %) | 0 % | 0 % |
| 17 | 61 % (100 %) | 0 % | 0 % |

Ve srovnávacích textech má arch jen 30 řádků, proto tam kolo po řádku vychází hůř než v rukách (arch rukou má v průměru 38, 79 a 94 řádků).

**Krok po archu** (řada archů, skládání): při kole na všech slovech 11 až 22 % (ruce 33 až 67 %), při polovině 11 % (33 %). Rukopis má na ruku 28, 11 a 8 archů; u rukou 2 a 3 jde zkoušet jen P do 8 a do 5, P = 12 a 17 vůbec ne.

**Krok jen na řádku, který začíná nejčastějším písmenem ruky** (ruce, písmeno `o` nebo `q`, 70 až 210 řádků): při kole na všech řádcích 0 až 33 %, jinak nic. Řada je na to krátká.

**Dvě kola naráz** (krok po slově; přední kus s P1, zadní s P2; obě musí vyjít správně a aspoň 5):

| P1, P2 | všechna slova | polovina | čtvrtina |
|---|---|---|---|
| 4, 17 | obě 100 % | obě 100 % | obě 6 % |
| 6, 12 | obě 100 % | obě 94 % | 0 % |
| 17, 6 | obě 100 % | obě 56 % (přední 56 %, zadní 100 %) | 0 % |

Dvě kola v různých částech slova se navzájem neruší: každé se najde ve své části se svým P.

**Nejslabší kolo, které test vidí:** kolo krokované po slově, které posune zadní (nebo přední) kus aspoň u poloviny slov, se najde vždy; u čtvrtiny slov napůl (P = 4 a 6) nebo skoro nikdy (P = 12 a 17); u desetiny nikdy. Kolo po řádku se v rukách najde, když posune první slovo každého řádku; při polovině řádků už ne.

## Rukopis

Nejlepší P od 2 do 40 a jeho skóre (práh 5). Slova: skládání, za lomítkem spektrum. „Písmeno“: nejvyšší skóre přes řádky začínající `y`, `d`, `s`, `o`, `q` (řady `ch` a `sh` mají 18 až 71 řádků a na skóre nestačí, stejně tak `s` u ruky 1).

| ruka | řada | přední kus | počet `e` | zadní kus |
|---|---|---|---|---|
| 1 | slova (8 152) | P 32: 2,2 / P 14: 1,4 | P 26: 2,0 / P 12: 3,0 | P 11: 2,1 / P 28: 1,1 |
| 1 | první slova řádků (1 064) | P 32: 1,6 | P 34: 2,1 | P 6: 3,7 |
| 1 | archy (28) | P 14: 0,9 | P 14: 0,1 | P 24: 0,9 |
| 1 | písmeno (4 řady) | | | nejvýš 2,8 (`d`, zadní kus, P 7) |
| 2 | slova (8 086) | P 30: 2,0 / P 7: 1,2 | P 28: 2,1 / P 40: 0,8 | P 36: 1,8 / P 21: 3,0 |
| 2 | první slova řádků (872) | P 16: 2,8 | P 32: 2,1 | P 15: 4,1 |
| 2 | archy (11) | P 2: −0,1 | P 8: 1,4 | P 8: 0,6 |
| 2 | písmeno (5 řad) | | | nejvýš 4,1 (`o`, zadní kus, P 4; 72 řádků) |
| 3 | slova (8 096) | P 34: 2,3 / P 31: 3,4 | P 34: 2,2 / P 24: 2,9 | P 7: 2,0 / P 19: 3,2 |
| 3 | první slova řádků (749) | P 26: 1,8 | P 38: 2,6 | P 18: 3,4 |
| 3 | archy (8) | P 5: 0,4 | P 4: 0,7 | P 5: 1,0 |
| 3 | písmeno (5 řad) | | | nejvýš 2,4 (`d`, zadní kus, P 5) |

Nic nepřejde práh a nejlepší P skáče bez řádu (32, 26, 11, 30, 28, 36, 34, 7 u slov). Tytéž hodnoty dává zamíchaný text (nejvýš 3,7 skládáním a 4,5 spektrem). Dvě nejvyšší čísla, 4,1 u prvních slov řádků ruky 2 a 4,1 u 72 řádků na `o`, stojí na různých P (15 a 4) a jsou ve stejné výšce jako nejvyšší kontroly.

**Kruh (kolo posouvané podle obsahu).** Osm nejčastějších hodnot kusu, kruhové pořadí nalezené na každém druhém archu, změřené na ostatních; míra je podíl přechodů mezi sousedními slovy o jedno nebo dvě místa po kruhu nad tím, co dají četnosti.

| | rukopis | zamíchané uvnitř archu | obliby dvojic bez kruhu, stejná vazba | zasazený krok u 25 % / 10 % / 5 % slov |
|---|---|---|---|---|
| ruka 1, přední kus | +0,055 | +0,011 ± 0,013 | +0,071 ± 0,021 (15 z 20 aspoň jako rukopis) | +0,196 / +0,084 / +0,073 |
| ruka 1, zadní kus | +0,003 | +0,008 ± 0,008 | +0,060 ± 0,018 (20 z 20) | +0,198 / +0,085 / +0,030 |
| ruka 2, přední kus | +0,084 | +0,008 ± 0,010 | +0,080 ± 0,028 (10 z 20) | +0,218 / +0,103 / +0,090 |
| ruka 2, zadní kus | +0,044 | +0,007 ± 0,008 | +0,049 ± 0,018 (11 z 20) | +0,189 / +0,077 / +0,047 |
| ruka 3, přední kus | +0,067 | +0,000 ± 0,012 | +0,089 ± 0,022 (14 z 20) | +0,204 / +0,106 / +0,071 |
| ruka 3, zadní kus | +0,057 | +0,007 ± 0,007 | +0,075 ± 0,018 (17 z 20) | +0,201 / +0,077 / +0,074 |

Rukopis je nad zamíchaným textem, ale přesně tam, kam ho dostanou náhodné obliby dvojic sousedních slov bez jakéhokoli kruhu (vazba sousedů 0,04 až 0,15 bitu, přední kus nese [šev](../../VLASTNOSTI.md#sev-mezi-slovy)). Je to stejný výsledek jako test T6 u začátků řádků: kruh se nepotvrdil, obliba dvojic stačí. Kolo, které by posunulo o krok aspoň čtvrtinu slov, by dalo +0,19 až +0,22, nad všemi oblibami (nejvýš +0,13); to je vyloučené.

## Grafy

![Skládání: zasazené kolo o 17 polohách na polovině slov, ruka 2 a zamíchaný text](../../images/stroje/periody_01_skladani.svg)

Vlevo nahoře svítí posuny 17, 34, 51 a další násobky, vpravo vyskočí P = 17 (13,6) a slabší P = 34. U ruky 2, jak je napsaná, a u zamíchaného textu je to šum kolem nuly.

![Spektrum: totéž jako periodogram](../../images/stroje/periody_02_spektrum.svg)

Zasazené kolo dělá čáry na 1/17, 2/17, 3/17, 4/17; rukopis i zamíchaný text jsou rovné.

## Co z toho plyne a meze

- **Kolo krokované po slově** s 4 až 17 polohami, které by řídilo přední nebo zadní kus aspoň u poloviny slov, v rukopisu není. Totéž pro dvě taková kola naráz. Slabší kolo (čtvrtina slov a míň) test vyloučit neumí.
- **Kolo krokované po řádku**, které by řídilo první slovo každého řádku, v rukopisu není (v rukách se najde vždy). Kolo, které řídí jen část řádků, test nevyloučí.
- **Kolo krokované po archu** test nerozhodne: archů je 28, 11 a 8. Proti pootočení kotouče po arších mluví jiná měření: pořadí oblíbenosti koncovek mezi archy drží (skupina (d) a test T1 v `docs/hypotezy_agenti/mechanismus.md`).
- **Kolo krokované jen na řádcích s jedním písmenem** test neuvidí: řad je 70 až 210 řádků a ani zasazené plné kolo se najde jen v 0 až 33 %.
- **Kolo posouvané podle obsahu** (kruh) se nepotvrdilo: krok po kruhu je stejný jako u oblib dvojic bez kruhu.
- Meze: P jen od 2 do 40 (kolo o víc polohách by se ukázalo jako pomalé kolísání a test ho nehledá); slova, která nepadnou do vzorce slova, se vynechávají (asi čtvrtina); pořadí archů je pořadí v přepisu, ne nutně pořadí psaní; zasazené kolo posouvá kus po kotouči sedmnácti nejčastějších hodnot o tolik míst, kolik ukazuje kolo, jiné druhy kola (náhodné pořadí na kotouči, kolo s výměnou kotouče) zkoušené nebyly.
