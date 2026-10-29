# Značky nastavení v přepisu: kde ještě může být řada, klíč nebo počítadlo

*Pozorování, 2. 10. 2026. Zadání RemoteFox: najít v přepisu další místa, kde si písař mohl zapsat nastavení pomůcky (řada značek s pevným pořadím, klíč, počítadlo, značka u řádku), nebo ukázat, že nejsou. Přepis `data/ZL3b-n.txt`. Skript `scripts/archive/analysis/setting_marks.py`, jeho výstup `data/results/2026-10-02_setting_marks/setting_marks_run.txt`. Co o řadách víme odjinud: `docs/pozorovani/cisla.md`, `docs/pozorovani/rada_znacek.md`, a prohlídka skenů `docs/pozorovani/okraje_skenu.md`.*

Spuštění z adresáře `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/setting_marks.py` (celé necelé 3 minuty; jednotlivé části: přidat `loci`, `vertical`, `ring`, `notes`, `rare`, `lone` nebo `heads`).

> !! **Kandidát.** Nové místo s řadou značek v pevném pořadí přepis neobsahuje. Stejné hledání, které samo najde sloupec na f49v a prstenec na f57v (oba 0 z 1000 zamíchání), nenajde nic dalšího, co by zamíchaný text nenašel taky. Jediná věc, která zamíchání přežije a je nová, není místo, ale vlastnost celého textu: první znak řádku se pod sebou střídá s převažujícím směrem (po `q` přijde o řádek níž `ch` 37krát, obráceně 12krát; nesouměrnost 130 proti 77 ± 10 při náhodném otočení, 0 z 1000). Chová se tedy trochu jako značka, která krokuje, ale pevný cyklus netvoří.

![Sloupec jednotlivých znaků u řádků na f49v, výřezy po jednom znaku](../../images/cisla/f49v_sloupec_26.jpg)

## Verdikt

1. **Dvě známá místa hledání potvrdí, třetí nepřidá.** Mezi všemi lokusy z jednoho znaku a všemi běhy jednotlivých znaků v textu má opakovanou řadu jen f49v (šestice dvakrát celá, p 0,001) a f57v (osmnáct znaků za sebou se vrací, p 0,001). Sloupec na f66r, značky na f76r, f75v a f69r žádnou řadu neopakují.
2. **Pořadí `o r y e` ani `p o r y e` se svisle nikde nevrací.** Ani v prvních znacích řádků, ani v druhých, ani v posledních, ani v prvních znacích popisků a odstavců: všude 0 výskytů. Stejně tak kus řady z f57v o čtyřech znacích není nikde jinde, vodorovně ani svisle.
3. **První znak řádku se řídí řádkem nad sebou a má směr.** To první projekt zná (E12), směr je nový. Je to nejbližší věc ke „značce u řádku, která se posouvá“, ale poměry jsou 2 až 3 ku 1, ne pevná řada.
4. **Vzácné znaky nestojí v pravidelném kroku.** Na okrajích řádků jich je víc, než dá náhoda, ale jsou to známé koncové tvary a ozdobné první znaky stránek, pokaždé jiný kód.
5. **Osamělé znaky v textu nemají pravidelné místo ani krok.** Nejlepší stránka (f79r) se při stejném hledání na zamíchaném textu najde v 77 případech z 1000.
6. **Hlavička stránky ani [archu](../archiv/EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu) není.** První znak, první slovo ani první řádek nejsou na stránkách jednoho archu stejné častěji, než když se stránky téhož oddílu a téže ruky zamíchají.

## Co se hledalo a jak

Sedm hledání přes celý přepis, každé jako jedna funkce skriptu. Znak `f` se všude čte jako `p` (projekt je má za volně zaměnitelné, B1). Mezera jistá i nejistá se bere jako mezera.

