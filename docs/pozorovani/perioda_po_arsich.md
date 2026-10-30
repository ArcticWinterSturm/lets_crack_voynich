# Otočná mřížka měněná po arších: test periody skládaný od začátku archu

*5. a 6. 10. 2026. Test, který si vyžádala [třetí recenze](recenze_2026-10-06.md) (nález 1): na rukopisu dosud neběžel. Skript `scripts/archive/analysis/sheet_period.py`, výpisy `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_power/sheet_period_power_run.txt` (síla), `data/results/2026-10-06_sheet_period/sheet_period_run.txt` (rukopis), `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_look/sheet_period_look_run.txt` (druhý pohled na to, co vyčnívalo), `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_example/sheet_period_example.txt` (příklad). Uložené řádky běhů jsou v `data/sheet_period/`. Společné kapitoly (`EXPERIMENTY.md`, `docs/FAKTA.md`, `ZMENY.md`, `SIFRA.md`, `HYPOTEZY.md`, `docs/archiv/KARTA_2026-10-29.md`) jsem neměnila; návrhy řádků a vět jsou na konci.*

## Krátce

- **Verdikt: tímhle testem a s tolika archy se to rozhodnout nedá.** Mřížku měněnou po arších test v podmínkách rukopisu nevidí, ani když ji tam sama zasadím a počet slov nechám přesný. Záporný výsledek na rukopisu proto mřížku nevylučuje.
- **Proč.** Recenze viděla mřížku stroje S1 proto, že věděla, který arch má kterou velikost, a sečetla archy stejné velikosti. V rukopisu to nikdo neví. Když si test musí velikost archu najít sám, trefí ji u textu psaného přes seznam S1 u 4 až 8 % archů (náhoda 2,7 %) a proti zamíchanému textu vyjde stejně často kladně jako tentýž text bez mřížky.
- **Jedna úzká věc vyloučit jde, slabě:** u ruky 3 (osm velkých archů) mřížka nad textem, kde psané slovo je slovo jazyka jedna ku jedné a při opisu se neztratilo ani jedno slovo. Tu test našel u všech šesti textů (4,4 až 21 odchylek), rukopis má nejvýš 2,0. Stačí jedno ztracené slovo na arch a jistota je pryč (1,7 až 11,5).
- **Rukopis sám:** v hlavních testech (jednotka arch, 36 kombinací ruky, podoby textu a pohledu na slovo) nic, co by přežilo: ze 108 hodnot jsou tři na 3,4 a výš (4,1; 3,4; 3,6) a při druhém pohledu se 150 zamícháními z nich zbylo 2,2 až 2,4 proti přísnější nule a 0,4 až 1,7 proti přeházeným řádkům. Velikosti 9, 16, 25 a 36 nevyčnívají nikde (nejvýš 2,8).
- **Co vyšlo navíc:** první nula nedržela první řádek odstavce a test od začátku odstavce na to u ruky 3 naletěl (9,0 odchylky, po opravě 2,3 a 0,7). Je to známá past (první řádek odstavce má `p` a `f` místo `k` a `t`).
- **Co by bylo potřeba,** aby šla mřížka po arších vyloučit: vědět odjinud, které archy patří k sobě, mít na jednu velikost několik tisíc slov a počítat slova s chybou nejvýš asi jedno na 300. Slitá slova (17,9 % psaných slov) dávají po řezu kolem deseti chyb na 300 slov.

## Co mřížka dělá

Otočná mřížka je čtverec s vyříznutými okénky. Položí se na list, do okének se po řádcích napíšou první slova textu, mřížka se otočí o čtvrt otáčky, píše se dál, a po čtyřech polohách je čtverec plný. Pak se čtverec opíše po řádcích do knihy. Slova zůstanou stejná, změní se jen jejich pořadí, a to v každém čtverci stejně.

Příklad na latinské větě *aqua vitae bis in die recipe radicem et folia (salviae)* a mřížce 3 × 3 (devět políček, desáté slovo už patří do dalšího čtverce). Okénka jsou vyříznutá v prvním řádku uprostřed, ve druhém uprostřed a ve třetím vlevo (`data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_example/sheet_period_example.txt`):

| poloha | první řádek | druhý řádek | třetí řádek |
|---|---|---|---|
| 1 | · *aqua* · | · *vitae* · | *bis* · · |
| 2 | *in* aqua · | · vitae *die* | bis · · |
| 3 | in aqua *recipe* | · vitae die | bis *radicem* · |
| 4 | in aqua recipe | *et* vitae die | bis radicem *folia* |

Do knihy se opíše: **in aqua recipe et vitae die bis radicem folia**. Slova *aqua* a *vitae*, která v řeči stojí vedle sebe, jsou teď tři místa od sebe, *radicem et folia* je rozházené na osmé, čtvrté a deváté místo. Kdo čte řádek za řádkem, nevidí, že slova na sebe navazují. Přesně tohle rukopis dělá: sousední slova v něm na sebe nenavazují (`docs/FAKTA.md` C12 až C14, P46).

Mřížka ale nechá stopu. V každém čtverci leží první slovo textu na druhém místě a druhé slovo na pátém. Slova, která k sobě v řeči patří, tedy stojí v psaném textu vždycky na stejných místech čtverce a ve stejné vzdálenosti. Test periody hledá právě tohle.

## Co test měří

Míru jsem nevymýšlela, je to ta z `scripts/archive/analysis/grille_test.py` a její funkce skript volá:

1. Pro každou dvojici slov se spočítá, o kolik častěji stojí druhé slovo jedno až 24 míst za prvním, než by odpovídalo jejich četnostem.
2. Text se rozdělí na bloky po N slovech. Pro každé místo v bloku se sečte, jak moc k sobě patří slovo na tom místě a slova za ním.
3. Když N odpovídá velikosti mřížky, některá místa bloku vyčnívají (tam, kde mřížka pokládá vedle sebe slova, která k sobě patří). Když N nesedí, všechno se rozmaže. Míra říká, jak moc je ten profil hrbolatý, tedy kolik místo slova v bloku vypovídá o tom, jaká slova stojí kolem něj.

Zkouší se každé N od 4 do 40. Číslo se čte proti zamíchaným podobám téhož textu a uvádí se v jejich směrodatných odchylkách. Protože se vybírá nejlepší N z 37, prochází stejným výběrem i každé zamíchání; tím je výběr započtený.

