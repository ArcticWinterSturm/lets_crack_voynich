# 2026-11-01 wheel_rules

```toml
jmeno = "wheel_rules"
datum = 2026-11-01
rodina = ""
co = "Prstence 1 a 3 f57v jako přepisovací pravidla (RemoteFox 1. 11. večer, „teď fakt hledám random korelace“): čtyři testy jako jedna rodina, každý registrovaný přes box.control před rukopisem, Bonferroni 0,05/4 a Holm. (1) q jako pravidlo z qokar, (2) dvojice značek prstence 1 jako záměna X↔Y, (3) kam míří nožička 172 (popis), (4) p/f v prvním řádku odstavce."
otazka = "(1) Je q na začátku slova úplně určené jednotkou za o (pravidlo z jediného q kola, qokar), jen zčásti, nebo vůbec? (2) Stojí slova lišící se právě záměnou dvojice sousedních značek prstence 1 blízko sebe častěji než slova lišící se záměnou jiných písmen stejné četnosti? (3) Kam míří nožička 172 v každé čtvrtině a jak často text používá zamířenou položku? (4) Je p/f v prvním řádku odstavce častější než v ostatních řádcích i mimo první slovo?"
mira = "(1) slova na o / qo: I(Q;U), H(Q|U), I(Q;E|U), I(Q;L|U) v bitech (U jednotka za o, E poslední písmeno předchozího slova v řádku, L místo v řádku). (2) minimální dvojice typů slov (stejná délka, jedno místo, X proti Y); O = dvojice tokenů na jednom řádku (vedle: sousední řádky, stránka), E = očekávání při slovech zamíchaných ve stránce, rho = log((O+½)/(E+½)); z proti 15 dvojicím písmen nejbližší četnosti M; T = průměr z sedmi testovatelných dvojic prstence; hlavní: řádek bez prvního a posledního slova. (3) přímka napasovaná na inkoust tahu na skenu (vážená PCA tmavých pixelů v pásu ±4 px), prodloužená na prstenec 1 (ven) a 3 (dovnitř); u zamířené položky celé slovo, slova s jejím během písmen, kusy nejlevnějších rozkladů obálky (prstence 1, 3, 4), pořadí mezi položkami prstence. (4) log R, R = p/f na jednotku v prvním řádku odstavce / v ostatních řádcích, první slovo každého řádku vynechané."
nula = "(1) q zamíchané mezi slova na o téže stránky (I(Q;U)), téže stránky a téhož U (I(Q;E|U), I(Q;L|U)); H(Q|U) proti 1 999 textům psaným pravidlem. (2) falešná kola: dvojice prstence přenesené permutací písmen uvnitř pásem šesti písmen podobné četnosti (týž tvar, čtyři dvojice sdílejí o), 1 999 losů. (4) první řádek odstavce rozdaný na náhodný řádek téhož odstavce, 1 999 losů. Viděno = z rank ≥ 2,2414 (p ≤ 0,0125)."
kontrola = "(1) slova na o rukopisu s vlastním U, E, L a stránkou, q napsané znovu: pravidlo (q přesně před ok/ot, 4 % chyb) 20 z 20 viděno, zčásti (q pravděpodobnější před ok/ot a po -y) 20 z 20, náhodně s četností stránky 19 z 20 neviděno; H(Q|U): zčásti a náhodně 20 z 20 viděno, pravidlo 20 z 20 ne; E: zčásti 20 z 20, pravidlo a náhodně 20 z 20 ne. (2) na rukopisu zamíchaném ve stránce: dvojčata pro dvojice prstence ve 3 % řádků (4 % s chybou navíc) 20 z 20 viděno (T 3,44), slepá dvojčata pro sousedy podle četnosti a zamíchaný text 20 z 20 neviděno. (4) kniha: p/f vtažené do prvních řádků na poměr 1,5 viděno 20 z 20, rozházené 18 z 20 neviděno; jeho čtyři stránky: zasazené viděno jen 1 z 20 (kontrola neprošla, síla)."
skript = "scripts/analysis/kolo/wheel_rules.py"
skripty = ["scripts/analysis/kolo/wheel_rules.py", "scripts/box/wheel/envelope.py", "scripts/box/control/run.py"]
commit = "a47d1bf0"
verdikt = "zčásti"
vysledek = "(1) q není pravidlo jednotky za o (H(Q|U) 0,867 bitu proti 0,241 u zasazeného pravidla, p 0,0005), ale závisí na ní (I(Q;U) 0,114, nula 0,003, Holm 0,002) a navíc na konci předchozího slova (I(Q;E|U) 0,099 proti 0,021) a slabě na místě v řádku: zčásti. (2) Registrované pravidlo formálně drží (T 1,13, p 0,0035, Holm 0,007), ale nese ho jen pár jednopísmenných slov (l ~ o 26 na řádku proti 6,9): bez nich T 0,37, p 0,22, bez nejčastější minimální dvojice každé dvojice p 0,40, první půlka knihy p 0,10; jako přepisovací pravidlo slabé. (3) Nožička 172 míří ve čtvrtinách 1 až 4 na ofol (63°), dkals (140°; horní část tahu před zalomením na oty/pchchy, 149°), qokar (230°), saly (313°); popis, pořadí užití 7., 25., 1., 21. z 51 kusy. (4) p/f v prvním řádku odstavce i mimo první slovo platí: 39,5 proti 3,0 na tisíc jednotek, R 13, p 0,0005, ve všech sedmi sekcích; jeho čtyři stránky 60,4 proti 5,2, ale bez síly (nerozhodnuto)."
fakta = ["I253", "I254", "I255"]
soubory = ["wheel_rules_run.txt", "wheel_rules_summary.json"]
data_v_gitu = true
vyplneno = "ručně (agentka wheel_rules, 1. 11. 2026)"
```

