# Popisky a klíč podle stránky: existuje pravidlo, které popisek jedné stránky převede na popisek druhé?

*Pozorování, 4. a 5. 10. 2026. Námět RemoteFox ze 4. 10. (`SIFRA.md`, oddíl „Popisky“): popisky jsou jména věcí zapsaná šifrou, jejíž klíč závisí na stránce. Skript `scripts/archive/analysis/label_key.py`, výpis `data/results/2026-10-05_label_key/label_key_run.txt`. Popisky v psané podobě, nic se neslučuje (`k` a `t`, `ch` a `sh` zůstávají zvlášť, protože klíč může sedět právě tam).*

Spuštění z adresáře `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/label_key.py > label_key_run.txt` (asi 5 minut).

## Krátce

- **Pravidlo se nenašlo v žádné z pěti zkoušek.** U měr, které by klíč zvedl, leží rukopis nejvýš +0,9 odchylky nad zamíchanými popisky. Kde se odchyluje víc, jde to proti klíči: stránky sdílejí celá slova, ne slova s jednou vyměněnou částí (−1,6 až −6,1).
- **Spolehlivě padá jen silná podoba:** na každé stránce zodiaku tentýž seznam věcí ve stejném pořadí, klíč stránky mění koncovku a drží se ho většina popisků. Takový klíč by test našel (+49 a +61 odchylek, rukopis +0,9), i s neznámým začátkem a směrem prstence.
- **Slabší podoby test nevidí.** Když se seznamu drží jen polovina popisků, nebo když každý prstenec začíná jinde a drží se ho míň než všechny, kontrola vychází jako šum. Tam je výsledek „nevím“, ne „není“.
- **Rozdíl mezi dvěma stránkami není jedna záměna** začátků, koncovek ani vysokého znaku (`ok` ↔ `ot`). Kontrola by to viděla, kdyby se pravidla držela aspoň polovina popisků a zbytek slova zůstával stejný.
- **Páry rostlin nic nepřidaly:** 40 párů „táž rostlina ve farmacii a v herbáři“, průměrné pořadí 0,50. Test by poznal, kdyby aspoň čtvrtina párů byla pravá a klíč měnil jen koncovku.
- **Stránky, které sdílejí popisek, nemají společného nic kromě oddílu,** a soustavně odlišné taky nejsou. Sdílená slova jsou běžná slova textu (typicky 14 výskytů v textu; popisky jen z jedné stránky typicky žádný).
- **Popisky nosí oblibu své stránky třikrát slaběji než slova jejího textu** (0,13 proti 0,34). Klíč, který by měnil všechna slova stránky stejně, by dal obojí stejné. Výjimkou jsou lázně.
- **Co zbývá:** klíč, který mění celé slovo a nenechá z něj nic stát, nad seznamem věcí, který je na každé stránce jiný. Ten se z popisků samých nedá potvrdit ani vyvrátit; chtěl by dvojice, u kterých víme jistě, že jde o tutéž věc.

## Co se zkoušelo

Hypotéza říká, že existuje pravidlo f(popisek, stránka A, stránka B). Aby se dalo hledat, je potřeba vědět, které dva popisky jsou tatáž věc. To víme jen na dvou místech a obě jsou nejistá: v zodiaku (jestli je to na každé stránce tentýž seznam) a u rostlin nakreslených dvakrát (jestli jsou páry pravé). Proto pět zkoušek z různých stran.

**Zasazené klíče.** Pevný seznam třiceti věcí se napíše na každou stránku zodiaku klíčem stránky nad osmi nejčastějšími koncovkami. Dvě podoby klíče: pro každou stránku vylosovaná permutace koncovek; krok stránky po jednom tajném kruhu koncovek. Seznamu se drží jen část popisků (100, 70, 50, 25 %), zbytek jsou náhodné popisky té stránky. Opačná kontrola: popisky složené náhodně z obliby stránky (začátek, jádro a koncovka každý z náhodného popisku té stránky).

### 1. Zodiak: stejné místo na dvou stránkách