Tři podoby testu:

- **společná velikost:** všechny archy ruky se složí stejným N. Mřížka na čtvrtině archů se projeví slaběji.
- **po arších:** každý arch zvlášť, u každého se vezme jeho nejlepší N a hodnoty se zprůměrují. To je „velikost archu neznáme“.
- **sdílená velikost:** pro každé N se sečte čtvrtina archů, které ho mají nejvýš. Odpovídá představě, že archů je několik skupin a každá má svou velikost.

Každá ještě jednou jen s velikostmi čtvercové mřížky (9, 16, 25, 36).

## Proč byl starý test slepý

Starý test skládal celou ruku jedním N od prvního slova do posledního. Arch stroje S1 má 300 slov a 300 není násobek 9, 16 ani 36, takže čtverce každého dalšího archu začínaly jinde a stopa se sama rušila. Zkoušel jen N = 8, 12, 16 a dál po čtyřech, takže 9 a 25 vůbec ne. A neměl kontrolu, která by držela místo slova v řádku.

Tady se počítá od začátku každé jednotky znovu, zkouší se každé N a kontrola místo v řádku drží.

## Co je jednotka

Písař, který píše přes mřížku, ji někde začne plnit znovu od prvního okénka. Kde, to nevíme. Zkouším šest možností:

| jednotka | co to je | co předpokládá |
|---|---|---|
| arch | velký list přeložený napůl; složka a arch podle přepisu, stránky v pořadí knihy | písař psal arch po archu; **hlavní test** |
| strana archu | dvě stránky, které leží vedle sebe na rozloženém archu, levá první | psal na rozložený arch, jednu stranu po druhé |
| stránka | | mřížka začíná s každou stránkou |
| odstavec | | začíná s každým odstavcem |
| blok od začátku řádku | další blok začne na prvním začátku řádku za předchozím blokem | čtverec se vždy dopíše a nový začne s řádkem |
| stránka po sloupcích | první slova všech řádků, pak druhá slova… | text se četl shora dolů |

Každá jednotka se počítá i od konce („pozpátku“). Velikost N je buď jedna pro ruku, nebo volná pro každý arch. Čtverec opsaný po sloupcích místo po řádcích test vidí stejně (míře je jedno, jak jsou slova uvnitř bloku přeházená); ověřeno zasazením.

Archů je u ruky 1 celkem 27 (146 až 913 slov, medián 344), u ruky 2 jedenáct (396 až 1 665, medián 1 048), u ruky 3 osm (535 až 2 267, medián 1 576).

## Podoby textu a co která předpokládá

Test potřebuje vědět, kolikáté slovo od začátku jednotky které je. To je jeho slabé místo: rukopis má slitá slova a nejisté mezery. Proto běží na šesti podobách textu (řádek f34v.6, `|` je hranice políčka):

| podoba | slov (ruce 1 / 2 / 3) | co předpokládá | příklad |
|---|---|---|---|
| jak je psán | 10 584 / 10 847 / 11 765 | políčko je slovo, jak ho písař napsal; počítá se každá mezera přepisu, i nejistá | `pchedar \| chear \| … \| lr \| ar \| chedain` |
| jen jisté mezery | 9 837 / 10 109 / 10 895 | nejistá mezera přepisu není mezera | `… \| chedy \| lrar \| chedain` |
| očištěný | 10 584 / 10 847 / 11 765 | jako psaný, jen bez znaku navíc před prvním slovem řádku | `chedar \| chear \| …` |
| opatrně rozdělený | 11 968 / 12 829 / 14 334 | políčko je slovo vzorce; slité slovo jsou dvě políčka | `ched \| ar \| chear \| … \| l \| r \| ar \| ched \| ain` |
| volně rozdělený | 12 491 / 13 262 / 14 948 | totéž, horní mez řezu | `che \| dar \| chear \| …` |
| na samostatná slova | 11 835 / 11 985 / 13 410 | políčko je slovo, které rukopis píše i samo | `chedar \| chear \| …` |

Ve všech jsou sloučené volné varianty znaků (`t`→`k`, `f`→`p`, `sh`→`ch`, `ii`→`i`). Nečitelné slovo a slovo vyřazené jako šum zůstává v počtu jako prázdné políčko; kdyby vypadlo, posunulo by počítání. Podobu „jen jisté mezery“ systém korpusů nemá, postavila jsem ji ve skriptu ze sloupce mezer.

Slovo se bere dvojím pohledem: celé, a bez začátku (`qo`, `o`, `d`, `y`, `s`). Stroj S1 totiž začátek přidává až při opisu podle předchozího slova, takže do okénka patří jen zbytek.

## Kontroly

**Nula, která drží místo v řádku** (hlavní). Slova se zamíchají uvnitř stránky, ale jen mezi místy stejné třídy: kolikáté je slovo od začátku kusu psaní (řádek, nebo část řádku vedle kresby), jestli je v kusu poslední, a jestli je to první slovo odstavce. Drží tedy to, čím jsou zvláštní okraje řádku (`docs/FAKTA.md` A21, A26, A35, E23), a taky oblibu stránky. Přesune 75 až 97 % slov.

**Nula, která drží jen arch.** Slova se zamíchají volně uvnitř archu. Ukazuje, kolik z výsledku dělá samo místo v řádku.

Obou po třiceti.

**Dvě přísnější nuly pro druhý pohled** (150 zamíchání, jen pro hodnoty, které vyčnívaly): první nula doplněná o to, že slova prvního řádku odstavce zůstávají v prvních řádcích; a celé řádky přeházené mezi řádky stejné délky na stránce, což drží i to, co mají slova jednoho řádku společného.

## Předpověď před měřením rukopisu

Zapsáno 5. 10. 2026 večer, po napsání skriptu a po zkušebním běhu se třemi zamícháními na jedné ruce a jedné podobě (ruka 3, opatrně rozdělený text; tři zamíchání nestačí na žádné číslo, jen ověřila, že skript doběhne). Běh síly v tu chvíli teprve počítal, běh na rukopisu nezačal.

**Co čekám.**

