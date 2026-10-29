# Koncovky, které si po řezu mění strany obliby: klíč, obliba, nebo konec řádku?

*Pozorování, 5. 10. 2026. Když se přeměřovala čtyři vyloučení šifer na textu s rozdělenými slitými slovy ([zápis](vylouceni_po_rezu.md)), objevila se jedna nová věc: několik podobných koncovek (`al`, `am`, `ar`, `ol`, `or`, `aiin`) si mezi dvěma polovinami stránek „vymění místa“. Tady je rozhodnuto, co to je. Skript `scripts/archive/analysis/ending_swap.py`, výpis `data/results/2026-10-05_ending_swap/ending_swap_run.txt`.*

> !! **Opraveno po nezávislé recenzi ([recenze](recenze_2026-10-06_b.md), nález 4).** Závěr „obliba, ne klíč“ stojí pro klíč nad celou stranou obliby nebo celým archem. Věta „klíč na jedné stránce z dvanácti by byl vidět“ a celý sloupec „klíč vidět od“ jsou špatně. Síla se měřila tak, že se klíč zasadil do rozdaného textu a srovnal s rozdáními bez klíče. Rukopis se ale měří proti nule udělané z něho samého, a ta by prohozená slova rozdala na obě strany také. Když se zasazený text měří stejně jako rukopis, dá klíč `al` ↔ `am` na jedné stránce z dvanácti u ruky 3 +0,3 odchylky místo +8,6, na čtyřech +6,2 místo +27,0 a na celé straně +31,8 místo +69,0. Vidět je tedy až od třetiny stránek jedné strany u ruky 3 a od poloviny u ruky 2 (11 stránek z 22: +8,4, nejméně +2,0). Stejnou vadu má sloupec „jako kdyby bylo prohozeno“. Co na nule nezávisí a platí dál: mez z místa v řádku (u dvojic s `am` nejvýš 6,2 % prohozeného textu ruky 3) a zkouška po arších. Nově k mezím: klíč, po kterém se šev teprve píše, test nevidí.

## Krátce

**Je to obliba slov, ne klíč nad celou stranou obliby nebo celým archem, a konec řádku za tím není. Klíč na malé části stránek test nevidí.**

| otázka | odpověď | číslo a jeho kontrola |
|---|---|---|
| je to malý klíč (na části archů se dvě koncovky přejmenují)? | **ne** u všech dvojic s `am` a u `al`/`ar`, `ol`/`or` | ruka 3, stránky bez kreseb, `al`/`am`: koncovka drží svou společnost na −1,99 bitu na slovo; text se zasazenou oblibou a bez přejmenování dá −2,00 ± 0,06; text, kde je `al` ↔ `am` prohozené na celé jedné straně, by ležel o 72 odchylek výš (proti nule z téhož textu, jak se měří rukopis, o 32) |
| je to obliba (mění se jen, jak často se co píše)? | **ano** u ruky 3; u ruky 2 je to rozdíl mezi lázněmi a herbářem | text, kde se nic nepřejmenuje a stránky si jen drží své počty holých kusů a delších slov, dá ve starém testu „výměnu“ `al` ↔ `am` ve 34 pokusech ze 40 a zisk 0,055 ± 0,018; rukopis má 0,062 |
| je to vedlejší účinek konce řádku (slova na `-am` stojí hlavně tam)? | **ne** jako délka řádku; u ruky 2 ale výměna na posledních slovech řádku stojí | u ruky 3 mají obě strany stejně dlouhé řádky (12,54 a 12,44 slova po volném řezu) a stejně `am` na konci řádku (15,7 a 15,6 na tisíc slov); bez posledních slov výměna u ruky 3 zůstane |
| odkud je vidět zasazený klíč? | ruka 3: od **třetiny stránek jedné strany**; ruka 2: od poloviny; u ruky 1 síla po opravě přepočítaná není (starým způsobem u `al`/`am` „od třetiny až poloviny“). Dřív tu stálo „ruka 3 od jedné stránky z dvanácti, ruka 2 od desetiny až pětiny“; to bylo špatně | síla měřená stejně jako rukopis: zasazený text proti nule z téhož textu, 60 rozdání a 8 zasazení na každou sílu (přepočet recenze, opatrný řez) |
| kde test nerozhodne | `ain`/`aiin` (obě koncovky mají skoro stejnou společnost), ruka 1 (málo slov), arch H2 ruky 3 (34 slov) | viz oddíl „Co data neřeknou“ |