**Otázka.** RemoteFox 1. 11. 2026 večer, doslova: „moje teorie původně byla že kolo 1 a 3 jsou přepisovací pravidla. a text na nich je možná jen návod jak je použít. jenže to že je tam jen jedno q a text přitom qo- dělá každou chvíli tohle krapet rozbíjí“; „já fakt nevím. můžeš pustit subagentku na testy. možná je to dané geometrií. například 172 v tomhle kvadrantu tou jednou nožičkou míří na qokar. možná vždycky míří na slovo co se používá nějak častěji nebo tak něco. v kvadrantu předtím je to zvláštní, protože ho kreslili a pak ho ohli aby nemířil na oty, ale dkals. ale nevidím nějak že by se dkals nebo jeho část nějak opakovala že. v prvním kvadrantu míří na sh nebo ofol.“ A hned: „teď fakt hledám random korelace, nevím.“ Proto čtyři testy jako jedna rodina: každý má předpověď a pravidlo verdiktu v registraci `box.control` před měřením rukopisu a práh viděno je po Bonferroniho korekci (p ≤ 0,05/4). Test 3 je jen popis, ale do korekce se počítá.

**Zdroj textu.** Text odstavců přes `box.sources`: jeho čtení, kde stránku přečetl (f49v, f58r, f66r, f85r1), jinde ZL. Je to 207 stránek, 750 odstavců, 4 130 řádků, 35 048 slov a 156 199 jednotek. Test 4 bere vedle i jeho čtyři stránky samotné (20 odstavců, 134 řádků, 1 135 slov), tytéž stránky v ZL, ZL všude a sekce podle `$I`. Abeceda kola: `sh` a `ch` jsou znaky kola, lavice s vysokým znakem je jednotka `^k ^t ^p ^f` a rodina `a` je rozepsaná na glyfy (`aiin` = `a i i n`, aby šly záměny jako `ain`/`air`). `k t p f` a `r s` se drží zvlášť. Bere se první čtení jednotky; jeho `{a|b}` a alternativy ZL ne. **Hranice odstavců:** `box.sources` je bere ze ZL (`corpus.paragraph_tokens`) i na jeho stránkách, jeho řádky se napárují po lokusu. V jeho souborech jsou hranice prázdné řádky („Prázdné řádky (hranice odstavců) nemaž“). Na f58r a f85r1 sedí bloky přesně na odstavce ZL. Na f49v a f66r jeho bloky navíc začínají řádky popisků a sloupců (lokus L: f49v.1, .27, .35; f66r.1, .16), a textové odstavce se shodují.

**Míra a nuly.** Viz hlavička a docstring skriptu. U testu 2 se dvojice `vs`/`ar` (dvoupísmenné značky) a `v`/`r` (`v` je v textu pod 100×) testovat nedají. Testovatelných je sedm: `a/r`, `d/o`, `f/o`, `k/o`, `l/m`, `l/o`, `s/y`. Srovnávací soubor je 169 dvojic písmen s M ≥ 200. Výběr dvojic stojí jen na četnosti, ne na místě. Proti triviální příčině (časté dvojice se zamění samy od sebe) chrání normalizace z na 15 dvojic nejbližší četnosti a nula z falešných kol téhož tvaru. Korelace rho s log M ve srovnávacím souboru je +0,14.