Dvanáct stránek, 15 nebo 30 postav v prstencích, 34 dvojic stránek stejné velikosti, 923 míst. Pro sedm rysů popisku (začátek, první znak jádra, koncovka, délka, první znak, poslední znak, vysoký znak) se měří, kolik bitů říká rys na místě jedné stránky o rysu na stejném místě druhé. Jednou se začátkem prstenců podle přepisu, jednou s nejlepším pootočením a směrem pro každou dvojici. Nula: popisky zamíchané uvnitř svého prstence, 200krát; nejlepší pootočení rukopisu se srovnává s nejlepším pootočením zamíchaných stránek. V kontrole nese věc jen koncovka (začátek a jádro jsou z náhodného popisku stránky) a začátek je ztracený.

| text | koncovka, začátek podle přepisu | koncovka, nejlepší pootočení |
|---|---|---|
| **rukopis** | 1,301 (1,295 ± 0,024), **+0,3** | 1,606 (1,595 ± 0,013), **+0,9** |
| popisky z obliby stránky | −0,1 | −1,6 |
| permutace, 100 %, ztracený začátek stránky | −0,4 | **+48,9** |
| permutace, 70 % | +1,0 | +8,2 |
| permutace, 50 % | −1,3 | +0,7 |
| permutace, 100 %, každý prstenec začíná jinde | +1,4 | +5,9 |
| permutace, 70 %, každý prstenec jinde | +0,9 | +0,8 |
| krok po kruhu, 100 %, ztracený začátek stránky | −1,1 | **+60,9** |
| krok po kruhu, 70 % | −0,3 | +2,1 |
| krok po kruhu, 50 % | +1,7 | +1,4 |
| krok po kruhu, 100 %, každý prstenec jinde | +0,4 | +6,7 |
| krok po kruhu, 70 %, každý prstenec jinde | −0,5 | +1,0 |

Ostatní rysy rukopisu (odchylky, začátek podle přepisu / nejlepší pootočení): začátek +0,8 / −0,1; první znak jádra −0,7 / −0,8; délka −0,9 / +0,1; první znak +0,9 / −0,5; poslední znak +1,0 / +0,1; vysoký znak −0,1 / −1,7. Čtrnáct čísel, největší −1,7.

**Čtení.** Úplný klíč nad společným seznamem by byl vidět na dálku. Síla ale padá rychle: při 70 % zbývá +8 nebo +2, při 50 % nic, a když si každý prstenec začíná po svém, stačí na ztrátu i 70 %.

### 2. Je rozdíl dvou stránek jedna záměna?

Slovo se rozdělí na jednu část a zbytek (části: začátek, jádro, koncovka, první vysoký znak). Pro dvě stránky se vezmou všechny dvojice popisků se stejným zbytkem. Počítá se, kolik jich má část stejnou (totéž slovo), kolik jich vysvětlí nejlepší jediná záměna části mezi těmi dvěma stránkami (každá hodnota na jednu hodnotu; permutace i krok po kruhu jsou zvláštní případy) a o kolik je to víc než „každá hodnota je sama sebou“. Nula: hodnoty části rozdané znovu mezi popisky stránky výměnami, které nechají slova stránky různá, 100krát. Zisk je podíl dvojic.