## Co je obliba archu a co znamená „vyměnit si strany“

**Obliba archu.** Arch je velký list pergamenu přeložený napůl. Stránky jednoho archu se podobají tím, jak často se na nich píše která koncovka: na jednom archu je hodně slov na `-al`, na jiném hodně na `-aiin`. Dosud platí čtení, že je to obliba (četnost), ne klíč (jiný význam tvaru): řádek H17 v `docs/FAKTA.md`.

**Jak se to zkoušelo.** Stránky jedné ruky se seřadí podle toho, jak moc se liší podíly koncovek, a rozdělí se v půli. Tomu říkám dvě **strany obliby**. Pak se na každé straně zvlášť spočítá, s jakými jádry která koncovka stojí (`al` stojí za `k` v `okal`, za `ch` v `chal`, nebo samo). Když je to klíč a na jedné straně se píše `am` tam, kde druhá píše `al`, bude `am` jedné strany stát s těmi jádry, se kterými na druhé straně stojí `al`. Test tedy páruje koncovky jedné strany s koncovkami druhé podle jader. „Vyměnit si strany“ znamená, že se `al` jedné strany hodí líp k `am` druhé strany než k `al`.

Na textu, jak je psán, se takhle nevyměnila žádná koncovka. Po rozdělení slitých slov ano, nejsilněji u ruky 3 na stránkách bez kreseb: `al` ↔ `am`.

**Příklad na dvou arších ruky 3** (opatrný řez; řádky aspoň o třech slovech):

| | arch T6 (f108, f111), 2 713 slov | arch T3 (f105, f114), 1 891 slov |
|---|---|---|
| `al` celkem | 222 | 106 |
| z toho holé `al` (celé slovo) | 89 (40 %) | 59 (56 %) |
| z toho v delším slově (`okal`, `qokal`, `chal`) | 133 | 47 |
| `am` celkem | 65 | 30 |
| z toho holé `am` | 29 (45 %) | 9 (30 %) |
| `al` jako poslední slovo řádku | 19 (9 %) | 10 (9 %) |
| `am` jako poslední slovo řádku | 47 (72 %) | 25 (83 %) |

Na T6 je častěji holé `am` než `al` (45 % proti 40 %), na T3 naopak (30 % proti 56 %). Starý test dělá z každé koncovky jeden profil „s čím stojí“, a po řezu v tom profilu převažuje jediná položka: „stojí sama“. Proto mu `am` z T6 připadá jako `al` z T3. Poslední dva řádky tabulky ale říkají, že se nevyměnilo nic: `am` končí řádek na obou arších, `al` na žádném.

Na psaném textu se to nestane, protože holých kusů je málo: na T6 je holé `al` v 19 % a `am` v 15 %, na T3 ve 26 % a 13 %; pořadí je na obou arších stejné.

## Tři čtení a co které předpovídá

- **Malý klíč.** Na části archů se dvě podobné koncovky přejmenují. Přejmenovaná koncovka pak převezme všechno, co patřilo té druhé: místo v řádku, slovo před sebou a po sobě, kmeny. Kdyby se na T3 psalo `al` místo `am`, končilo by tam `al` řádky v sedmi případech z deseti.
- **Obliba.** Archy se liší jen tím, jak často se které slovo píše. Každá koncovka si svou společnost nechá.
- **Konec řádku** (hypotéza zadaná k vyvrácení). Slova na `-am` stojí hlavně na konci řádku, slova na `-ol` a `-or` se mu vyhýbají ([konec řádku](konec_radku_m.md)). Arch s kratšími řádky má víc konců řádku na slovo, tedy víc `am` a míň `ol` a `or`; výměna by pak byla jen stín délky řádku. Hypotéza původně počítala i s tím, že `am` na konci řádku je přepsané `al` nebo `ar`. To se mezitím nepotvrdilo (tamtéž), takže se o to tady nic neopírá: úbytek `al` tam, kde přibývá `am`, by potřeboval vlastní důkaz, a u ruky 3 ani není (viz níž).