| č. | co | kde | proti čemu |
|---|---|---|---|
| 1 | lokusy z jednoho znaku, běhy tří a víc jednoznakových slov uvnitř lokusu, běhy stejného znaku | všechny lokusy včetně kruhů a paprsků | znaky téže řady zamíchané |
| 2 | první, druhý a poslední znak řádku čtený svisle; první znak popisků; první znak odstavců po stránce a v pořadí stránek | 202 stránek s aspoň 6 řádky textu, 4107 řádků; 43 stránek s popisky; 740 odstavců | řádky zamíchané uvnitř stránky, podruhé se začátky odstavců na místě; stránky zamíchané uvnitř oddílu |
| 3 | kusy řady z f57v vodorovně i svisle; slova, jejichž znaky jdou v pořadí řady | celý přepis kromě samotného prstence | tytéž znaky řady v 1000 náhodných pořadích |
| 4 | poznámky přepisovatelů o okrajích, značkách, číslicích a cizích rukou | řádky `#` a vložky `<!...>` | čtení a roztřídění |
| 5 | vzácné znaky (85 kódů `@NNN;` a písmena `x b v j u z`, dohromady 279 výskytů) na začátku a konci řádku, lokusu, odstavce; pravidelný krok řádků | celý přepis | slovo se vzácným znakem na náhodném místě stránky; stejný počet řádků vybraný náhodně |
| 6 | slova z jednoho znaku v textu (1150 kusů): místo v řádku, krok řádků, pořadí | řádky odstavců se třemi a víc slovy | průměr rukopisu; náhodně vybrané řádky; zamíchané pořadí |
| 7 | první znak, první dva znaky, první slovo a první řádek stránky proti archu a složce | 207 stránek s textem | hodnoty zamíchané mezi stránkami téhož oddílu a téže ruky |

**Jak se počítá s tím, že se hledá na mnoha místech.** U každé stránky nebo řady se spočítá, kolikrát z 1000 zamíchání vyjde totéž nebo víc (to je p). Pak se stejné hledání pustí na každý z 1000 zamíchaných rukopisů celý a spočítá se, v kolika z nich se najde stránka aspoň tak výjimečná jako nejlepší skutečná. Když je to číslo velké, nález není nález, i kdyby jeho vlastní p bylo malé. Ve výstupu je to řádek „shuffled manuscripts with … as strong as the best“.

## Kandidáti

Seřazeno od nejsilnějšího. První dva jsou známá místa; jsou tu proto, že ukazují, jak vypadá nález, který kontrolou projde.