1. Proti nule, která drží místo slova v řádku, nevyjde v hlavních testech (jednotka arch, čtení dopředu, celá ruka; 3 ruce × 6 podob textu × 2 pohledy na slovo, tedy 36 testů společné velikosti a 36 testů po arších) nic: odchylky mezi −2 a +2, hodnot s p do 0,05 asi tolik, kolik dá náhoda (kolem dvou z 36), žádná nad 3,4. Nejlepší velikosti budou rozházené mezi 4 a 40 a nebudou se scházet na 9, 16, 25 a 36.
2. Proti volnější nule (slova zamíchaná volně uvnitř archu) vyjde kladný signál tam, kde se bloky počítají od začátku řádku, kde se stránka čte po sloupcích a kde se jednotka počítá od konce (poslední slova řádků a odstavců jsou zvláštní). Nejvíc u rukou 2 a 3 a u rozdělených podob textu, při malých velikostech. Je to místo slova v řádku (FAKTA E23) a proti první nule zmizí.
3. Síla: zasazenou mřížku test uvidí nejlíp u ruky 3 (osm velkých archů, 500 až 2 300 slov), nejhůř u ruky 1 (27 archů kolem 340 slov). Tři ztracená slova na arch ji u ruky 1 schovají. Slepení šestiny mezer ji schová u všech rukou, i po řezu, protože řez vrátí jen 85 až 90 % hranic a po desítkách slov se počítání rozejde.

**Co z toho plyne předem.** Verdikt bude nejspíš dvojí: pro čtení „okénko = slovo, jak je psáno“ půjde mřížka po arších vyloučit aspoň u ruky 3, pro čtení „okénko = slovo vzorce a písař slova při opisu sléval“ to tímhle testem rozhodnout nepůjde.

**Co by mě překvapilo.**

- Odchylka nad 3,4 v některém hlavním testu proti nule držící místo v řádku.
- Test po arších kladný u ruky 3 a nejlepší velikosti archů na dvou až čtyřech číslech (u zasazené mřížky se to stane).
- Signál, který je v textu, jak je psán, a po řezu zmizí (to by mluvilo pro okénko = psané slovo), nebo obráceně, a který drží v obou pohledech na slovo.
- Kladný test po arších bez oblíbené velikosti: to by neznamenalo mřížku, ale nějaké pořadí slov, které rukopis podle dosavadních měření nemá.

**Co se po zapsání předpovědi změnilo, ještě před během rukopisu.** První řádky běhu síly ukázaly, že u ruky 1 test nevidí ani čistou mřížku. Přidala jsem proto dvě podoby testu (sdílená velikost; jen velikosti 9, 16, 25, 36) a běh síly pustila znovu od začátku. Předpověď jsem neměnila.

**Jak předpověď dopadla.**

- Bod 1 vyšel zhruba: mediány +0,1 (společná velikost), +0,5 (po arších) a 0,0 (sdílená); p do 0,05 mají 2, 3 a 1 test z 36. Nevyšlo „žádná nad 3,4“: dvě jsou nad (4,1 a 3,6) a jedna přesně na hraně (3,40); druhý pohled je srazil na 2,2 až 2,4.
- Bod 2 vyšel u bloků od začátku řádku (počítáno od konce: 17 testů z 36 s p do 0,05 proti volnější nule, 4 proti hlavní) a u odstavce. Nevyšel u stránky čtené po sloupcích (0 a 3 z 36).
- Bod 3 jsem přestřelila. Čekala jsem, že čistou mřížku test uvidí u všech rukou a že ji schovají až chyby. U ruky 1 ji nevidí vůbec a u textu psaného přes seznam S1 u žádné ruky.
- „Co z toho plyne“ vyšlo jen z malé části: vyloučit jde u ruky 3 jen mřížka nad slovy jazyka jedna ku jedné, ne mřížka stroje S1.
- Čtvrté překvapení zčásti nastalo: testy po arších jsou proti hlavní nule mírně kladné častěji, než dá náhoda (34 ze 432 místo 14), a oblíbenou velikost nemají. Viz níž.

## Síla: vidí test zasazenou mřížku v podmínkách rukopisu?

Zasadila jsem mřížku do textu, kde odpověď znám, a text rozložila do skutečných archů, stránek a řádků každé ruky (stejný počet slov na arch, stejné délky řádků). Velikost mřížky se střídá po arších: 9, 16, 25, 36. Poslední čtverec archu zůstane nedopsaný jako u S1.

- **Text L:** slova skutečného textu, jak jsou (šest textů: latinský herbář, tagalog, albánština, italština, stará čeština, raná nová horní němčina). Nejlepší možný případ: psané slovo je slovo jazyka.
- **Text S:** tentýž text psaný přes seznam stroje S1 (častá slova na políčkách tabulky, ostatní zkrácená), se začátky slov a pravidly opisu S1. To je stroj, kvůli kterému test vznikl. Čte se pohledem „bez začátku“.
- **Text M:** slova ruky sama, zamíchaná uvnitř archu a protažená mřížkou. Tady test nesmí ukázat nic.

Každý pokus se měří proti 20 zamícháním, která drží místo v řádku. „Bije všechna zamíchání“ se náhodou stane v jednom pokusu z 21. Náhoda, že arch trefí svou velikost, je 1 ze 37, tedy 2,7 %.

### Ruka 3 (8 archů, medián 1 576 slov)