| text, část | dvojic | stejných (rozdáno) | zisk záměny (rozdáno) | odchylka |
|---|---|---|---|---|
| **zodiak**, koncovka | 413 | 58 (47,4) | 0,281 (0,314 ± 0,021) | **−1,6** |
| zodiak, začátek | 83 | 58 (42,5) | 0,108 (0,233 ± 0,061) | −2,1 |
| zodiak, vysoký znak | 132 | 51 (44,7) | 0,280 (0,323 ± 0,046) | −0,9 |
| farmacie, koncovka | 108 | 17 (14,8) | 0,528 (0,523 ± 0,049) | +0,1 |
| lázně, koncovka | 78 | 10 (8,9) | 0,385 (0,393 ± 0,042) | −0,2 |
| astronomie a kosmologie, koncovka | 129 | 21 (13,0) | 0,271 (0,333 ± 0,033) | −1,9 |
| **všechny stránky** (43, 903 dvojic stránek), koncovka | 2 777 | 367 (299,8) | 0,336 (0,360 ± 0,010) | **−2,5** |
| všechny stránky, začátek | 620 | 367 (229,0) | 0,229 (0,380 ± 0,025) | −6,1 |
| všechny stránky, vysoký znak | 733 | 285 (244,0) | 0,300 (0,354 ± 0,022) | −2,5 |
| popisky z obliby stránky, koncovka | 161 | 22 (19,4) | 0,329 (0,347 ± 0,028) | −0,6 |
| zasazená permutace koncovek, 100 % | 1 336 | 165 | 0,774 (0,273 ± 0,011) | **+46,7** |
| permutace, 50 % | 520 | 76 | 0,602 (0,429 ± 0,019) | +9,2 |
| permutace, 25 % | 268 | 58 | 0,410 (0,460 ± 0,024) | −2,0 |
| zasazený krok po kruhu, 100 % | 1 444 | 211 | 0,654 (0,268 ± 0,010) | **+40,2** |
| krok po kruhu, 50 % | 443 | 69 | 0,657 (0,507 ± 0,021) | +7,2 |
| krok po kruhu, 25 % | 239 | 40 | 0,515 (0,500 ± 0,028) | +0,5 |

**Čtení.** V rukopisu jde odchylka všude dolů: stránky sdílejí celá slova častěji, než dá rozdání (367 proti 300), a příbuzná slova (stejný zbytek, jiná koncovka) se jednou záměnou vysvětlují hůř než náhodně rozdaná. To je obraz zásoby slov, ze které si stránky berou, ne přejmenování. Kontrola záměnu vidí do poloviny popisků; čtvrtinu už ne.

**Jádra.** Řádek pro jádro ve výpisu je (zodiak −0,8, všechny stránky −3,7), ale zasazenou kontrolu nemá a nic nevylučuje. Klíč nad jádry by potřeboval pro každou stránku tabulku stovek jader a na stránce jich je třicet; 79 % jader stojí mezi popisky své stránky jen jednou.

**Totéž mírou z textu (H17).** Koncovky dvou půlek oddílu spárované podle společnosti (začátek a první znak jádra), jak to `group_keys.py` dělal pro archy. Zodiak 173 a 156 popisků, sedm koncovek: rukopis −1,3, zasazené pootočení +0,1. Farmacie +0,7 a −0,6; astronomie −1,6 a −1,0; lázně jedna koncovka. **Tahle míra na popisky nemá sílu** (zasazený klíč nevidí) a neříká nic.

### 3. Rostliny nakreslené dvakrát

29 párů z literatury (5 silných, 24 slabých, `docs/reserse/pharma_herbal_matches.md`) a 11 párů určených jen z obrázků (`data/plants/rating/labels.tsv`). Pořadí herbářové stránky rostliny mezi všemi herbářovými stránkami podle nejbližšího slova k popisku (0 nejblíž, 0,5 žádný vztah), s částmi, které by klíč podle stránky mohl měnit, nechanými volně. Nula: náhodná herbářová stránka místo pravé, 4 000krát.

| podoba slova | silné (5) | slabé (24) | z obrázků (11) | všechny (40) |
|---|---|---|---|---|
| jak je psáno | 0,261 (p 0,023) | 0,527 | 0,546 | 0,499 (p 0,49) |
| koncovka volná | 0,408 | 0,497 | 0,581 | 0,509 (p 0,59) |
| začátek volný | 0,473 | 0,505 | 0,526 | 0,507 (p 0,57) |
| začátek i koncovka volné | 0,442 | 0,489 | 0,540 | 0,497 (p 0,47) |
| vysoký znak volný | 0,224 (p 0,009) | 0,442 (p 0,14) | 0,545 | 0,443 (p 0,09) |

Kontrola (popisek s jinou koncovkou zapsaný do herbářové stránky u části párů, podoba „koncovka volná“, 40 pokusů): 40 pravých ze 40 nalezeno vždy, 20 vždy, 10 v 98 %, 5 ve 22 %.