| č. | místo | co tam je | jak silné proti zamíchání | co by to mohlo být | co proti |
|---|---|---|---|---|---|
| 1 | f49v, levý okraj | 26 lokusů po jednom znaku, šestice `p o r y e @140;` dvakrát celá | opakovaná řada délky 6, zamíchaně průměr 1,81; p 0,001; řadu stejně výjimečnou má 1 zamíchaný rukopis z 1000 | zapsaná řada nebo klíč (známé, `docs/pozorovani/cisla.md`) | řádky nečísluje popořadě, mezery mezi šesticemi nejsou stejné |
| 2 | f57v, druhý prstenec | 68 jednotlivých značek, řada sedmnácti čtyřikrát | opakovaný úsek 18 znaků, zamíchaně průměr 2,21; p 0,001 | stupnice nebo abeceda pomůcky (známé) | `r` a `v` jsou v řadě dvakrát; vedle není co počítat |
| 3 | celý text, první znak řádku | o řádek níž skoro nikdy nestojí stejný znak (267 dvojic, zamíchaně 492 ± 19); o dva řádky níž naopak častěji (569 proti 492 ± 19, 0 z 1000); přechody mají směr: `q` nad `ch` 37krát a obráceně 12krát, `q` nad `y` 41 ku 18, `y` nad `d` 58 ku 33, `q` nad `sh` 37 ku 18, `o` nad `s` 26 ku 11 | nesouměrnost přechodů 130, při náhodném otočení každé dvojice 77 ± 10, 0 z 1000; počítáno jen od čtvrtého řádku odstavce (1366 přechodů) | písmeno před prvním slovem řádku (E3) jako značka řádku, která se posouvá v převažujícím pořadí; stejná myšlenka jako sloupec na f49v, jen zapsaná v řádku | pevný cyklus to není: nejlepší svislá čtveřice `o q o q` stojí 10krát (čekáno 1,5 až 1,7), a tak silnou čtveřici najde 21 až 44 zamíchaných rukopisů z 1000; trojice `q y d` stojí 9krát dolů a 3krát nahoru. Podle E14 se to písmeno vybírá podle slova, ke kterému se lepí, takže směr může být jen stín pořadí slov |
| 4 | f57v, řada čtená od `o` | pořadí řady souhlasí s pořadím znaků ve slovech: sousední znaky uvnitř slov stojí v pořadí řady v 85,6 %, při náhodném pořadí týchž znaků 49,8 % | 10 z 1000 náhodných pořadí; slova o čtyřech a víc znacích v pořadí řady 55 výskytů proti průměru 10 (29 z 1000) | řada by mohla být seřazená podle místa znaku ve slově (`o` první, `y` skoro poslední), tedy podle kroků pomůcky | dělá to hlavně `o` na začátku a `y` u konce; prstenec začátek nemá, a bez pevného začátku to vyjde v 63 a 214 případech z 1000; čtvrtý prstenec s jiným pořadím dá 90,9 % |
| 5 | f70r1, začátek vnějšího prstence (`f70r1.1`) | devět `o` těsně za sebou, před nimi tři nečitelné znaky, za nimi `lar` | jediný běh čtyř a víc stejných znaků v celém přepisu mimo `e` (to stojí čtyřikrát za sebou na 9 místech); zamíchat se nedá, je to jeden kus | počítadlo nebo čárky stupnice | na skenu je to tečkovaný oblouk, který přejde v kroužky a pak v bledý text; může to být jen ozdobný začátek prstence. Popsáno v `docs/pozorovani/okraje_skenu.md` |
| 6 | f66r, levý okraj | 33 lokusů po jednom znaku a sloupec 15 slov | žádná řada: nejdelší opakovaný úsek 2 znaky, zamíchaně průměr 1,94; p 0,906 | značka u řádku s hodnotou, která se nepravidelně opakuje (známé) | bez pořadí se nedá říct, jestli je to nastavení, nebo písmena slov psaných svisle |
| 7 | f76r, f75v, f69r | 9, 6 a 5 lokusů po jednom znaku (`s d q s o l k r s`, `s l l o r s`, `y d o l s`) | uvnitř žádné opakování; tříznakových kusů společných dvěma různým řadám jednotlivých znaků je v rukopisu 7, zamíchaně 3,43 (47 z 1000): `d o l` (f57v.2 a f69r), `o l s` (f13v.4 a f69r), `l o r` (f102v2.19 a f75v), `y d o` (f66r a f69r), `y o d`, `o l r`, `o r a` | značky úseků; slabý náznak, že jednotlivé znaky drží mezi sebou pořadí `o` před `l` před `r`, `s` | hranice 47 z 1000 při jediném testu nic neunese; čtyřznakový společný kus není žádný; pořadí `o l r` je i běžné pořadí znaků ve slově |
| 8 | f102v2.19 a fRos.62 | v běžném řádku šest jednoznakových slov za sebou `o l o r o l`; v prstenci rozet `s y o d` a hned `x k r` | nic, co by šlo měřit: délka 6, opakuje se jen dvojice `o l` (p 0,354) | krátká řada vložená do textu | `o l`, `o r` jsou nejběžnější kousky rozdělených slov (F14); některé mezery jsou v přepisu nejisté |
| 9 | f79r | 5 z 12 osamělých znaků stojí jako první slovo řádku (průměr rukopisu 9,2 %) | p 0,002; při stejném hledání přes 122 stránek se stejně silná stránka najde v 77 zamíchaných rukopisech z 1000 | značka před řádkem (`y` před `f79r.20` a `f79r.28`) | kontrolou neprošlo; `y` před prvním slovem je známé písmeno navíc (E3) oddělené mezerou |
| 10 | f78v, f42v, f49v (text) | svisle se na stránce dvakrát opakuje řada: druhé znaky `sh o e ch o e` (f78v), první znaky `sh q ch o` (f42v); na f49v začíná posledních devět řádků `q ch o q ch o q ch y` | p 0,003 až 0,005 na stránku; stejně silnou stránku má 152 až 223 zamíchaných rukopisů z 1000 | místní krokování první značky řádku | kontrolou neprošlo; `q`, `ch`, `o` pod sebou je právě nejčastější cesta z bodu 3 |