## Proč se výměna objeví až po řezu

Řez oddělí krátké kusy, které rukopis píše dohromady se sousedním slovem. Koncovky, o které jde, se tím z velké části stanou celými slovy:

| ruka 3 | `al` | `am` | `ar` | `aiin` |
|---|---|---|---|---|
| jak je psán: holý kus | 17 % | 12 % | 16 % | 16 % |
| opatrný řez: holý kus | 39 % | 41 % | 37 % | 34 % |
| volný řez: holý kus | 34 % | 37 % | 31 % | 28 % |

U ruky 2 je to po opatrném řezu 23 až 33 % (psaný text 7 až 17 %), u ruky 1 17 až 20 % (psaný 6 až 8 %). Koncovky `ol` a `or` jsou jiný případ: holé `ol` a `or` čte dělení slova jako začátek `o` s koncovkou `l` nebo `r`, takže „koncovky `ol` a `or`“ jsou v testu jen konce delších slov (`chol`, `cheor`) a holých kusů mezi nimi není.

Tím se profily koncovek slijí. Měřeno podobností profilů (1 = stejné) na dvou náhodných polovinách řádků ruky 3:

| | `al` se sebou a `am` se sebou | `al` s `am` |
|---|---|---|
| jak je psán | 0,972 | 0,962 |
| opatrný řez | 0,994 | 0,993 |
| volný řez | 0,994 | 0,993 |

Po řezu se `al` podobá `am` stejně jako samo sobě. Párování pak rozhoduje třetí desetinné místo a stačí malý posun, aby koncovky „vyměnilo“.

**Co z toho plyne pro starý test.** Na rozděleném textu ruky 3 přejmenování `al` ↔ `am` vůbec nevidí: když jsem obě koncovky na celé jedné straně prohodila (v textu bez obliby), dal zisk 0,005 ± 0,008, tedy tolik co text bez klíče (0,005 ± 0,005). Rukopis má 0,062. Takový zisk malý klíč vyrobit neumí; obliba ano (další oddíl).

## Starý test na textech se známou odpovědí

Zasazená obliba: řádky ruky se rozdají znovu mezi stránky tak, aby každá stránka měla stejně řádků s holým `al`, s `al` v delším slově, s holým `am` a s `am` v delším slově jako ve skutečnosti. Nic se nepřejmenuje; každé slovo si nese svůj řádek, tedy své sousedy a své místo. Při jednom rozdání skončí 84 až 85 % těch slov na jiné stránce.

Ruka 3, stránky bez kreseb:

| | zisk párování | co se „vymění“ |
|---|---|---|
| rukopis, opatrný řez | 0,062 | `al` ↔ `am` |
| zasazená obliba, 40 rozdání | 0,055 ± 0,018, nejvýš 0,104 | `al` ↔ `am` ve 34 ze 40 |
| zasazený klíč `al` ↔ `am` na jedné straně, bez obliby | 0,005 ± 0,008 | |
| řádky rozdané mezi strany (stará nula) | 0,005 ± 0,005 | |
| celé stránky rozdané mezi strany | 0,016 ± 0,022 | |
| rukopis, volný řez | 0,065 | `al` ↔ `am` |
| zasazená obliba, volný řez | 0,043 ± 0,019, nejvýš 0,085 | `al` ↔ `am` ve 29 ze 40 |

Rukopis leží +0,4 odchylky (opatrně) a +1,2 (volně) od zasazené obliby. Starý údaj „+10,7 nad náhodou“ byl proti nule, která rozdává jednotlivé řádky a oblibu stránek nedrží; proti celým stránkám je to +2,1 a +3,1.

**Ruka 3, všechny oddíly:** rukopis 0,028 (opatrně) a 0,046 (volně), zasazená obliba 0,030 ± 0,013 a 0,035 ± 0,017; rozdíl −0,1 a +0,6 odchylky.

