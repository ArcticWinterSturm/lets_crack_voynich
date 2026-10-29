# Pátá nezávislá recenze: mezery v inkoustu u I85 a I87

8. 10. 2026, zadání „hledej, co je špatně“. Navazuje na [čtvrtou recenzi](spojeni_recenze_4.md), jejíž nález 3 chtěl změřit mezery uvnitř slov stejným metrem. Nic jsem neměnila, jen četla, přepočítávala a dívala se na sken. Vlastní počty jsou ad hoc přes funkce `unrolled` a `gaps_of` ze `scripts/archive/analysis/f57v_ring1_gaps.py`; obrázky jsem si vykreslila mimo repozitář.

**Verdikt.** Tvrzení o `sal` nedrží: 9,0 bodu je vzdálenost od `a` ke špičce dlouhého tahu `l`, ne mezera mezi písmeny, a ve výšce těl písmen je tam 18,5 bodu, tedy dvakrát až třikrát víc, než kolik je mezi `a` a `l` ve slovech téhož prstence. `sa`–`l` i `l`–`y` jsou obě na hraně a měření mezi `sal,y` a `sa` `l` `y` nerozhodne. I87 drží s výhradou: značky skupin stojí dál od sebe než písmena slova (to vyjde i při férovém srovnání), ale ne „jako položky“ (stojí blíž než položky se slovem) a obě „výjimky psané těsně jako jedno slovo“ jsou chyba míry, ne písaře.

## Nálezy od nejzávažnějšího

### 1. `sa`–`l` 9,0 je mezera ke špičce ocasu `l`; ve výšce těl písmen je 18,5 a `sal` jako „jeden kus“ z měření neplyne

**Co je špatně.** Mezera se počítá přes celou výšku pásu (poloměry 1078 až 1172). `l` má dlouhý tah, který běží doleva dolů pod `a`; sloupce pod `a` tedy mají inkoust a mezera se zkrátí. Tohle projekt sám ví: docstring `scripts/f57v_reading.py` (ř. 9 až 12) říká „the long stroke of l that runs under a hid the first gap in the count of ink over the whole height of the line“ a dává ve výšce těl 17 bodů. Nové měření se k počtu přes celou výšku vrátilo a závěr postavilo na něm.

**Důkaz.**

- Stejný skript, jen jiný pás (maska beze změny):

| pás (poloměry) | `sa`–`l` | `l`–`y` | uvnitř slov: počet, medián, 9 z 10 do |
|---|---|---|---|
| 1078 až 1172 (výpis) | 9,0 | 21,6 | 63; 7,1; 12,2 |
| 1085 až 1160 | 13,0 | 21,6 | 68; 7,5; – |
| 1092 až 1122 (těla písmen) | 18,5 | 25,5 | 124; 9,0; 16,1 |
| 1095 až 1120, `DARKER` 18 | 20,8 | 25,9 | 117; 8,2; – |

- Ve výšce těl je `sa`–`l` 18,5: stejně velkých nebo větších mezer uvnitř slov je 10 ze 124, nejširší mezeru na slovo má takovou nebo větší 8 slov z 29, a mezi 53 dvojicemi položek je to nejmenší mezera vůbec (druhá `l g` 19,2, třetí `l`–`y` 25,5, čtvrtá `okal` `okal` 26,7; medián 46,7). `l`–`y` 25,5: stejně velkých nebo větších mezer uvnitř slov 6 ze 124. Obě mezery leží na stejné hraně; rozdíl „jedna je uvnitř slova, druhá na hraně“ dělá jen ocas `l`.
- Srovnání stejného se stejným: `al` stojí v prvním prstenci šestkrát uvnitř slova (`okal` dvakrát, `dal`, `ddal`, `dkals`, `shkeal`). Na skenu se tam `l` dotýká `a` nebo k němu těsně přiléhá; ve výšce těl má `dal` dvě mezery na dva spoje, 4,7 a 5,9, `ddal` 9,8 a 5,5. U `sa` `l` je mezi těly 18,5. `l` je tam od `a` odsazené dvakrát až třikrát víc než v `dal`, `ddal` a `okal`.
- Úhly `sa` (311,60 až 315,35) a `l` (316,20 až 318,20) nejsou změřené, jsou dosazené ručně (`SPLIT`, `scripts/f57v_reading.py` ř. 29; tabulka `f57v_prstence.tsv` má jen `sal` 311,60 až 318,20). Mezera mezi nimi, 0,85°, je přesně těch 16,7 bodu ze starého měření ve výšce těl. Samotné číslo 9,0 dosazené není (změřila jsem nejširší úsek bez inkoustu mezi středy `sa` a `l`: 9,0 v celém pásu, 18,5 ve výšce těl), ale řádek I85 teď nese pro totéž místo 16,7 i 9,0 a závěr si vybral menší.
- „Tolik jako největší mezera uvnitř `saiin` (9,8)“: `saiin` má v masce pět mezer na tři spoje glyfů (4,7; 4,7; 9,8; 5,1; 3,5). Slovo je bledé, `s` a `a` v masce skoro chybějí (je to vidět i na `images/teorie/f57v_prstenec1_mezery.jpg` vlevo: z písmen zbyly tečky). Mezery v `saiin` jsou výpadky masky, ne mezery mezi písmeny; jako metr pro `sa`–`l` se nehodí.

