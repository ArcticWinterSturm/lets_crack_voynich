# Načtení pro agenta

Co má agent přečíst, než začne v projektu pracovat, a základní data, aby nemusel číst velké dokumenty celé. Stav k 13. 10. 2026.

## Postup

1. Tenhle soubor celý.
2. [`KARTA.md`](KARTA.md): axiomy, abeceda, stroj, text v číslech, co je vyloučeno.
3. [`remotefox_sifra_zjisteni.md`](remotefox_sifra_zjisteni.md): pracovní obraz stroje a slovníček (nula, z, bit, šev, rám, třída slova).
4. [`ZMENY.md`](ZMENY.md), oddíl „Právě se dělá“ a poslední den; [`TODO.md`](TODO.md).
5. `RELACE.md`: jen tabulka „Kdo teď co drží“ a oddíl „Společné, co se změnilo pod rukama“; zapsat se.

Dohromady asi 60 kB. Pravidla práce (protokol zápisu, měření, git) jsou ve skillu `voynich`.

## Co nečíst celé

| soubor | velikost | jak z něj brát |
|---|---|---|
| [`remotefox_analyza_kola.md`](remotefox_analyza_kola.md) | 272 kB | živý dokument RemoteFox, bude z něj článek. Číst oddíl podle kotvy z tabulky níž; celý jen při práci přímo na něm. Psát do něj jen na pokyn RemoteFox |
| [`remotefox_abeceda.md`](remotefox_abeceda.md) | 43 kB | kanon abecedy; shrnutí je v `KARTA.md`, oddíl znaku podle kotvy (`#a`, `#sh`, `#169` …) |
| `remotefox_analyza_kola_pokusy.md`, `remotefox_analyza_spojeni_dokumentu.md`, `EXPERIMENTY.md` | 55 až 125 kB | zápisy pokusů zkrácené na data (výsledek, čísla, meze, soubory); hledat podle nadpisu nebo kódu FAKTA, plné znění pod stejným nadpisem v `docs/archiv/<jméno>_2026-10-13.md` |
| `docs/FAKTA.md` | 284 kB | `grep '^| I90 '` podle kódu řádku |
| `docs/log.md`, `docs/hypotezy_agenti/mechanismus.md`, `docs/archiv/` | 280 až 770 kB | jen grep |

## Kolo f57v a list f66r v datech

Zdroje: `remotefox_analyza_kola.md`, `scripts/f57v_reading.py` (položky z `data/f57v_prstence.tsv`).

### Stavba kola

- Čtyři prstence zvenku dovnitř, čte se po směru hodin (0° nahoře); uprostřed čtyři postavy a osm nápisů; vně kola jediné slovo `dairal` (317°).
- Prstenec 1: 51 položek (slova a značky). Prstenec 2: řada 17 znaků čtyřikrát (68). Prstenec 3: 31 položek. Prstenec 4: 35 položek, nejdřív znaky, ke konci slova.
- Čtvrtina = jedna kopie řady; 1 je nahoře, číslují se po směru. Začátek vyznačuje nakreslená čára (299° až 309°: největší mezera v prstencích 1, 3, 4).
- Prstence 1 a 3 tvoří smyčku: 3 končí `v`, 1 začíná `v`; 1 končí `saiin`, 3 začíná `daiin`.
- Dvě kola po dvou pásech (RemoteFox, 10. 10., bere ji za danou): vnější kolo (prstenec 1 + řada) stojí a čte se na něm; vnitřní kolo (prstence 3 + 4 + střed) se točí jedním kusem a začíná se jím zespodu. Řada je čtyřikrát, aby vnitřní kolo mělo s čím lícovat. Pásů je sedm, psaný každý druhý.
- Střed: čtyři nápisy obloukem a čtyři paprskem (57°, 135°, 224°, 334°); `ocfhor okear` jsou dvě slova, tedy devět slov.
- Slova kola: 60 různých (23 jen tady, 11 jinde nejvýš pětkrát, 26 běžných); stránka jinde píše 65 slov.

### Položky v našem čtení

Značky (samostatné znaky, běh značek za sebou v jedné závorce) jsou v hranatých závorkách, analýza je píše tučně; slova jsou bez závorky. 169 až 172 jsou čísla znaků z přepisu. Řádek bloku = čtvrtina.