**Ruka 2.** Strany obliby jsou tu skoro přesně dva oddíly: lázně (archy M1 až M5) proti herbáři a rozkládacím listům (D2, E1, E2, F3, G2, N1). Uvnitř lázní a uvnitř herbáře zvlášť výměna není: přesunuto 0, jen u lázní po opatrném řezu `ol` ↔ `or` v mezích náhody (+0,4 odchylky). Mezi oddíly: opatrný řez 0,053 proti zasazené oblibě 0,068 ± 0,025 (−0,6), volný řez 0,105 proti 0,045 ± 0,019 (+3,2). U volného řezu tedy obliba kusů vysvětlí necelou polovinu, a tahle kontrola je navíc slabší než u ruky 3: hlídá šest koncovek naráz, takže na jinou stránku přemístí jen 52 % slov. Zbytek připisuju tomu, že lázně a herbář píšou koncovky na jiných slovech (v lázních je `qokain` 181 ze 456 `ain`, na druhé straně 10 z 83); to je odhad, změřené to není.

**Ruka 1.** Nad náhodou nic: po opatrném řezu přesunuto 0, po volném `al` ↔ `am` se ziskem 0,008 proti 0,009 ± 0,009.

## Nový test: čí společnost koncovka drží

**Míra.** Pro dvojici koncovek X, Y a dvě sady řádků se každého slova na X nebo Y ptám: hodí se jeho společnost víc k tomu, jak se v druhé sadě chová jeho vlastní koncovka, nebo ta druhá? Společnost jsou tři věci mimo slovo samo: místo v řádku (první, uvnitř, před kresbou, poslední), poslední znak slova před ním a první znak slova za ním. Čtvrtá, kmen slova, se vypisuje zvlášť. Výsledek je v bitech na slovo: **pod nulou drží každá koncovka svou společnost, nad nulou převzala cizí.** Když se koncovky v jedné sadě prohodí, číslo přesně otočí znaménko.

**Kontroly.** Zasazená obliba jako výš (200 rozdání). Zasazený klíč: na vršku zasazené obliby se X a Y prohodí na části stránek jedné strany (5 až 100 %, nejmíň jedna stránka; 40 pokusů na každou sílu). „Vidět“ znamená aspoň tři odchylky nad zasazenými oblibami v devíti pokusech z deseti.

**Ruka 3, stránky bez kreseb** (kde byla výměna nejsilnější):

| dvojice | rukopis, opatrně | zasazená obliba | rozdíl | jako kdyby bylo prohozeno | klíč na celé straně | klíč vidět od |
|---|---|---|---|---|---|---|
| `al` / `am` | −1,99 | −2,00 ± 0,06 | +0,2 | 0,3 % ± 1,4 % stránek | +72 odchylek | jedné stránky z dvanácti |
| `ar` / `am` | −2,68 | −2,70 ± 0,06 | +0,4 | 0,4 % ± 1,1 % | +94 | jedné stránky |
| `al` / `ar` | −0,52 | −0,53 ± 0,02 | +0,7 | 1,0 % ± 1,5 % | +67 | jedné stránky |
| `ol` / `or` | −0,63 | −0,69 ± 0,04 | +1,3 | 3,9 % ± 3,0 % | +33 | pětiny stránek |
| `aiin` / `al` | −0,46 | −0,49 ± 0,01 | +2,9 | 3,8 % ± 1,3 % | +77 | jedné stránky |
| `aiin` / `ain` | −0,09 | −0,10 ± 0,01 | +0,5 | 3,3 % ± 6,1 % | +16 | třetiny stránek |

> !! Poslední tři sloupce tabulky neplatí tak, jak jsou nadepsané. „Klíč na celé straně“ a „klíč vidět od“ jsou měřené proti rozdáním bez klíče; rukopis se měří proti nule ze sebe sama. Stejně jako rukopis měřeno (přepočet recenze, ruka 3, stránky bez kreseb, `al` / `am`): klíč na 1 stránce z 12 dá +0,3 odchylky (−0,4 až +1,2), na 2 stránkách +0,9 (−1,3 až +2,7), na 4 stránkách +6,2 (+3,5 až +8,7), na 6 stránkách +9,9, na všech 12 +31,8. U `al` / `ar` jedna stránka +1,3 a čtyři +5,4; u `ol` / `or` jedna stránka −0,8 a šest +3,1 (nejméně +0,1). Důvod: klíč na jedné stránce posune hodnotu z −2,00 na −1,50, ale nula udělaná z takového textu leží na −1,51. Sloupec „jako kdyby bylo prohozeno“ měří vzdálenost od nuly, která prohození obsahuje, a má tutéž vadu. První tři sloupce (hodnota rukopisu, zasazená obliba, rozdíl) recenze přepočítala a sedí.