**Jak opravit.** Větu „`sal` je psané jako jeden kus a naše dělení mezery nepodporují“ a „přepis `sal,y` to popisuje přesně“ stáhnout ze `remotefox_analyza_kola_pokusy.md` (odrážka „Mezery změřené v inkoustu“), z FAKTA I85, ze stránky `remotefox_analyza_spojeni_dokumentu.md` (ř. 30 a 263) a z deníku 09:00. Co lze říct: „přes celou výšku řádku je mezi `a` a špičkou tahu `l` 9 bodů, mezi těly písmen 18,5; mezi `l` a `y` 21,6 a 25,5. Ve slovech prstence se `l` k `a` přimyká (do 6 až 10 bodů). Obě mezery jsou větší než uvnitř slov a menší než mezi položkami; čtení nerozhodnou.“ To je věta, kterou řádek I85 už má („mezery čtení nerozhodnou“). Kdyby se mělo měřit dál: mezery brát mezi těly glyfů na ručně označených spojích, ne z průmětu.

**Jak moc to mění závěr.** Obrací ho. Z „měření říká, že přepis má pravdu a dělení bylo naše“ zbývá „nerozhodnuto“, jako po čtvrté recenzi. Otázka pro RemoteFox „jestli dělení vrátit“ nemá v měření oporu ani jedním směrem.

### 2. I87: `l g` a `f o` nejsou „psané těsně jako jedno slovo“; je to ocas `g` a rameno `f`

**Co je špatně.** Stejná chyba míry jako v nálezu 1. `g` má tah, který běží doleva pod `l`; `f` má kličku, která přesahuje doprava nad `o`. Mezi těly znaků jsou mezery jako u ostatních dvojic. `d o` (13,4) dělá tečka v masce mezi znaky.

**Důkaz.** Nejširší úsek bez inkoustu mezi středy obou značek, první prstenec:

| dvojice | celý pás (výpis) | výška těl (1092 až 1122) |
|---|---|---|
| `l g` | 3,9 | 19,2 |
| `f o` | 6,3 | 36,5 |
| `d o` | 13,4 | 28,3 |
| `l y` | 21,6 | 25,5 |
| `v r` | 26,3 | 28,7 |
| `o d` | 27,5 | 27,9 |
| `s y` | 29,1 | 31,0 |
| `o l` | 30,6 | 33,0 |
| `o k` | 31,4 | 31,4 |
| `a r` | 45,2 | 48,3 |

Na skenu (pás 5° až 21° a 35° až 44°) stojí `l` a `g` i `f` a `o` zřetelně od sebe; pod `l` běží jen spodní tah `g`. Totéž platí pro „značku těsně u slova“: `okal` `d` 7,5 je úlomek mezery rozdělené tečkami (ve výpisu `f57v_ring1_gaps_run.txt` jsou mezi `okal` a `d` tři mezery: 4,7, 7,5, 7,5); podle tabulky úhlů je mezi nimi 21,6 bodu.

**Jak opravit.** Větu o výjimkách vyškrtnout ze zápisu (tučný výsledek, odrážka „Proti I76“), z FAKTA I87 („`l g` a `f o` jsou psané těsně“), ze stránky (ř. 16 a 201) a ze `ZMENY.md` (ř. 13). Náhrada: „žádná dvojice značek není na skenu psaná jako jedno slovo; tři malé hodnoty (`l g`, `f o`, `d o`) dělá spodní tah, rameno a tečka v masce“. Do skriptu doplnit druhý sloupec s pásem ve výšce těl.

**Jak moc to mění závěr.** Hlavní větu I87 posiluje (deset dvojic z deseti má mezi těly 19 až 48 bodů), ale věta „čtení ‚skupina značek je kus slova psaný s mezerami‘ platí nanejvýš pro `l g`, `f o` a možná `d o`“ padá celá. Zároveň je to přímá ukázka, že hodnotám pod 15 bodů z téhle míry se u jedné dvojice věřit nedá, a `sa`–`l` 9,0 je přesně taková hodnota.

### 3. I87: „stojí od sebe jako samostatné položky“ říká víc než čísla; značky skupin stojí blíž než položky se slovem

**Co je špatně.** Nadpis, tučný výsledek, FAKTA I87 a souhrn stránky říkají „jako samostatné položky“. Čísla říkají „mezi obojím, blíž k položkám“, což je přesně předpověď z docstringu.