| text a podmínka | po arších: bije všechna zamíchání | po arších: odchylka (medián) | archů, které trefily svou velikost | sdílená velikost: bije všechna | velikosti známé: hodnota při správné velikosti, medián (rozsah) |
|---|---|---|---|---|---|
| L, mřížka, počet přesný | **6 z 6** | +6,8 (4,4 až 21,0) | 31 % | 5 z 6 | +7,8 (+2,2 až +36,7) |
| L, 1 slovo na arch ztracené nebo přidané | 5 z 6 | +4,9 (1,7 až 11,5) | 21 % | 4 z 6 | +4,0 |
| L, 2 slova | 6 z 6 | +4,6 (2,5 až 11,1) | 27 % | 5 z 6 | +3,9 |
| L, 3 slova | 3 z 6 | +3,1 (0,6 až 26,0) | 15 % | 2 z 6 | +3,7 |
| L, **bez mřížky**, v pořadí řeči | 3 z 6 | +2,5 (0,2 až 7,5) | 0 % | 3 z 6 | |
| S, mřížka, počet přesný | 3 z 6 | +2,1 (−0,9 až 5,9) | 8 % | 3 z 6 | +2,0 (−1,0 až +13,2) |
| S, 1 slovo | 1 z 6 | +1,3 | 2 % | 2 z 6 | +1,6 |
| S, 2 slova | 2 z 6 | +1,9 | 6 % | 2 z 6 | +1,2 |
| S, 3 slova | 1 z 6 | +1,9 | 12 % | 1 z 6 | +1,4 |
| S, **bez mřížky** | 3 z 6 | +2,3 (−0,9 až 4,2) | 0 % | 3 z 6 | |
| S, slepeno, jak je psáno | 1 z 6 | +1,5 | 6 % | 1 z 6 | +0,8 |
| S, slepeno a rozděleno jako opatrný řez | 2 z 6 | +0,7 | 4 % | 1 z 6 | +0,3 |
| S, slepeno a rozděleno jako volný řez | 1 z 6 | +0,7 | 0 % | 0 z 6 | +0,1 |
| M (zamíchaná slova ruky) | 0 ze 4 | +0,2 | 12 % | 0 ze 4 | +0,9 |

### Ruka 2 (11 archů, medián 1 048 slov)

| text a podmínka | po arších: bije všechna zamíchání | po arších: odchylka (medián) | archů, které trefily svou velikost | sdílená velikost: bije všechna | velikosti známé |
|---|---|---|---|---|---|
| L, mřížka, počet přesný | 4 z 6 | +3,9 (−1,0 až 35,4) | 27 % | 3 z 6 | +8,6 (+2,0 až +40,1) |
| L, 1 slovo | 2 z 6 | +1,3 | 17 % | 1 z 6 | +4,5 |
| L, 2 slova | 3 z 6 | +2,0 | 18 % | 1 z 6 | +3,4 |
| L, 3 slova | 3 z 6 | +2,4 | 18 % | 3 z 6 | +3,5 |
| L, bez mřížky | 2 z 6 | +1,5 | 0 % | 3 z 6 | |
| S, mřížka, počet přesný | 2 z 6 | +1,7 (0,1 až 8,5) | 5 % | 2 z 6 | +3,3 (0,0 až +12,0) |
| S, 1 slovo | 3 z 6 | +2,4 | 5 % | 3 z 6 | +1,9 |
| S, 2 slova | 3 z 6 | +1,9 | 9 % | 2 z 6 | +1,6 |
| S, 3 slova | 1 z 6 | +0,2 | 3 % | 1 z 6 | +0,7 |
| S, bez mřížky | 4 z 6 | +3,0 | 0 % | 0 z 6 | |
| S, slepeno, jak je psáno | 2 z 6 | +0,8 | 3 % | 1 z 6 | +0,4 |
| S, slepeno, opatrný řez | 2 z 6 | +1,7 | 2 % | 2 z 6 | +0,6 |
| S, slepeno, volný řez | 1 z 6 | +0,6 | 0 % | 2 z 6 | +0,4 |
| M | 0 ze 4 | −1,0 | 7 % | 0 ze 4 | +1,2 |

### Ruka 1 (27 archů, medián 344 slov)

| text a podmínka | po arších: bije všechna zamíchání | po arších: odchylka (medián) | archů, které trefily svou velikost | sdílená velikost: bije všechna | velikosti známé |
|---|---|---|---|---|---|
| L, mřížka, počet přesný | 1 z 6 | +0,5 (−1,5 až 9,8) | 13 % | 1 z 6 | +6,1 (+1,6 až +35,0) |
| L, 1 slovo | 1 z 6 | +0,2 | 7 % | 1 z 6 | +2,7 |
| L, 2 slova | 2 z 6 | +1,0 | 9 % | 2 z 6 | +1,8 |
| L, 3 slova | 1 z 6 | +0,1 | 9 % | 2 z 6 | +2,4 |
| L, bez mřížky | 1 z 6 | +0,6 | 0 % | 1 z 6 | |
| S, mřížka, počet přesný | 2 z 6 | +0,9 (0,0 až 3,8) | 4 % | 1 z 6 | +2,3 (−0,5 až +9,8) |
| S, 1 slovo | 3 z 6 | +1,6 | 4 % | 1 z 6 | +2,6 |
| S, 2 slova | 2 z 6 | +0,9 | 6 % | 1 z 6 | +1,2 |
| S, 3 slova | 1 z 6 | +0,4 | 1 % | 1 z 6 | +1,4 |
| S, bez mřížky | 2 z 6 | +1,3 | 0 % | 3 z 6 | |
| S, slepeno, jak je psáno | 0 z 6 | +0,5 | 3 % | 1 z 6 | +0,4 |
| S, slepeno, opatrný řez | 0 z 6 | +0,6 | 2 % | 1 z 6 | +0,9 |
| S, slepeno, volný řez | 0 z 6 | +0,5 | 2 % | 1 z 6 | +1,1 |
| M | 0 ze 4 | −0,4 | 4 % | 0 ze 4 | +0,4 |

Test společné velikosti (jedno N pro všechny archy) je ještě slabší: nejlepší N je správná velikost u textu L v 1, 2 a 4 pokusech ze 6 (ruce 1, 2, 3) a u textu S v 0, 1 a 2. Jiné velikosti (12, 15, 20, 28), nový výřez mřížky na každém archu a čtverec opsaný po sloupcích dopadly u textu S stejně jako základní mřížka; jen pár archů (4, 8, 16) hůř. Všechno je ve výpisu.

### Co tabulky říkají

1. **Když velikosti archů znám, mřížka vidět je** (poslední sloupec): u slov jazyka +6 až +9 mediánem, u seznamu S1 +2 až +3. To je číslo recenze, v podmínkách rukopisu nižší.
2. **Když je neznám, vidím ji jen u ruky 3 a jen u slov jazyka.** Tam ji test našel ve všech šesti textech a třetina archů trefila svou velikost. U ruky 2 ve čtyřech textech ze šesti, u ruky 1 v jednom.
3. **U seznamu S1 ji nevidím u žádné ruky.** Test vyjde kladně u 2 až 3 textů ze 6, ale stejně často vyjde kladně i **tentýž text bez mřížky** (2, 4 a 3 ze 6). Test po arších totiž reaguje na jakékoli pořadí slov, ne jen na mřížku; mřížku od pouhého pořadí odliší až to, že arch trefí svou velikost, a to se u S1 děje u 4 až 8 % archů. Seznam S1 slévá vzácná slova do pár set políček a začátky slov losuje, takže z vazeb mezi slovy zbyde málo.
4. **Slepení a řez mřížku schovají úplně.** Když se vynechá 13,6 % mezer, je počítání mimo na 41 místech z 300 slov; po řezu s chybami opatrného pravidla na 9,5 místa, po volném na 27. Už tři chyby na arch test nepřežije.
5. **Zamíchaná slova rukopisu neukázala nic** (0 ze 4 u všech rukou), takže test si mřížku nevymýšlí.

