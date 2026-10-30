# Řádek jako jednotka

> !! **Část o konci řádku je od 5. 10. odpoledne překonaná** ([Konec řádku: `m`, `ly`, `ry`](konec_radku_m.md)). Kontroly, které tu jsou popsané, byly podle recenze špatně a jsou opravené: „opravitelných“ posledních slov je 17,7 % a předposledních 4,7 % (tady 15,7 a 3,5). Že se na konci řádku znak přidává nebo zaměňuje, z počtů rozhodnout nejde.

Tři otázky, které zbyly po 4. 10. 2026: co říká místo slova v řádku o slově samém, jestli se na konci řádku se slovem něco dělá (jako se na začátku přidává znak navíc), a jestli signál v testu mřížky na rozděleném textu je něco víc než místo slova v řádku. Měřeno 4. a 5. 10. 2026, skript `scripts/archive/analysis/line_unit.py`, výpis `data/results/2026-10-05_line_unit/line_unit_run.txt`. Čtyři korpusy podle [stránky o korpusech](../distributed/korpusy/korpusy.md) (jak je psán, očištěný, opatrně rozdělený, volně rozdělený), text odstavců, ruce 1, 2 a 3.

## Krátce

- **Zvláštní jsou okraje řádku, vnitřek skoro ne.** Místo v řádku říká o začátku slova 0,02 až 0,11 bitu, o jádru 0,04 až 0,09 a o koncovce 0,06 až 0,09. Bez prvního a posledního slova z toho zbyde desetina až necelá polovina (0,003 až 0,026 bitu). O délce slova, o slovech psaných jednou a o slitých slovech říká místo něco jen na okrajích.
- **Druhé slovo řádku má začátků míň a první slovo za to nemůže, kromě ruky 2.** U rukou 1 a 3 má druhé slovo začátek ve 33 a 37 % případů (uvnitř řádku 48 a 49 %), ať první slovo začátek má, nebo ne. U ruky 2 je druhé slovo chudší jen tam, kde první slovo má vlastní začátek (44 % proti 57 %). Z prvního slova se to předpovědět nedá: podle jeho posledního znaku by druhé slovo mělo mít začátek ve 47 až 55 %.
- **Na konci řádku se se slovem něco dělá u šestiny řádků.** Poslední znak se buď přidá (`ol` → `oly`, `ar` → `ary`, `dal` → `daly`), nebo zamění (`okal` nebo `okar` → `okam`). Pravidlo zasáhne u 15,7 % posledních slov, u předposledních (plané zásahy) u 3,5 %. Zkrácené poslední slovo vidět není (1,3 % proti 1,4 %).
- **Co `m` na konci řádku nahrazuje, se zpátky poznat nedá.** `okam` může být `okal` i `okar`; zasazenou záměnu pravidlo pozná v polovině případů a správné slovo vrátí ve třetině. Jako vrstva korpusu se proto hodí přidané `y` a značka „konec řádku“ u `m`, ne oprava slova.
- **Přebytek slov psaných jednou na konci řádku pravidlem nezmizí.** Poslední slovo je psané jednou v 17,3 % případů, slovo uvnitř v 7,1 %. Po pravidlu 15,9 %, při nejvolnějším čtení 14,1 %; délka slova nevysvětlí nic. Po opatrném řezu zbývá 8,4 % proti 3,8 %, po volném 6,7 % proti 2,1 %.
- **Poslední slovo řádku je dvakrát častěji slité.** Opatrný řez dělí 29 % posledních slov, 17 % předposledních a 15 % slov uvnitř; u rukou 2 a 3 je to 34 a 38 % proti 15 a 18 %.
- **Signál v testu mřížky je místo slova v řádku.** Jakmile zamíchání drží místo slova od začátku řádku, to, jestli je slovo poslední, a první řádek odstavce, leží rukopis uvnitř rozptylu zamíchaného textu (−1,2 až +1,0 odchylky u velikostí 8 až 12, ve všech třech podobách textu a u všech rukou). To, co zbývalo nad zamícháním držícím jen místo od začátku (u volného řezu ruky 3 přes 5 odchylek), dělá poslední slovo řádku.
- **Vyloučení mřížky tím nezesílilo.** Proti nule, která drží místo, test vidí jen mřížku přes všechny bloky, a i tu ve čtyřech případech ze šesti a slabě (3 až 5 odchylek). Mřížku ve čtvrtině nebo polovině bloků nevidí.

