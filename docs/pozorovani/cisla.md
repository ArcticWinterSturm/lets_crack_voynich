# Čísla ve Voynichově rukopisu: kde by mohla být a jestli se tak chovají

*Pozorování, 2. 10. 2026. Otázka RemoteFox: „Můžeme tam najít čísla? Na čísla bych čekal jiné znaky, nebo tak něco.“ Přepis `data/ZL3b-n.txt`, skeny `data/scans/`, dobové texty `data/period/`. Skript `scripts/archive/analysis/numerals_hunt.py`, tabulka vzácných znaků `data/results/2026-10-02_numerals_hunt/numerals_hunt.tsv`.*

Spuštění z adresáře `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/numerals_hunt.py` (celé asi 3 minuty; jednotlivé části: přidat `rare`, `columns`, `words` nebo `strokes`).

## Verdikt

1. **Zvláštní sada znaků pro číslice v běžném textu není.** Vzácné znaky jsou většinou jednorázové odchylky pera rozházené po celé knize. V receptech a lázních, kde by dávky a počty měly být nejhustší, je jich nejméně.
2. **[Tři místa se chovají jako řada, klíč nebo značení](rada_znacek.md#tri-mista), ne jako text:** kruh na f57v, sloupec na okraji f49v a sloupec na f66r. Jsou to nejlepší kandidáti na „něco jako čísla“. Žádný z nich ale nepočítá způsobem, který bych uměl dokázat.
3. **Jediné skutečné číslice v původním textu jsou na f49v: `1 2 3 4 5` obyčejnými arabskými číslicemi** vedle sloupce znaků, u jeho druhého až šestého znaku. Nejsou voynichovským písmem; inkoust se na skenu od sloupce neliší. Jestli je psal písař, nebo pozdější čtenář, ze skenu nepoznám.
4. **[Číslovky psané slovy](#3-cislovky-jako-slova) nejdou tímhle způsobem ani najít, ani vyloučit.** Ve skutečných receptářích tvoří číslovky 2–12 jen 0,3–2 % slov a moje slepé hledání je najde ve 2 z 35 skutečných textů. Že ve Voynichu nic nenašlo, tedy neříká skoro nic.
5. **[Počet čárek](#4-pocitani-tahy) `i` a počet `e` nejsou čísla 1–3.** Tři čárky jsou všude kolem 2 %; v římských číslicích je `iii` skoro stejně časté jako `ii`. `daiin` nestojí na místě dávky.
6. **[Cyklus sedmi](#cyklus-sedmi) (dny v týdnu) nikde není.** Jediná řada, která se v celém rukopisu opakuje ve stálém pořadí, je sedmnáctka na f57v.

Čím to tedy není: není to kniha, kde by vedle textu stály číslice jiným písmem, jak je tomu v latinských receptářích (`ʒ ii`, `ana lib. iii`). Jestli v ní čísla jsou, jsou zapsaná stejnými znaky jako všechno ostatní.

## 1. Jiné znaky

### Co jsem hledal

Číslice by měly tvořit malou uzavřenou sadu (deset znaků, nebo pár znaků, které se skládají jako římské `i v x`), stát samostatně nebo ve skupinách, a být husté v receptech a u diagramů. Udělal jsem soupis všech vzácných znaků přepisu: 85 kódů `@NNN;` a vzácná písmena `g x v b j z u`. U každého počet, stránky, druh lokusu a místo ve slově. Celá tabulka je v `data/results/2026-10-02_numerals_hunt/numerals_hunt.tsv`.

### Co jsem našel

93 vzácných znaků, 427 výskytů. Z 85 kódů `@NNN;` se jich **51 vyskytuje jednou** v celém rukopisu. To je opak uzavřené sady: číslice by se vracely.

| znak | výskytů | stránek | sám / na začátku / uvnitř / na konci slova / v ligatuře | kde | co to nejspíš je |
|---|---|---|---|---|---|
| `g` | 151 | 91 | 14 / 2 / 9 / 126 / 0 | 95× v posledním slově řádku | koncový tvar na konci řádku (známé, E4) |
| `x` | 41 | 17 | 11 / 10 / 12 / 8 / 0 | fRos 9, f57v 7, f66r 5 | řídké písmeno; samostatně jen v řadách na f57v a f66r |
| `v` | 15 | 2 | 8 / 3 / 0 / 4 / 0 | f57v 14, f3r 1 | znak řady na f57v |
| `b` | 15 | 14 | 0 / 0 / 0 / 15 / 0 | herbář | koncový tvar, vždy na konci slova |
| `j` | 13 | 10 | 0 / 1 / 8 / 4 / 0 | různě | varianta uvnitř slova |
| `@133;` | 11 | 11 | jen v ligatuře | různě | varianta gallows v lavici `c…h` |
| `@132;` | 10 | 10 | jen v ligatuře | různě | totéž |
| `z` | 9 | 8 | 0 / 2 / 6 / 1 / 0 | různě | varianta uvnitř slova |
| `u` | 8 | 8 | 1 / 0 / 0 / 7 / 0 | 5× konec řádku | koncový tvar |
| `@172;` | 6 | 2 | 6 / 0 / 0 / 0 / 0 | f57v 5, f66r 1 | znak řady na f57v |
| `@175;` | 6 | 4 | 0 / 0 / 0 / 6 / 0 | 5× konec řádku | koncový tvar (přepis ho střídá s `m`) |
| `@169;` `@170;` `@171;` | 5 + 5 + 5 | 1–2 | samostatně | f57v, `@169;` i f66r | znaky řady na f57v |
| `@140;` `@192;` `@164;` | 4 + 4 + 1 | 1–3 | samostatně | sloupec f49v | znaky sloupce na f49v |
| `@243;` | 3 | 3 | 3 / 0 / 0 / 0 / 0 | f19r, f20r, f49v | znak podobný dvojce, viz níže |
| ostatních 70 kódů | 1–4 | 1–4 | hlavně začátek slova nebo ligatura | různě, hlavně herbář | jednorázové tvary |

Vzácné znaky na 1000 znaků textu podle oddílu:

| oddíl | vzácných znaků | na 1000 znaků |
|---|---|---|
| kosmologie | 83 | 8,7 |
| astronomie | 22 | 5,3 |
| herbář | 171 | 3,6 |
| farmacie | 32 | 2,8 |
| zodiak | 13 | 2,0 |
| **recepty** | 62 | **1,1** |
| **lázně** | 21 | **0,7** |

Recepty a lázně mají vzácných znaků nejméně. Kosmologii táhne nahoru jediná stránka: f57v má 43 vzácných znaků, podle velikosti stránky by jich mělo být 1,1.

Kde se vzácné znaky scházejí (tři a víc v jednom lokusu): jen f57v (kruhy), f18r.3, f58v.3 a f68r2.31. Na f68r2 stojí na konci kruhového textu čtyři jednorázové znaky za sebou (`@231;@232;@233;@234;`) jako jedno slovo; je to jediný výskyt, takže se s ním nedá nic měřit.

Stránky s nejvíc vzácnými znaky: f57v 43 (čekáno 1,1), fRos 19 (6,0), f49v 10 (1,6), f66r 9 (3,7). Tři z nich jsou právě stránky se sloupci a řadami z oddílu 2.

### Znak podobný dvojce (`@243;`)

Jediný vzácný znak, který stojí víckrát samostatně v běžném textu. Dvakrát na konci řádku za slovem na `-aiin` (f19r.5 `… daiin @243;`, f20r.5 `… shosaiin @243;`), jednou uprostřed řádku (f49v.46).

![f19r, konec pátého řádku: za slovem daiin stojí samostatný znak podobný dvojce](../../images/cisla/f19r_243.jpg)

![f20r, konec pátého řádku: totéž za slovem shosaiin](../../images/cisla/f20r_243.jpg)

Na skenu je to háček podobný dnešní „2“ s tahem dolů. Stejný tvar je ve sloupci na f49v (tam ho přepis značí `@192;`). Proti číslici mluví: tři výskyty v celé knize, všechny v herbáři, a tvar je blízko běžnému `r` a `s`. Slovo z jediného `s` je v textu 310× a slovo z jediného `r` 139×, takže samostatně stojící znak tohoto tvaru není nic zvláštního. Beru to jako variantu `r`/`s`, ne jako číslici.

### Kontrola

Kdyby číslice byly běžné znaky použité samostatně, poznalo by se to na jednoznakových slovech. Ta tvoří 3,3 % slov textu (1163 z 34 977) a jsou to `s` 310, `y` 258, `l` 165, `o` 146, `r` 139, `d` 46. Pět znaků pokrývá 91 %. To je známý jev (písmeno navíc na začátku řádku E3, kousky slov rozdělených mezerou F14), ne sada deseti číslic.

## 2. Sloupce a kruhy jednotlivých znaků

Lokusy z jediného znaku jsou v přepisu na pěti stránkách: f49v (26), f66r (33), f76r (9), f75v (6), f69r (5). K tomu kruh na f57v.

### f57v: řada sedmnácti znaků, čtyřikrát dokola

![f57v, kruhy; druhý prstenec zvenku je řada jednotlivých znaků](../../images/cisla/f57v_kruhy.jpg)

Druhý prstenec má 68 jednotlivých znaků. Je to řada 17 znaků čtyřikrát za sebou:

`o l d r v x k m f @169;v t r @170; @171; y c @172;`

Shoda při posunu o 17 míst: 49 z 51 pozic. Dvě odchylky: v prvních dvou opakováních stojí `f`, ve třetím a čtvrtém `p`; v prvním `I`, pak `c`. Dvojice `p`/`f` projekt zná jako volně zaměnitelnou (B1).

![f57v, detail řady: zleva v, x, k, m, f, klikatý znak @169;v, t, r, tečkovaný @170;, velký zdobený @171;, y](../../images/cisla/f57v_rada.jpg)

Co na skenu vidím: znaky stojí jednotlivě s velkými mezerami, mezi běžnými písmeny (`o l d r k m f t y`) jsou tvary, které jinde nejsou: stříška (`v`), stříška s nožkou (`x`), klikatá čára, malý háček s tečkou, velký zdobený znak se smyčkami.

Je to číslování? **Pro:** je to jediné místo v rukopisu, kde stojí pevná řada různých znaků ve stálém pořadí a opakuje se. Přesně tak vypadá stupnice nebo pořadí (1–17 čtyřikrát, po jednom úseku na každou ze čtyř postav uprostřed). Zvláštní znaky navíc odpovídají tomu, co RemoteFox čekal. Moje [slepé hledání skupin (oddíl 3)](#slepe-hledani-a-jeho-sila) tuhle řadu najde samo jako nejsilnější skupinu v textech kruhů (skóre 0,94 proti 0,36 při zamíchání), takže hledání ve Voynichu fungovat umí.
**Proti:** sedmnáct není počet, který by v kalendáři nebo astronomii něco znamenal, a 68 také ne. V přepisu se v řadě `r` vyskytuje dvakrát a `v` dvakrát; pořadové číslování by znak neopakovalo. (Oprava podle skenu: obě `r` nejsou stejná, na 4. místě je „otazník“ a na 12. místě „dvojka“, takže se opakuje jen stříška `v`, a to jako součást složeného znaku na 10. místě.) Znaky se neskládají (žádné „deset a jedna“), takže to není římský ani poziční zápis. Devět ze sedmnácti jsou běžná písmena textu. Čtvrtý prstenec téže stránky má stejné znaky v jiném, neopakovaném pořadí (`o v l r m … d @170; c f s y l k x l r @171;`), což se k pořadovým číslům nehodí.
**Čtení:** spíš abeceda nebo klíč (výčet znaků) než čísla. Písmena jako pořadové značky (a, b, c… místo 1, 2, 3) ale byla v 15. století běžná, takže „[řada značek pro úseky kruhu](rada_znacek.md)“ vyloučená není. Rozhodnout to nejde: řada nestojí vedle ničeho, co by šlo spočítat.

### f49v: sloupec znaků u řádků, vedle něj číslice 1–5

![f49v, horní polovina sloupce: vlevo bledé číslice 1 až 5, vedle nich sloupec znaků, vpravo text](../../images/cisla/f49v_sloupec_nahore.jpg)

![f49v, dolní polovina sloupce](../../images/cisla/f49v_sloupec_dole.jpg)

Stránka má 26 řádků textu a před každým stojí zvlášť jeden znak (26 znaků, přesně jeden na řádek):

`f | o r y e ɔ | k s | p o r y e ɔ | @164; | p o r y e ɔ | d y e k y`

(`ɔ` je malý obloučkový znak, v přepisu `@140;`; druhé a třetí `r` má tvar dvojky, v přepisu `@192;`, a na skenu je to jiný tvar než `r` v první šestici.)

**Šestice `p o r y e ɔ` stojí ve sloupci dvakrát celá a potřetí se začátkem `f` místo `p`** (zase dvojice `p`/`f`). Když týchž 26 znaků zamíchám, nejdelší dvakrát opakovaný úsek má průměrně 1,9 znaku; úsek dlouhý 6 nevyšel ani jednou z 2000 pokusů. Opakování tedy není náhoda.

Vlevo od sloupce jsou u řádků 2–6 číslice `1 2 3 4 5`, tedy přesně u pětice `o r y e ɔ` při jejím prvním výskytu.

![f49v, číslice 1 až 5 vedle druhého až šestého znaku sloupce](../../images/cisla/f49v_cislice.jpg)

Co na skenu vidím: číslice jsou stejně hnědé a stejně syté jako znaky sloupce vedle nich (měření v [oddílu „Sloupec na f49v a kruh na f57v“, bod 2](#2-cislice-1-az-5); dřívější údaj „bledší a narezlejší“ neplatí). Liší se jen podobou. Tvary jsou obyčejné západní arabské číslice pozdního středověku („4“ se zavřeným okem, „5“ jako háček). Voynichovské písmo to není.

Je to číslování? **Pro:** někdo k druhému až šestému znaku sloupce připsal 1–5, tedy je četl jako řadu a první znak do ní nepočítal. Sloupec opravdu obsahuje opakovanou řadu ve stálém pořadí. Jsou v něm znaky, kterými řádek běžně nezačíná (`e` je v 99 % uprostřed slova), takže to nejsou jen odsazená první písmena řádků.
**Proti:** sloupec řádky nečísluje popořadě: po šestici přijde jeden nebo dva jiné znaky a šestice začne znovu, a hranice šestic nesedí na hranice odstavců (ty jsou za 13. a 17. řádkem). Mezery mezi šesticemi jsou jednou dva znaky, jednou jeden, takže to není ani čistý cyklus (šest ani sedm). Číslice 1–5 jsou arabské, ne voynichovské; inkoust se od sloupce na skenu neliší, takže nevím, jestli je připsal písař, nebo čtenář, který si opakování všiml.
**Čtení:** slovo nebo krátká řada napsaná třikrát pod sebou po jednom znaku na řádek, spíš klíč nebo značka než počítání. Je to ale nejpevnější „řada ve stálém pořadí u řádků“ v celém rukopisu.

### f66r: sloupec znaků a sloupec slov vedle textu

![f66r, levý okraj: úplně vlevo sloupec slov, vedle sloupec jednotlivých znaků, vpravo text](../../images/cisla/f66r_sloupec.jpg)

Vlevo od textu jsou dva sloupce: 15 slov (`rary`, `rals`, `qor`, `dary`, `ykeol`, `saly`, `salf`, `fary`…) a vedle nich 34 jednotlivých znaků:

`y o s sh y d o f @169; x air d sh y f f y o d s f c @172; x t o @195; l r t o x p d`

Stránka má 32 řádků textu, takže znak připadá zhruba na každý řádek a slovo na každý druhý. Na skenu znaky stojí v jedné svislici, odděleně od textu, a některé jsou větší a zdobnější než písmo textu (znak podobný velkému A s nožkami, velké gallows).

Je to číslování? **Pro:** vypadá to jako tabulka: slovo, znak, řádek textu. Čtyři znaky jsou společné s řadou na f57v a jinde skoro nejsou (`@169;`, `@172;`, `x`, `c`), takže samostatně stojící znaky tvoří napříč stránkami jednu zásobu.
**Proti:** žádné pořadí. 16 různých znaků se opakuje nepravidelně (`o` 5×, `y d f` po 4×, `x` 3×). Nejdelší úsek, který se vrátí, má 2 znaky, což je přesně tolik, kolik dá zamíchání (stejně dlouhý nebo delší v 1757 z 2000 pokusů). Pořadová čísla řádků by se neopakovala; cyklus by se opakoval pravidelně.
**Čtení:** značky u řádků, jejichž hodnoty se nepravidelně opakují. To by se hodilo na údaj u každého řádku (třeba množství nebo den), ale stejně dobře na písmena slov psaných svisle. Bez druhé takové stránky to nejde rozlišit.

### f76r, f75v, f69r

![f76r, levý okraj: devět znaků u prvního dlouhého odstavce](../../images/cisla/f76r_okraj.jpg)

- **f76r:** devět znaků na okraji prvního odstavce: `s d q s o l k r s`, po 2, 2, 3, 3, 3, 4, 3 a 5 řádcích. `s` je tam třikrát, takže to nejsou pořadová čísla. Rozestupy jsou nepravidelné. Vypadá to jako značky úseků dlouhého odstavce.
- **f75v:** podle poznámky v přepisu to jsou poslední znaky prvních pěti řádků zarovnané pod sebe (`s l l o r s`), tedy konce řádků, ne samostatný sloupec.
- **f69r:** šest znaků kolem hvězdy uprostřed diagramu (`y d o l s` a `ed`), po jednom u každého paprsku. Každý jiný, žádné opakování. Může to být značení šesti dílů, ale je to jediný výskyt.

![f69r, střed diagramu: šest samostatných znaků kolem hvězdy](../../images/znacky/f69r_stred_znaky.jpg)

### Cyklus sedmi

Hledal jsem v celém přepisu úsek 2 až 20 různých slov nebo znaků, který se hned zopakuje ve stejném pořadí: ve slovech lokusů, v prvních slovech řádků po stránkách a v popiscích po stránkách. Našla se jen řada na f57v (perioda 17, slouží jako kontrola, že hledání funguje) a šest náhodných dvojic typu `A B A B`. **Perioda 7 nikde, perioda 12 také ne.** Dny v týdnu ani měsíce jako opakovaná řada sedmi nebo dvanácti značek v rukopisu nejsou.

## 3. Číslovky jako slova

### Jak se číslovky chovají ve skutečných textech

Vzal jsem 272 textů z `data/period/` s aspoň 8000 slovy v šesti jazycích (latina, italština, němčina, kastilština, francouzština, čeština) a spočítal slova pro 2–12 a římské číslice `ii`–`xii` psané písmeny. „Jedna“ počítám zvlášť, protože v románských jazycích a němčině je to zároveň člen.

| text | slov | „jedna“ % | 2–12 % | z toho římsky % | shluky | další číslovka do 10 slov (zamícháno) | délka proti průměru |
|---|---|---|---|---|---|---|---|
| kastilský lékárnický spis (`castilian_compendio_boticarios_saladino`) | 34 958 | 0,72 | 1,58 | 0,27 | 2,89 | 0,44 (0,14) | 0,83 |
| italský kuchařský receptář (`italianmed_lvii_ricette_…`) | 9 380 | 1,19 | 2,12 | 1,07 | 2,10 | 0,40 (0,19) | 0,74 |
| italský receptář (`italianmed_ricettario_galante_sec16`) | 17 236 | 2,78 | 1,45 | 0,12 | 1,35 | 0,32 (0,13) | 0,91 |
| latinská *Practica* (`latin_platearius_practica`) | 40 741 | 0,03 | 0,44 | 0,28 | 1,48 | 0,15 (0,04) | 0,61 |
| latinská *Trotula* | 15 990 | 0,09 | 0,54 | 0,29 | 1,30 | 0,23 (0,06) | 0,70 |
| latinský *Macer floridus* (herbář ve verších) | 14 123 | 0,07 | 0,33 | 0,08 | 0,92 | 0,04 (0,04) | 0,80 |
| český herbář (`oldczech_herbar_se_zdravovedou`) | 16 231 | 0,20 | 0,25 | 0,02 | 1,25 | 0,15 (0,03) | 0,79 |
| české lékařské knihy 1502 | 25 029 | 0,25 | 0,77 | 0,04 | 1,97 | 0,29 (0,06) | 0,80 |
| české hvězdářství | 22 565 | 0,23 | 1,02 | 0,13 | 12,35 | 0,64 (0,12) | 0,77 |
| kastilské astronomické knihy | 257 261 | 0,82 | 1,19 | 0,30 | 2,02 | 0,26 (0,11) | 0,79 |
| kastilský lunář (`castilian_repertorio_tiempos_lunario`) | 18 743 | 0,45 | 2,75 | 2,17 | 2,16 | 0,33 (0,24) | 0,70 |

„Shluky“ je rozptyl počtu číslovek v kusech po 60 slovech dělený tímtéž po zamíchání (1 = rovnoměrně). „Další číslovka do 10 slov“ je podíl číslovek, za kterými do deseti slov stojí jiná.

Co z toho plyne:

- **Číslovek je málo.** Medián všech 272 textů je 0,29 % slov; receptáře a astronomie 0,5–2,7 %. Herbář má číslovek nejméně (0,25–0,33 %). Ve Voynichových receptech (11 600 slov) by to bylo 60 až 250 slov, v herbáři A (8000 slov) 20 až 30.
- **Četnost klesá.** Součet přes texty: dvě 19 069, tři 11 453, čtyři 6 800, pět 2 330, šest 4 831, sedm 3 313, osm 2 681, devět 2 153, deset 1 469, jedenáct 817, dvanáct 2 203. Pokles není hladký (pětka je slabá, protože římské `v` jsem pro nejednoznačnost vyřadil; dvanáctka je silnější než jedenáctka).
- **Číslovky se drží pohromadě.** V 191 textech s aspoň 0,2 % číslovek je medián shluků 1,49 a další číslovka je do deseti slov u 17 % (po zamíchání 5 %).
- **Jsou krátké.** Medián délky 0,80 průměrného slova.

### Slepé hledání a jeho síla

Ve Voynichu nemůžu hledat „slovo po jednotce“, protože [předchozí slovo další nenapovídá](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) (F1). Zbývá hledat **malou skupinu slov, která se v textu drží pohromadě**: pro 150 nejčastějších slov spočítám výskyty v kusech po 60 slovech a hledám osmici, jejíž počty spolu nejvíc stoupají a klesají.

Kontrola na skutečných textech, kde je každé slovo nahrazené kódem (35 textů, které mají mezi 150 nejčastějšími slovy aspoň tři číslovky):

| co se měří | výsledek |
|---|---|
| nejlepší nalezená osmice je aspoň z poloviny z číslovek | **2 z 35** |
| aspoň jedna ze tří nejlepších osmic | 3 z 35 |
| číslovky se drží pohromadě víc než náhodná stejně častá slova (víc než 3 sd) | 20 z 35 |

Číslovky tedy shluky tvoří v polovině textů, ale naslepo je skoro nikdy nenajdu, protože se stejně shlukují slova jednoho tématu (názvy nemocí, bylin, planet). Našly se jen v pařížském deníku (`frm_journal_dun_bourgeois_de_paris`) a v lehnické právní knize (`enhg_liegnitzer_stadtrechtsbuch_a`); v žádném receptáři.

Druhá kontrola, zasazený signál: do voynichovských receptů jsem na místa, kde má skutečný text číslovky, vložil značky `N2`–`N12`. Z 39 textů hledání zasazené číslovky našlo u **5** (české hvězdářství, kastilská kniha o hvězdných obrazech, *De proprietatibus rerum*, *Poridat de las poridades* a lehnická právní kniha; číslovky v nich stojí v hustých výčtech). U žádného receptáře ani lékařského textu.

**Síla hledání je tedy asi 6–13 %.** Negativní výsledek níže je slabý.

### Co hledání našlo ve Voynichu

| část | slov | nejlepší osmice | skóre | zamícháno celé | zamícháno uvnitř stránek |
|---|---|---|---|---|---|
| recepty (ruka 3) | 11 603 | `qokeey qokeedy qokedy otedy okeedy qokey okedy lkedy` | 0,243 | 0,127 ± 0,006 | 0,214 ± 0,012 |
| lázně (ruka 2) | 6 251 | `qokedy otedy tedy olkedy keedy dshedy otey dor` | 0,233 | 0,193 ± 0,012 | 0,216 ± 0,009 |
| herbář A (ruka 1) | 8 020 | `daiin cthor otaiin chodaiin qotol qotor choiin ytor` | 0,197 | 0,178 ± 0,011 | 0,204 ± 0,011 |
| kruhy a paprsky | 2 721 | `k m t @170; @171; @172; f @169;v` | 0,936 | 0,364 ± 0,027 | |

- **Recepty:** nejlepší osmice jsou slova na `-edy`/`-eey` s předponou `qok-`/`ok-`. Proti zamíchání celé sekce je to silné, ale když slova zamíchám jen uvnitř stránek, zbude 2,4 sd. Skupina tedy drží pohromadě hlavně proto, že některé stránky mají těch slov víc. To je známý [posun slovníku po stránkách](../archiv/EXPERIMENTY_do_2026-10-29.md#slovnik-stranek-pomaly-drift-nebo-obsah), ne číslovky: osm tvarů jednoho vzoru, které tvoří 5 % slov sekce, je na číslovky moc (skutečné receptáře 0,5–2 %) a nejsou krátké.
- **Lázně a herbář A:** nejlepší osmice se od zamíchání uvnitř stránek neliší (1,9 sd a méně než 0).
- **Kruhy:** hledání samo najde řadu z f57v. To je jediné místo, kde skupina vyčnívá jasně.

**Kandidát na číslovky mezi slovy tedy není.** Ale podle kontrol by tam hledání číslovky našlo jen zhruba v jednom případě z deseti, takže z toho neplyne, že tam nejsou.

## 4. Počítání tahy

Otázka: jsou `ain`, `aiin`, `aiiin` a `e`, `ee`, `eee` čísla 1, 2, 3 jako římské `i`, `ii`, `iii`?

### Rozložení počtů

| část | slov | slova na `-a(i)n` % | i : ii : iii (%) | e : ee : eee (%) | `dain` / `daiin` / `daiiin` (počet) |
|---|---|---|---|---|---|
| recepty, ruka 3 | 11 142 | 18,5 | 35 : 63 : 2 | 60 : 37 : 4 | 48 / 123 / 3 |
| herbář, ruka 1 | 8 020 | 14,3 | 15 : 84 : 2 | 70 : 26 : 4 | 81 / 387 / 9 |
| lázně, ruka 2 | 6 251 | 12,9 | 53 : 45 : 2 | 71 : 28 : 1 | 40 / 81 / 2 |
| herbář, ruka 2 | 2 359 | 14,4 | 19 : 78 : 3 | 77 : 21 : 2 | 6 / 55 / 3 |
| farmacie, ruka 1 | 2 318 | 12,4 | 15 : 84 : 2 | 70 : 28 : 3 | 12 / 96 / 2 |
| text, ruka 2 | 1 787 | 17,3 | 26 : 68 : 6 | 73 : 24 : 3 | 11 / 16 / 0 |

Proti číslům mluví tři věci:

- **Trojka skoro není.** Tři čárky mají 2 % slov na `-a(i)n` ve všech částech, tři `e` 1–4 %. Ve skutečných textech jsou římské číslice psané čárkami v poměru `ii` 3266 : `iii` 2705 : `iiii` 1880, tedy trojka má 83 % dvojky. Ve Voynichu má 2–9 %.
- **Je jich moc.** Slova na `-a(i)n` tvoří 12–18 % všech slov; samotné `daiin` 4,8 % herbáře A. Číslovky 2–12 dohromady mají ve skutečných herbářích 0,3 %.
- **V receptech není rozložení „číselnější“ než jinde.** Liší se [podle ruky](../../PISARI.md) (ruka 1: 15 : 84 : 2 v herbáři i ve farmacii), což projekt už ví (B4).

Jedna věc ale s „[je to jen zvyk písaře](../archiv/EXPERIMENTY_do_2026-10-29.md#je-pocet-carek-i-ain-aiin-zvyk-pisare)“ úplně nesedí: **táž ruka 2 píše v lázních jednu čárku v 53 %, v herbáři v 19 %.** Platí to i pro jeden kmen: `dain`/`daiin` 40/81 v lázních proti 6/55 v herbáři. Počet čárek tedy závisí i na oddílu nebo na tom, co se píše. Neříká to, že jde o čísla (v lázních se od herbáře liší skoro všechno), ale B4 by stálo za to přeměřit po oddílech.

### Kde stojí `daiin`

Dávka by v receptu stála na stálém místě (typicky ke konci položky nebo po názvu přísady). Podíl slova na daném místě, v závorce odchylka od podílu v celé části:

| část | `daiin` celkem | první slovo řádku | poslední slovo řádku | poslední slovo odstavce |
|---|---|---|---|---|
| recepty (292 odstavců) | 1,11 % | 5,8 % (+13 sd) | 0,2 % (−2,5 sd) | 1,4 % (+0,4 sd) |
| lázně (87 odstavců) | 1,30 % | 2,6 % (+3,0 sd) | 1,2 % (−0,1 sd) | 0,0 % (−1,1 sd) |
| herbář A (179 odstavců) | 4,83 % | 4,0 % (−1,2 sd) | 7,2 % (+3,5 sd) | 11,7 % (+4,3 sd) |

- **V receptech `daiin` na konci odstavce nestojí** častěji než kdekoli jinde. Stojí na začátku řádku, což je známé [písmeno navíc před prvním slovem řádku](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) (E3: `d` + `aiin`).
- **Odstavec bez jediného slova na `-aiin`:** v receptech 5 z 292 (při zamíchání 1,8 ± 1,3). „Každý recept má svou dávku“ z toho neplyne ani jedním směrem; při 18 % slov je `-aiin` skoro v každém odstavci i náhodou.
- **Slovo před `daiin`/`aiin`:** v receptech nejčastěji `or` (20×, náhodou 2,6), `r`, `ar`, `s`. To jsou známé kousky rozdělených slov (`or ain`, F14), ne jednotky míry.
- **Herbář A:** odstavec končí slovem `daiin` v 11,7 % (21 ze 179), dvakrát častěji než náhodné místo. Zčásti je to konec řádku (7,2 %; F15 ví, že `dain` ke konci řádku přibývá). Je to jediné místo, kde `daiin` stojí tam, kde by mohla stát závěrečná dávka, ale stejně dobře tam může stát běžné koncové slovo věty.
- **Týž kmen se dvěma počty čárek v jednom řádku** (`dain … daiin`): 128 řádků, při zamíchání uvnitř stránek 121 ± 10. Žádný přebytek; řádky „jedna toho, dvě onoho“ netvoří.

## Sloupec na f49v a kruh na f57v: je to táž řada?

> !! **Vysoká priorita.** Sloupec na f49v a prstenec na f57v jsou jediná dvě místa v rukopisu, kde stojí řada jednotlivých značek v pevném pořadí, takže jsou to hlavní kandidáti na zapsané nastavení pomůcky (viz `docs/hypotezy_agenti/mechanismus.md`, [odkaz](../hypotezy_agenti/mechanismus.md)).

*Pozorování na skenech, 2. 10. 2026. Skeny `data/scans/f49v.jpg` (1500 × 1926) a `data/scans/f57v.jpg` (3028 × 3769), přepis `data/ZL3b-n.txt`. Skript na pořadí: `scripts/archive/analysis/column_ring_order.py`, spouští se z kořene projektu `uv run python scripts/archive/analysis/column_ring_order.py`. Znak má na f49v 15 až 30 bodů, na f57v 40 až 80 bodů, takže kruh je čitelný mnohem lépe než sloupec.*

**Krátká odpověď.** Zásoba tvarů je společná: pět ze šesti znaků řady `p o r y e ɔ` má v prstenci znak téhož tvaru, a sedí i jemnost, kterou jsem nečekal (sloupec i prstenec rozlišují „otazník“ `r` a „dvojku“ `@192;` jako dva různé znaky). Že je to táž řada, ale skeny nedokládají: obloučku `ɔ` v prstenci nic neodpovídá, společné znaky v prstenci nestojí vedle sebe (místa 1, 4 nebo 12, 9, 15, 16) a shoda pořadí „čtyři z pěti“ vyjde u 46 % všech možných pořadí šestice.

**Dvě ztotožnění, na kterých stojí výpočet v `docs/pozorovani/rada_znacek.md`** ([odkaz](rada_znacek.md); tam vychází, že `o r y e ɔ` jde přesně po místech 1, 4, 15, 16, 17 kruhu):

- **(a) `e` ze sloupce f49v = znak `c` na 16. místě kruhu: nejde poznat, spíš ne.** Oba jsou oblouk otevřený doprava. Znak kruhu má ale dlouhý rovný horní tah a je dvakrát širší než vyšší; `e` ve sloupci je kulaté, asi tak široké jako vysoké, a dlouhý horní tah nemá v žádném ze tří čitelných výskytů. Na f49v má znak jen kolem 10 bodů, takže to nemohu ani vyloučit.
- **(b) oblouček `@140;` = `@172;` na 17. místě kruhu: ne.** `@172;` je vidlička se třemi rameny, oblouček je oblouk otevřený doleva. Nesedí ani na `@170;` (nízký háček se dvěma tečkami), ani na `@171;` (velký zdobený znak). Oblouček v kruhu partnera nemá.
- **Na f66r naopak obojí platí:** `c` a `@172;` ve sloupci f66r jsou tytéž tvary jako 16. a 17. místo kruhu a stojí hned za sebou ve stejném pořadí.

Z přesné shody pěti míst tak po kontrole na skenu zbývá `o r y` jistě (místa 1, 4 nebo 12, 15), `e` možná a `ɔ` ne. Podrobně v bodu 7.

### 1. Sloupec na f49v znak po znaku

![f49v, všech 26 znaků sloupce, zvětšeno šestkrát až sedmkrát; nad každým číslo řádku a přepis](../../images/cisla/f49v_sloupec_26.jpg)

| řádek | přepis | co vidím | jistota | sedí přepis? |
|---|---|---|---|---|
| 1 | `f` | vysoký znak s jednou nohou, nahoře hranatá hlavička se smyčkou vpravo, vlevo velký hák stažený dolů; stojí výš a je větší než ostatní | střední | druh znaku ano, `f` proti `p` nerozhodnu |
| 2 | `o` | kroužek | jisté | ano |
| 3 | `r` | „otazník“: nahoře otevřený hák, dole tlustá patka vlevo | jisté | ano, je to běžné `r` textu |
| 4 | `y` | „devítka“ | jisté | ano |
| 5 | `e` | bledá tečka asi 6 bodů, tvar nejde poznat | **nejisté** | nevím; místo obsazené je |
| 6 | `@140;` | tenký oblouk otevřený doleva, jako pravá závorka | jisté, že oblouk | ano |
| 7 | `k` | dvě nohy, smyčka vpravo nahoře | jisté | ano |
| 8 | `s` | malá zavřená smyčka vlevo nahoře, z ní hák a ocásek dolů | střední | asi ano; není to ani `r` z řádku 3, ani dvojka z řádku 11 |
| 9 | `p` | jedna noha, dvě smyčky na příčce, vlevo hák | jisté | ano |
| 10 | `o` | kroužek | jisté | ano |
| 11 | `@192;` | „dvojka“: oblouk shora a zvlášť rovná vodorovná čárka dole | jisté | ano |
| 12 | `y` | „devítka“ | jisté | ano |
| 13 | `e` | malé `c` | jisté | ano |
| 14 | `@140;` | drobný narezlý znak, oblouk doleva se zoubkem uprostřed, skoro jako malá trojka | **nejisté** | spíš ano |
| 15 | `@164;` | nahoře zavřená smyčka, pod ní háček otevřený doprava; jako nedotažená osmička | střední | jediný výskyt, není s čím srovnat |
| 16 | `p` | totéž co řádek 9 | jisté | ano |
| 17 | `o` | kroužek | jisté | ano |
| 18 | `@192;` | „dvojka“ s rovnou čárkou dole, totéž co řádek 11 | jisté | ano |
| 19 | `y` | „devítka“; vlevo od ní dvě tři tmavé tečky | jisté | ano |
| 20 | `e` | malé `c`, bledé | střední | ano |
| 21 | `@140;` | tmavší a větší než v řádcích 6 a 14; oblouk doleva, uvnitř ještě jeden tah, takže vypadá skoro zavřeně | střední | ano, ale je to nejméně „čistý“ oblouk ze tří |
| 22 | `d` | „osmička“ | jisté | ano |
| 23 | `y` | „devítka“ s dlouhým ocasem | jisté | ano |
| 24 | `e` | malé `c`, bledé | střední | ano |
| 25 | `k` | bledý znak se dvěma nohama a smyčkou vpravo | střední | `k` nebo `t`, nerozhodnu |
| 26 | `y` | „devítka“ | jisté | ano |

Přepis tedy sedí ve všech 26 řádcích, s výhradou u řádků 1, 5, 14 a 25, kde sken nestačí na rozhodnutí.

**Je `@192;` týž tvar jako `r` ve třetím řádku? Ne.** Oba připomínají dvojku, ale `r` v řádku 3 je „otazník“ s patkou vlevo dole (tak vypadá `r` i v textu vedle), kdežto `@192;` v řádcích 11 a 18 má dole samostatnou rovnou čárku a je to opravdu tvar dnešní „2“. Řádky 11 a 18 jsou spolu stejné. Řada tedy není třikrát táž: poprvé `p o r y e ɔ`, podruhé a potřetí `p o 2 y e ɔ`. Buď písař psal týž znak dvěma způsoby, nebo jsou to dva znaky; prstenec na f57v mluví pro druhou možnost (bod 3).

**Je první znak `f` a pozdější `p` týž druh znaku? Ano, druh je týž:** jedna noha, hlavička, hák vlevo. Řádky 9 a 16 jsou spolu stejné a mají zřetelně dvě smyčky. První znak je větší, hlavičku má hranatou a hák vlevo mnohem delší. Jestli má jednu smyčku (`f`), nebo dvě (`p`), ze skenu nepoznám. Stojí nad prvním řádkem odstavce, kde bývá první znak zdobený, takže rozdíl může být jen ozdoba.

**Oblouček `@140;`** je ve třech výskytech třikrát trochu jiný: v řádku 6 čistý tenký oblouk, v řádku 14 drobný se zoubkem, v řádku 21 tmavý a skoro zavřený. Společné mají jen to, že se otvírají doleva, opačně než `e`. Že jde třikrát o týž znak, beru z místa v řadě, ne z tvaru.

**`@164;`** je smyčka s háčkem pod sebou. Tvarem je nejblíž `s` z řádku 8 a znaku na 12. místě prstence v jeho prvním opakování (bod 3), ale jistota je malá.

### 2. Číslice 1 až 5

![f49v, prvních šest řádků: vlevo číslice 1 až 5, vedle nich sloupec, vpravo text](../../images/cisla/f49v_cislice_radky.jpg)

- **Stojí u řádků 2 až 6**, tedy u znaků `o r y e ɔ`. U prvního znaku (`f`) číslice není. Výšky sedí na pár bodů: „1“ ve výšce 325 a `o` 327, „2“ 361 a `r` 360, „3“ 415 a `y` 415, „4“ 460 a `e` 454, „5“ 493 a `ɔ` 488. Číslice stojí asi 85 bodů vlevo od sloupce.
- **Počítání tedy začíná u `o`, ne u `p`.** Kdo číslice psal, bral první znak jako něco jiného než člen řady (třeba jako ozdobný začátek odstavce) a řadu četl `o r y e ɔ`.
- **Níž ve sloupci žádná další číslice není.** Prošel jsem okraj vlevo od sloupce v celé výšce se zvýšeným kontrastem. Je tam jen tmavá tečka vlevo od řádku 14 a dvě tři tečky vlevo od řádku 19; tvar číslice nemá žádná z nich. U druhého a třetího opakování řady číslice nejsou.
- **Inkoust: rozdíl proti sloupci nevidím.** Změřil jsem barvu nejtmavších bodů: číslice jsou o 43 až 77 stupňů tmavší než pergamen kolem, znaky sloupce v týchž řádcích o 31 až 82, text vedle o 60 až 70. Odstín hnědé je stejný. Šířka tahu je také podobná (asi 3 body). Dřívější tvrzení tohoto dokumentu, že číslice jsou bledší a narezlejší, tedy neplatí; kolem „1“ je narůžovělá skvrna, která ten dojem dělá. Jiná je jen sama podoba: jsou to arabské číslice, ne voynichovské znaky. „4“ je vzpřímená a zavřená jako dnešní, „5“ má dlouhý praporek, „1“ má nahoře háček. Jestli je psala táž ruka, nebo pozdější, ze skenu rozhodnout neumím.

### 3. Tvary: sloupec proti prstenci

![f57v, druhý prstenec rozvinutý do řádků: sedmnáct míst řady ve čtyřech opakováních](../../images/cisla/f57v_rada_ctyrikrat.jpg)

![Srovnání: vlevo znaky ze sloupce f49v, vpravo znak z téhož místa prstence f57v ve všech čtyřech opakováních](../../images/cisla/sloupec_kruh_srovnani.jpg)

| znak sloupce | týž tvar v prstenci? | místo v řadě | jistota |
|---|---|---|---|
| `p` | ano: jedna noha, smyčky, hák vlevo | 9. (přepis `f f p p`) | jisté |
| `o` | ano | 1. | jisté |
| `r` („otazník“, řádek 3) | ano: otazník s patkou | 4. | jisté |
| `@192;` („dvojka“, řádky 11 a 18) | ano: dvojka s čárkou dole; přepis ji tu píše `r` | 12. | střední až jisté; ve druhém opakování je shoda úplná, v prvním má znak nahoře smyčku |
| `y` | ano | 15. | jisté |
| `e` | spíš ano: znak přepsaný `c` je také `c` otevřené doprava, jen větší a s dlouhým rovným horním tahem (v prvním opakování skoro ležatá čárka s háčkem) | 16. | střední |
| `ɔ` (`@140;`) | **ne** | žádné | jisté |

- **`e` a `c` na 16. místě:** týž základní tvar, jiná velikost a jiný horní tah. Ve sloupci je `e` tak malé a bledé, že víc říct nejde.
- **Oblouček a `@172;` (17. místo):** `@172;` je vidlička, tvar „Y“ položený na bok, se třemi rameny. Oblouk to není. **`@170;`** (13. místo) je nízký háček se dvěma tečkami, **`@171;`** (14. místo) velký zdobený znak. Žádný z nich není oblouček. Jediná výhrada: oblouček v řádku 14 má uprostřed zoubek a je tak malý, že by pod ním mohlo být cokoliv.
- **Prstenec má dvě „r“ a nejsou stejná.** Přepis píše na 4. i na 12. místě `r`. Na skenu je na 4. místě otazník a na 12. místě dvojka, ve všech čtyřech opakováních. Stejný rozdíl dělá sloupec mezi řádkem 3 a řádky 11 a 18. To je nejpevnější shoda obou míst: obě znají dvojku jako zvláštní znak, který se v běžném textu skoro nevyskytuje.
- **Další společné znaky mimo šestici:** `k` (sloupec řádky 7 a 25, prstenec 7. místo) a `d` (řádek 22, 3. místo). `s` z řádku 8 a `@164;` z řádku 15 mají smyčku nahoře a háček dole, podobně jako 12. místo prstence v prvním opakování; to je slabá podoba, ne shoda.
- Sloupec má 11 různých tvarů (`p/f o r 2 y e ɔ k s @164; d`). Z nich má prstenec jistě 7 (`p o r 2 y k d`), jeden asi (`e`), tři ne (`ɔ`, `s`, `@164;`). Z druhé strany: 9 ze 17 míst prstence ve sloupci není (`l v x m @169;v t @170; @171; @172;`).

### 4. Pořadí

Řada prstence s čísly míst a pod ní šestice ze sloupce, zarovnaná na místa stejných tvarů:

| místo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| prstenec | `o` | `l` | `d` | `r` | `v` | `x` | `k` | `m` | `p` | `@169;v` | `t` | `2` | `@170;` | `@171;` | `y` | `c` | `@172;` |
| sloupec, 1. šestice | `o` | | | `r` | | | | | `p` | | | | | | `y` | `e` | |
| sloupec, 2. a 3. šestice | `o` | | | | | | | | `p` | | | `2` | | | `y` | `e` | |

Sloupec čte `p o r y e ɔ`, tedy místa **9, 1, 4, 15, 16** (první šestice) a **9, 1, 12, 15, 16** (druhá a třetí). Oblouček místo nemá.

- **Ve shodném pořadí jsou čtyři z pěti:** `o r y e` (místa 1, 4 nebo 12, 15, 16 jdou vzestupně). Mimo pořadí je `p`: ve sloupci stojí první, v prstenci až za `o` a `r`. Když se prstenec čte od 9. místa dokola, je ve shodě `p 2 y e` a mimo pořadí je `o`. Všech pět najednou nesedí při žádném začátku.
- **Souvislý kus to není.** Mezi společnými znaky leží v prstenci 2, 4 nebo 7, 5 nebo 2 a 0 jiných znaků. Jen `y` a `e` (15. a 16. místo) stojí hned vedle sebe v obou řadách.
- **Jak často to vyjde náhodou** (skript projde všech 720 pořadí šestice a pro každé hledá nejlepší začátek čtení prstence):

| jak se tvary párují | společných | ve shodě | stejně dobrých nebo lepších pořadí |
|---|---|---|---|
| podle skenu (`r` na 4. místě, nebo `2` na 12. místě) | 5 ze 6 | 4 | 330 ze 720, tedy 46 % |
| volně (`r` smí být 4. i 12. místo) | 5 ze 6 | 4 | 480 ze 720, tedy 67 % |
| kdyby oblouček byl `@172;` (sken to nepodporuje) | 6 ze 6 | 5 | 180 ze 720, tedy 25 % |

Shoda pořadí tedy nic nedokládá: skoro každé druhé náhodné pořadí je stejně dobré. Je to dáno tím, že prstenec je kruh a společných znaků je jen pět. Pořadí samo neříká ani „táž řada“, ani „jiná řada“.

Jedna věc stojí za zapsání: číslice začínají u `o`, a řada bez prvního znaku (`o r y e`) je s prstencem ve shodě celá, a to při čtení od jeho vlastního začátku (místo 1 je `o`). Náhodě to neuniká (čtyři znaky ve shodě při volném začátku nejsou vzácné), ale je to nejjednodušší popis toho, co oba zápisy spojuje: **`o … r … y e` v tomto pořadí, začínající znakem `o`.**

### 5. Stojí `o r y e` ještě jinde?

Z přepisu, na sken jsem se díval jen u čtvrtého prstence f57v.

- **f66r, sloupec 34 znaků** (`y o s sh y d o f @169; x air d sh y f f y o d s f c @172; x t o @195; l r t o x p d`): `r` je tam jednou, `e` vůbec. Jediný kus je `c @172;` vedle sebe, což je 16. a 17. místo prstence ve správném pořadí (přepis to sám poznamenává). Dvojice `y o` je tam dvakrát, ale v opačném pořadí než ve sloupci f49v. Řada `o r y e` tam není.
- **f76r** (`s d q s o l k r s`): `o … r` v tomto pořadí, mezi nimi `l k`. V prstenci je pořadí `o l d r … k`, tady `o l k r`. Nic.
- **f75v** (`s l l o r s`): `o r` vedle sebe. Jsou to ale konce řádků, ne sloupec značek, a dvojice `or` je v textu běžná.
- **f69r** (`y d o l s`, `ed`): nic.
- **Čtvrtý prstenec f57v** (lokus `f57v.5`): na skenu čtu od začátku `o ʌ l r m aiin d @170; c f r y l k x l r @171; ar o ? y t l r d y dar …`. Dvě místa:

![f57v, čtvrtý prstenec, dva výřezy rozvinuté do řádku: nahoře znaky @170;, c, f, r, y; dole o, bledý znak s tečkou, y, t, l, r](../../images/cisla/f57v_ctvrty_prstenec.jpg)

  - **`c f r y`** hned za sebou (horní výřez). `f r y` je `p r y` ze sloupce bez `o`; `r` tu má tvar otazníku, ne dvojky. `c` (tedy `e`) stojí před nimi, ne za nimi.
  - **`o ? y`** (dolní výřez): kroužek, pak bledý tah s tmavou tečkou nahoře, který přepis čte `r`, pak znak, u kterého si přepis není jistý (`[a:?]`) a který na skenu vypadá jako `y`. Kdyby prostřední znak bylo `r`, stálo by tu `o r y` jako ve sloupci. Prostřední znak ale otazník s patkou není; nejisté.
  - Čtvrtý prstenec řadu neopakuje, takže jde nejvýš o krátké kusy.

Celá řada `o r y e` tedy jinde jako jednotlivé znaky nestojí. Kusy: `r y` s `f` před sebou a možná `o r y` ve čtvrtém prstenci téže stránky.

### 6. Co je na f57v nakresleno

![f57v, celý kruh; červené čárky a čísla ukazují, kde v druhém prstenci začíná každé ze čtyř opakování řady](../../images/cisla/f57v_ctvrtiny.jpg)

- **Čtyři soustředné prstence a střed.** Zvenku: první prstenec je souvislý text (lokus `f57v.2`), u jeho začátku vlevo nahoře stojí vně kruhu jedno slovo (`dairal`). Druhý prstenec je řada jednotlivých znaků (68 znaků). Třetí prstenec je zase text. Čtvrtý prstenec jsou jednotlivé znaky a mezi nimi několik slov. Prstence jsou odděleny tenkými kružnicemi. Všechny čtyři začínají zhruba na témže místě, vlevo nahoře (asi 300° od svislice ve směru hodin); u třetího a čtvrtého je tam krátká příčná čárka nebo mezera.
- **Uvnitř čtyři postavy** do pasu, hlavami ke středu stran: nahoře (12°), vpravo (93°), dole (182°), vlevo (270°). Horní je vidět shora nebo zezadu, s rozježenými vlasy a rozpaženýma rukama. Pravá má tvář z profilu a drží v ruce kulatý předmět. Dolní je z profilu s dlouhými vlasy a zvednutou rukou. Levá má tvář obrácenou vzhůru, dlouhé vlasy a ruku nataženou dolů. Postavy jsou kreslené stejným inkoustem jako písmo a nejsou vybarvené, jen vlasy mají nažloutlý tón.
- **Ve středu** obrys o osmi lalocích (jako květ nebo oblak) a v něm kroužek s tečkou. Mezi středem a postavami je osm [krátkých nápisů psaných paprskovitě](../popisky/f57v.md) (v přepisu čtyři `@L0` a čtyři `@Ro`).
- **Přes stránku prosvítá** zelená kresba z druhé strany listu; k diagramu nepatří.
- **Čtyři opakování a čtyři postavy.** Řada začíná znakem `o` na úhlech 307°, 46°, 137° a 221°; hranice mezi opakováními jsou tedy na úhlopříčkách (303°, 44°, 135°, 220°), v mezerách mezi postavami. Každé opakování tak leží nad jednou postavou: středy úseků jsou na 354°, 90°, 177° a 261°, postavy na 12°, 93°, 182° a 270°. Rozdíl je 18°, 3°, 5° a 9°. Řada tedy odpovídá jak čtyřem dílům kruhu, tak čtyřem postavám, protože postavy stojí uprostřed dílů. Úseky nejsou přesně stejné (99°, 91°, 84° a 86°); první je nejdelší a poslední dva jsou stlačené, jak bývá, když písaři dochází místo. Nad hlavou postavy stojí pokaždé 10. až 12. místo řady (`@169;v`, `t`, dvojka), tedy ne začátek ani přesný střed.

### 7. Rozhodující ztotožnění ve velkém zvětšení a sloupec na f66r

![Nahoře e ze sloupce f49v proti 16. místu kruhu a znaku c z f66r; pod tím oblouček ze sloupce f49v proti 17., 13. a 14. místu kruhu](../../images/cisla/sloupec_kruh_e_obloucek.jpg)

Měřítka výřezů nejsou stejná, protože sken f49v má poloviční rozlišení. Přepočteno na stejnou velikost stránky je `e` na f49v asi 20 bodů široké a 24 vysoké, znak na 16. místě kruhu asi 45 širokých a 25 vysokých.

| otázka | odpověď | proč |
|---|---|---|
| (a) `e` na f49v = 16. místo kruhu (`c`) | **nejde poznat, spíš ne** | týž směr otevření, ale jiné proporce: v kruhu dlouhý rovný horní tah (ve třech opakováních ze čtyř), na f49v kulaté malé `c`. Řádek 5 je jen tečka, řádky 13, 20, 24 jsou kulaté |
| (b) oblouček na f49v = 17. místo kruhu (`@172;`) | **ne** | vidlička proti oblouku; řádky 6 a 21 jsou jasné, řádek 14 je nečitelný |
| oblouček = 13. místo (`@170;`) | ne | háček na lince se dvěma tečkami nad sebou |
| oblouček = 14. místo (`@171;`) | ne | velký znak se smyčkami přes celou výšku prstence |

**Sloupec znaků na f66r proti kruhu:**

![Znaky ze sloupce f66r proti místům kruhu f57v](../../images/cisla/f66r_kruh_srovnani.jpg)

| znak na f66r | proti čemu | odpověď |
|---|---|---|
| `c` (22. znak sloupce) | 16. místo | **ano, týž tvar**: háček vlevo dolů a dlouhý rovný tah doprava |
| `@172;` (23. znak) | 17. místo | **ano, týž tvar**: vidlička, nejvíc jako ve druhém a třetím opakování |
| `x` (10., 24., 32. znak) | 6. místo | ano |
| `@169;` (9. znak) | 10. místo (`@169;v`) | **ne.** V kruhu je to velký znak z klikaté smyčky a stříšky. Na f66r je to malý bledý znak ze dvou krátkých tahů nad sebou (dole háček jako malé `c`, nad ním čárka). Velikostí a tím, že má značku nad sebou, je blíž 13. místu (`@170;`), ale ani to není shoda. Nejisté |
| `@195;` (27. znak) | okolí `o`, `l`, `d` | bledý krátký tah dolů a z něj rameno doprava se ztluštělým koncem. Znaku `l` (2. místo, smyčka s křížením) ani `d` se nepodobá. Nejblíž je vidličce ze 17. místa, hlavně jejímu bledému čtvrtému opakování, jen je menší. Podobá se i bledému znaku s tečkou ve čtvrtém prstenci (bod 5). **Nejisté** |
| `sh` (4. a 13. znak) | 10. místo | přepis píše `sh`, ale na skenu to běžné `sh` není: nahoře smyčka nebo kaňka, pod ní dvě nožky a háček. Stavbou připomíná 10. místo kruhu (smyčka a stříška), shodou to není |

Pořadí: `c` a `@172;` stojí na f66r hned za sebou jako 22. a 23. znak, stejně jako 16. a 17. místo kruhu. Hned po nich přichází `x t o`, tedy 6., 11. a 1. místo. Poznámka přepisovatele „cf f57v seq.“ u těch dvou znaků tedy sedí na tvar i na pořadí. Kdyby `@195;` byla vidlička, stálo by na f66r `o @172;` (místa 1 a 17), ne znak mezi `o` a `l`.

**[Sloupec slov na f66r](rada_znacek.md#sloupec-slov-na-f66r)** (15 slov vlevo od sloupce znaků, viz obrázek v oddílu 2):

- **Ruka a inkoust: stejné jako text.** Tvary písmen jsou tytéž (`8`, `a`, `r`, `y`, gallows se smyčkami) a slova jsou stejně velká jako text. Barva nejtmavších bodů je u slov o 82 až 85 stupňů tmavší než pergamen, u sloupce znaků o 84 až 87, u textu o 88 až 90; odstín je stejný. Sytost kolísá slovo od slova (`saly` 76, `qotesy` 108) stejně, jako kolísá v textu, když dochází inkoust v peru.
- **Stojí u určitých znaků sloupce.** Podle výšky na stránce: `rary` u 1. znaku, `rals` u 3., `qor` u 5., `dary` u 8., `ykeol` u 10., `saly` u 13., `salf` u 15., `fary` u 17., `qotesy` u 19., `ykaly` u 22. (to je `c`), `doly` u 24., `saiin` u 26., `qokal` u 29., `qolsa` u 31., `raral` mezi 33. a 34. Rozestupy jsou 2, 2, 3, 2, 3, 2, 2, 2, 3, 2, 2, 3, 2, 2, tedy slovo u každého druhého nebo třetího znaku. Pravidelný vzor ve střídání dvojek a trojek nevidím.
- **Znaky a řádky textu.** V horní polovině stojí znak u každého řádku. V dolní třetině jsou znaky hustší než řádky (9 znaků na 8 řádků) a neleží přesně ve výšce řádků, takže „jeden znak na řádek“ platí jen přibližně: 34 znaků na 32 řádků.

### Co z toho plyne a co ne

- Kruh na f57v a sloupec na f66r sdílejí dva vzácné znaky v témže pořadí (`c`, `@172;`). To je jisté. Sloupec f49v tuhle dvojici nemá: jeho `e` je s `c` nanejvýš příbuzné a jeho oblouček vidlička není.
- Sloupec a prstenec čerpají z jedné zásoby značek a obě místa mají dvojku jako samostatný znak. To je pozorování na skenu, jisté.
- Že sloupec je výřez z řady prstence nebo její zkrácený zápis, skeny nepotvrzují: jeden znak chybí, znaky nejsou v prstenci vedle sebe a pořadí sedí jen tak, jak sedí u poloviny náhodných pořadí.
- Číslice 1 až 5 počítají od `o`. Kdo je psal, četl řadu jako `o r y e ɔ` a první znak nepočítal.

## Tři nejsilnější kandidáti

| kandidát | co pro něj mluví | co proti němu | verdikt |
|---|---|---|---|
| **f57v, řada 17 znaků čtyřikrát** | jediná pevná řada různých znaků ve stálém pořadí; pět až šest znaků jinde není; čtyři opakování, každé nad jednou ze čtyř postav | 17 a 68 nic neznamenají; `r` a `v` v řadě dvakrát; znaky se neskládají; vedle řady není co počítat | [řada značek](rada_znacek.md) (abeceda, klíč nebo značení úseků), ne číselný zápis |
| **f49v, sloupec u řádků** | šestice `p o r y e ɔ` třikrát (zamíchání 0 z 2000); někdo k ní od druhého znaku připsal 1–5; znaky, kterými řádek nezačíná | řádky nečísluje popořadě; mezery mezi šesticemi nepravidelné; číslice jsou obyčejné arabské | opakovaná svislá řada; kdo připsal číslice, ze skenu nejde poznat |
| **f66r, sloupec znaků a slov** | znak skoro u každého řádku, slovo u každého druhého, vypadá jako tabulka; sdílí vzácné znaky s f57v | žádné pořadí ani cyklus (opakování jako při zamíchání) | značky řádků s nepravidelně se opakující hodnotou; může to být údaj u řádku, nedá se ověřit |

Počet čárek (`ain`/`aiin`/`aiiin`) je nejlákavější, ale neobstál: trojka skoro chybí a slov na `-a(i)n` je řádově víc, než bývá číslovek (12–18 % proti 0,3–2 %).

## Čím si nejsem jistý

- **Stáří číslic 1–5 na f49v.** Ze skenu vidím jen jinou podobu znaků; odstín a sytost inkoustu jsou stejné jako u sloupce. Kdyby byly původní, znamenalo by to, že písař čísla psal arabskými číslicemi a voynichovské písmo je na ně nepoužíval. To by změnilo otázku; chtělo by to podívat se do literatury nebo na snímky v jiném světle.

![Číslice z okraje f49v proti číslům listů (foliace) a značkám složek](../../images/znacky/f49v_cislice_proti_foliaci.jpg)
- **Číslovky jako slova.** Hledání má sílu kolem deseti procent. „Nenašel jsem“ tu znamená „neumím to vidět“. Seznamy číslovek jsou navíc hrubé (italské `sei` je i sloveso, `nove` i přídavné jméno, staročeský pravopis kolísá), takže i čísla v kalibraci berte na desetiny procenta volně.
- **Ruka 2 a počet čárek.** Rozdíl mezi lázněmi a herbářem (53 % proti 19 % jedné čárky) stojí na přiřazení stránek rukám z přepisu a na 61 slovech `dain`/`daiin` v herbáři ruky 2. Neověřoval jsem to proti `PISARI.md`.
- **Tvary vzácných znaků.** Na skenu jsem viděl jen f57v, f49v, f66r, f76r, f19r a f20r. U ostatních kódů `@NNN;` se opírám o přepis.
- **f66r.** Počet znaků (34) a řádků (32) jsem neporovnával řádek po řádku na skenu; „znak na řádek“ je přibližné.