**Závěr o síle, dřív než přijde řada na rukopis:** nulový výsledek na rukopisu nebude znamenat, že mřížka po arších není. Bude znamenat jen to, co je v bodě 2.

Dvě poznámky k tomu, jak byla síla měřena:

- Řez jsem na zasazeném textu nepouštěla skutečný, ale napodobila jsem jeho změřené chyby (opatrný: vrátí 87,5 % slepených míst a 1,8 % celých slov rozřízne vedle; volný 88,5 % a 8,9 %). Skutečná pravidla řezu jsou odečtená z rukopisu a na cizím textu řežou něco jiného: u S1 rozříznou jeho zkrácená slova s předponou. Zkusila jsem to na jednom textu a počítání bylo mimo na 17 až 47 místech na arch.
- Test jsem postavila znovu podle popisu recenze (její pomocné skripty se nedochovaly). Na 64 stejných arších po 300 slovech dává můj test při správné velikosti 2,1 až 17,0 (tagalog 2,1 / 5,5 / 17,0 / 7,8; albánština 6,6 / 12,1 / 12,9 / 13,7; latinský herbář 5,8 / 8,8 / 8,9 / 7,0), recenze uvádí 10,5 až 33. Řád sedí, čísla jsou asi o třetinu až polovinu nižší a proč, jsem nedohledala (jiné rozložení do řádků, sloučené varianty znaků, jiný řez začátku slova, jiný výřez mřížky). Tohle srovnání je jen zkouška na okraji, ve výpisech není.

## Rukopis

### Hlavní testy: jednotka arch, čtení dopředu, celá ruka, nula držící místo v řádku

Odchylky od zamíchání. V každém políčku „celá slova / bez začátku“.

| ruka | podoba textu | společná velikost | po arších | sdílená velikost |
|---|---|---|---|---|
| 1 | jak je psán | +0,8 / −1,3 | −0,9 / +2,4 | −0,1 / +1,4 |
| 1 | jen jisté mezery | 0,0 / +2,7 | 0,0 / +1,1 | −1,5 / +0,1 |
| 1 | očištěný | +0,3 / +0,2 | +0,9 / **+3,4** | +0,7 / **+3,6** |
| 1 | opatrně rozdělený | −1,1 / +0,4 | −1,5 / +0,5 | −1,4 / −0,8 |
| 1 | volně rozdělený | +2,1 / +2,3 | −0,9 / +1,0 | −0,4 / +2,3 |
| 1 | na samostatná slova | +0,2 / +0,3 | +0,9 / +0,5 | −1,1 / +1,7 |
| 2 | jak je psán | −0,1 / +0,6 | +0,9 / +1,4 | +0,7 / +0,9 |
| 2 | jen jisté mezery | +1,5 / +0,9 | 0,0 / +1,2 | +1,0 / +0,7 |
| 2 | očištěný | −0,8 / −0,1 | 0,0 / +1,4 | −0,8 / 0,0 |
| 2 | opatrně rozdělený | −0,4 / −0,5 | +0,1 / +0,6 | −0,2 / +0,1 |
| 2 | volně rozdělený | +1,5 / −0,9 | +1,9 / +1,9 | +0,6 / −0,3 |
| 2 | na samostatná slova | −1,6 / +0,1 | +0,5 / +0,1 | −1,4 / −0,7 |
| 3 | jak je psán | +0,5 / −0,5 | +2,0 / +1,5 | −0,1 / −0,9 |
| 3 | jen jisté mezery | **+4,1** / +0,7 | +0,2 / −0,1 | +1,2 / −0,6 |
| 3 | očištěný | −0,5 / −0,6 | +1,0 / −0,1 | +1,5 / −1,1 |
| 3 | opatrně rozdělený | −1,8 / −0,9 | −0,2 / −0,1 | +0,3 / −0,1 |
| 3 | volně rozdělený | −0,7 / −0,3 | −0,1 / −0,5 | +0,7 / +0,5 |
| 3 | na samostatná slova | +1,5 / +0,1 | −1,3 / −0,2 | −0,3 / +1,2 |

- Mediány 36 testů: +0,1, +0,5 a 0,0. Se třiceti zamícháními je nejmenší možné p 1/31; náhoda ho dá u 1,2 testu z 36, vyšlo u 2, 3 a 1.
- Jen velikosti 9, 16, 25 a 36: nejvýš +2,8 (společná), +1,2 (po arších), +1,7 (sdílená); p do 0,05 u 2, 0 a 0 testů.
- Nejlepší N společného testu: 5 a 26 čtyřikrát, 30 třikrát, ostatní rozházená. Velikost 16 dvakrát, 9, 25 a 36 nejvýš jednou.
- Tři tučné hodnoty jsem přeměřila se 150 zamícháními a přísnějšími nulami:
  - ruka 3, jen jisté mezery, celá slova: +4,1 při N = 15 → +2,2 (p 0,040), tentokrát při N = 5, a +0,7 proti přeházeným řádkům. Velikost se mezi běhy změnila, je to šum.
  - ruka 1, očištěný, bez začátku: po arších +3,4 → +2,4 (p 0,020) a +1,7; sdílená velikost 7 má +3,6 → +2,2 (p 0,033) a +0,4. Sedm slov je u ruky 1 obvyklá délka řádku, takže to čtu jako řádek, ne jako mřížku; ověřené to není.

### Ostatní jednotky

Každý řádek je 36 testů (3 ruce × 6 podob × 2 pohledy), nula držící místo v řádku. Odchylka: medián (nejnižší až nejvyšší); za ní počet testů s p do 0,05 (náhoda 1,2).