**Předpověď (v registraci před rukopisem).** (1) Závislost na U viděna, pravidlo zamítnuto, konec předchozího slova viděn (I160). (2) Agentka čekala „neviděno“ (I37, I76, I213). (4) Kniha viděna (P1, E13), jeho čtyři stránky asi bez síly. Změny po sondě (jen planty, bez řádku rukopisu) jsou v registraci (`changes`). U testu 2 je to nula z falešných kol místo náhodných sedmic (náhodné sedmice pustily 1 z 5 zamíchaných textů, protože dvojice prstence sdílejí `o`). Dále dvojčata ve 3 % místo 10 % řádků a planty na textu zamíchaném ve stránce (na rukopisu nesly jeho vlastní signál). U testu 1 nula pravidla s plným počtem losů.

**Výsledek.**

| test | míra | kontrola | rukopis | p (Holm) | verdikt |
|---|---|---|---|---|---|
| 1 závislost na U | I(Q;U) | prošla | 0,114 bitu, nula 0,003 ± 0,001 | 0,0005 (0,002) | **platí**, ruce 1 / 2 / 3 / 5: 0,112 / 0,164 / 0,107 / 0,146 |
| 1 pravidlo? | H(Q\|U) proti zasazenému pravidlu | prošla | 0,867 proti 0,241 ± 0,008 | 0,0005 | **q není pravidlo** (zbývá 88 % nejistoty) |
| 1 konec předchozího slova | I(Q;E\|U) | prošla | 0,099 proti 0,021 ± 0,001 | 0,0005 | platí (mimo rodinu) |
| 1 místo v řádku | I(Q;L\|U) | bez kontroly | 0,015 proti 0,006 | 0,0005 | vedle, malé |
| 2 dvojice prstence 1 | T, řádek, bez okrajových slov | prošla | T 1,13, nula 0,05 ± 0,41 | 0,0035 (0,007) | formálně drží, **post hoc nese jedna minimální dvojice, slabé** |
| 2 vedle | sousední řádky / stránka / s okrajovými slovy | – | 0,65 (p 0,048) / 0,06 (p 0,42) / 1,12 (p 0,0005) | – | vedle |
| 2 post hoc | bez jednopísmenných slov / bez nejčastější minimální dvojice / bez f102v2 / půlky | – | 0,37 (p 0,22) / 0,15 (p 0,40) / 1,05 (p 0,0025) / 0,81 (p 0,10) a 0,97 (p 0,0125) | – | neviděno bez jednopísmenných slov |
| 3 nožička 172 | popis | – | viz níž | – | bez verdiktu |
| 4 p/f, kniha | log R bez prvních slov řádků | prošla | 2,59 (R 13,3), nula 0,19 ± 0,09 | 0,0005 (0,002) | **platí** |
| 4 p/f, jeho 4 stránky | totéž | neprošla (zasazené 1,5× viděno 1 z 20) | 2,45 (R 11,6), nula 0,19 ± 0,48 | 0,0005 | nerozhodnuto (síla); směr i síla jako v knize |

**(1) `q` na skutečných slovech.** Ze slov s `q` jich 2,3 % nemá za `q` písmeno `o`. Ze slov na `qo` je 84,2 % před `o` + vysokým znakem a 13,5 % před `o` + ostatním. Mezi slovy na `o` má `q` 50,8 % slov s `o` + vysokým znakem (4 486 z 8 837) a 20,2 % slov s `o` + ostatním (717 z 3 556). Po rukách to je 1: 44,6 / 20,1 %, 2: 59,5 / 20,0 %, 3: 46,8 / 20,2 %, 5: 43,9 / 10,0 %. Po jednotce za `o`: `qok` 3 079 z 5 123 slov s `ok`, `qot` 1 099 z 2 959, `qol` 246 z 1 747, `qor` 29 z 570, `qop` 164 z 473, `qockh` 69 z 101. Pravidlo „před `ok`/`ot` vždy, jinde nikdy“ by dalo 100 % a 0 %; rukopis má 60 % a 37 % proti 14 % a 5 %. `q` se drží `ok`/`ot` (`qokar` má `ok`), ale je volitelné, a co ho ještě určuje, je konec předchozího slova (šev, I160) víc než místo v řádku.

