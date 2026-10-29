# Vlastnosti šifry

Plné znění (105 kB, všechny tabulky a postupy) je v [archivu](docs/archiv/SIFRA_2026-10-13.md); tady je jádro, stav k 23. 10. 2026. Axiomy: kolo na f57v je šifrovací pomůcka, text nese obsah, není to generátor; že na sebe slova nenavazují, je výchozí bod, ne otázka. Měří se, co šifra nesmazala: šev a stavba slova. Obraz stroje a slovníček: [zjištění](remotefox_sifra_zjisteni.md); abeceda: [Abeceda](remotefox_abeceda.md). Kódy (D18, I90…) jsou řádky `docs/FAKTA.md`. Čísla platí pro text, jak je psán; po rozdělení slitých slov viz [odlitý korpus](docs/pozorovani/odlity_korpus.md).

## Krátce

- **Stroj: kolo na f57v, dvě kola po dvou pásech.** Vnější (první prstenec, řada sedmnácti čtyřikrát) stojí, vnitřní (třetí a čtvrtý prstenec, střed) se točí a u něj se začíná. List f66r je druhá půlka téhož archu a používá znaky kola.
- **Pravidla stroje jsou páry, čtou se jako inverze:** co pravidlo nahradilo, v textu není; kandidáti stojí na kole (`v`, 169 až 172, 24 slov jen z kola). Skupina značek a slovo za ní je políčko tabulky švu: 12 skupin ze 14 (I90).
- **Jednotka je slovo = rám + jádro** (začátek, vysoký znak s během `e`, koncovka); části jsou svázané. Začátek je lepidlo švu (zbytek slova o něm říká nejvýš 0,05 bitu).
- **Stav:** konec slova řídí začátek dalšího a to, jestli dostane vysoký znak (0,13 / 0,25 / 0,24 bitu; D1, D18); přes konec řádku nevede nic (E1). Že má stav jeden článek, je hypotéza RemoteFox.
- **Klíč v textu zapsaný není:** řádek, odstavec, stránka ani arch nic nepřepínají (první znak řádku nese jen slabý stav v rukou 1 a 2, I159), mezi archy se mění obliba, ne význam (H17); perioda není. Pořadí řeči ve výstupu není: 0,005 bitu, jazyky nejméně 0,012 (C14); slévání to nevyrobí (C12).
- **Psalo se z hlavy, plynule, [pěti lidmi](PISARI.md).** Otevřené: kudy do slova vstupuje otevřený text (čtyři postupy z [pokusu 27](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit) dělají jen kraje slov a řádků).

## Kolo na f57v jako stroj

![Kolo na f57v, sken s latinkou nad každým slovem](images/teorie/f57v_kolo_sken_s_prepisem.jpg)

Čtyři prstence po směru hodin, řada sedmnácti čtyřikrát, střed s osmi nápisy. Čtení znak po znaku: [analýza kola](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis).

![Kolo f57v rozdělené na dvě kola: vnější s prvním prstencem a řadou, vnitřní se třetím a čtvrtým prstencem a středem; vedle kresba z listu f66r](images/teorie/f57v_dve_kola.jpg)