| jednotka | společná velikost | po arších | sdílená velikost |
|---|---|---|---|
| arch | +0,1 (−1,8 až +4,1); 2 | +0,5 (−1,5 až +3,4); 3 | 0,0 (−1,5 až +3,6); 1 |
| arch pozpátku | −0,1 (−2,5 až +2,9); 2 | +0,5 (−1,4 až +3,8); 2 | +0,2 (−1,3 až +4,6); 1 |
| strana archu | +0,4 (−1,8 až +4,6); 5 | +0,3 (−2,1 až +4,1); 3 | +0,2 (−1,3 až +4,3); 1 |
| strana archu pozpátku | +0,4 (−2,6 až +4,1); 1 | +0,4 (−1,8 až +4,0); 4 | −0,1 (−1,7 až +3,8); 2 |
| stránka | +0,2 (−2,2 až +3,7); 4 | +0,4 (−1,2 až +2,9); 3 | +0,1 (−1,2 až +1,9); 0 |
| stránka pozpátku | +0,2 (−1,7 až +5,6); 1 | +0,4 (−1,8 až +3,3); 2 | +0,1 (−1,3 až +1,8); 1 |
| odstavec | +0,3 (−1,2 až **+9,0**); 6 | +0,4 (−1,4 až +5,2); 4 | +0,1 (−1,4 až +3,2); 1 |
| odstavec pozpátku | +0,1 (−2,2 až +3,1); 1 | +0,4 (−1,6 až +4,4); 3 | +0,4 (−1,9 až +2,8); 1 |
| blok od začátku řádku | +0,2 (−2,1 až +2,7); 0 | +0,6 (−1,4 až +2,8); 4 | +0,4 (−2,1 až +3,3); 3 |
| blok od konce řádku | +0,1 (−2,7 až +4,6); 4 | +0,7 (−3,5 až +3,9); 4 | +0,3 (−2,2 až +4,3); 4 |
| stránka po sloupcích | −0,3 (−1,5 až +2,5); 1 | +0,1 (−2,0 až +1,6); 0 | 0,0 (−1,9 až +2,7); 2 |
| stránka po sloupcích pozpátku | 0,0 (−2,0 až +2,0); 0 | −0,5 (−2,3 až +2,8); 2 | −0,4 (−2,1 až +3,5); 1 |

Dohromady proti téhle nule: společná velikost má p do 0,05 u 66 testů z 1 152 (5,7 %, náhoda 3,2 %; počítám i oddíly), po arších u 34 ze 432 (7,9 %), sdílená velikost u 18 ze 432 (4,2 %). Testy po arších jsou tedy kladné asi dvakrát častěji, než dá náhoda. Oblíbenou velikost přitom nemají: nejlepší N archů jsou rozházená od 4 do 40.

Proti volnější nule (jen arch) je to podle předpovědi: bloky od konce řádku 17 testů z 36 s p do 0,05 a nejvyšší odchylka 16,4, odstavec 9 z 36 a 11,3. To je místo slova v řádku a první řádek odstavce.

### Druhý pohled na to, co vyčnívalo

Jedenáct hodnot z několika tisíc, které byly nejvýš, znovu se 150 zamícháními proti dvěma přísnějším nulám (`data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_look/sheet_period_look_run.txt`). První číslo je původní, druhé proti nule s prvním řádkem odstavce, třetí proti přeházeným celým řádkům.

| co | původně | první řádek držen | celé řádky přeházené |
|---|---|---|---|
| ruka 3, volně rozdělený, bez začátku, od odstavce, společná velikost | +9,0 (N 38) | +2,3 (N 19) | +0,7 |
| ruka 3, opatrně rozdělený, bez začátku, od odstavce | +5,1 | +0,6 | −0,6 |
| ruka 2, opatrně rozdělený, celá slova, lázně, od odstavce | +5,6 (N 15) | +3,3 (p 0,013) | +2,7 (p 0,020) |
| ruka 2, volně rozdělený, celá slova, byliny, strana archu | +7,8 (N 4) | +3,9 (p 0,007) | +2,0 (N 14) |
| ruka 1, volně rozdělený, bez začátku, farmacie, arch | +6,6 (N 5) | +3,2 (p 0,020) | +1,3 |
| ruka 3, jen jisté mezery, celá slova, blok od konce řádku | +5,7 (N 12) | +4,0 (p 0,007) | +2,1 (p 0,040) |
| totéž, po arších | +3,8 | +4,0 (p 0,007) | +3,7 (p 0,007) |
| ruka 2, volně rozdělený, bez začátku, stránka pozpátku | +5,6 (N 36) | +3,4 (p 0,007) | +2,0 (p 0,053) |
| ruka 1, jak je psán, celá slova, strana archu, po arších | +4,1 | +1,6 | +1,2 |
| ruka 1, jen jisté mezery, farmacie, stránka | +5,1 (N 16) | +2,0 (p 0,020) | +3,1 (p 0,013) |

- **Odstavec u ruky 3 byla chyba nuly.** První řádek odstavce má jiná slova (s `p` a `f`) a moje první nula je rozházela po stránce. Když zůstanou v prvních řádcích, z 9,0 je 2,3.
- **Nic nedrží nad 4 proti oběma přísnějším nulám.** Nejblíž je ruka 3, jen jisté mezery, bloky od konce řádku: po arších +4,0 a +3,7 (p 0,007, tedy pod všemi 150 zamícháními), společná velikost 12 má +4,0 a +2,1. Dvanáct slov je u ruky 3 délka řádku, takže blok počítaný od konce řádku je řádek sám a test měří místo slova od konce řádku. To moje nuly nedrží celé (drží místo od začátku a to, jestli je slovo poslední). Nejlepší N archů jsou rozházená (6, 12, 21, 22, 24, 26, 37, 38) a sdílená velikost nevyčnívá (+1,6 a +1,4).
- Tyhle hodnoty jsou vybrané jako nejvyšší z několika tisíc testů. S 150 zamícháními je nejmenší možné p 0,007 a na opravu za tolik pokusů to nestačí; čtu je jako „nevyvráceno, ale nic, co by ukazovalo na jednu velikost“.

### Proč jsou testy po arších mírně kladné

