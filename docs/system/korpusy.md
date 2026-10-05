# Korpusy: čtyři podoby téhož textu

První box [systému měření](../../SYSTEM.md). Přepis rukopisu (`data/ZL3b-n.txt`) se nikdy nepřepisuje. Všech 39 026 slov je v jedné tabulce `data/corpus/tokens.tsv`, každé na svém řádku s polohou a s tím, co z něj udělá která úprava. Korpus je pak jen seznam vrstev, které se zapnou. Sloupce tabulky a čtení z Pythonu popisuje [normalizovaný korpus](../pozorovani/normalizovany_korpus.md).

## Krátce

| korpus | vrstvy | co se změní | slov odstavců B |
|---|---|---|---|
| jak je psán | jen bez nečitelných slov | nic; takhle četly všechny pokusy do 3. 10. | 23 084 |
| očištěný | šum, znaky navíc | pryč jsou slova se vzácným znakem a znak před prvním slovem řádku a odstavce | 22 873 |
| opatrně rozdělený | k tomu opatrný řez | slitá slova rozdělená tam, kde rukopis sám píše kus i zvlášť | víc o šestinu |
| volně rozdělený | k tomu volný řez | rozdělené každé slovo, které jde složit ze dvou slov vzorce | víc o čtvrtinu |

Ve všech čtyřech se navíc slučují volné varianty znaků (`t`→`k`, `f`→`p`, `sh`→`ch`, `ii`→`i`), jak to dělaly staré skripty.

## Tytéž řádky ve čtyřech podobách

Řádek f34v.6, ruka 2:

| korpus | text |
|---|---|
| jak je psán | `pchedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| očištěný | `chedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` |
| opatrně rozdělený | `ched ar shear qokchdy qokees cheol y pchdaiin chedy l r ar ched ain` |
| volně rozdělený | `che dar shear qokchdy qokees cheol ypch daiin chedy l r ar che dain` |

Řádek f50r.4, ruka 2:

| korpus | text |
|---|---|
| jak je psán | `tchdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` |
| očištěný | `chdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` |
| opatrně rozdělený | `chdy qokas chedy qokchdy qokaiin or ar al ol keodaiin ol s` |
| volně rozdělený | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` |

Řádek f58v.20, ruka 3:

| korpus | text |
|---|---|
| jak je psán | `tolain ar ykeain qokeey otal chol okal ar chhty chkalarol` |
| očištěný | `olain ar ykeain qokeey otal chol okal ar chkalarol` |
| opatrně rozdělený | `ol ain ar ykeain qokeey otal chol okal ar chkal ar ol` |
| volně rozdělený | `ol ain ar ykeain qokeey otal chol okal ar chkalarol` |

Na příkladech je vidět každá vrstva: `p` a `t` před prvním slovem zmizí, `chhty` vypadne jako šum, `alol` se rozdělí na `al ol`. A taky to, kde se podoby rozcházejí: opatrný řez dělí `chedar` na `ched ar`, volný na `che dar`.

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
- **Podrobně:** [rukopis s rozdělenými slitými slovy](../pozorovani/odlity_korpus.md).

## Volně rozdělený

Místo opatrného řezu volný: rozdělí se každé slovo mimo vzorec, které jde složit ze dvou slov vzorce, v místě s nejkratším kusem.

- **Kolik:** 9 297 slov, tedy 24 %.
- **Kontrola:** 82 až 95 % hranic správně, ale 8,9 % slov řízne vedle. Na příkladech výš je to vidět (`she oky`, `che dar`).
- **K čemu je:** horní mez. Co drží i po volném řezu, není věc mezer.

## Co vrstvy udělají se slovníkem

Prvních 20 000 slov odstavců B:

| korpus | různých slov | z nich jednou | jednou ze všech slov |
|---|---|---|---|
| jak je psán | 3 342 | 65 % | 10,9 % |
| očištěný | 3 058 | 65 % | 9,9 % |
| opatrně rozdělený | 1 708 | 63 % | 5,4 % |
| volně rozdělený | 1 317 | 53 % | 3,5 % |

## Co ještě není vrstva

Čtyři úpravy, které jsou samy hypotézou o tom, co písař dělal. Každá potřebuje vlastní kontrolu, než se stane korpusem:

- **Konec řádku.** Poslední slovo řádku je psané jednou dvakrát častěji než slovo uvnitř. Může to být zkracování, když dochází místo. Od 5. 10. má korpus pro konec řádku pomocnou vrstvu `ends` (sloupce `end`, `restored`, `careful_restored`, `loose_restored` v `data/corpus/tokens.tsv`): poslední slovo řádku na `-m`, jehož tvar na `-r` nebo `-l` je uvnitř řádků běžný, označí, a jen v 15 případech z 381 rozhodne, který znak by tam byl. Do čtyř korpusů měření nepatří, protože není jisté, že se na konci řádku něco mění ([dokument](../pozorovani/konec_radku_m.md), `docs/FAKTA.md` A30, A31).
- **Počet čárek.** `aiin` proti `aiiin`, `ee` proti `eee`. Může to být chyba v počítání tahů, ale taky to může nést obsah.
- **Pravopis ruky.** Ruka 1 píše `ain`, `or`, `cho`, kde ruce 2 a 3 píšou `aiin`, `ol`, `cheo`.
- **Začátek slova podle předchozího konce.** `k`, `ok` a `qok` se střídají podle toho, čím končí slovo před nimi.
