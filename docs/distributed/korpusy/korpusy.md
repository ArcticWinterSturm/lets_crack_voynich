# Korpusy: šest podob téhož textu a jedna studie

Druhý box [systému měření](../system.md). Přepis rukopisu (`data/ZL3b-n.txt`) se nikdy nepřepisuje. Všech 39 026 slov je v jedné tabulce `data/corpus/tokens.tsv`, každé na svém řádku s polohou a s tím, co z něj udělá která úprava. Korpus je pak jen seznam vrstev, které se zapnou. Sloupce tabulky a čtení z Pythonu popisuje [normalizovaný korpus](../../pozorovani/normalizovany_korpus.md).

## Krátce

| korpus | vrstvy | co se změní | slov odstavců B |
|---|---|---|---|
| jak je psán | jen bez nečitelných slov | nic; takhle četly všechny pokusy do 3. 10. | 23 084 |
| očištěný | šum, znaky navíc | pryč jsou slova se vzácným znakem a znak před prvním slovem řádku a odstavce | 22 873 |
| opatrně rozdělený | k tomu opatrný řez | slitá slova rozdělená tam, kde rukopis sám píše kus i zvlášť | víc o šestinu |
| volně rozdělený | k tomu volný řez | rozdělené každé slovo, které jde složit ze dvou slov vzorce | víc o čtvrtinu |
| rozdělený na samostatná slova | místo toho řez na slova, která stojí i sama | slovo mimo vzorec rozdělené, jen když je celé řetízkem slov psaných samostatně aspoň desetkrát | 25 695 |
| bucket korpus | řez na samostatná slova a kusy přilepené k sousedovi | každá jednotka jeden bucket: po řezu se kus bez jádra, který rukopis píše většinou slitě (`l`, `r`, `ol`, `o`, `d` …), přilepí k dalšímu slovu | 23 050 |
| rozdělený do konce (jen studie) | místo toho řez až do konce | každé slovo mimo vzorec rozdělené na slova vzorce | 29 629 |