Tohle je moje čtení, ne měření. Test po arších reaguje na jakékoli pořadí slov, ne jen na mřížku: text bez mřížky v pořadí řeči ho zvedne na +0,6 až +3,0 (mediány šesti řádků „bez mřížky“ v tabulkách síly). Rukopis má mediánem kolem +0,4 a nejvýš kolem +4 až +5. Nula, která míchá slova po stránce, ruší i věci, o kterých se ví, že v rukopisu jsou a s mřížkou nesouvisí: slova jednoho řádku sdílejí koncovku, stejné jádro se vrací do tří čtyř slov, častá slova chodí ve shlucích. Proti nule, která drží celé řádky, kladných hodnot ubude, ale ne u všech. Co z toho je řádek a co odstavec, jsem neměřila.

## Co to vylučuje a co ne

**Vylučuje, slabě** (šest textů, jedna ruka, dvacet zamíchání na pokus):

- U ruky 3 mřížku měněnou po arších nad textem, ve kterém psané slovo odpovídá slovu jazyka jedna ku jedné a mezi začátkem archu a slovem se nezměnil počet slov. Zasazená dala 4,4 až 21,0 odchylky u všech šesti textů; rukopis má ve dvanácti kombinacích podoby a pohledu −1,3 až +2,0.

**Nevylučuje:**

- Mřížku nad textem psaným přes seznam (stroj S1) u žádné ruky. Test ji nevidí ani zasazenou, ani bez jediné chyby.
- Mřížku u rukou 1 a 2 vůbec (u ruky 2 nalezena ve 4 textech ze 6 i v nejlepším případě, u ruky 1 v jednom).
- Mřížku, při jejímž opisu se ztratilo nebo přidalo slovo na arch nebo víc, a tedy žádnou mřížku, pokud písař slova sléval a řez je vrací s dnešní chybou (kolem deseti míst na 300 slov).
- Mřížku větší než 40 políček a mřížku, kde slova, která k sobě patří, leží dál než 24 míst od sebe.
- Mřížku položenou na stránku tak, že čtverec zabírá několik řádků pod sebou a v řádku jen pár slov (políčka jednoho čtverce pak v přepisu nejdou za sebou). Tu test nehledal vůbec. Čtení stránky po sloupcích je jen hrubá náhrada.

**Co by bylo potřeba:**

1. Vědět odjinud, které archy mají stejnou velikost (značka na archu, pořadí ve složce). S tou znalostí je i mřížka S1 vidět, pokud je na jednu velikost dost textu: recenze měla 4 800 slov na velikost, ruce mají 2 600 až 3 400.
2. Počítat slova s chybou nejvýš asi jedno na 300. To řez slitých slov neumí.
3. Nebo míru, která počítání nepotřebuje: jestli k sobě patří slova do vzdálenosti N, ať stojí kdekoli. Ta by ale mřížku nerozlišila od volného pořadí slov.

## Meze

- Síla je ze šesti textů a 20 zamíchání na pokus; „bije všechna zamíchání“ má sama 4,8 % planých nálezů a zlomky po šestinách jsou hrubé.
- Rukopis má 30 zamíchání na nulu, takže p neklesne pod 0,032 a odchylka nejvyšší hodnoty z 37 velikostí není z normálního rozdělení. Proto druhý pohled se 150.
- Hlavní běh má první nulu bez prvního řádku odstavce. Opravená je jen u jedenácti hodnot druhého pohledu; řádky „odstavec“ v hlavní tabulce jsou tím nadsazené.
- Pořadí stránek v archu beru podle knihy, stranu archu podle toho, jestli je list v první nebo druhé půlce složky a jestli je to líc nebo rub. U skládaných listů (f85 až f90, f95, f102) je to odhad.
- Oddíl archu je druh stránky, na které má arch nejvíc slov.
- Podobu „jen jisté mezery“ a napodobený řez jsem zavedla tady; kontrolu jako vrstvy korpusu nemají.
- Text S používá tabulky stroje S1 odečtené z rukopisu, stejně jako S1 sám.

## Návrhy pro společné kapitoly

### Řádky do `docs/FAKTA.md` (kódy přidělí hlavní session)

| stav | fakt | čísla | kontrola / skript |
|---|---|---|---|
| ⚠ | Test periody skládaný od začátku archu mřížku měněnou po arších v podmínkách rukopisu nevidí, když velikost archu nezná | zasazená mřížka 9/16/25/36 po arších, 6 textů, rozložení ruky 1 / 2 / 3: nad slovy jazyka nalezena (po arších, bije 20 zamíchání) 1 / 4 / 6 ze 6, arch trefí svou velikost 13 / 27 / 31 %; nad seznamem S1 2 / 2 / 3 ze 6 a 4 / 5 / 8 %, tentýž text bez mřížky 2 / 4 / 3 ze 6; při známých velikostech hodnota při správné velikosti mediánem +6,1 / +8,6 / +7,8 (slova) a +2,3 / +3,3 / +2,0 (S1) | `sheet_period.py power`, `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_power/sheet_period_power_run.txt`; zamíchaná slova ruky 0 ze 4; náhoda trefy 2,7 % |
| ⚠ | Ztracené slovo a slepení mřížku po arších před testem schovají | ruka 3, slova jazyka, po arších odchylka mediánem: přesně +6,8 (4,4 až 21,0), 1 / 2 / 3 slova na arch +4,9 / +4,6 / +3,1; slepeno 13,6 % mezer: počítání mimo na 41 místech z 300 slov, po řezu s chybami opatrného pravidla 9,5, volného 27; nalezeno 0 až 2 ze 6 | `sheet_period.py power`; řez napodoben změřenými chybami (87,5 % a 1,8 %; 88,5 % a 8,9 %), ne puštěn |
| ✔ | Rukopis v testu periody po arších nemá nic, co by ukazovalo na jednu nebo několik velikostí | jednotka arch, 36 kombinací ruky, podoby a pohledu, nula držící místo v řádku: mediány +0,1 (společná velikost) / +0,5 (po arších) / 0,0 (sdílená), p do 0,05 u 2 / 3 / 1 (náhoda 1,2); jen 9, 16, 25, 36 nejvýš +2,8; tři nejvyšší hodnoty (4,1; 3,4; 3,6) po 150 zamícháních 2,2 až 2,4 a proti přeházeným řádkům 0,4 až 1,7 | `sheet_period.py manuscript`, `look`; `data/results/2026-10-06_sheet_period/sheet_period_run.txt`, `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_look/sheet_period_look_run.txt`; síla viz řádek výš: nulový výsledek nevylučuje |
| ⚠ | U ruky 3 je vyloučena (slabě) mřížka po arších nad textem slovo za slovo s přesným počtem slov | zasazená 4,4 až 21,0 odchylky u 6 textů ze 6; rukopis ruky 3 ve 12 kombinacích −1,3 až +2,0 | `sheet_period.py`; 6 textů, 20 zamíchání; s jedním ztraceným slovem na arch 1,7 až 11,5 |
| ✔ | Test periody od začátku odstavce ukáže signál, který je první řádek odstavce | ruka 3, volně rozdělený, bez začátku: 9,0 odchylky proti nule držící místo v řádku; když slova prvního řádku zůstanou v prvních řádcích 2,3, proti přeházeným celým řádkům 0,7 | `sheet_period.py look`, 150 zamíchání |
| ⚠ | Testy po arších jsou proti nule držící místo v řádku kladné asi dvakrát častěji, než dá náhoda, bez oblíbené velikosti | p do 0,05 u 34 testů ze 432 (náhoda 14); nejvýš ruka 3, jen jisté mezery, bloky od konce řádku: +4,0 a +3,7 proti přísnějším nulám (p 0,007); text v pořadí řeči bez mřížky dá mediánem +0,6 až +3,0 | `sheet_period.py manuscript`, `look`; čím to je (řádek, odstavec), neměřeno |