## 1. Místo slova v řádku

Řádky aspoň šesti slov, bez prvních řádků odstavců (ty mají `p` a `f` a patří jinam). Místa: první, druhé, třetí, uvnitř, třetí od konce, předposlední, poslední. Slovo se dělí na začátek (`qo o q d y s`), jádro a koncovku jako všude (`word_parts`). Volné varianty jsou sloučené. Tabulka je z očištěného korpusu (bez šumu a bez znaku navíc před prvním slovem řádku), tři čísla jsou ruce 1 / 2 / 3.

| místo | se začátkem | holé `ch`, `sh` v čele | s vysokým znakem | délka (znaků) | psané jednou | slité |
|---|---|---|---|---|---|---|
| první | 65 / 64 / 64 % | 27 / 22 / 25 % | 41 / 37 / 28 % | 4,03 / 4,46 / 4,42 | 9,0 / 7,6 / 12,6 % | 10 / 17 / 18 % |
| druhé | 33 / 48 / 37 % | 43 / 34 / 39 % | 41 / 45 / 39 % | 3,66 / 4,21 / 4,31 | 6,5 / 3,6 / 6,8 % | 10 / 13 / 19 % |
| třetí | 40 / 55 / 48 % | 36 / 29 / 30 % | 47 / 53 / 53 % | 3,80 / 4,45 / 4,58 | 6,3 / 4,7 / 5,2 % | 11 / 16 / 20 % |
| uvnitř | 48 / 56 / 49 % | 30 / 26 / 27 % | 42 / 49 / 55 % | 3,80 / 4,18 / 4,49 | 7,6 / 3,7 / 6,3 % | 9 / 15 / 18 % |
| třetí od konce | 50 / 60 / 50 % | 27 / 23 / 24 % | 43 / 54 / 56 % | 3,74 / 4,30 / 4,43 | 7,8 / 4,6 / 4,9 % | 11 / 15 / 21 % |
| předposlední | 48 / 55 / 49 % | 29 / 24 / 22 % | 43 / 54 / 55 % | 3,80 / 4,35 / 4,37 | 7,7 / 4,1 / 6,5 % | 12 / 18 / 20 % |
| poslední | 58 / 59 / 46 % | 18 / 13 / 18 % | 36 / 37 / 42 % | 3,87 / 4,07 / 4,40 | 16,1 / 11,4 / 18,9 % | 18 / 34 / 38 % |

Řádků je 797 / 910 / 800. V korpusu, jak je psán, má první slovo začátek v 75 / 74 / 78 % případů; rozdíl proti tabulce dělá znak navíc, který očištěný korpus snímá.

Co je vidět:

- **První slovo:** začátek o 9 až 17 bodů častěji než uvnitř i po sejmutí znaku navíc, vysokých znaků míň.
- **Druhé slovo:** nejmíň začátků a nejvíc holých `ch`, `sh` ze všech míst. Třetí slovo leží mezi druhým a vnitřkem, takže je to spíš náběh přes první tři slova než jedno zvláštní místo.
- **Poslední slovo:** holé `ch`, `sh` nejvzácnější, vysokých znaků míň, slov psaných jednou a slitých dvakrát víc. U ruky 1 začíná poslední slovo na `d` ve 30 % případů (uvnitř 14 %): `dain`, `dy`, `dar`, `dal`, `dam`.
- **Koncovky posledního slova:** u ruky 2 `-y` 23 % (uvnitř 12 %) a `-edy` 8 % (16 %); u ruky 3 `-y` 16 % (7 %) a `-ain` 12 % (20 %).