**Důkaz.**

- První prstenec: dvě značky medián 26,9, značka a slovo 41,4, dvě slova 38,9. Devět z deseti dvojic značek leží pod mediánem dvojic slov; Mannův–Whitneyho test dvojic značek proti dvojicím se slovem 0,3 %, proti dvojicím slov 0,6 %. Ve výšce těl totéž (29,8 proti 55,8 a 47,1; jedna dvojice značek z deseti nad mediánem dvojic slov).
- Třetí prstenec: tři dvojice (15,8; 25,2; 29,0) proti 32,5 a 30,7; test 27 %, tedy nic neříká žádným směrem. „Prstenců 1 a 3“ v zápisu stojí na prvním.
- Proti slovům rozdíl drží i při férovém srovnání (viz nález 4): sedm z deseti dvojic je nad hranicí, pod kterou leží devět z deseti nejširších mezer slov (15,3); zbylé tři jsou ty z nálezu 2.

**Jak opravit.** „Značky ve skupinách stojí od sebe dál než písmena slova (27 proti 9 bodům, nejširší mezera na slovo) a blíž než položky, z nichž aspoň jedna je slovo (39 až 41); předpověď vyšla.“ Třetí prstenec uvést jako tři dvojice bez síly.

**Jak moc to mění závěr.** Směr proti I76 („na kole jako slovo psané nejsou“) drží. Padá silnější čtení, že skupina značek je řada položek jako každá jiná: jsou k sobě staženější, což se dá číst oběma směry (skupina, nebo volně psané slovo).

### 4. Srovnání 26,9 proti 7,1 není stejnou mírou; „medián 7,1 uvnitř slov“ je medián jen těch mezer, které jsou vidět

**Co je špatně.** Mezi dvěma položkami se bere nejširší úsek, uvnitř slov všechny úseky od 3 bodů. A těch 63 mezer není „mezery mezi písmeny“: první prstenec má 29 slov o třech a více glyfech (ne 37) s 98 spoji glyfů; mezer je 63, pět slov nemá žádnou (`defo`, `ofol`, `sar`, `oty`, `pchchy`), a část těch 63 jsou výpadky bledého inkoustu.

**Důkaz.**

- Nejširší mezera na slovo: první prstenec medián 9,0 (29 slov, pět s nulou), třetí 7,1 (18 slov). Proti 26,9 a 25,2 rozdíl zůstává (test 0,3 % a 0,8 %). Závěr se nemění, číslo „7“ ve větách „27 proti 7“ má být „9“.
- Největší mezery uvnitř slov jsou výpadky masky: `daram` 30,2 a 12,2, `okeey` 21,6 a 13,0 jsou bledá slova, kterým maska nechala dvě třetiny šířky (inkoust v 65 a 67 % sloupců; u `defo` 100 %). Na vykresleném pásu z `daram` zbylo `d`, kousek `r` a `m`. `rkedam` má čtyři mezery, z toho dvě v rozpadlém `k`. „Devět z deseti do 12,2“ a „největší 30,2“ tedy popisují masku, ne písmo.
- Kolik mezer je, záleží na prahu, medián skoro ne: `DARKER` 14 / 18 / 26 / 34 dá 41 / 51 / 63 / 81 mezer uvnitř slov, medián 5,9 / 6,3 / 7,1 / 7,1. Ve výšce těl je mezer 124 na 98 spojů, tedy i mezery mezi tahy jednoho glyfu.
- Spodní mez 3 body (`LEAST`) zahazuje vše menší; nejméně 35 spojů z 98 nemá mezeru žádnou. Typický spoj písmen má mezeru 0 až 7, ne 7.

**Jak opravit.** Do obou výpisů řádek „nejširší mezera na slovo“ a počet slov a spojů; ve větách psát „kde je mezi písmeny mezera vidět, má kolem 7 bodů; třetina spojů žádnou nemá“. Bledá slova (`daram`, `okeey`, `saiin`, `shkeal`) buď vynechat, nebo říct, že jejich mezery jsou výpadky.

**Jak moc to mění závěr.** Mediány málo. Mění to čtení horního konce: „21,6 je větší než 61 ze 63 mezer uvnitř slov“ je pravda, ale dvě větší (`daram`, `okeey`) mezerami nejsou; bez nich je `l`–`y` nad vším, co je uvnitř slov vidět.

### 5. „Mezi položkami medián 32,2“ je křehký: 62 mezer na 53 dvojic, úlomky ho stahují