K bodu 3 podrobněji, protože je to jediný nový výsledek, který kontrolou prošel. Stejných svislých trojic v prvních znacích řádků je v rukopisu 14 505 dvojic, po zamíchání řádků uvnitř stránky 10 177 ± 189, a když začátky odstavců zůstanou na místě, 10 801 ± 194 (v obou případech 0 z 1000). Čtveřic 1885 proti 1238 ± 48, pětic 245 proti 142 ± 14. U druhého znaku řádku se totéž projeví až o dva a tři řádky níž (859 proti 777 ± 22 a 819 proti 749 ± 20), u posledního znaku řádku vůbec (976 proti 969 ± 22). Vazba tedy sedí na začátku řádku, ne na jeho konci. To je v souladu s E12 a E13; nové je, že přechod má směr a že je vidět i hluboko v odstavci, kde už nerozhoduje pořadí řádku (P31).

## Co se hledalo a nenašlo

- **`o r y e` a `p o r y e` svisle:** 0 výskytů v prvních, druhých i posledních znacích řádků, v prvních znacích popisků i odstavců. Ani trojice `o r y`, `r y e`, `p o r` nikde (čekáno 0,0 až 1,8). Řádek textu na `e` skoro nezačíná, takže sloupec na f49v nemá v textu dvojníka.
- **Kus řady z f57v o čtyřech a víc znacích:** 0 vodorovně (náhodná pořadí průměr 1,26) i svisle. Jediná trojice řady, která se v textu vyskytuje, je `o l d` (678krát), což je běžný začátek slova.
- **Opakovaná řada v prvních znacích odstavců:** v pořadí stránek 3743 stejných trojic proti 4007 ± 211 při zamíchání stránek uvnitř oddílu; nejdelší dvakrát stojící řada má 12 znaků, zamíchaně průměr 11,8. Odstavce začínají na `p` 365krát, `t` 172krát, `k` 78krát ze 740, a jejich pořadí je náhodné.
- **Řada v prvních znacích popisků:** nejlepší stránka f102v1 (`o d y` dvakrát) p 0,060; 641 z 1000.
- **Opakovaná řada ve druhých a posledních znacích řádků:** počet stejných svislých trojic, čtveřic a pětic jako po zamíchání (363 až 684 z 1000).
- **Vzácný znak v pravidelném kroku řádků:** 20 případů se třemi a víc označenými řádky; nejlepší f105v (řádky 11, 19, 27, krok 8) p 0,042; stejně silný případ najde 246 zamíchaných rukopisů z 1000.
- **Vzácný znak jako značka na okraji řádku:** na konci řádku 19 (čekáno 7,5 ± 2,5, 0 z 1000), ale jsou to koncové tvary `u` a `@175;` (po pěti) a znak podobný dvojce `@243;`, vše známé. Na začátku řádku 13 (čekáno 6,6 ± 2,4, 14 z 1000); 7 z nich otevírá odstavec a 5 celou stránku (`f42v.1`, `f47r.1`, `f78v.1`, `f87v.1`, `f105r.1`), pokaždé jiným kódem. To je ozdobný první znak, ne značka, která by se vracela. Jediný kód, který stojí na začátku řádku dvakrát, je `@135;` na `f10r.11` a `f10r.12`.
- **Osamělý znak na stálém místě řádku:** první slovo řádku 9,2 %, poslední 9,6 %, náhodné místo by dalo 11,0 %. Stránka s nápadným přebytkem na konci řádku není (923 z 1000).
- **Osamělý znak v pravidelném kroku:** nejlepší f113r (6 řádků po čtyřech od řádku 27) p 0,031; 697 z 1000. Pro jeden určitý znak nejlepší `r` na f113v (řádky 29, 35, 41) p 0,022; 315 z 1000.
- **Osamělé znaky ve stálém pořadí:** nejlepší f89r2 (`s s o` dvakrát) p 0,081; 748 z 1000.
- **Hlavička archu nebo složky:** stejný první znak na stránkách jednoho archu 115 dvojic proti 110,5 ± 6,7 (272 z 1000); stejné první slovo 1 dvojice proti 0,8; první řádky stránek jednoho archu nesdílejí slova víc než náhodou (347 z 1000). Stejný první znak v jedné složce 513 proti 482,8 ± 13,9 (28 z 1000) je jediné číslo pod 50 ze třinácti měření tohoto oddílu, tedy nic. První znaky stránek jedné složky čtené popořadě neopakují žádnou řadu (788 a 543 z 1000) a není v nich kus řady z f57v ani z f49v.