### Kolik bitů

Vzájemná informace mezi místem (sedm míst) a částí slova, od které je odečtená táž míra na řádcích se slovy zamíchanými uvnitř řádku (60 zamíchání). Očištěný korpus, ruce 1 / 2 / 3; v závorce odchylky od zamíchaného.

| část slova | všechna místa | bez prvního a posledního |
|---|---|---|
| začátek | 0,044 / 0,024 / 0,064 (29 až 68) | 0,017 / 0,006 / 0,006 (6 až 18) |
| jádro | 0,067 / 0,067 / 0,089 (18 až 34) | 0,016 / 0,008 / 0,023 (3 až 8) |
| koncovka | 0,064 / 0,060 / 0,090 (39 až 82) | 0,007 / 0,006 / 0,016 (3 až 11) |
| délka | 0,006 / 0,009 / 0,008 (5 až 8) | 0,001 / 0,002 / 0,000 (pod 2) |
| psané jednou | 0,006 / 0,007 / 0,013 (17 až 34) | 0,000 (pod 1) |
| slité | 0,003 / 0,013 / 0,012 (8 až 43) | 0,000 (pod 1) |
| vysoký znak | 0,001 / 0,010 / 0,024 (2 až 73) | 0,000 / 0,002 / 0,007 (0 / 6 / 27) |

Ve čtyřech korpusech stejný obraz. Začátek přes všechna místa: jak je psán 0,062 / 0,061 / 0,114, očištěný 0,044 / 0,024 / 0,064, opatrně rozdělený 0,045 / 0,025 / 0,050, volně 0,035 / 0,022 / 0,044; znak navíc tedy nese třetinu až polovinu toho, co místo říká o začátku. Jádro 0,044 až 0,091, koncovka 0,059 až 0,094 ve všech čtyřech. Bez okrajů: začátek 0,003 až 0,017, jádro 0,008 až 0,026, koncovka 0,006 až 0,022.

V rozdělených korpusech vyjde uvnitř řádku i délka slova (ruce 2 a 3: 0,004 až 0,008 bitu, 5 až 11 odchylek) a „slité“ (0,003 až 0,008). To je tím, že kus po řezu stojí hned vedle svého druhého kusu; o řádku to nic neříká.

**Kontrola.** Do zamíchaného textu se na třetí místo přesunulo slovo se začátkem v desetině, ve třech desetinách a v šesti desetinách řádků. Posun o 4 až 5 bodů test spolehlivě nevidí (−1,2 až +5,6 odchylky), posun o 11 až 18 bodů vidí (5 až 16 odchylek, 0,006 až 0,012 bitu), posun o 24 až 35 bodů vidí vždy (28 až 65 odchylek). Rozdíl mezi druhým slovem a vnitřkem řádku je 8 až 15 bodů, tedy v dosahu.

### Proč má druhé slovo začátků míň

Tři možná vysvětlení a co na ně říkají čísla (očištěný korpus, ruce 1 / 2 / 3):

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| druhé slovo se začátkem | 33,2 % | 48,4 % | 37,1 % |
| slovo uvnitř řádku se začátkem | 48,3 % | 56,4 % | 49,0 % |
| předpověď z posledního znaku prvního slova (šev) | 46,7 % | 55,1 % | 46,8 % |
| předpověď z toho, jestli první slovo má začátek | 50,2 % | 56,0 % | 49,6 % |
| první slovo má začátek → druhé | 34,6 % | 43,7 % | 36,5 % |
| první slovo nemá začátek → druhé | 30,7 % | 56,6 % | 38,2 % |
| rozdíl (odchylek proti druhým slovům rozdaným jiným řádkům) | +3,9 (+1,2) | −12,8 (−3,7) | −1,7 (−0,4) |
| prvnímu slovu byl sejmut znak navíc → druhé | 35,5 % | 54,9 % | 41,5 % |
| nebyl sejmut → druhé | 32,6 % | 45,9 % | 35,8 % |
| rozdíl | +2,8 (+0,7) | +9,0 (+2,4) | +5,7 (+1,4) |