- **Dvě kola:** kresba na f66r má dva kruhy 0,71 průměru, řez prázdným pásem dá vnitřní kolo 0,66 až 0,74 vnějšího ([pokus 19](remotefox_analyza_spojeni_dokumentu.md#pokus-19-dve-dolozene-pomucky-ktere-druhe-kolo-nepotrebuji)).
- **Pět znaků, kterými kniha nepíše:** `v`, 169 až 172.

![Tabulka švu: řádek je poslední znak slova, sloupec začátek, první znak a koncovka slova za ním; červeně častěji, modře řidčeji než jinde](images/teorie/sev_jako_tabulka.png)

- **Šev je tabulka:** 0,26 bitu o prvním znaku, 0,03 o koncovce; v abecedě kola 0,212 bitu o první jednotce, nad nulou 0,190, silné švy drží a zostří se (I145). Z geometrie kola samotné (paprsek, čtvrtina, sousední položka) ho žádné ze 102 pravidel nevysvětlí (I167). Skupiny značek: 12 ze 14 (ruka 1 11 ze 13), po značce 8 z 8, po slově 8 z 19 (I90). Tentýž spoj má první prstenec čtyřikrát (rozdaná slova ho nedají v 5 000 rozdáních ([pokus 26](remotefox_analyza_spojeni_dokumentu.md#pokus-26-pravidlo-svu-jako-dane-jak-ho-kolo-rika-a-co-po-nem-zbude)).
- **Rámy kolem jednoho jádra** (hypotéza, neměřeno): `okeeod`, `lkeeol`, `dkedar`, `rkedam` mají totéž `k`+`e` a liší se rámem; v knize nosí tytéž středy oba rámy (I68). Počet `e` jde po prstenci 3 jako 3 3 2 2 1 0.
- **Na kole a ne v knize:** prstence 1 a 3 mají 16 slov, která kniha jinde nepíše, 14 u skupiny značek (rozdaná 0,5 %, po opravě 3,5 %). Potvrdit by to mohla díra v knize a předpověď z kola na list; neudělané.
- **List f66r:** znak na okraji zavírá řádek (11 ze 14 proti 0 z 11) a jde po řadě dopředu (18 dvojic z 24); jako natočení čtené znak za znak nevychází (I72; pokusy 22, 24, 28).
- **Abeceda:** 13 znaků stojí na kole samo a dělá 72 % textu; po snížení abecedy má čtvrtý prstenec místo pro 94 % znaků f66r, bez místa zůstává `q`, `al`, `am`, holé `a` ([pokus 28](remotefox_analyza_spojeni_dokumentu.md#pokus-28-list-pres-dve-kola-se-snizenou-abecedou)).
- **Latinka na řadě** (hypotéza RemoteFox, 13. 10. 2026; jako celek neměřeno, krok +1 po řadě mezi začátky slov rukopis nemá, I146): řada je otevřená strana (17 míst = latinka se samohláskami), čtvrtý prstenec míchá, prstence 1 a 3 převádějí; klíč se nastaví na začátku řádku, pak se kolo obchází. Po `-o` jdou `l`, `d`, `r`, tři místa hned za `o` (3,91 / 3,39 / 5,60krát). [Stránka teorie](remotefox_teorie.md#latinka-na-rade-postup-sifrovani).

## Jednotka

V abecedě kola (lavice `ee`, znak v lavici `e`+znak+`e`, `k` ≠ `t`, rodina `a` jeden znak); rozsah přes čtyři pevná čtení lavic a `sh`, v závorce EVA se sloučenými volnými tvary (`scripts/archive/analysis/canon_recount.py`, I169 až I171).

- Slovo nese 9,5 bitu (B i A; v EVA 8,9 a 9,1); jazyky 8,3 až 11,3 (C1). Znak 2,06 až 2,12 bitu (B), 2,27 až 2,33 (A), v EVA 1,9; hlásková písma 2,7 až 3,5 (A2): málo je ve znaku, ne ve slově.
- Slovník 3 884 až 3 967 slov na 20 000 (B; v EVA 3 290), jazyky medián 3 442; slov jednou 67 až 69 % (C2). Slova se tvoří, neberou se ze seznamu.
- Délka slova 4,5 jednotky ± 2,0 (v EVA 4,4 ± 1,5; I170): poměr rozptylu k průměru 0,45 už není daleko od zápisů přirozených slov (0,5 až 0,6), „skoro stejně dlouhá“ slova (A6) platí jen v EVA, kde je lavice jeden znak. Mezera není spolehlivá hranice jednotky (slovo jde rozříznout na dvě běžná v 33 až 41 %; P4, v EVA).
- Po opatrném rozdělení slitých slov (řez v EVA, pak převod): 2 021 až 2 079 různých slov v prvních 20 000 místo 3 884 až 3 967, jednou 60 %, délka 3,7 (A18, A19).

## Tvar slova

- Tři přihrádky: začátek, jádro, jedna z 20 koncovek v abecedě kola (`eey`, `eedy`, `edy`, `ey`, `dy`, `y`, `ol`, `or`, `l`, `r`, `n` a rodina `a` jako jeden znak: `aiin`, `ain`, `aiiin`, `air`, `aiir`, `ar`, `al`, `am`, `an`; v EVA 16, A4). Části jsou svázané: přední × zadní kus 0,56 až 0,74 bitu (v EVA).
- Čtyři jádra dělají 38 až 43 % (A) a 46 až 49 % (B) slov: prázdné, `k`, `t`, `e` (v A `ee` místo `e`); v EVA, kde `t` bylo `k` a `ch` jeden znak, 45 a 53 % (G11, I171). Vysoký znak ve slově nejvýš jeden (1,1 %; A7). Po `p` a `f` stojí `ee` (v přepisu lavice `ch`, po `p` 54 %), samotné `e` skoro nikdy (pod 1 %); `e` za `p` a `f` (51 až 66 % v abecedě kola) je tedy skoro vždy začátek `ee`; „`p` a `f` nestojí před `e`“ platilo jen v EVA (A12). Kmen si koncovku nedrží (G12).

## Co nenese nic

- Volné tvary `k`/`t`, `p`/`f`, `ch`/`sh` (B2, B3) a počet čárek `ain`/`aiin` (B4, P29) nenesou nic, jen zvyk ruky a archu; kód v bitech v nich není (B8, B9). Měřeno v EVA; kanon je drží zvlášť: `k` a `t` jsou dvě písmena (I96, I106), `sh` je lavice s `s`, `r` nebo `d`, ne podoba `ch` (I107).
- Proud koncovek 0,03 bitu (G9); proud jader nejvýš 0,003 (F2); jeden rys slova nejvýš 0,05 (F9); akrostich vyloučen jen slabě (E16). Počet `e` a volbu `a`/`o` jádro předpoví (B5).

## Stav: co se kdy mění

- **Po slově, šev** ([hranice slov](docs/pozorovani/hranice_slov.md)): 0,13 / 0,25 / 0,24 bitu (ruce 1 / 2 / 3); po `-y` začíná další na `qo-` v 31 %, jinde 5 až 9 % (D1, D2). Rozhoduje znak, ne slovo (D5). `q` není volná předpona: šev jde přes něj a za `o` stojí `k`, `t`, ne `l`, `r` (I160).
- **Šev sahá za první znak:** další slovo na `ch` po `-l` 18 / 14 / 16 % proti 22 / 25 / 27 % (D18). Paměť je jeden článek (F16, F17).
- **Po řádku:** šev se přetrhne (E1). První slovo dostane písmeno navíc (`y`, `d`, `s`, `o`; E3, E12, E14); pravidlo ho sejme u 24,1 % prvních slov (A21), skoro stejně první slovo za kresbou (A35). První znak řádku nese stav pro zbytek řádku v rukou 1 a 2 slabě (pětina až třetina zasazeného indikátoru), v ruce 3 ne (I159).
- **Po archu:** obliba koncovek a slov, ne klíč (0,12 až 0,13 bitu; H5, H17). Společná pravidla, osobní síla rukou (H11).

## Klíč

Vyloučeno jako klíč zapsaný v textu:

- **První znak řádku** (F20, H17), i jako klíč vztahů uvnitř řádku; písmeno navíc je předpona vybraná podle slova, popisky ho nemají častěji (I34). **Stránka, arch:** obliba, ne přejmenování (H17). **Šev jako klíč** (T3). **Poslední znak jako klíč přepínající abecedy:** zostření 1,5 až 4 % proti 24 až 34 % u zasazeného; jako celý klíč ne (pokus 23).
- **Kolo krokované po slově:** žádná perioda 2 až 40 (`docs/pozorovani/periody_kol.md`); po řádku ne, pokud řídí první slovo řádku. **Klíč posouvaný po slovech:** žádná perioda ani restart (F20). **Otočná mřížka, mřížka po arších:** vyloučená jen slabě (E23 až E25).
- **Znak na okraji f66r** jako natočení čtené znak za znak: ne (I72); jako místo na řadě, které zavírá řádek: ano. **Natočení vnitřního kola:** žádná poloha nevyskočí (pokusy 20, 27).
- Znaky řady jako písmena (I35), střed jako návod k přeskládání (F26), tabulka otáčená švem u rukou 2 a 3 (I36), kolo se skrytou polohou nad jedním rysem (F22): ne.
- **V abecedě kola s prošlou kontrolou:** kolo otočené jednou na stránku (I143), otočení z posledního znaku předchozího slova na řadě (I148), krok +1 po řadě mezi začátky slov (I146), krok k po slově pod solverem (I147), jádro jako písmeno pevným klíčem s rámem jako stavem (I149): ne. Pseudonáhodná značka nastavení na žádném místě slova ani řádku (I165).
- Axiom kola vyřazuje jen způsoby obsluhy: písmeno za znak přes řadu a čtvrtý prstenec, Alberti doslova (I32), šev jako krok po prstenci (I75), řada a čtvrtý prstenec pootočené proti sobě (I80).

## Pořadí

Výchozí bod, ne otázka; neměří se znovu, jestli se slova k sobě hodí.

- Předchozí slovo nenapovídá další: 0,002 až 0,003 bitu (B), 0,002 (A) v abecedě kola (v EVA 0,005 a 0,003); texty nejméně 0,020, typicky 0,25 (F1, I171).
- Po rozdělení návaznost B 0,020 až 0,023 (v EVA 0,033), z části ji vyrábí řez; bez odříznutých kusů 0,006 (A19, v EVA). Slévání slov pořadí neschová (C12, C13, P46).
- Přeskládání po sloupcích, šikmo, trasou 4 × 17: nic (E8, E15, F26). Přeházení slov uvnitř řádku vyloučené není (F25): vnitřek řádku ruky 3 je k nerozeznání od slov v libovolném pořadí.
- Nad šev je pořadí malé: v abecedě kola 0,012 až 0,014 / 0,020 až 0,024 / 0,009 až 0,011 bitu (ruce 1 / 2 / 3; v EVA 0,021 / 0,042 / 0,023; texty nejméně 0,031; I169), z větší části šev za prvním znakem (D18), ozvěna a slova s mezerou; častá slova se shlukují (H3), rodiny tvarů, ne slova (H4). Opakované řady čtyř slov má i ruka 2 v abecedě kola pod skutečnými texty (4 až 5 z tisíce; v EVA se sloučenými tvary 29; I169).

## Popisky

- Stejné slovo stojí jako popisek u různých věcí na různých stránkách: 75 ze 121 slov, která jsou popiskem víckrát (I28). Pravidlo mezi stránkami se nenašlo (I29): klíč podle stránky by zodiak ukázal s +49 až +61, rukopis má +0,9. Šifru se stavem popisky nepotřebují: rukopis je nejblíž stroji bez stavu (vzdálenost 6,1 proti 12,3 až 34,5), stav po stránce a volba po výskytu vyvráceny; stav nulovaný na začátku řádku popisky vyvrátit nemůžou (I161).
- Popisek je slovo bez souseda: začátek `ok-`/`ot-` 92 %, konec jako poslední slovo řádku (D9, D16). První písmeno o druhu věci +0,005 bitu. 47 % popisků se v textu nevyskytuje (I2). Nejsou to čísla, názvy ani jména (I18, I20).

## Provedení

- **[Pět písařů, stejná pravidla](PISARI.md).** Z 52 archů píše 50 jedna ruka (H12).
- **Plynule a skoro bez oprav** (P35).
- **[Tvar slova se řídí řádkem písma](docs/clanky/NAMETY.md#5-radek-pisma-ridi-tvar-slova),** řádky se lámou podle kresby: text vznikal při psaní na stránku. **[Styl jde za rukou](docs/clanky/NAMETY.md#7-styl-jde-za-rukou-ne-za-jazykem),** ne za předlohou (H11).
- Požadavky z praxe (RemoteFox, 4. 10.): čte se bez otevřeného mezikroku; pravidelnosti padají z postupu samy. Přeskládání slov je na celou knihu nepraktické.

## Co je jako šifra vyloučené

Drží i po rozdělení slitých slov. Důvody: [archiv](docs/archiv/SIFRA_2026-10-13.md#co-je-jako-sifra-vyloucene).

- Jeden znak za písmeno: lamač rozlomí každý ze 463 textů (A1, A2). Slovo za slovo, kódová kniha (F1, F18). Slabika na slovo (C2, C10). Výplň (A10). Písmeno na slovo z jedné tabulky (C3, H3).
- Přeskládání písmen a sloupců (E8, E15, F26). Klíč po slovech nebo řádcích (F20). Šifra v pořadí řeči nad třemi částmi slova: návaznost 0,07 až 0,94 proti 0,031 až 0,045 (C13). Stav měněný po každém slově: čtyři jádra 70 až 73 % proti 9 až 34 % u šifer.
- Klíč po stránkách nebo arších přejmenující koncovky (H17); dvojice „znak řádku × stránka“ není (A24).
- Kolo otočené jednou na stránku (písmeno = položka, bez homofonů, programy, které píšou aspoň 0,4 kusů) rukopis nepřečte: 27 016 programů v 9 jazycích, nejvýš +0,145 pod prahem +0,15 (I143). Starší síto bez stavu z francouzštiny (I122, I124, I127) četlo rukopis před kanonem, je jen slabé.
- Nápis latinkou na f66r kostrou kola v kanonu s jednou lokální chybou písaře: žádné zařízení ho nesloží bez uklouznutého stavu (0 z 5 900 544 konfigurací, I164).
- Ze 74 strojů v [přehledu](docs/hypotezy_agenti/mechanismus.md#souhrnna-tabulka-vsech-stroju-proti-rukopisu-jak-je-psan) nevyrobí celý rukopis žádný.

## Co šifra ještě být může

- **Rámec je [teorie RemoteFox](remotefox_teorie.md).** Pro: pomůcka se stavem schová pořadí a jde číst (I39), na kole jsou znaky z okrajů (I44), konec slova řídí začátek dalšího jen uvnitř řádku (D6), řádek nezačíná jako řádek nad ním (I46), začátek chybí tam, kde by zdvojil znak před sebou (I47). Proti: poslední znak sám tabulkou neotáčí (I36), znak na začátku řádku sám nic nenastavuje u rukou 2 a 3 (I42, I57), pravidlo kořen → koncovka v textu není (I56), doslovné kolo text nepřečte (I32). Nerozhodnutelné: obě kola naráz (I53), otočení lamačem (I54, I58).
- **Stroje z gramatiky lidských operací** (vstup, pohyb nebo úprava kusu, výstup, pravidlo otočení, s osami buňky, automatu čtvrtin a písaře) prochází síto strojů v poolu (I152, I168; přeživší měření 2 nic nečtou, I184; měření 3 se čtenářem s jazykem běží, I187) a programy kola hrubá síla se skóre s3c; nic zatím nečte. Celý rámec (vnitřní kolo s nezapsaným nastavením, vnější s rámy a tabulkou švu, snížená abeceda) jako jeden stroj nikdo nepostavil.
- **Stroje před kolem (3. až 6. 10.):** žádný z 68 nevyrobí rukopis (`docs/system/vysledky_stroju.md`); nejblíž Naibbe a seznamy slov S1 až S8, oba bez švu a bez slov jednou. Šifra srovnávaná podle posledního znaku: šev vznikne jen tehdy, když stav mění začátek slova, ne celé slovo.
- **Písmeno na slovo s volnou výplní:** vyloučená jen s jednou pevnou tabulkou; padá u rukou 2 a 3 při nejvýš čtvrtině nul (F24, F25, F27). Přeházení slov v řádku je od losování bez paměti nerozlišitelné (F25).

Podrobnosti: [archiv](docs/archiv/SIFRA_2026-10-13.md#co-sifra-jeste-byt-muze).

## Návrhy zvenku, které se zkoušely

Kralyk, 3. 10. (`docs/hypotezy_agenti/kralyk.md`):

- **Řídká šifra s pevným odstupem:** řetěz od začátku odstavce najde zasazenou 14 ze 14, rukopis žádný ze sedmi rysů; opis od řádku výš 15 až 16 buněk z 54 proti 0 (`scripts/archive/analysis/kralyk_tests.py`). Otevřený zůstává přeskok podle celého slova.
- **Naibbe s volbou opisovanou od sousedů:** trefí návaznost, jádra (47 %) a slovník (3 203), ne šev (0,005 proti 0,245) ani slova jednou (41 % proti 65 %). Rukopis čtený Greshkovými tabulkami +0,012 bitu, skutečná šifra +0,588 (`scripts/naibbe_tests.py`).

## Kde testy nevidí

- **Program kola, který píše jen část kusů:** skóre s2 ho nevidí (I140), rodiny s2 jsou jen slabé; s3b kontrolu prošlo (I141), s3c běží. Programy, které píšou pod 0,4 kusů rukopisu, hlavní běh neprohledal (I143); skóre s3c změří otočení z předchozího slova jen u ~1 % programů (I153).
- **Klíč pod vazbou slovo → slovo:** míra vidí špatný stav a otočení, přejmenování písmen ne (I162). **Automat čtvrtin a značka nastavení** jsou změřené jen na pěti stránkách (I165, I166).
- **Inverzi pravidla:** nahrazená strana v textu není; potvrdit může jen díra v knize, stejná dvojice na dvou místech kola a předpověď z kola na list.
- **Natočení vnitřního kola řídící méně než desetinu až pětinu slov** (I80); stav závislý na slovech už napsaných (pokus 24); volbu mezi místy téhož znaku (`l` pětkrát ve čtvrtém prstenci); kolo nebo klíč řídící čtvrtinu slov a míň.
- **Ruku 1** (nejmíň textu, slabý šev; I59). **Znaky k řádkům f66r pod řádkem 66** (devět znaků vedle osmi řádků 73 až 80): nálezy o znaku na okraji na tom visí.
- Klíč nad celými slovy nebo začátky slov (H17 hlídá koncovky a jádra); kolo po archu; mřížku po arších (E23, E24).
- **Nula „šev uvnitř odstavce“ nedrží místo v řádku:** stojí na ní F23, F24, I35. Míra „koncovka → další jádro“ je podhodnocená (B 0,082 → 0,112); přepočet dlužný.
- **Měřítko:** počet měr v rozsahu nepozná text bez pořadí (A46); rozdělení slitých slov je jeden model řezu (A18); jazyky jednou cestou jeden text na skupinu (C15). Konec řádku: změna znaku, nebo jiná slova, nerozhodnutelné (A30).