Prstenec 1 (51):
```
[v] saly soeos [vs ar] okees [o d] soefchees [l m] sos okey defo [f o]
rkedam [sh] ofol sar ddal yty [s y] daiir otey dshdy
dkals oty pchchy [a r] opaiin dal karody [v r] okeey daram
qokar okal okal [d o l] shkeal dydas [o k] sher saiin
```
Řada sedmnácti (prstenec 2), místa 1 až 17:
```
 1 o    2 l    3 d    4 r    5 v    6 x    7 k    8 m    9 f/p   10 169v
11 t   12 r?  13 170  14 171  15 y   16 e   17 172
```
Čtyři kopie se liší jen na místě 9: `f` v kopiích 1 a 2, `p` ve 3 a 4. Místo 16 čteme `e` ve všech čtyřech (přepis `I` v kopii 1, `c` ve 2 až 4). `169v` jsou dva znaky, 169 a `v`. Místo 12 čteme `r`, ale RemoteFox ho za `r` ani `s` nemá („orotovaná 2“); nejisté.

Prstenec 3 (31):
```
daiin otey ofchey shes [o d] okeeod [l o] lkeeol
dkedar [yf] aros [s y] chedaiin [k] chety
[x] deeodal [vo] tchor [sh] kedar
dal [172] daiin aiin otal daro [v]
```
Prstenec 4 (35), v pořadí analýzy od `v` (v tabulce skriptu stojí `o` první, na 298,85°):
```
[v l r m] aiin [d 170 e f s y l]
[k x l r 171] ar [o r? y t l]
[s d y] dar teodar otodal
sheky oteeody [x s l o]
```
`ar` je zde slovo (v prvním prstenci značka); `r?` (103,95°) je nejisté jako místo 12 řady.

Střed (osm nápisů; čísla jsou čtvrtiny podle hypotézy o přechodovém grafu):
```
oblouk: otodaram (1-2)  oparairdly (2-3)  olkeedal (3-4)  otardaly (4-1)
paprsek: arkaldy (1 do 3)  aralarar (2 do 4)  okeely (3 do 1)  ocfhor okear (4 do 2)
```
Skript a stránka se v položkách neliší, jen v zápisu: tsv má `@169;v`, `@170;` až `@172;`, `ch'`, `eeety`, `ara?arar`, které skript přečte přes `READ` a `CENTRE`.

### Kde čteme kolo jinak než přepis

| místo | přepis | naše čtení |
|---|---|---|
| prstenec 1, začátek | `sal`, `y` | `saly`, jedno slovo (stojí ve sloupci f66r; I85) |
| prstenec 1, začátek | `vs`, `ar` jako slova | značky `vs ar`, za nimi `okees` |
| prstenec 1 | `dy`, `das` | `dydas` (mezi nimi 0,75°, kolem 1,8° a 2,25°) |
| prstenec 1, konec | `s`, `aiin` | `saiin` (mezi nimi 0,15°) |
| prstenec 1, značka za `soefchees l` (11,6° až 13,9°) | `g` | `m` |
| prstenec 3 | `yf`, `vo` jako slova | značky; `vo` nejspíš `v` a smyčka znaku 169 obráceně |
| prstenec 3 | `{ch'}` | `sh` (lavice a krátká čárka místo háčku) |
| střed | `ara?arar` | `aralarar` |
| řada, místo 16, 1. čtvrtina | `I` | `e` (ujetá ruka) |
| řada, místo 16 ve 2. až 4. čtvrtině; prstenec 4, 1. čtvrtina (7,7° až 12,35°); f66r, sloupec, znak 22 | `c` | `e` |
| prstenec 4, 2. čtvrtina (111° až 115°) | `[a:?]` | `y` |
| řada, místo 12 ve všech čtvrtinách; prstenec 4 (104° až 108°) | `r` | `r?` (nejisté) |
| prstenec 3 (131° až 142°) | `eeety` | `chety` |

### Pět znaků jen tady