### `SIFRA.md`

- **Shrnutí nahoře („Klíč není“):** „… a mřížku, jejíž velikost se mění po arších, test tak, jak běžel, vidět nemohl.“
  → „… a mřížku, jejíž velikost se mění po arších, test nerozhodne: skládaný od začátku archu na rukopisu nic nenašel, ale zasazenou mřížku v rozložení rukopisu taky nevidí, pokud neví, který arch má kterou velikost (`docs/pozorovani/perioda_po_arsich.md`).“
- **Tabulka klíčů, řádek „mřížka měněná po arších“:** celý nahradit:
  → „| mřížka měněná po arších | otevřené, tímhle testem nerozhodnutelné. Test skládaný od začátku archu (každé N od 4 do 40, velikost volná pro každý arch, nula držící místo v řádku) na rukopisu nenašel nic: mediány 36 hlavních testů +0,1 / +0,5 / 0,0, velikosti 9, 16, 25, 36 nejvýš +2,8. Sílu ale nemá: mřížku zasazenou do rozložení rukopisu přes seznam S1 najde u 2 až 3 textů ze 6, stejně často jako tentýž text bez mřížky, a arch trefí svou velikost u 4 až 8 % archů. Slabě vyloučena je jen u ruky 3 mřížka nad textem slovo za slovo s přesným počtem slov (zasazená 4,4 až 21 odchylek, rukopis nejvýš 2,0) ([zápis](docs/pozorovani/perioda_po_arsich.md)) |“
- **„Kde testy nevidí“, odrážka „Mřížka měněná po arších“:**
  → „**Mřížka měněná po arších:** test periody skládaný od začátku archu na rukopisu běžel a nic nenašel, ale v podmínkách rukopisu nevidí ani zasazenou mřížku, pokud nezná velikost archu; jedno ztracené slovo na arch nebo slitá slova ji schovají úplně. Chybí znalost, které archy patří k sobě, a počítání slov s chybou do jednoho na 300.“

### `HYPOTEZY.md`

- **Odstavec za „Otočná mřížka pevné velikosti je vyloučená jen slabě…“:** „… mřížku, jejíž velikost se mění po arších (test periody ji tak, jak běžel, vidět nemohl) …“
  → „… mřížku, jejíž velikost se mění po arších (test periody skládaný od začátku archu na rukopisu nic nenašel, ale zasazenou mřížku v rozložení rukopisu taky nevidí) …“
- **Příloha, řádek „mřížka, jejíž velikost se mění po arších; kolo krokované jen po arších“:**
  → „| mřížka, jejíž velikost se mění po arších; kolo krokované jen po arších | ○ | [test periody skládaný od začátku archu](docs/pozorovani/perioda_po_arsich.md) na rukopisu nenašel nic (36 hlavních testů: mediány +0,1 / +0,5 / 0,0), ale sílu nemá: mřížku S1 zasazenou do archů rukopisu najde stejně často jako tentýž text bez mřížky (2 až 3 ze 6 proti 2 až 4 ze 6). Slabě vyloučena jen u ruky 3 mřížka nad textem slovo za slovo s přesným počtem slov. Rozhodlo by to až vědět, které archy patří k sobě, a spolehlivý počet slov. Kolo krokované jen po arších test nerozhodne |“
- **„Co k tomu přibylo 3. 10.“ a zmínka u třetí recenze („mřížku měněnou po arších test periody tak, jak běžel, vidět nemohl“):** doplnit větu „Test v opravené podobě běžel 5. 10.: rukopis v něm nemá nic, ale test nemá sílu (`docs/pozorovani/perioda_po_arsich.md`).“

### `docs/archiv/KARTA_2026-10-29.md`

- **Věta o testu otočné mřížky po řezu** („Signál, který test otočné mřížky ukazoval po řezu u rukou 2 a 3, je místo slova v řádku, ne mřížka … Síla testu proti takové nule je ale malá, takže mřížka pevné velikosti …“): připsat za ni „Mřížku, jejíž velikost se mění po arších, test nerozhodne: na rukopisu nic nenašel, ale nevidí ji ani zasazenou.“
- Obraz se jinak nemění: „co zůstává ve hře“ zůstává, jak je.

### `EXPERIMENTY.md`, `ZMENY.md`, `TODO.md`

- Zápis do oddílu o otočné mřížce: „Je v rukopisu mřížka, jejíž velikost se mění po arších?“ s výsledkem **otevřené (test nemá sílu)**.
- Do `TODO.md`: (1) test po arších s nulou, která drží i místo slova od konce řádku; (2) čím je mírný přebytek kladných testů po arších (řádek, odstavec); (3) mřížka položená na stránku přes několik řádků (čtverec ve dvou rozměrech), kterou tenhle test nehledá.