- **Šev to není.** Kdyby se druhé slovo řídilo posledním znakem prvního slova tak, jak se slova uvnitř řádku řídí slovem před sebou, mělo by začátek ve 47 až 55 % případů.
- **„První slovo začátek dostalo, druhému se ubralo“ platí jen u ruky 2.** Tam je druhé slovo chudší jen za prvním slovem s vlastním začátkem (43,7 %); za prvním slovem bez začátku je jako uvnitř řádku (56,6 %). Na řádcích, kde žádné z prvních dvou slov není slité, je rozdíl ještě větší (40,1 % proti 59,8 %, −5,2 odchylky). Uvnitř řádku ruka 2 střídá taky, ale slaběji (54 % po slově se začátkem, 60 % po slově bez).
- **U rukou 1 a 3 je druhé slovo chudé vždycky.** Na prvním slovu nezáleží (+1,2 a −0,4 odchylky) a na znaku navíc taky ne.
- **Znak navíc jde opačným směrem, než by čekalo „ubrání“.** Kde byl prvnímu slovu sejmut, má druhé slovo začátků spíš víc (u ruky 2 +9 bodů, 2,4 odchylky). Souhlasí to s předchozím: slovo se sejmutým znakem je slovo bez vlastního začátku.

U ruky 2 to drží ve všech čtyřech korpusech (na řádcích bez slitých slov: jak je psán −9 bodů a −2,0 odchylky, očištěný −20 a −5,2, opatrně rozdělený −20 a −5,2, volně −19 a −4,4). U rukou 1 a 3 se záporná závislost objeví až ve volně rozděleném korpusu (−14 a −17 bodů) a je z velké části umělá: druhé „slovo“ je tam často zadní půlka rozříznutého prvního. Na řádcích bez slitých slov z ní zbyde −6 bodů (−1,7 odchylky) a −11 bodů (−2,6).

## 2. Konec řádku jako vrstva

Pravidlo je dvojče pravidla pro znak navíc na začátku řádku (`corpus.py`, `mark_letters`) a je napsané ve skriptu jako funkce `end_tails`, `marked`, `inside_words`, `final_glyphs` a `restored`, které jdou přenést. Do `corpus.py` se nezasahovalo.

1. **Označené konce.** Konec slova o jednom nebo dvou znacích je označený, když jím poslední slovo řádku končí aspoň 1,5krát častěji než slovo před koncem řádku (a aspoň dvacetkrát). V očištěném korpusu: `am` 20krát častěji, `m` 18krát, `ry` 12krát, `im` 12krát, `om` 10krát, `ly` 5krát, `ls` 5krát, `an` 4krát, `ty`, `ky` a `d` necelé dvakrát.
2. **Tři druhy zásahu** u slova s označeným koncem: *sejmutí* posledního znaku (`oly` → `ol`), *záměna* posledního znaku za jiný (`okam` → `okal`), a bez ohledu na konec *doplnění* koncovky (`lched` → `lchedy`), kdyby poslední slovo bylo zkrácené.
3. **Podmínka** je stejná jako u znaku navíc: výsledné slovo stojí před koncem řádků aspoň pětkrát a aspoň desetkrát častěji než slovo, jak je psáno.

Text odstavců všech rukou, řádky aspoň čtyř slov, slova jak jsou v přepisu.