Volný řez dává totéž (`al` / `am`: −2,02 proti −2,04 ± 0,06, +0,4 odchylky; klíč +73). Na psaném textu taky (−1,83 proti −1,85 ± 0,03): koncovky svou společnost držely před řezem i po něm, řez na tom nic nezměnil.

**Z čeho ta jistota je.** U dvojic s `am` skoro celá z místa v řádku (−1,71 z −1,99 bitu): `am` je poslední slovo řádku v 71 % na jedné straně a v 83 % na druhé, `al` v 8 % a v 10 %. U `al` / `ar` a `ol` / `or` z prvního znaku dalšího slova (−0,44 a −0,63 bitu): po `-l` a po `-r` začíná další slovo jinak, a to drží na obou stranách.

**Po arších.** Každý arch proti ostatním archům ruky. U ruky 3 nemá žádný arch u žádné dvojice číslo nad nulou. Kdyby byl jeden arch prohozený celý, ležel by u `al` / `am` nejmíň +15 odchylek nad svou zasazenou oblibou (prostřední arch +34).

**Mez bez ohledu na jednotku klíče.** `am` je u ruky 3 poslední slovo řádku v 77 %, `al` v 9 %. I kdyby pravé `am` stálo na konci řádku vždy a pravé `al` nikdy, mohlo by být prohozeno nejvýš 6,2 % textu ruky 3 (ruka 2: 5,9 %, ruka 1: 16,6 %; opatrný řez). To platí pro klíč po arších, stránkách, řádcích i slovech.

**Ruka 2** (opatrný řez, všechny oddíly): `al` / `am` −1,76 proti −1,88 ± 0,05 (+2,5; jako 3,1 % ± 1,3 %; klíč na celé straně +80, vidět od desetiny stránek; měřeno stejně jako rukopis dá klíč na 2 stránkách z 22 +0,7, na 7 stránkách +2,4 a na 11 stránkách +8,4, nejméně +2,0, takže vidět je až od poloviny); `ar` / `am` −2,55 proti −2,47 ± 0,17 (−0,5); `al` / `ar` −0,34 proti −0,41 ± 0,02 (+3,9; jako 9,1 % ± 2,4 %; klíč +43); `ol` / `or` −0,56 proti −0,62 ± 0,06 (+1,0). Všechno hluboko pod nulou, ale ne vždy přesně na zasazené oblibě; viz další oddíl.

**Ruka 1** (opatrný řez): `al` / `am` −0,87 proti −0,72 ± 0,10 (−1,4), `ol` / `or` −0,30 proti −0,27 ± 0,02 (−1,1). Test tu má málo síly: klíč na celé straně dá jen +13 až +25 odchylek a vidět je podle dvojice od desetiny až poloviny stránek (u `al` / `am` od třetiny; síla měřená starým způsobem, viz upozornění nahoře; stejně jako rukopis ji u ruky 1 nikdo nepřeměřil); jeden prohozený arch by u `al` / `am` vyšel nejmíň +3,1, prostřední +4,9.

## Co se od zasazené obliby odchyluje

Z 219 změřených kombinací (korpus × ruka nebo oddíl × dvojice) leží 22 aspoň tři odchylky nad zasazenou oblibou a jedna pod ní. Dvacet z těch 22 je u ruky 2. Nikde to není převzetí cizí společnosti; koncovka svou společnost drží, jen o 4 až 24 % míň ostře, než dá samotná obliba počtů (u `aiin` / `ain`, kde test skoro nemá sílu, vychází až 44 %).