**(2) Dvojice na skutečných slovech** (O na řádku / E): `l/o` 51 / 27,2 (z +2,38), `a/r` 3 / 0,3 (z +2,84), `k/o` 4 / 1,7, `d/o` 14 / 8,7, `l/m` 15 / 10,3, `s/y` 22 / 17,5, `f/o` 0 / 0,0. Nejčastější minimální dvojice jsou osamělé znaky: `l` ~ `o` 26 proti 6,9 (f1v.1 `kchsy chydaiin ol o l tchey char cfhar am`), `s` ~ `y` 14 proti 9,1 (f6v.4 `y shckhy ytchoy s os y dady …`), `a` ~ `r` 3 proti 0,2 (f108v.14 `… keear a ral olaiin …`), `d` ~ `o` 4 proti 1,3 (f13v.8 `… okchy o kald d y taiin`). Ze slov: `dal` ~ `dam` 5 proti 2,7 (f24r.16 `sham okeal dal dam dal`), `chal` ~ `cham` 2 proti 0,2 (f3r.4 `schey chor chal cham cham cho`), `lkaiin` ~ `okaiin` 6 proti 4,5, `ches` ~ `chey` 5 proti 3,3. Bez jednopísmenných slov kladný výsledek mizí (T 0,37, p 0,22). Stejně tak bez nejčastější minimální dvojice každé dvojice (p 0,40), a první půlka knihy ho nemá (p 0,10). Záměna X↔Y z prstence 1 tedy mezi blízkými slovy nevybočuje (souhlas s I76, I213). Vybočují jen řádky s osamělými znaky prstence 1 (`ol o l`, `s os y`). To je jiná otázka: post hoc, nepředpovězená, na skenu neověřená (rozdělená slova přepisu, nebo znaky samy).

**(3) Kam míří nožička 172.** Sken `data/scans/f57v.jpg`, střed `SCAN_CENTRE`. Tah vybraný okem, přímka napasovaná na inkoust, sklon od paprsku (+ = po směru hodin) a místo, kde prodloužení protne prstenec 1 (vnitřní hrana / střed pásu / vnější hrana):

| čtvrtina (pás) | 172 na řadě | sklon | prstenec 1 | ±5° sklonu | jeho čtení |
|---|---|---|---|---|---|
| 1 (místa 0–16) | 40,2–43,1° | +70,7° | 60,2° mezera `sh`/`ofol`, 63,3° `ofol`, 65,9° `ofol` | 60,5° mezera / 66,5° `ofol` | „sh nebo ofol“: sedí |
| 2 (místa 17–33) | 129,9–133,0° | +37,2° | 138,2 / 139,7 / 141,0° `dkals` | 138,5 / 141,0° `dkals` | „dkals“: sedí |
| 2, horní část tahu | | +64,3° | 146,3° `oty`, 149,1° `pchchy`, 151,6° `pchchy` | 146,9° `oty` / 151,7° `pchchy` | „kreslili a pak ho ohli, aby nemířil na oty“: horní část míří na hranici `oty`/`pchchy` |
| 2, dolní část tahu | | +13,8° | 134,6 / 135,1 / 135,6° `dkals` | `dkals` | |
| 3 (místa 34–50) | 215,2–218,4° | +53,0° | 227,3 / 229,6° `qokar`, 231,5° mezera `qokar`/`okal` | 227,9° `qokar` / 231,5° mezera | „qokar“: sedí |
| 4 (místa 51–67) | 297,3–300,0° | +58,6° | 310,6° mezera `v`/`saly`, 313,2 / 315,5° `saly` | 311,3° mezera / 315,3° `saly` | (nejmenoval) |

Všechny čtyři nožičky jdou ven a po směru hodin, 37° až 71° od paprsku. Dovnitř prodloužení míjí prstenec 3 ve čtvrtinách 1 a 4; ve čtvrtině 2 trefí `chedaiin` (120°), ve čtvrtině 3 `tchor` (183°) a `sh` (200°). Užití zamířených položek (pořadí mezi 51 položkami prstence 1 / mezi 30 slovy; 1 = nejvíc):

| položka | celé slovo | běh písmen | kusy nejlevnějších rozkladů |
|---|---|---|---|
| r1:18 `ofol` | 0 (44,5. / 25.) | 7 (34,5. / 16,5.) | 1 734 (7. / 7.) |
| r1:27 `dkals` | 0 (44,5. / 25.) | 0 (46,5. / 26.) | 498 (25. / 25.) |
| r1:39 `qokar` | 157 (8. / 3.) | 160 (25. / 7.) | 6 135 (1. / 1.) |
| r1:1 `saly` | 2 (35. / 18.) | 5 (36. / 18.) | 764 (21. / 21.) |

`qokar` je první v kusech triviálně: je to jediné `q` kola, takže každé slovo na `q` bere jeho kus. `dkals` text nepíše vůbec, ani jako běh (jeho „nevidím, že by se dkals nebo jeho část opakovala“ sedí). Čtyři body s rozptýleným pořadím (1., 7., 21., 25. v kusech) žádný vzorec „míří na častější slovo“ neukazují. Aby šlo něco tvrdit, musel by být cíl i míra pevně dané předem. Potom je při průměrném percentilu zamířených položek 0,75 potřeba asi 7 ukazatelů, při 0,65 asi 19, při 0,6 asi 42; na kole je znaků 172 čtyři.