| korpus | sejmutí: poslední / předposlední | záměna: poslední / předposlední | doplnění: poslední / předposlední | vše: poslední / předposlední |
|---|---|---|---|---|
| jak je psán | 8,0 / 1,2 % | 9,8 / 1,4 % | 1,3 / 1,3 % | 16,7 / 3,3 % |
| očištěný | 7,6 / 1,4 % | 8,9 / 1,4 % | 1,3 / 1,4 % | 15,7 / 3,5 % |
| opatrně rozdělený | 6,8 / 0,9 % | 10,6 / 0,5 % | 0,4 / 0,7 % | 16,4 / 2,1 % |
| volně rozdělený | 7,6 / 1,0 % | 11,0 / 0,5 % | 0,8 / 2,0 % | 17,7 / 3,4 % |

- **Sejmutí** je skoro celé `y` za `l` nebo `r` (198 z 295 v očištěném korpusu): `oly` → `ol` 39krát, `ary` → `ar` 16krát, `daly` → `dal` 13krát, `dary` → `dar` 10krát, `aly` → `al` 10krát, `ory` → `or` 9krát. Zbytek `m` (`om` → `o`), `d` a `s` (`ols` → `ol`). Ruce 1 / 2 / 3: 6,7 / 9,6 / 6,3 %.
- **Záměna** je skoro celá `m`: `m` → `r` 146krát, `m` → `l` 115krát, `m` → `n` 18krát; `am` → `ar` 57krát, `qokam` → `qokal` 20krát, `okam` → `okal` 20krát. Ruce 1 / 2 / 3: 8,1 / 7,1 / 11,6 %.
- **Doplnění** zasáhne stejně často na předposledním slově jako na posledním. Zkrácené poslední slovo tedy vidět není.
- **Poslední řádek odstavce** má zásahů míň (sejmutí 5,1 %, záměna 5,3 %).

**Kontrola.** Změny, které pravidlo našlo, se udělaly obráceně na desetině předposledních slov (kde vznikl označený konec) a pravidlo, naučené znovu, je mělo vrátit. Očištěný korpus:

| druh | zasazeno | pravidlo zasáhlo | vrátilo správné slovo | u slov psaných aspoň pětkrát | vrátilo jiné slovo | zásahy na nezměněných |
|---|---|---|---|---|---|---|
| sejmutí | 186 | 69 % | 69 % | 91 % | 0 | 1,5 % |
| záměna | 66 | 52 % | 32 % | 43 % | 13 | 1,4 % |
| doplnění | 78 | 77 % | 54 % | 63 % | 18 | 1,4 % |

Sejmutí je spolehlivé. Záměna pozná polovinu a správné slovo vrátí ve třetině, protože `okam` jde číst jako `okal` i `okar` a pravidlo bere častější. Pravidlo nemůže zasáhnout u vzácných slov (výsledek musí stát jinde aspoň pětkrát), takže 15,7 % je spodní odhad: označený konec má 30,8 % posledních slov a 6,6 % slov uvnitř řádku.

### Slova psaná jednou

Podíl slov psaných jednou (volné varianty sloučené, počítáno přes celý text odstavců) podle místa a po zásahu pravidla. „Volně“ je horní mez: sejmutí nebo záměna bez spodní hranice, kdykoliv vyjde častější slovo.

| korpus | uvnitř | předposlední | poslední | poslední po pravidlu | poslední „volně“ | předposlední po pravidlu / „volně“ |
|---|---|---|---|---|---|---|
| jak je psán | 7,6 % | 8,7 % | 19,2 % | 17,2 % | 15,0 % | 8,3 / 8,2 % |
| očištěný | 7,1 % | 8,2 % | 17,3 % | 15,9 % | 14,1 % | 7,8 / 7,7 % |
| opatrně rozdělený | 3,8 % | 3,7 % | 8,4 % | 7,8 % | 7,3 % | 3,5 / 3,6 % |
| volně rozdělený | 2,1 % | 2,2 % | 6,7 % | 6,2 % | 5,8 % | 2,1 / 2,1 % |