- **`ain` / `am` u ruky 2: +6 odchylek, jako kdyby bylo prohozeno 10 až 13 % stránek.** Je to stejné na psaném textu (+6,9), takže to není z řezu. Příčina je v `am`: v lázních stojí `am` jen na konci řádku (48 z 50), v herbáři a na rozkládacích listech i uvnitř řádku (39 ze 125). Ta `am` mimo konec řádku jsou `dam` 9krát, `okam` 9krát, `chdam` 4krát a holé `am` 4krát, tedy obvyklá slova na `am`. Kdyby to byla přejmenovaná `ain`, muselo by mezi nimi převažovat `qokam`, protože v lázních je `qokain` 181 ze 456 `ain`; `qokam` je tam 2krát. Je to tedy volnější vazba `am` na konec řádku v jednom oddílu, ne přejmenování.
- **`aiin` / `ain` u ruky 2: +2,3 až +3,5, na arších M3 a M4 číslo těsně nad nulou (+0,07 až +0,19).** Tahle dvojice má skoro stejnou společnost (−0,04 až −0,10 bitu), takže test tu sílu nemá: klíč na celé straně dá jen +8 až +11 odchylek, v lázních samotných nic. Že se `ain` a `aiin` mezi rukama a archy zaměňují, je známé (H17, „počet čárek“); tenhle test k tomu nic nepřidá.
- **Arch H2 ruky 3 (f58r, f58v): +4,5 až +5,5 u `al` / `am`.** Číslo je pořád hluboko pod nulou (−1,47 proti −2,06 jinde). `am` tam stojí na konci řádku jen v 17 případech z 34 (jinde 77 %), a uvnitř řádku jsou to `ykam`, `okam`, `kam`, `cham`, tedy kmeny, na kterých tam stojí `al`. Stránka f58 je navíc `al` plná (193 z 969 slov po řezu). Na 34 slovech se to rozhodnout nedá.

## Hypotéza konce řádku

**Co mluví pro.**

- Předpoklad platí: `am` je slovo konce řádku. Mezi slovy na `al`, `ar`, `am` je `am` na konci řádku 39 % / 53 % / 62 % (ruce 1 / 2 / 3), uvnitř řádku 10 % / 2,7 % / 3,5 %. Před kresbou, která řádek přeruší, je to u ruky 2 5 z 21 (24 %) a u ruky 1 8 z 54 (15 %), tedy mezi tím.
- U ruky 3 jde to málo, čím se archy v podílu `am` liší, opravdu za místem v řádku: shoda podílu `am` s tím, co dá místo samo, je +0,82 (osm archů), a rozptyl mezi archy klesne z 1,20 na 0,37 (1 = losování).
- **U ruky 2 výměna na posledních slovech stojí.** Bez posledního slova každého řádku zbude po opatrném i volném řezu jen `ol` ↔ `or` v mezích náhody (−0,1 odchylky); kolečko `aiin` → `al` → `am` zmizí.

**Co mluví proti.**

- **Délka řádku to není, u žádné ruky.** Ruka 3: strany obliby mají 12,54 a 12,44 slova na řádek (volný řez; bez kreseb opatrně 12,13 a 12,01) a `am` na konci řádku 15,7 a 15,6 na tisíc slov. Co se mezi stranami liší, je `al` uvnitř řádku: 82,3 proti 45,7 na tisíc. Ruka 2: strana s víc `am` má řádky delší, ne kratší (11,12 proti 10,70). Ruka 1: strana s delšími řádky (9,08 proti 7,56) má `am` víc, opačně než hypotéza čeká.
- **Podíl `am` po arších nejde za podílem konců řádku.** Shoda podílu `am` s podílem posledních slov: ruka 1 +0,39, ruka 2 −0,31, ruka 3 −0,53 (volný řez; kladná a silná by měla být u všech). U rukou 1 a 2 místo v řádku rozptyl mezi archy nevysvětlí vůbec: 3,14 → 3,53 a 6,27 → 6,62.
- **U ruky 3 se podíl `am` mezi archy skoro nehýbe** (10 až 17 %, rozptyl 1,20), takže tam není co vysvětlovat. Výměna u ruky 3 je věc `al`, ne `am`.
- **Bez posledních slov výměna u ruky 3 zůstane**, jen se `am` (kterého uvnitř řádku skoro není) vystřídá za `ar`: `al` ↔ `ar`, zisk 0,019 a 0,022, +5,3 a +7,1 odchylky proti rozdaným řádkům (stránky bez kreseb, opatrně a volně). Na posledních slovech samotných se nevymění nic (přesunuto 0).
- **U ruky 2 se liší, čím řádek končí, ne kolik konců je.** Na `am` končí 6,0 % řádků v lázních (48 ze 796) a 21,7 % řádků na druhé straně (86 z 396). To je obliba oddílu na konci řádku.
- **`ol` ↔ `or` a `aiin` hypotéza vysvětlit nemá a nevysvětluje**: `ol` ↔ `or` zůstane i bez posledních slov, a u ruky 1 po volném řezu se bez posledních slov vymění `aiin` ↔ `al` (+9,8 odchylky).