- `v`: 15×. Na f57v 14× (řada místo 5, 4×; vedle 169, 4×; prstenec 1: `v`, `vs`, `v r`; prstenec 3: `vo` a na konci; prstenec 4 1×, přepis váhá `[v:a]`); mimo kolo f3r řádek 9 `vor` (nejisté). Na f66r není.
- 169: 5×, f57v 4× (řada místo 10, vždy těsně u `v`), f66r 1× (sloupec); podle našeho čtení ještě jednou ve třetím prstenci (`vo`).
- 170: 5×, jen f57v: řada místo 13 (4×), prstenec 4 nahoře (1×, vedle `169v`).
- 171: 5×, jen f57v: řada místo 14 (4×), prstenec 4 (1×, pod `m` řady).
- 172: 6×, f57v 5× (řada místo 17, 4×; prstenec 3, 4. čtvrtina, pod `v` řady), f66r 1× (sloupec; 195 je podle RemoteFox 172).

### List f66r

- Druhá půlka téhož archu jako f57v; podle hlavičky přepisu psala kolo ruka 1, list f66 ruka 5.
- Zleva: sloupec 15 slov (`rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral`), sloupec 34 samostatných znaků (jeden před každým řádkem; 34 = 2 × 17), vpravo text.
- Sloupec znaků: `y o s sh y d o f 169 x air d sh y f f y o d s f e 172 x t o 195 l r t o x p d`. 27 z 34 je z řady na kole. Nad 169 stojí `f`, nad 172 `e`, jako v řadě; za oběma číslovanými znaky `x`. `v`, 170, 171 a `m` ve sloupci nejsou.
- Text (přepis z papíru, RemoteFox 11. 10.): 32 číslovaných řádků po 3 až 11 slovech, dva znaky sloupce bez textu; odstavce začínají řádky 1, 14, 18 (`|p|`). Stojí v něm `dairal` (f66r.68); `saly` a `saiin` jsou ve sloupci slov i na kole.
- Kresba v levém dolním rohu: ležící postava, dva nestejné kruhy (menší 0,71 průměru většího), válec; nápis písmem knihy `otcheo,daiin chty ykees,chem`, šipka, pod ní latinkou `u en mue clef` (hypotéza RemoteFox, jisté jen `mue clef`).
- Souvislost s kolem: sloupec slov proti 4. prstenci 8 z 15, není nález (I70); blíž kolu než vzácná slova knihy jen dvě trojice a `saiin` (I84); sloupec znaků I71; slovník znak a slovo slabý (I25).

### Rejstřík analýzy

Dlouhé nadpisy jsou v odkazech zkrácené.