Prvních šest je v systému měření. Stroje jsou změřené proti prvním pěti; proti bucket korpusu, který přibyl 6. 10. 2026, zatím ne. Sedmý má tabulku, ale stroje se proti němu nezkoušejí: [neobstál v kontrole](#rozdeleny-do-konce-jen-studie).

Ve všech se navíc slučují volné varianty znaků (`t`→`k`, `f`→`p`, `sh`→`ch`, `ii`→`i`), jak to dělaly staré skripty.

## Tytéž řádky ve všech podobách

Řádek f34v.6, ruka 2:

| korpus | text |
|---|---|
| jak je psán | `pchedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| očištěný | `chedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| opatrně rozdělený | `ched ar shear qokchdy qokees cheol y pchdaiin chedy l r ar ched ain` |
| volně rozdělený | `che dar shear qokchdy qokees cheol ypch daiin chedy l r ar che dain` |
| na samostatná slova | `chedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| bucket korpus | `chedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| do konce | `che dar shear qokchdy qokees cheol ypch daiin chedy l r ar che dain` |

Řádek f50r.4, ruka 2:

| korpus | text |
|---|---|
| jak je psán | `tchdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` |
| očištěný | `chdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` |
| opatrně rozdělený | `chdy qokas chedy qokchdy qokaiin or ar al ol keodaiin ol s` |
| volně rozdělený | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` |
| na samostatná slova | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ols` |
| bucket korpus | `chdy qokas chedy qokchdy qokaiin or ar alolkeo daiin ols` |
| do konce | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` |

Řádek f58v.20, ruka 3:

| korpus | text |
|---|---|
| jak je psán | `tolain ar ykeain qokeey otal chol okal ar chhty chkalarol` |
| očištěný | `olain ar ykeain qokeey otal chol okal ar chkalarol` |
| opatrně rozdělený | `ol ain ar ykeain qokeey otal chol okal ar chkal ar ol` |
| volně rozdělený | `ol ain ar ykeain qokeey otal chol okal ar chkalarol` |
| na samostatná slova | `olain ar ykeain qokeey otal chol okal ar chkal ar ol` |
| bucket korpus | `olain ar ykeain qokeey otal chol okal ar chkal arol` |
| do konce | `ol ain ar ykeain qokeey otal chol okal ar chkal ar ol` |

Na příkladech je vidět každá vrstva: `p` a `t` před prvním slovem zmizí, `chhty` vypadne jako šum, `alol` se rozdělí na `al ol`. A taky to, kde se podoby rozcházejí: opatrný řez dělí `chedar` na `ched ar`, volný na `che dar`, řez na samostatná slova ho nechá celé (`che` samo skoro nestojí) a `chkalarol`, které volný řez nechal, rozdělí na tři. Bucket korpus vychází z řezu na samostatná slova a kusy bez jádra lepí k sousedovi: `al ol keo` slepí do `alolkeo` (dopředu) a `ol` na konci řádku přilepí dozadu k `ar`.

## Jak je psán

Slova přepisu, jak je čte `q_marker.tokenize`: bez komentářů a značek, z dvojího čtení první možnost. Vynechají se jen slova s nečitelným znakem (308). Je to přesně text, který četly všechny pokusy před přestavbou, a test `tests/test_corpus.py` hlídá, že do slova.

## Očištěný

Dvě vrstvy.

**Šum přepisu.** Vynechá se slovo s nečitelným znakem (308) nebo se vzácným znakem a rozpadlou ligaturou (588): `g x v b j z u` a samostatné `c` nebo `h`. Dohromady 2,3 % slov.

**Znak navíc.** Před prvním slovem řádku a odstavce často stojí znak, po jehož odebrání zbyde běžné slovo.

- **Které znaky:** ty, které začínají první slovo řádku aspoň 1,5krát častěji než slovo uvnitř řádku. U řádku `s` (4,9krát), `y` (4,8krát), `t` (3,6krát), `p` (2,7krát), `d` (2,2krát). U odstavce `p` (93krát), `f` (18krát), `t` (13krát), `k` (3krát).
- **Kdy se sejme:** když zbytek slova stojí uvnitř řádků aspoň pětkrát a aspoň desetkrát častěji než celé slovo. `yshey` → `shey` (uvnitř řádků 263krát), `dchar` → `char`, `pcheol` → `cheol`.
- **Kolik:** 801 z 3 319 prvních slov řádku (24,1 %) a 324 ze 712 prvních slov odstavce (45,5 %).
- **Kontrola:** stejné pravidlo na druhém slově řádku zasáhne u 2,1 %. Tolik je planých zásahů.
- **Slabina:** sejme jen znak před běžným slovem. Znak před vzácným slovem zůstane.

## Opatrně rozdělený

K očištěnému se přidá řez slitých slov. Krátký kus (`l`, `ol`, `r`, `or`, `ar`, `al`, vzadu `aiin`, `dy`) se v rukopisu píše dohromady se sousedním slovem podle toho, který to je: `l` v 90 % případů, `ol` v 71 %, `ar` v 31 %. Opatrný řez rozdělí slovo mimo vzorec jen tehdy, když odříznutý kus rukopis jinde píše i zvlášť (aspoň v 5 % míst, kde se s takovým slovem potká).

- **Kolik:** 6 929 slov, tedy 17,9 %.
- **Kontrola:** na textech, kde jsou hranice známé, vrátí 85 až 90 % hranic na správné místo a 1,8 % slov řízne vedle.
- **Podrobně:** [rukopis s rozdělenými slitými slovy](../../pozorovani/odlity_korpus.md).

## Volně rozdělený

Místo opatrného řezu volný: rozdělí se každé slovo mimo vzorec, které jde složit ze dvou slov vzorce, v místě s nejkratším kusem.

- **Kolik:** 9 297 slov, tedy 24 %.
- **Kontrola:** 82 až 95 % hranic správně, ale 8,9 % slov řízne vedle. Na příkladech výš je to vidět (`she oky`, `che dar`).
- **K čemu je:** horní mez. Co drží i po volném řezu, není věc mezer.

## Rozdělený na samostatná slova

Opatrná mez toho, co může schovávat psaní mezer. Slovo, které nesedí do [vzorce slova](../../../VLASTNOSTI.md), se rozdělí jen tehdy, když je celé řetízkem slov, která rukopis píše samostatně aspoň desetkrát (takových slov je 408); bere se nejméně kusů a při shodě ty častější. Jinak zůstane celé. Na rozdíl od opatrného a volného řezu se nezastaví u dvou kusů.

- **Kolik:** 4 522 slov z 39 026; v textu odstavců 3 713 z 8 700 slov mimo vzorec.
- **Kontrola:** sousední slova vzorce slepená po dvou a po třech a rozdělená znovu. Po dvou vrátí správně 74,0 %, jinak rozdělí 9,3 %, celé nechá 12,0 % (4,7 % slepenců je samo slovem vzorce a nepozná se). Po třech 64,5 / 23,7 / 11,6 %.
- **U stroje:** slova, která stojí samostatně, se berou z textu stroje (aspoň desetkrát). Stroj, který kusy samostatně nepíše, se nerozdělí.
- **Obstál v kontrole se zamíchanými znaky, u slov jednou těsně:** rukopis má 54 % různých slov psaných jednou, čtyři texty beze slov 63 až 81 % ([krajní korpusy](../../pozorovani/krajni_korpusy.md)). Rukopis vedený cestou stroje má 60 %, protože slova stojící samostatně se pak berou jen z jeho 23 000 slov; stroj je tím v téhle míře o pár bodů zvýhodněný.

## Bucket korpus

Návrh RemoteFox z 6. 10. 2026 ([spis teorie kola](../../pozorovani/bucket_korpus.md#bucket-korpus-zadani-a-co-vyslo)): podoba, kde je každá jednotka právě jeden bucket začátek, jádro, koncovka. Jedno pravidlo, dva směry. Slovo ze dvou bucketů se rozdělí: bere se hotový řez na samostatná slova, nový se nepsal. Kus, který bucket není, se přilepí k sousedovi.

- **Co je kus:** slovo bez jádra (jen koncovka, jen začátek, nebo obojí), které rukopis píše s dalším slovem většinou dohromady: aspoň 20 míst, kde se to dá poznat, a víc než 50 % z nich slitě. Měří se jako v `docs/FAKTA.md` A17, ale pro každé slovo. Vyjde 12 kusů: `d` 98 %, `o` 95 %, `l` 89 %, `qo` 87 %, `r` 71 %, `s` 70 %, `ol` 68 %, `sol` 64 %, `sal` 55 %, `al` 55 %, `y` 52 %, `sor` 52 %. Slovy zůstávají `dal` 49 %, `qol` 47 %, `dy` 35 %, `or` 32 %, `ar` 29 %, `daiin` 2 %.
- **Kam se lepí:** dopředu, k další jednotce téhož [kusu psaní](#radky-prerusene-kresbou); víc kusů za sebou k témuž slovu; na konci řádku nebo před kresbou dozadu.
- **Kolik:** v textu odstavců 3 999 kusů slepených do 3 496 jednotek, z toho 2 194 přes mezeru a 1 302 uvnitř jednoho psaného slova (tam se jen vrací řez); 536 kusů šlo dozadu. Jednotek je 34 730; psaných slov 34 390, po řezu na samostatná slova 38 717.
- **Kontrola na textu se známými hranicemi** (slova vzorce slitá s podíly rukopisu, jako u opatrného řezu): 96,8 % pravých jednotek vrátí celých; ze slitých hranic najde 78,1 %, ze zvlášť psaných kusů přilepí 77,7 %, uvnitř pravého slova řízne u 0,33 % slov.
- **Plané zásahy:** kus stojí před dalším psaným slovem 1 794krát a vrstva je slepí; 652 z těch dvojic rukopis jako jedno slovo nepíše nikdy. Dvojici s kusem píše rukopis jinde dohromady v 64 %, dvojici se slovem bez jádra, které zůstává, ve 23 %. Kusy `al`, `sal`, `sol`, `sor` se v té kontrole chovají jako slova (17 až 40 %); práh je vzal těsně.
- **Obstál v kontrole se zamíchanými znaky:** rukopis od všech čtyř textů beze slov pozná 12 měr z 36 (očištěný text 11, opatrný řez 14, volný 16, na samostatná slova 14) a z jedenácti měr, které platí v očištěném textu, drží 9. Podíl slov psaných jednou v něm ale rukopis od slov losovaných podle dvou znaků neodliší (63 % proti 65 %), stejně jako v psaném a očištěném textu.
- **Podobá se psanému textu, ne řezům:** různých slov v 9 000 je 1 418 (psaný 1 732, na samostatná slova 906), návaznost slov 0,010 bitu (psaný 0,005, opatrný řez 0,031), čtyři nejčastější jádra 55 % slov (psaný 54 %, opatrný řez 70 %).
- **Stroj:** kusy se učí z textu stroje stejným měřením, slova stojící samostatně také. Stroje proti téhle podobě zatím změřené nejsou.
- **Kruh:** co je bucket, je model, na kterém podoba stojí. Jestli slovo bucket je, se na ní testovat nedá; dá se testovat to, co je mezi buckety (stav, pořadí, bity na jednotku).
- **Podrobně:** [bucket korpus](../../pozorovani/bucket_korpus.md), včetně toho, proč kusem není slovo s jádrem (`che`, `cho`) a co dělá práh.

## Rozdělený do konce (jen studie)

Horní mez: každé slovo mimo vzorec se rozdělí na slova vzorce, na nejméně kusů, při shodě na ty častější (pravidlo ze `scripts/archive/analysis/words_once.py`, test hlídá, že dává do slova totéž).

- **Kolik:** 10 668 slov; v textu odstavců všech 8 700 slov mimo vzorec.
- **Kontrola řezu:** slepená sousední slova vzorce vrátí po dvou správně v 93,7 %, po třech v 88,4 %.
- **Proč není korpusem měření:** po tomhle řezu vyjdou míry slovníku stejně pro rukopis a pro text, který má znaky uvnitř každého slova zamíchané, i pro slova losovaná znak po znaku. Podíl slov psaných jednou je 44,8 % u rukopisu a 42,5 až 45,5 % u čtyř textů bez slov. Řez drtí cokoli na týchž tisíc kusů. Našla to [recenze z 6. 10.](../../pozorovani/recenze_2026-10-06_b.md) a kontrola `scripts/archive/analysis/extreme_corpora.py earn` to potvrdila všemi 36 měrami ([krajní korpusy](../../pozorovani/krajni_korpusy.md)).
- **K čemu je:** vrstva `pieces` v tabulce zůstává a má [tabulku měr](tabulky.md); slouží jako mez pro míry, které nejsou o slovníku.

## Řádky přerušené kresbou

Každý řádek tabulky `data/corpus/tokens.tsv` má od 5. 10. čtyři další sloupce: `broken` (řádek přerušuje kresba), `part` (kolikátý kus psaní v řádku), `part_place` a `part_length` (místo slova v kusu a délka kusu). Kus psaní je řádek nebo část řádku po jedné straně kresby; za kresbou písař začíná znovu jako na začátku řádku.

- **Co se bere za přerušení:** značky `<->` (746 v textu odstavců) i `<~>` (6). Co je za značkou (kresba, díra, širší mezera), z přepisu poznat nejde.
- **Kolik:** z 4 130 řádků textu odstavců je přerušených 616, kusů psaní je 4 882. Byliny 33 % řádků (jazyk A) a 31 % (B), lázně 7 %, farmacie 10 %, recepty a stránky jen s textem 0 %.
- **Slovo rozdělené značkou:** na f34r.9 stojí `qod<->ar<->ch…`; čtenář z toho dělá tři slova ve třech kusech, jako starý čtenář přepisu. Kusů o jediném slově je 193 z 1 368 kusů přerušených řádků.
- **Kontrola sloupců:** první slovo za kresbou začíná na `d`, `y`, `s` (po glyfech, `sh` není `s`) ve 41,6 %, první slovo řádku mimo začátek odstavce ve 48,3 %, slovo uvnitř týchž řádků v 15,6 %; recenze z 6. 10. má jinou cestou 41,5 / 48,5 / 15,7 %.
- **Vzorky:** [tabulky](tabulky.md) mají tři vzorky navíc: B souvislý (řádky bez přerušení v receptech, na stránkách s textem a v lázních; 18 490 slov očištěného textu), A nepřerušené (7 627) a A přerušené (3 358).
- **Jen hutný text** (od 6. 10. 2026, k [bucket korpusu](#bucket-korpus)): čtyři další vzorky berou všechny řádky odstavců, které kresba nepřerušuje, na kterékoli stránce: hutné B (21 218 slov očištěného textu z 22 873) a hutný text rukou 1 / 2 / 3 (6 888 / 9 495 / 11 411 slov z 10 246 / 10 711 / 11 591). Ruce 1 tedy zůstanou dvě třetiny textu, ruce 3 skoro všechno. Je to výběr řádků, ne vrstva: každá podoba se dá měřit na celém textu i jen na hutném.

## Co se korpusem nestalo

**Mezery nalezené znovu.** Námět: mezery z řádku vyhodit a hranice slov najít ze samotného textu, aby srovnání nezáviselo na písařových mezerách ani na vzorci slova. Zkoušel se jeden předem zvolený model (slova losovaná nezávisle, nové slovo hláskované znak po znaku; `scripts/archive/analysis/found_spaces.py`). Podmínka pro korpus byla stanovená předem: na textech jazyků musí vrátit aspoň 85 % hranic a aspoň 85 % nalezených hranic musí být správně, jako opatrný řez. Na 76 textech (jeden z každé skupiny) vrátil 83 % hranic, ale správně bylo jen 48 % nalezených: řeže slova na kusy. Korpusem se proto nestal a zůstal jako studie ([krajní korpusy](../../pozorovani/krajni_korpusy.md)).

**Řádek jako proud znaků bez mezer** nemůže nést míry slov; je jen vstupem té studie.

## Co vrstvy udělají se slovníkem

Prvních 20 000 slov odstavců B:

| korpus | různých slov | z nich jednou | jednou ze všech slov |
|---|---|---|---|
| jak je psán | 3 342 | 65 % | 10,9 % |
| očištěný | 3 058 | 65 % | 9,9 % |
| opatrně rozdělený | 1 708 | 63 % | 5,4 % |
| volně rozdělený | 1 317 | 53 % | 3,5 % |
| na samostatná slova | 1 574 | 57 % | 4,5 % |
| bucket korpus | 2 582 | 63 % | 8,2 % |
| do konce (jen studie) | 989 | 41 % | 2,0 % |

## Co ještě není vrstva

Čtyři úpravy, které jsou samy hypotézou o tom, co písař dělal. Každá potřebuje vlastní kontrolu, než se stane korpusem (pátá, [bucket korpus](#bucket-korpus), je od 6. 10. 2026 postavená):

- **Konec řádku.** Poslední slovo řádku je psané jednou dvakrát častěji než slovo uvnitř. Může to být zkracování, když dochází místo. Od 5. 10. má korpus pro konec řádku pomocnou vrstvu `ends` (sloupce `end`, `restored`, `careful_restored`, `loose_restored` v `data/corpus/tokens.tsv`): poslední slovo řádku na `-m`, jehož tvar na `-r` nebo `-l` je uvnitř řádků běžný, označí, a jen v 15 případech z 381 rozhodne, který znak by tam byl. Do čtyř korpusů měření nepatří, protože není jisté, že se na konci řádku něco mění ([dokument](../../pozorovani/konec_radku_m.md), `docs/FAKTA.md` A30, A31).
- **Počet čárek.** `aiin` proti `aiiin`, `ee` proti `eee`. Může to být chyba v počítání tahů, ale taky to může nést obsah.
- **Pravopis ruky.** Ruka 1 píše `ain`, `or`, `cho`, kde ruce 2 a 3 píšou `aiin`, `ol`, `cheo`.
- **Začátek slova podle předchozího konce.** `k`, `ok` a `qok` se střídají podle toho, čím končí slovo před nimi.