## Poznámky přepisovatelů

Všech 87 řádků `#` a 65 vložek `<!...>`, které skript vybral, je ve výstupu v části 4. Roztříděno podle toho, kdo značku nejspíš psal:

| kdo | stránka | co poznámka říká |
|---|---|---|
| původní písař | f49v | „key-like sequence“; sloupec u řádků (známé) |
| původní písař | f57v | „key-like sequences“, čtyři prstence; slovo vně prstence snad „začni tady“ |
| původní písař | f66r | „key-like sequence“; jednotlivé znaky vlevo od textu, ne přesně jeden na řádek, a vlevo od nich občas slovo |
| původní písař | f76r | „key-like sequence“ `sdqsolkrs` na okraji |
| původní písař | f75v | [poslední znak prvních pěti řádků zarovnaný pod sebe](../../images/znacky/f75v_znaky_za_radky.jpg), čte se `slors` |
| původní písař | f58r | u každého odstavce hvězda se šesti, sedmi a osmi cípy; „v posledním odstavci tuším řadu jako klíč“, většina řádků prý má první znak navíc |
| původní písař | f1r, f8r, f9r | poslední slova odstavců zarovnaná vpravo („podpisy?“) |
| původní písař | f67r2 | vnější kruh a 12 kousků textu červeným inkoustem; čára, která snad značí začátek textu |
| původní písař | f68v3, f69r, f71r | značka začátku kruhového textu |
| původní písař | f65v, f34r | text ve dvou sloupcích vedle rostliny, vpravo o řádek posunutý |
| pozdější ruka | f1r | [na pravém okraji řada jako klíč](../../images/znacky/f1r_pravy_okraj.jpg), nejspíš latinská abeceda `a` až `r` bez `j`, připsaná po textu; dole podpis |
| pozdější ruka | f8v až f103r | značky složek 1 až 20; čísla listů |
| pozdější ruka | f70v1, f70v2, f71v a další díly zodiaku | jména měsíců latinkou (`Mars`, `Abril`, `May`) |
| pozdější ruka | f17r, f66r, f66v, f86v3, f116v | cizí písmo: řádek nahoře, slova u ležící postavy, čtyři řádky na poslední stránce |
| pozdější ruka | f67r1, f67r2, f68r1 až f68r3, f70r1, f70r2 | malé písmeno `a`, `b`, `c` v rohu každého dílu skládaného listu; podle `docs/pozorovani/okraje_skenu.md` tužkou moderní rukou |
| nejasné | f49v | [číslice 1 až 5](../../images/cisla/f49v_cislice.jpg) vlevo od sloupce, od druhého řádku |
| nejasné | f1r | tlustý znak podobný podtržené 29 za prvním řádkem (`@254;`) a tlusté cizí znaky na začátku druhého a třetího odstavce (`@252;`, `@253;`) |
| nejasné | f57v | znak Saturnu v pravém dolním rohu (`@255;`) |
| nejasné | f66r | znak jako ležatá dvojka v pravém dolním rohu |