**Čtení.** Uvolnění koncovky nebo začátku podobnost nezvedá, spíš ji u silných párů ruší (0,26 → 0,41 až 0,47): co se u pěti silných párů podobá, je psaný tvar, jak říká I4. Dvacet čísel, dvě pod 0,05, obě u pěti silných párů, ze kterých čtyři test kdysi inspirovaly. Každý pár spojuje jinou dvojici stránek, takže volné pravidlo pro dvojici stránek se z párů naučit nedá; zkoušet jdou jen úzké rodiny („liší se jen koncovka“).

### 4. Stejný popisek na dvou stránkách: čím se ty stránky liší?

1 037 slov popisků na 54 stránkách, 801 různých; na dvou a více stránkách stojí 111 slov. Dvojic stránek, které sdílejí slovo, je 265 (377 sdílení); u jiného druhu věci 210 dvojic (285 sdílení). Každá vlastnost dvojice stránek se zprůměruje přes sdílející dvojice s počtem sdílených slov jako vahou. Nula: slova popisků rozdaná mezi všechna místa, a mezi místa svého oddílu, 200krát.

| vlastnost dvojice stránek | sdílející dvojice | rozdáno mezi všechna místa | rozdáno uvnitř oddílu |
|---|---|---|---|
| stejný oddíl | 0,244 | 0,189 ± 0,018 (+3,0) | 0,264 ± 0,009 (−2,2) |
| stejná ruka | 0,438 | +0,4 | −1,1 |
| stejná složka | 0,130 | +2,0 | −0,5 |
| stejný arch | 0,111 | +2,2 | +0,2 |
| koncovky textu (kosinus, 262 dvojic) | 0,712 | −1,1 | −1,4 |
| 20 nejčastějších slov textu (262 dvojic) | 0,075 | +2,3 | +1,4 |
| první znaky řádků (87 dvojic) | 0,622 | +2,0 | +2,1 |
| znaky navíc před řádky (25 dvojic) | 0,604 | 0,0 | −0,1 |

U dvojic, kde slovo stojí u jiného druhu věci: stejný oddíl +0,2 / −0,3; ruka −1,4 / −0,1; složka +0,8 / +0,2; arch +0,3 / +0,3; koncovky textu −2,5 / −1,5; nejčastější slova +1,3 / +0,7; první znaky řádků +1,3 / +1,4; znaky navíc −0,1 / −0,2 (21 dvojic).

Dvě čísla vedle:

- **Sdílí se spíš míň než náhodou.** 377 sdílení proti 432,8 ± 15,8 při rozdání mezi všechna místa a 414,5 ± 13,9 uvnitř oddílu; u jiného druhu věci 285 proti 353,2 ± 15,8 a 307,9 ± 10,1. „Stejné slovo u různých věcí“ tedy není víc, než dá společná zásoba slov; je toho o něco míň.
- **Sdílená slova jsou běžná slova textu.** Slovo, které je popiskem na dvou a více stránkách, stojí v ostatním textu typicky 14krát a jen 8 % jich v textu není vůbec. Slovo, které je popiskem na jediné stránce, typicky v textu není (60 %).

**Čtení.** Kromě oddílu (a ten zmizí, když se rozdává uvnitř oddílu) nemají sdílející stránky společného nic, a soustavně odlišné taky nejsou. Šestnáct vlastností krát dvě nuly, největší odchylka +3,0. Tahle zkouška sama nic nevylučuje, jen popisuje; sedí ale na čtení „obecná slova“: sdílejí se ta slova, která jsou běžná i v textu.

### 5. Nosí popisky oblibu své stránky stejně jako její text?

Podíly hodnot části slova mezi popisky stránky a v jejím ostatním textu, obojí bez průměru oddílu; korelace přes stránky a hodnoty. Nula: text rozdaný mezi stránky oddílu, 200krát. Kontrola: místo popisků stejný počet slov vytažených z textu stránky proti zbytku toho textu; to je číslo, které by dal klíč nebo obliba, která zachází se všemi slovy stránky stejně.