**(4) `p`/`f` v prvním řádku.** Na tisíc jednotek (bez prvního slova řádku) je to v prvním řádku / v ostatních: kniha 39,5 / 3,0, jeho stránky 60,4 / 5,2, tytéž stránky v ZL 60,3 / 5,2 (jeho čtení `p`/`f` proti ZL nemění: 69 a 69). Po sekcích: A 26,7 / 2,9, B 30,9 / 2,0, C 35,3 / 5,3, H 51,3 / 3,9, P 36,7 / 0,8, S (recepty) 33,1 / 2,2, T 70,4 / 6,4; všude p ≤ 0,004. S prvními slovy řádků je log R 2,73. `p`/`f` tedy nese celý první řádek odstavce, ne jen první znak (E5). Pro teorii „první znak odstavce = nastavení kola“ to znamená, že nastavení by platilo pro celý první řádek. Nebo je první řádek psaný jinak celý (P1, P32: zčásti záměna `k`/`t` → `p`/`f`).

**Korekce na mnohonásobné testování.** Čtyři testy, α rodiny 0,05, na test 0,0125 (z rank ≥ 2,2414). Holm: 1 (závislost `q`) 0,002, 4 (p/f kniha) 0,002, 2 (dvojice) 0,007, 3 bez p. Všechny tři projdou i po korekci. U testu 2 ale verdikt po korekci shazuje post hoc rozklad: výsledek stojí na jednom typu slova (jednopísmenné tokeny), tedy přesně na tom, co zadání jmenuje jako znak chybně udělaného testu.

**Meze.**

- (1) Populace jsou slova na `o`/`qo` (2,3 % slov s `q`, kde za `q` není `o`, se nebere). Plug-in informace má posun (nula I(Q;E|U) 0,021), proto se srovnává jen s nulou téhož kódu. Zasazené pravidlo je jen „před `ok`/`ot`“; H(Q|U) 0,867 ale vylučuje jakékoli pravidlo z jednotky za `o` se 4 % chyb (pravidlo dá ~0,24).
- (2) Jen záměna na jednom místě slova stejné délky; záměny, které mění délku (`vs` ↔ `ar`), a `v` netestované. Místo ve slově se nedrží (`o`/`d` na začátku i uprostřed dohromady). Síla: viditelné 0,37 zasazeného (dvojčata ve 3 % řádků). Post hoc řádky jsou až po pohledu.
- (3) Tah je vybraný okem; ve čtvrtinách 1 a 4 je inkoust slabý, rozptyl kolmo na tah ±10° až ±11°. Ve čtvrtině 1 je nožička skoro tečná (71°), takže ±5° sklonu posune cíl o ±3° (`sh`/`ofol`). Přímka v rovině skenu, ne křivka v rozvinutých pásech.
- (4) Zasazený efekt je skromný (1,5×) a kniha je 13×; síla proti polovině plantu 0,44, rukopis ale leží 26 sd nad nulou. Jeho čtyři stránky na 1,5× sílu nemají.
- Čte se první čtení jednotky; jeho alternativy `{a|b}` a alternativy ZL ne.

**Co doplnila agentka (osy, ne pevná volba).** Populace slov na `o`/`qo`, třídy E (poslední písmeno předchozího slova) a L (místo v řádku). Zasazený mechanismus „zčásti“ s pravděpodobnostmi 0,85 / 0,65 / 0,25 / 0,10. Abeceda s rozepsanou rodinou `a` a lavicí jako vlastní jednotkou. Minimální dvojice jako záměna na jednom místě, řádek bez okrajových slov jako hlavní měřítko, 15 sousedů podle četnosti, pásma šesti písmen u falešných kol, dvojčata ve 3 % řádků. Nožička jako přímka z inkoustu a cíl ve středu pásu prstence 1. Tři míry užití položky. U testu 4 první slovo řádku vynechané a poměr plantu 1,5.

**Soubory.** `wheel_rules_run.txt` obsahuje banner zdrojů, šest registrací (pravidlo, předpověď, změny po sondě) a pak po testech tabulky kontrol, rukopisné řádky, verdikty, tabulku dvojic, příklady, nožičky, užití všech položek prstenců 1 a 3 a korekci rodiny. `wheel_rules_summary.json` obsahuje řádky rukopisu, kontroly, verdikty, čísla dvojic po měřítkách, cíle nožiček s užitím a Holma.