Z poznámek, které mluví o klíči, hledání nepotvrdilo jedinou navíc. Podezření na f58r se v prvních znacích řádků neprojeví: poslední odstavec začíná řádky na `k y y o y o o s y d s o s d y d`, žádná řada se tam nevrací a stránka není mezi nápadnými.

## Místa, na která se podívat na skenu

1. **f1r, začátky druhého a třetího odstavce a konec prvního řádku.** Tři tlusté cizí znaky (`@252;`, `@253;`, `@254;`). Jsou to jediné značky u začátku odstavce, které přepis výslovně označuje jako jiné písmo. Otázka: stejný inkoust jako text, nebo jako červené znaky na okraji?
2. **f49v, [číslice 1 až 5](../../images/cisla/f49v_cislice.jpg).** Stáří číslic zůstává nerozhodnuté. K tomu posledních devět řádků textu: začínají `q ch o q ch o q ch y`, tedy trojice třikrát pod sebou vedle konce sloupce. Stojí první znaky těch řádků odděleně od slova?
3. **f70r1, začátek vnějšího prstence.** [Spočítat kroužky](../../images/znacky/f70r_rada_krouzku.jpg) (přepis jich má 9, ve výřezu jich vidím 11 až 12 a před nimi tečky) a porovnat s počtem dílů kresby.
4. **f58r, poslední odstavec.** Přepisovatel tuší klíč a první znak navíc u většiny řádků. Stojí první znak řádku zvlášť, jako na f49v?
5. **f79r, řádky 20 a 28; f113r, řádek 35.** Osamělé `y` (na f113r `y sh s`) před řádkem. Je to značka na okraji, nebo jen široká mezera?
6. **f102v2, řádek 19.** Šest jednotlivých znaků `o l o r o l` uprostřed řádku. Jsou mezery skutečné?
7. **Rozety, prstenec `fRos.62`.** Po přerušení kresbou `s y o d`, pak slovo a `x k r`. Znak `x` jinde samostatně stojí jen na f57v a f66r.
8. **f10r, řádky 11 a 12.** Dva řádky pod sebou začínají stejným vzácným znakem `@135;`.
9. **f57v a f66r, pravý dolní roh.** Znak Saturnu a ležatá dvojka: táž ruka a inkoust jako text?
10. **f75v, prvních pět řádků.** [Šest zarovnaných znaků](../../images/znacky/f75v_znaky_za_radky.jpg) za konci řádků (`s l l o r s`); podle `docs/pozorovani/okraje_skenu.md` je poslední tmavším inkoustem.

## Čím si nejsem jistý

- **Směr v bodu 3.** Test bere jen řádky od čtvrtého v odstavci, aby směr nedělala známá poloha v odstavci (P31). Jestli se složení prvních znaků mění i hlouběji v odstavci nebo ke konci odstavce, část nesouměrnosti může být tohle. Neověřoval jsem to zvlášť po rukách ani po oddílech.
- **Hranice odstavců.** Beru je ze značky `<%>` v přepisu. Kde přepis odstavec neoznačil, míchání se „začátky na místě“ ho nechrání.
- **Mezery.** Jistou i nejistou mezeru beru stejně. Běhy jednotlivých znaků v textu (f102v2.19, f79r) na tom stojí.
- **Bod 4.** Pořadí řady z f57v proti pořadí znaků ve slově záleží na tom, kde prstenec začíná. Začátek beru podle přepisu (u slova vně prstence). Čtyři měření tohoto druhu dala 10, 29, 41 a 63 z 1000, páté 214; dohromady je to slabé.
- **Skeny.** Sám jsem se díval jen na f70r1. Všechno ostatní v seznamu míst je z přepisu a z `docs/pozorovani/okraje_skenu.md`.
- **Co hledání vidět neumí.** Značky, které přepis nezapsal (tečky, čárky, dílky v kresbách), a řady delší než stránka, které by šly přes hranici stránek jinde než v prvních znacích odstavců a stránek.