| oddíl (stránek, popisků) | koncovka: popisky | koncovka: slova z textu | začátek | první znak jádra | vysoký znak |
|---|---|---|---|---|---|
| zodiak (12, 329) | −0,08 (−0,8) | +0,31 ± 0,07 | +0,42 (+2,4) / +0,16 | −0,03 / +0,20 | −0,20 / +0,32 |
| farmacie (13, 227) | +0,14 (+1,4) | +0,35 ± 0,07 | +0,22 / +0,43 | +0,15 / +0,38 | +0,09 / +0,38 |
| lázně (8, 106) | +0,29 (+2,1) | +0,33 ± 0,09 | −0,14 / +0,38 | +0,32 (+2,5) / +0,18 | +0,46 / +0,29 |
| astronomie a kosmologie (9, 324) | +0,14 (+1,5) | +0,46 ± 0,10 | +0,01 / +0,64 | +0,09 / +0,37 | −0,21 / +0,46 |
| **všechny** (43, 1 007) | **+0,127 (+2,4)** | **+0,343 ± 0,060** | +0,12 / +0,44 | +0,11 / +0,29 | −0,01 / +0,34 |

(U ostatních částí: popisky / slova z textu; v závorce odchylka od nuly, kde stojí za řeč.) S textem ostatních stránek téhož archu místo vlastní stránky: koncovka +0,04, ostatní −0,11 až +0,07.

**Čtení.** Popisky oblibu stránky nosí, ale slabě: koncovky +0,13 proti +0,34 u slov textu, vysoký znak vůbec. Jen v lázních jsou popisky na úrovni textu, což sedí k tomu, že tamní popisky jsou běžná slova (I13, I14). Kdyby klíč stránky měnil všechna její slova stejně, popisky by měly vyjít jako slova z textu. Výhrada: popisky jsou jiný druh slov než text (skoro všechny `ok-`/`ot-`, vzácná jádra), a obliba stránky může sedět hlavně v častých slovech, která popiskem nebývají.

## Co test nevidí

- **Klíč nad celým slovem.** Všechny zkoušky kromě první potřebují, aby z popisku něco zůstalo stát (zbytek slova, jádro). Klíč, který přepíše slovo celé, žádná z nich nevidí.
- **Jiný seznam na každé stránce.** První zkouška stojí na tom, že zodiak má všude tentýž seznam ve stejném pořadí. Jestli má každé znamení svých třicet věcí, není co zarovnávat.
- **Klíč, kterého se drží míň než dvě třetiny popisků** (zodiak, zarovnání), případně míň než polovina (záměna části).
- **Prstence, které začínají každý jinde,** a pořadí, které jde na různých stránkách přes prstence jinak (stránky mají prstence 19+10+1, 18+12, 20+10, 4+16+10, 5+15+9, 12+11+7). Zarovnání bere popisky v pořadí přepisu.
- **Klíč nad jádry** (bez kontroly, viz výš) a klíč jemnější než stránka (podle kresby nebo místa na stránce).
- **Páry rostlin:** jen rodina „jméno stojí na herbářové stránce a liší se koncovkou“. Jestli jméno rostliny v textu její stránky vůbec není, páry neřeknou nic.
- **Malé počty:** 34 dvojic stránek zodiaku; 5 silných párů rostlin; 25 dvojic stránek se znaky navíc; lázně 8 stránek a 106 popisků; míra z H17 na popiscích sílu nemá.

## Co dál

- **Jisté dvojice „tatáž věc“.** Bez nich se klíč nad celým slovem nedá ani potvrdit, ani vyvrátit. Kandidáti: postavy zodiaku se stejným atributem na dvou stránkách (bod (a) v `TODO.md`: projít očima všech 121 opakovaných popisků a u každé dvojice říct, jestli jde o stejný druh věci); nádoby ve farmacii stejného tvaru.
- **Opačný směr:** vzít věci, které na skenu vypadají stejně (stejná nádoba, stejný kořen), a zeptat se, jestli mají popisky bližší než náhodné dvojice z těch dvou stránek. Na kusech rostlin to vyšlo 3 z 19 proti 4 z 19 (P36); zodiak a nádoby se takhle nezkoušely.
- **Zarovnání podle úhlu.** Přepis nese u každého popisku zodiaku polohu na ciferníku. Zarovnání podle úhlu místo pořadí by zvedlo sílu tam, kde se prstence stránek liší počtem postav.