| oddíl | o čem je | stav |
|---|---|---|
| [Kolo na skenu a v přepisu](remotefox_analyza_kola.md#kolo-na-skenu-a-v-prepisu) | tři obrázky kola | čtení ze skenu |
| [Kde čteme kolo jinak než přepis](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis) | 13 míst, kde čteme jinak než ZL | čtení ze skenu |
| [Šestnáctý znak řady](remotefox_analyza_kola.md#sestnacty-znak-rady-ve-vsech-ctyrech-ctvrtinach) | `I` a tři `c` čteme `e` | čtení ze skenu |
| [Znak `ch'` je `sh`](remotefox_analyza_kola.md#znak-ktery-prepis-vede-jako-ch-je-sh) | `{ch'}` čteme `sh` | čtení ze skenu |
| [Prstence 2 a 4: znaky](remotefox_analyza_kola.md#prstence-2-a-4-znaky) | úvod | čtení ze skenu |
| [Druhý prstenec: řada sedmnácti](remotefox_analyza_kola.md#druhy-prstenec-rada-sedmnacti) | řada ×4; `v` jako separátor nebo zobáček; začátek a konec se střídají | hypotéza |
| [Čtvrtý prstenec: celý text](remotefox_analyza_kola.md#ctvrty-prstenec-cely-text) | 35 položek ve čtvrtinách 12, 11, 6, 6 | čtení ze skenu |
| [Jak leží proti sobě](remotefox_analyza_kola.md#jak-lezi-proti-sobe) | prstence 2 a 4 narovnané | čtení ze skenu |
| [Prstence 1 a 3: rewrite rules](remotefox_analyza_kola.md#prstence-1-a-3-rewrite-rules) | sada rewrite rules, `dairal` je začátek | hypotéza |
| [Začátek, vně kruhu](remotefox_analyza_kola.md#zacatek-vne-kruhu) | `dairal`, v knize 5× | čtení ze skenu |
| [Prstenec 1 (vnější)](remotefox_analyza_kola.md#prstenec-1-vnejsi) | položky | čtení ze skenu |
| [Prstenec 3](remotefox_analyza_kola.md#prstenec-3) | položky | čtení ze skenu |
| [Co k tomu říká měření](remotefox_analyza_kola.md#co-k-tomu-rika-mereni) | `dairal` 317°; skupiny značek po 2 až 3 | změřeno |
| [Hypotéza: prstence ukazují rámy…](remotefox_analyza_kola.md#hypoteza-prstence-ukazuji-ramy-kolem-jednoho-jadra-a-dvojice-znacek-je-ram-napsany-zvlast) | jedno jádro v rámech `o…od`, `l…ol`, `s…s`; neměřená | hypotéza |
| [Spoj prstenců 1 a 3](remotefox_analyza_kola.md#spoj-prstencu-1-a-3) | smyčka `v`/`v`, `saiin`/`daiin`; 1 z 1 643 (I67) | změřeno |
| [Dva příklady pravidla](remotefox_analyza_kola.md#dva-priklady-pravidla) | z 15 skupin sedí jen `o d` a `l o`, náhodou 1 ze 200; čtyři příklady po řadě (I68) | změřeno |
| [Poznámka k hypotézám 3 a 4…](remotefox_analyza_kola.md#poznamka-k-hypotezam-3-a-4-jeden-priklad-sedi-popredu-druhy-pozpatku) | `o d` sedí popředu, `l o` pozpátku | otevřené |
| [Značky a slovo jako příklad pravidla](remotefox_analyza_kola.md#znacky-a-slovo-jako-priklad-pravidla) | skupina značek + slovo sedí na tabulku švu: 12 z 14 (I90) | změřeno |
| [Směr čtení](remotefox_analyza_kola.md#smer-cteni) | zprava doleva ne (I69) | změřeno |
| [Pět znaků, které jsou jen tady](remotefox_analyza_kola.md#pet-znaku-ktere-jsou-v-celem-rukopisu-jen-tady) | `v`, 169 až 172, počty a místa | změřeno |
| [Slova kola…](remotefox_analyza_kola.md#slova-kola-ktera-jsou-jen-tady-a-ktera-i-jinde) | 60 různých slov: 23 jen tady, 11 nejvýš 5×, 26 běžných | změřeno |
| [Slova, která jsou jen tady](remotefox_analyza_kola.md#slova-ktera-jsou-jen-tady) | 23 slov | změřeno |
| [Slova nejvýš pětkrát jinde](remotefox_analyza_kola.md#slova-ktera-jinde-stoji-nejvys-petkrat) | 11 slov | změřeno |
| [Běžná slova](remotefox_analyza_kola.md#bezna-slova) | 26 slov | změřeno |
| [Kde stojí `dairal`](remotefox_analyza_kola.md#kde-stoji-dairal) | odstavec neotvírá, řádek 2 ze 3 | změřeno |
| [Kde se slova scházejí](remotefox_analyza_kola.md#na-kterych-strankach-se-vzacna-slova-kola-schazeji) | kruhové stránky; nula špatná | otevřené |
| [Střed: čtyři postavy a osm nápisů](remotefox_analyza_kola.md#stred-ctyri-postavy-a-osm-napisu) | střed říká, kdy použít které pravidlo | hypotéza |
| [Ruce postav a hranice čtvrtin](remotefox_analyza_kola.md#ruce-postav-a-hranice-ctvrtin) | kam ukazují ruce; nejisté | čtení ze skenu |
| [Čtyři čtvrtiny a čára na začátku](remotefox_analyza_kola.md#ctyri-ctvrtiny-a-cara-na-zacatku) | hranice čtvrtin, nakreslená čára | čtení ze skenu |
| [Přechodový graf středu](remotefox_analyza_kola.md#prechodovy-graf-stredu) | 4 stavy, 8 přechodů | hypotéza |
| [Čtvrtiny narovnané do řádků](remotefox_analyza_kola.md#ctvrtiny-narovnane-do-radku) | čtyři obrázky čtvrtin | čtení ze skenu |
| [Grafické vztahy v kole](remotefox_analyza_kola.md#graficke-vztahy-v-kole) | úvod: čáry a polohy, bez výkladu | čtení ze skenu |
| [Stejná slova](remotefox_analyza_kola.md#stejna-slova) | 6 slov po dvou výskytech | čtení ze skenu |
| [Slova uvnitř delších slov](remotefox_analyza_kola.md#slova-uvnitr-delsich-slov) | 7 slov, 35 dvojic | čtení ze skenu |
| [Ruce a pohledy postav](remotefox_analyza_kola.md#ruce-a-pohledy-postav) | pohledy dávají řetěz 1→2→3→4→3 | čtení ze skenu |
| [Čáry ze středu skrz nápisy](remotefox_analyza_kola.md#cary-ze-stredu-skrz-napisy) | čáry na 57°, 135°, 226°, 327° | čtení ze skenu |
| [Čáry ze středu do každého `v`](remotefox_analyza_kola.md#cary-ze-stredu-do-kazdeho-v) | 14 `v`; shody tolik, kolik dá náhoda | změřeno |
| [Loukotě](remotefox_analyza_kola.md#loukote-co-lezi-pod-kterym-znakem-rady) | loukoť padne na slovo 41 a 37 z 68 | změřeno |
| [Čáry do znaků jen na kole](remotefox_analyza_kola.md#cary-ze-stredu-do-znaku-ktere-jsou-jen-na-kole) | výskyty 171, 169, 170, 172 | čtení ze skenu |
| [Sémantické teorie](remotefox_analyza_kola.md#semanticke-teorie) | úvod | hypotéza |
| [`v` jako šipka](remotefox_analyza_kola.md#v-jako-sipka) | stříška ukazuje ven | hypotéza |
| [`dairal` jako vsuvka](remotefox_analyza_kola.md#dairal-jako-vsuvka) | slovo nad prstenec; pět slov u čáry | hypotéza |
| [`v` jako proměnná](remotefox_analyza_kola.md#v-jako-promenna) | páry `vs`, `v r`, `vo` | hypotéza |
| [Čím je psané kolo samo](remotefox_analyza_kola.md#cim-je-psane-kolo-samo) | stavěná jako slova knihy, 41 z 65 v knize (I88, I89) | změřeno |
| [Kolo jako dvě kola po dvou pásech](remotefox_analyza_kola.md#kolo-jako-dve-kola-po-dvou-pasech) | řez 0,66 až 0,74 vs 0,71 na kresbě; začíná se zespodu | hypotéza |
| [Substituční pravidla jako inverze…](remotefox_analyza_kola.md#substitucni-pravidla-jako-inverze-co-bylo-nahrazeno-v-textu-neni) | 14 z 16 slov, která kniha nepíše, stojí u značek | hypotéza |
| [Šifrovací teorie](remotefox_analyza_kola.md#sifrovaci-teorie) | úvod | otevřené |
| [Využití `x`](remotefox_analyza_kola.md#vyuziti-x) | otázka, proč je `x` v ciphertextu málo | otevřené |
| [List naproti kolu: f66r](remotefox_analyza_kola.md#list-naproti-kolu-f66r) | sloupec 34 znaků, 15 slov | čtení ze skenu |
| [Přepis listu a co na něm stojí](remotefox_analyza_kola.md#prepis-listu-a-co-na-nem-stoji) | přepis z papíru | čtení ze skenu |
| [Nápis latinkou `u en mue clef`](remotefox_analyza_kola.md#napis-latinkou-u-kresby-dvou-kol-na-f66r-u-en-mue-clef) | starofrancouzsky; jisté jen `mue clef` | hypotéza |
| [Slova sloupce otočená](remotefox_analyza_kola.md#slova-sloupce-otocena) | 15 slov čtyřikrát otočených | čtení ze skenu |
| [Sloupec slov jde po čtvrtém prstenci](remotefox_analyza_kola.md#sloupec-slov-jde-po-ctvrtem-prstenci) | 8 z 15, po kontrole není nález (19 ze 300; I70) | změřeno |
| [Číslované znaky na listu a na kole](remotefox_analyza_kola.md#cislovane-znaky-na-listu-a-na-kole) | `169v` jsou dva znaky; 195 je 172 (I71) | čtení ze skenu |
| [Slova sloupce spojená s kolem](remotefox_analyza_kola.md#slova-sloupce-spojena-s-kolem) | dvě trojice, `saly`, `saiin`; jinak ne (I84) | změřeno |
| [Slova sloupce po částech](remotefox_analyza_kola.md#slova-sloupce-po-castech) | části slov a kde stojí na kole | čtení ze skenu |
| [Co není ověřené](remotefox_analyza_kola.md#co-neni-overene) | f66r je první čtení, neměřeno | otevřené |
| [List f49v: sloupec před řádky](remotefox_analyza_kola.md#list-f49v-sloupec-pred-radky-a-v-nem-rada-peti) | šestice `p o r y e ɔ` třikrát | změřeno |
| [Co na něm stojí](remotefox_analyza_kola.md#co-na-nem-stoji-2) | f49v: společné tvary s kolem, pořadí ne (E22) | změřeno |
| [List f76r](remotefox_analyza_kola.md#list-f76r-devet-znaku-vedle-dlouheho-odstavce) | 9 znaků u řádků odstavce | otevřené |
| [Co o kole a sloupcích říká literatura](remotefox_analyza_kola.md#co-o-kole-a-sloupcich-rika-literatura) | Tiltman, D'Imperio, Brumbaugh, Stolfi | čtení ze skenu |
| [Hypotézy k ověření](remotefox_analyza_kola.md#hypotezy-k-overeni) | 10 hypotéz | hypotéza |
| [Popisky jako hlavní opora](remotefox_analyza_kola.md#popisky-jako-hlavni-opora) | stejné slovo u různých věcí (I28) | hypotéza |
| [Proč víc kol nestačí…](remotefox_analyza_kola.md#proc-vic-kol-nestaci-a-co-rikaji-caste-tvary) | stav schová pořadí, četnosti ne | hypotéza |
| [Šifra není neefektivní](remotefox_analyza_kola.md#sifra-neni-neefektivni) | 87 % popisků jedno slovo (I1) | hypotéza |
| [Co je v hypotéze ještě otevřené](remotefox_analyza_kola.md#co-je-v-hypoteze-jeste-otevrene) | šest děr | otevřené |
| [Jiná vysvětlení týchž věcí](remotefox_analyza_kola.md#jina-vysvetleni-tychz-veci) | alternativy | otevřené |
| [Co by teorii kola rozhodlo](remotefox_analyza_kola.md#co-by-teorii-kola-rozhodlo) | 11 testů (viz níž) | otevřené |
| [Co by teorie kola vysvětlila](remotefox_analyza_kola.md#co-by-teorie-kola-v-rukopisu-vysvetlila) | pět částí | hypotéza |
| [Znak na začátku slova a zdvojení](remotefox_analyza_kola.md#znak-na-zacatku-slova-a-zdvojeni) | zdvojení začátku platí pro `o`, `s` (I47) | změřeno |
| [Sloupec `p o r y e ɔ` na f49v](remotefox_analyza_kola.md#sloupec-p-o-r-y-e-na-f49v-je-to-zapsane-nastaveni) | zapsané nastavení po cyklu šesti? | hypotéza |
| [Hypotézy z prohlídky skenu](remotefox_analyza_kola.md#hypotezy-z-prohlidky-skenu) | 5 hypotéz Claude | hypotéza |
| [Co už je změřeno a proč to teorii netestuje](remotefox_analyza_kola.md#co-uz-je-zmereno-a-proc-to-teorii-jako-celek-netestuje) | vrstvy padly, celek neměřen | změřeno |
| [Otevřené otázky o kole a sloupcích](remotefox_analyza_kola.md#otevrene-otazky-o-kole-a-sloupcich) | 12 otázek | otevřené |
| [Co je změřeno](remotefox_analyza_kola.md#co-je-zmereno) | úvod: skoro vše „ne“ nebo „slabé“ | změřeno |
| [Listy, značky a text vedle nich](remotefox_analyza_kola.md#listy-znacky-a-text-vedle-nich) | E17 až E22, I23 až I25, I31 až I73 | změřeno |
| [Stroje a kola](remotefox_analyza_kola.md#stroje-a-kola) | I32 až I58, F22 až F30 | změřeno |
| [Znak navíc a sloupec na f49v](remotefox_analyza_kola.md#znak-navic-na-zacatku-radku-a-sloupec-na-f49v) | A21 až A35, E20, E21, I46 až I59 | změřeno |
| [Co se nepotvrdilo a co jsme stáhly](remotefox_analyza_kola.md#co-se-nepotvrdilo-a-co-jsme-stahly) | seznam stažených čtení | staženo |

### Změřeno, staženo, co by rozhodlo

Změřeno:
- Řada sedmnácti ×4, liší se jen místo 9; `q`, `ch`, `sh`, `n` v ní nejsou, `e` ano (I7).
- Prstence nejsou zarovnané; stejné slovo proti téže značce ve dvou čtvrtinách 0 ze 102 (I23, I24). Spoj prstenců 1 a 3: 1 z 1 643 (I67). Směr čtení: 31 z 48 popředu, 1 pozpátku (I69).
- Dva příklady pravidla: z 15 skupin jen `o d` a `l o`, náhodou 1 ze 200 (I68). Skupina značek + slovo sedí na tabulku švu u 12 z 14 skupin (I90).
- Poslední značka skupiny patří k prvnímu znaku slova za ní, +0,49 až +0,87 bitu, nesou to čtyři položky (I38, výstraha).
- Značky stojí před dlouhými slovy: 4,85 proti 3,73 znaku, náhodou 0,10 %; 75 % značek je z řady, 83 % z prvních sedmi míst (I31).
- Znaky prstenců 2 a 4 = znaky z okrajů knihy: 21 z 23 (I44).
- Slova kola jsou stavěná jako slova knihy; od odstavců rukou 1, 2, 3, 5 daleko, od kruhů ruky 4 se neodliší (I88, I89).
- Slova s `e` u začátku řádku, s rodinou `a` u konce; `k` u začátku, `t` u konce, 27 → 38 % (I95, I96).
- Sloupec slov f66r proti 4. prstenci: 8 z 15, po kontrole není nález (I70); kolu blíž než stejně vzácná slova knihy jen dvě trojice a `saiin` (I84).
- Znak před řádkem s textem řádku: 12 ze 147 měr pod 5 % (I72). Čtvrtiny kola se neliší víc, než unese sedm rysů (I73).
- Tabulka otáčená posledním znakem slova u rukou 2 a 3 není (I36); obě kola naráz otevřené (I42). Přesná kopie kola: 2,64 proti kontrolním 2,44 až 4,02 (I32).

Staženo:
- Třetí prstenec se nevešel (I67). Sloupec f49v v pořadí kruhu „7 z 20 000“ (E22); sloupce na okrajích jsou abeceda (E17).
- Střed jako jedna postava ×4; ruce jako pořadí čtvrtin 1→4→3→2 (I33, I32); dvě značky jako souřadnice tabulky 17 × 17 (I31, I32).
- f57v jako tabulka čtená po paprsku (I24) a doslovný nákres pomůcky (F1 až F3, M8 až M11); „prstence proti sobě“ slabé, ne vyloučené (I32).
- Znak navíc jako posouvaná značka řádku, náhodný znak na začátku řádku, dva klíče, „řádek začíná slovem se začátkem“ (A23 až A25), za kresbou stejně často (A35).

Co by rozhodlo:
- Nastavení archu a stránky, poslední znak slova, znak řádku, místo v řádku jako stav, měřeno uvnitř archu (I36, I42, I50, I52).
- Záměna kusů: začátek a koncovka daná zbytkem slova a stavem; plně daný není (I55, I56).
- Zdvojení začátku se zasazenou kontrolou (I47, E20). Popisky: první znak jako klíč ke zbytku (I34). Rozvrh po řádcích (I51).
- Stroj se sléváním a stavem (I39, I40). Šev jako pootočení kola: čistý posun to není (I43). Lamač s oběma koly (I41, I54, I58).
- Rámy: jádro pod rámy v knize, rám jako pár, řada jako zásoba rámů.
- Slova kola proti jinému kruhovému textu knihy.
- f66r: větší sken rohu, čtení naslepo, slovník staré francouzštiny.