- **Přebytek je skutečný:** poslední minus uvnitř +10,2 bodu v očištěném korpusu, 18,5 odchylky proti slovům zamíchaným uvnitř řádku; v rozdělených +4,5 bodu (10,5 a 14,6 odchylky).
- **Délka slova ho nevysvětlí:** slova uvnitř řádku stejně dlouhá jako poslední slova jsou psaná jednou v 7,1 % případů.
- **Pravidlo konce řádku vezme 1,4 bodu z deseti,** nejvolnější čtení 3,2 bodu.
- **Řez vezme víc, ale poměr drží:** poslední slovo je psané jednou 2,2krát až 3,2krát častěji než slovo uvnitř ve všech čtyřech korpusech.
- **I poslední slova bez označeného konce** jsou psaná jednou dvakrát častěji (14,6 % proti 6,4 % uvnitř).
- **První slovo řádku** má po sejmutí znaku navíc pořád 14,7 % (jak je psán 17,2 %).

Čísla jsou jiná než v `docs/FAKTA.md` A20 (12,3 % a 5,7 %): tam se počítalo v celém rukopisu po opatrném řezu bez sloučení variant, tady jen v textu odstavců a se sloučením.

Co ta zbylá slova jsou: v očištěném korpusu je mezi posledními slovy psanými jednou a bez označeného konce 61 % slitých (uvnitř řádku 40 %) a 88 % jich nesedí do vzorce slova (uvnitř 81 %): `ctholdar`, `lchiody`, `ckholsy`, `daiildy`, `dolody`. Vypadají jako slepence ze tří kusů, které řez nerozdělí celé.

## 3. Kontrola k testu mřížky

Test periody (`scripts/archive/analysis/grille_test.py`) hledá velikost bloku N, při které se vazba mezi předním kusem jednoho slova a zadním kusem slova o 1 až 12 míst vedle opakuje na stejných místech bloku. Na rozděleném textu ukázal u rukou 2 a 3 signál 9 až 17 odchylek s nejlepší velikostí 8 až 9, když bloky začínají od druhého slova řádku (`data/results/2026-10-04_recheck/grille_test_*.txt`). Řádek má kolem deseti slov, takže blok té velikosti je skoro řádek a místo v bloku je skoro místo v řádku.

Tady se stejná statistika (stejné funkce, N od 8 do 100) měří proti pěti zamícháním, která drží čím dál víc. Slova se rozdávají jen mezi místy se stejným klíčem; 30 zamíchání pro každé. Mezipaměť `data/grille_test_*.jsonl` se nečte ani nepíše, všechno se počítá znovu z textu (`unglued.read_as_manuscript`). Čísla rukopisu se shodují s `data/results/2026-10-04_recheck/` (ruka 2 opatrně: N 71, 15,1; volně: N 9, 12,6; ruka 3 volně: N 8, 17,1).

Bloky od druhého slova řádku, nejvyšší hodnota přes N 8 až 12. U každého zamíchání průměr ± rozptyl a v závorce, o kolik odchylek nad ním rukopis stojí:

| text | rukopis | celá stránka | místo od začátku, první řádek odstavce (stránka) | a poslední, nebo ne (stránka) | místo, délka řádku, první řádek (ruka) | místo, poslední, první řádek, šev (ruka) |
|---|---|---|---|---|---|---|
| jak je psán, ruka 1 | 4,1 | 2,5 ± 1,5 (+1,0) | 4,6 ± 1,6 (−0,3) | 6,0 ± 1,5 (−1,2) | 6,4 ± 2,1 (−1,0) | 6,7 ± 1,5 (−1,7) |
| jak je psán, ruka 2 | 9,9 | 2,9 ± 1,4 (+4,9) | 7,4 ± 1,9 (+1,3) | 12,8 ± 2,4 (−1,2) | 12,0 ± 1,5 (−1,4) | 15,7 ± 2,0 (−2,9) |
| jak je psán, ruka 3 | 6,0 | 1,8 ± 1,2 (+3,4) | 4,6 ± 1,5 (+0,9) | 6,4 ± 2,1 (−0,2) | 8,7 ± 2,0 (−1,3) | 7,8 ± 1,3 (−1,4) |
| opatrně, ruka 1 | 7,0 | 2,2 ± 1,3 (+3,7) | 3,7 ± 1,2 (+2,7) | 5,7 ± 1,5 (+0,9) | 6,8 ± 1,7 (+0,1) | 8,0 ± 1,7 (−0,6) |
| opatrně, ruka 2 | 10,4 | 2,0 ± 1,2 (+7,0) | 5,4 ± 1,7 (+3,0) | 8,4 ± 2,1 (+1,0) | 10,1 ± 1,8 (+0,2) | 13,0 ± 2,0 (−1,3) |
| opatrně, ruka 3 | 6,4 | 1,9 ± 1,3 (+3,5) | 4,5 ± 2,0 (+1,0) | 8,4 ± 1,7 (−1,1) | 12,2 ± 1,9 (−3,1) | 9,4 ± 1,6 (−1,9) |
| volně, ruka 1 | 6,3 | 2,0 ± 1,3 (+3,5) | 3,0 ± 1,2 (+2,9) | 6,6 ± 1,6 (−0,2) | 9,7 ± 2,4 (−1,4) | 11,9 ± 1,8 (−3,1) |
| volně, ruka 2 | 12,6 | 1,9 ± 1,1 (+9,7) | 7,7 ± 1,6 (+3,2) | 13,9 ± 2,3 (−0,5) | 17,3 ± 2,2 (−2,1) | 18,3 ± 2,7 (−2,1) |
| volně, ruka 3 | 17,1 | 1,6 ± 1,3 (+11,8) | 7,2 ± 1,9 (+5,3) | 18,2 ± 2,2 (−0,5) | 20,1 ± 2,1 (−1,4) | 20,8 ± 2,0 (−1,9) |

- **Proti zamíchané stránce** (tak se měřilo dosud) signál je: až +11,8 odchylky.
- **Když zamíchání drží místo od začátku řádku,** spadne na −0,3 až +5,3. Zbytek je největší u volného řezu rukou 2 a 3.
- **Když drží i to, jestli je slovo poslední,** nezbyde nic: −1,2 až +1,0. Zbytek z předchozího řádku tedy dělalo poslední slovo řádku (oddíl 2).
- **Přísnější zamíchání napříč rukou** (stejná délka řádku; první a poslední znak slova, tedy šev) dají totéž nebo víc než rukopis (−3,1 až +0,2).
- **Bloky od prvního slova řádku** (tam měl test až 26,8): proti zamíchání držícímu místo −2,4 až +1,1.
- **Nejvyšší hodnota přes všechna N** (8 až 100) dá nejvíc +3,2 (opatrný řez, ruka 1, N 76) a +2,6 (opatrný řez, ruka 2, N 71) nad zamícháním uvnitř stránky; je to nejvyšší z 93 zkoušených velikostí proti nejvyšší ze stejného počtu, a nejpřísnější zamíchání (se švem) dá +0,6 a +1,1.

Zamíchání, která drží místo, mají samy 6 až 30 odchylek: test periody tedy u textu s řádky hlásí „periodu“ pokaždé, když se slova na různých místech řádku liší, a s pořadím slov to nemá nic společného.

**Kontrola.** Rukopis sám zapsaný přes mřížku o devíti oknech: v blocích devíti slov od druhého slova řádku se slova přeskládají pevným pořadím (ve čtvrtině, polovině a ve všech blocích). To, co text mezi sousedními slovy má (šev), pak leží na pevných místech bloku, jako po mřížce. Hodnota při N 9 proti zasazenému textu rozdanému podle místa (poslední, nebo ne; první řádek; uvnitř stránky), v odchylkách:

| text | bez mřížky | čtvrtina bloků | polovina | všechny bloky |
|---|---|---|---|---|
| opatrně, ruka 1 | +2,4 | +2,2 | +1,0 | +3,2 |
| opatrně, ruka 2 | +0,2 | +1,0 | +1,5 | +5,4 |
| opatrně, ruka 3 | −2,3 | −1,4 | −0,9 | −0,1 |
| volně, ruka 1 | −0,7 | +0,5 | −0,9 | +2,6 |
| volně, ruka 2 | −0,1 | +0,8 | −0,1 | +4,0 |
| volně, ruka 3 | +0,6 | +0,2 | +0,1 | +3,7 |

Test proti téhle nule vidí jen plnou mřížku (čtyřikrát ze šesti nad 3 odchylky, u ruky 3 po opatrném řezu vůbec) a částečnou nevidí. Důvod je v textu: mezi slovy je jen šev, a ten je slabý. Mřížka nad textem, kde na sebe slova navazují jako v jazyce, dává v původním testu 29 až 36 odchylek; takový text ale rukopis není.

**Co z toho plyne pro tabulku vyloučených tříd.** „Nejisté“ u otočné mřížky pevné velikosti stálo na signálu 9 až 17 odchylek po řezu. Ten signál je místo slova v řádku a s mřížkou nesouvisí. Vyloučení samo zůstává tak silné, jak bylo na textu, jak je psán: mřížka nad textem s návazností slov by vidět byla, mřížka nad textem bez návaznosti (jen se švem) by vidět nebyla ani předtím.

## Co test nevidí

- **Malé posuny uvnitř řádku.** Posun podílu o 4 až 5 bodů na jednom místě je pod prahem; „vnitřek řádku skoro nic“ znamená „nic nad 0,005 bitu“.
- **Co `m` nahrazuje.** Pravidlo vrací častější z možných slov; které slovo písař mínil, z textu nepozná.
- **Zásahy u vzácných slov.** Pravidlo chce výsledek aspoň pětkrát jinde. Slovo psané jednou, které je na konci řádku pozměněné, a jeho základ je taky vzácný, zůstane.
- **Zkrácení jinak než o koncovku.** Zkoušelo se jen doplnění jedné z koncovek vzorce. Zkratka uprostřed slova nebo vypuštěné jádro by vidět nebyly.
- **Proč je poslední slovo slité.** Měří se, že ho řez dělí častěji; jestli písař na konci řádku slova stahuje k sobě, nebo tam stojí jiná slova, se nerozlišuje.
- **Mřížku nad textem bez návaznosti slov.** Proti nule, která drží místo v řádku, je vidět jen mřížka přes všechny bloky a slabě. Částečná mřížka, mřížka jiné velikosti než 9 a mřížka, jejíž bloky nezačínají na řádku, se nezkoušely.
- **Rozptyl nul je z 30 zamíchání,** takže odchylky v závorkách jsou na půl odchylky nejisté.

## Co dál

1. **Vrstva `end` do korpusu:** sejmout `y` za `l`, `r` (spolehlivé, 91 % u běžných slov) a `m` jen označit, ne opravovat. Kontrola planých zásahů je hotová (předposlední slovo), zbývá sloupec v tabulce a řádek ve `STACKS`.
2. **Opakovaný řez na posledním slově.** Zbylá slova psaná jednou na konci řádku vypadají jako slepence ze tří kusů; pustit řez opakovaně jen na posledním slově a podívat se, jestli přebytek zmizí.
3. **Je `y` za `l`, `r` jen na konci řádku?** Uvnitř řádku stojí `oly` a `ary` taky (označený konec má 6,6 % slov uvnitř). Zjistit, jestli stojí před nejistou mezerou nebo před kresbou, tedy před „malým koncem“.
4. **Ruka 2 a druhé slovo.** Jen u ní se druhé slovo řídí prvním. Zkusit totéž na dvojicích slov po kresbě uprostřed řádku: začíná se tam znovu?
5. **Ruka 1 a `d` na konci řádku** (30 % posledních slov proti 14 %): je to stejný zvyk jako `m` u rukou 2 a 3, jen jiným znakem?