**Důkaz.** Devět mezer navíc jsou úlomky mezi tečkami (`okal` a `d` třikrát, `shkeal` a `dydas`, `l` a `shkeal`, `d` a `o` dvakrát). Jiná maska: `SPECK` 3 dá 78 mezer a medián 21,6, `DARKER` 14 dá 75 a 23,2, `DARKER` 34 dá 57 a 38,5. Nejširší úsek na dvojici (jak to počítá `f57v_mark_gaps.py`) je stabilní: medián mezi položkami je skoro přesně vzdálenost z tabulky úhlů (dvě značky 26,9 proti 27,0; značka a slovo 41,4 proti 42,2; dvě slova 38,9 proti 39,3).

**Jak opravit.** V I85 uvádět nejširší úsek na dvojici (53 dvojic, medián 37,7; čtvrtá recenze měla ze starého měření 37,3), ne 32,2 z úlomků. Věty „menší než 45 ze 62 mezer mezi položkami“ přepočítat na 53 dvojic (`l`–`y` 21,6: menší nebo stejných 8 z 53).

**Jak moc to mění závěr.** Málo; `l`–`y` zůstává na dolním okraji mezer mezi položkami.

### 6. Míra I87 neměří nic navíc proti tabulce úhlů; druh položky a dvě dvojice stojí na ručním dělení

Nejširší mezera mezi dvěma položkami vychází na desetiny stejně jako rozdíl úhlů z `f57v_prstence.tsv` (viz nález 5), kromě míst, kde je v mezeře tečka nebo přesah tahu. Nové je v I87 jen srovnání s mezerami uvnitř slov. Dvojice `l y` (ve „dvou značkách“) a `sa` `l` (ve „značce a slově“) existují jen díky `SPLIT`; bez něj je dvojic značek v prvním prstenci devět a medián se nezmění (27,5). Zápis to v mezích říká („druh položky podle našeho čtení“), ale `l y` v seznamu dvojic uvádí bez toho.

## Čísla v dokumentech proti výpisům

Sedí: `remotefox_analyza_kola_pokusy.md` (odrážka „Mezery změřené v inkoustu“ i tabulka a seznamy I87), FAKTA I85 a I87, stránka (ř. 16, 30, 201, 263; zaokrouhleno), `ZMENY.md` ř. 13. Pořadí dvojic „v pořadí zápisu“ odpovídá výpisu. Počet slov prstence v dokumentech uveden není; je jich 29 o třech a více glyfech.

## Co se nepotvrdilo

- **Maska jako taková `sa`–`l` a `l`–`y` nemění.** `DARKER` 14 až 34, `AROUND` 12 a 40, `SPECK` 3, `FILLED` 1 a 4: `sa`–`l` 6,3 až 11,0, `l`–`y` 20,8 až 22,4. Citlivý je výsledek na pás (výšku), ne na prahy.
- **Zařazení mezer podle středu neškodí.** Žádná mezera zařazená „uvnitř slova“ nepřesahuje přes hranu položky (0 ze 63); úhly položek z tabulky sedí na inkoust.
- **Nakreslené kružnice v pásu prvního prstence nejsou.** Inkoust po řádcích pásu nemá řádek, který by běžel dokola; podíl sloupců s inkoustem je ve všech dvanácti výsečích 54 až 66 %.
- **Na tmavém inkoustu červené úseky sedí na sken** (začátek prstence, `qokar`, `okal`, `defo`). Nesedí jen u bledých slov.
- **Hlavní směr I87 nepadl** ani při nejširší mezeře na slovo, ani ve výšce těl.

## Co jsem prošla a jak hluboko

- Oba skripty řádek po řádku, oba výpisy, `f57v_reading.py`, `ring_items` ve `f57v_turntable.py`; věty v `remotefox_analyza_kola_pokusy.md`, FAKTA I85 a I87, na stránce a v `ZMENY.md` proti výpisům.
- Přepočet prvního prstence: mezery po slovech, dvanáct nastavení masky a pásu, pořadí `sa`–`l` a `l`–`y` v každém rozdělení, dvojice značek mezi středy položek ve dvou pásech, Mannův–Whitneyho test.
- Očima: oba obrázky z `images/teorie/`, tři výseče pásu pod skenem (30°, 210°, 300°) a osm výřezů skenu (`sa l y`, `l g`, `f o`, `dal`, `ddal`, `okal okal d o`, `shkeal`, `dkals`).
- Třetí prstenec jen přepočtem (medián, nejširší mezera na slovo, test); na sken jsem se u něj nedívala a pás ve výšce těl jsem pro něj nezkoušela.
- Neprošla jsem: jak vznikla tabulka `f57v_prstence.tsv` (kdo a z čeho měřil úhly), čtvrtý prstenec, starý skript `f57v_ring1_start`. Pás ve výšce těl (1092 až 1122) jsem zvolila od oka podle vykresleného pásu; je to hrubší míra než ruční označení spojů a má vlastní vadu (mezery mezi tahy jednoho glyfu, 124 mezer na 98 spojů), takže čísla 18,5 a 25,5 jsou odhad, ne nová pravda.