**Co by muselo platit, aby hypotéza byla správně, a jak to dopadlo.** (1) Bez posledních slov výměna zmizí: u ruky 2 ano, u rukou 1 a 3 ne. (2) Podíl `am` po arších jde za podílem konců řádku: ne u žádné ruky. (3) Strany obliby se liší délkou řádku: u rukou 2 a 3 ne, u ruky 1 ano, ale opačným směrem. Jako „stín délky řádku“ tedy hypotéza neplatí nikde; slabší podoba („výměna u ruky 2 je věc `am` na konci řádku, které je v herbáři víc“) platí.

**Totéž pro `ol` a `or` proti `al`, `ar`, `am`.** Slova na `-ol` a `-or` se konci řádku vyhýbají a slova na `-al`, `-ar`, `-am` se tam sbíhají, takže délka řádku by mohla mezi archy hýbat i jednou skupinou proti druhé. Nehýbe: podíl `al` + `ar` + `am` mezi těmi pěti koncovkami se mezi archy liší hodně (rozptyl 5,6 až 9,9 na psaném textu, 5,8 až 9,7 po volném řezu; 1 = losování), ale s podílem konců řádku nejde (shoda +0,04 / −0,30 / −0,35 u rukou 1 / 2 / 3 na psaném textu) a místo v řádku z rozptylu neubere u rukou 2 a 3 nic (9,88 → 10,19 a 5,61 → 5,88). U ruky 1 ubere desetinu (8,79 → 7,78).

**K řádku A30.** Rodiny tvarů na `-r`, `-l`, `-m` jsem rozdělila podle poslední samohlásky kmene, než přišlo přeměření v [dokumentu o konci řádku](konec_radku_m.md), a vyšlo totéž co tam: stejná váha rodiny na konci řádku a uvnitř (270 a 275 na tisíc slov) je součet dvou opačných pohybů.

| rodiny (všechny ruce), na tisíc slov: poslední slovo / uvnitř | tvar na `-m` | tvary na `-r`, `-l` | rodina |
|---|---|---|---|
| všechny kmeny (88 rodin) | 114 / 6 | 156 / 269 | 270 / 275 |
| kmen na `a` (`da-`, `oka-`; 34 rodin) | 91 / 4 | 89 / 104 | **179 / 108** |
| kmen na `o` (`cho-`, `o-`; 42 rodin) | 19 / 2 | 59 / 151 | **78 / 152** |

Na konci řádku přibývá slov na `-am` a ubývá slov na `-ol` a `-or`; slov na `-al` a `-ar` ubude jen o 15. Že je `am` přepsané `al` nebo `ar`, z toho neplyne, a žádný závěr tady na tom nestojí. Čísla se od druhého dokumentu trochu liší, protože tady jsou jen rodiny s běžným kmenem (jako v A30), tam všechna slova.

## Co data neřeknou

- **Dvojice se stejnou společností.** Kde se dvě koncovky chovají skoro stejně (`aiin` / `ain`: −0,04 až −0,10 bitu), nejde přejmenování od obliby poznat ničím, co se tu měří. U `aiin` / `ain` je klíč vidět až od třetiny stránek, u ruky 2 vůbec (síla měřená starým způsobem; viz upozornění nahoře).
- **Klíč na malé části textu.** U ruky 3 pod třetinou stránek jedné strany, u ruky 2 pod polovinou; klíč na jedné až dvou stránkách ruky 3 test stranami nevidí vůbec. U ruky 1 síla po opravě přepočítaná není. Mez z místa v řádku (nejvýš 6 % textu u `al` / `am`) platí jen pro dvojice s `am`. Chybí zkouška po stránkách (každá stránka proti ostatním), která by na malý klíč sílu měla.
- **Klíč, po kterém se šev teprve píše.** Zasazený klíč přehodí jméno koncovky a slovo nechá, kde stálo, se stejnými sousedy. U dvojic bez `am` (`al` / `ar`, `ol` / `or`) dělá celou sílu testu první znak dalšího slova. Šev ale čteme jako zvyk psaní: další slovo se řídí tím, co je napsáno. Kdyby písař na některých stránkách psal `ar` místo `al`, další slovo by šlo za napsaným `r` a test by neviděl nic. Vyloučen je tedy klíč, který přejmenovává hotový text, ne klíč, po kterém se šev teprve píše.
- **Klíč, který mění i místo v řádku.** Test stojí na tom, že přejmenovaná koncovka zůstane tam, kde v řádku byla. Jestli je `am` na konci řádku jiné slovo, nebo jinak napsané `al` či `ar`, tenhle test neřeší a nepotřebuje to vědět: vazbu `am` na konec řádku bere jen jako společnost koncovky, podle které se pozná, že se mezi archy nic neprohodilo.
- **Zasazená obliba drží jen počty čtyř druhů slov na stránce** (holé a delší X a Y). Rozdíl mezi stranami v tom, jak pevně se jedna koncovka drží svého místa (ruka 2, `am` uvnitř řádku), ji posune stejným směrem jako slabý klíč. Rozlišit to šlo jen pohledem na kmeny, ne mírou.
- **U ruky 2 po volném řezu** zasazená obliba kusů starý zisk celý nevyrobí (0,045 ± 0,019 proti 0,105). Že zbytek je rozdíl mezi lázněmi a herbářem, je odhad.
- **Ruka 1** má na všechno málo slov na `am` (158) a mnoho malých archů; záporný výsledek je tam „slabé“, ne „vyloučeno“.
- Nula starého testu (řádky rozdané mezi strany) nadsazuje: +11,2 proti ní je +2,1 proti celým stránkám a +0,4 proti zasazené oblibě.

## Kde se to liší od dřívějších zápisů

- `docs/pozorovani/vylouceni_po_rezu.md`, oddíl 4: „Nejspíš se mezi stránkami liší, jak často který kus stojí sám.“ Směr je správně (obliba), podrobnost ne: holé `al` je na obou stranách stejně časté (30,7 a 29,1 na tisíc slov), liší se `al` v delších slovech (64,6 a 25,5).
- Tamtéž a v `SIFRA.md`, `TODO.md`, `EXPERIMENTY.md`: „u volného řezu nad náhodou u rukou 2 a 3 (+4,7 a +7,9), na stránkách bez kreseb +10,7“. To je proti rozdaným řádkům. Proti zasazené oblibě je ruka 3 na +0,4 až +1,2, ruka 2 po volném řezu na +3,2.
- Čísla tady jsou z korpusů `scripts/corpus.py` (očištěný text a pak řez), přeměření četlo jen řez. Proto se o málo liší: stránky bez kreseb +11,2 a +11,7 místo +10,7 a +8,5; ruka 3 volně +4,9 místo +7,9; ruka 2 volně +3,6 místo +4,7 a přesunuto 6 místo 5 (přibylo `ain`).
- `docs/FAKTA.md` A30 a zápis „Přidává se na konci řádku znak, nebo tam stojí jiná slova?“: čtení „`m` stojí místo `r` nebo `l`“ neplatí tak, jak je psáno; podrobně v [dokumentu o konci řádku](konec_radku_m.md), tady jen souhlasná tabulka výš.
- `HYPOTEZY.md`, „Klíč, který se přepíná“: věta „Párování koncovek a jader mezi stránkami a archy (H17) se po řezu nepřeměřilo“ už neplatí; a „slabý klíč u malé části slov testy nevidí“ teď má číslo (viz „Co data neřeknou“).

## Jak se to pouští

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/ending_swap.py > ending_swap_run.txt
```

Čtyři části, každá jde pustit zvlášť (`pieces`, `old`, `company`, `lineend`); celý běh trvá asi čtyři minuty na jednom jádru. Text: řádky odstavců aspoň o třech slovech, ruce 1 až 3, čtyři korpusy (jak je psán, očištěný, opatrně a volně rozdělený). Slučuje se `t`→`k`, `f`→`p`, `sh`→`ch`, `cth`→`ckh`, `cfh`→`cph` jako v `scripts/archive/analysis/group_keys.py`; `ii` s `i` se **neslučuje**, aby `ain` a `aiin` zůstaly zvlášť.
