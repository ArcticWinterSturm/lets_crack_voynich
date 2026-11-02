# Analýza kola: zápisy pokusů

Nové pokusy od 26. 10. 2026: [v2](remotefox_analyza_kola_pokusy_v2.md).

Od 2. 11. 2026 se kolo čte jinak na dvou místech ([tabulka čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis), řádky 12 a 14): dvanácté místo řady a znak čtvrtého prstence za `ar` `o` zkusmo `s?` místo `r?`, `dar` čtvrtého prstence jako `d` `as` (36 položek místo 35). Zápisy tady jsou měřené na čtení své doby a přepočítané nejsou.

Zápisy jsou zkrácené na data (výsledek, čísla, meze, soubory). Plné znění každého zápisu je pod stejným nadpisem v [archivu](docs/archiv/remotefox_analyza_kola_pokusy_2026-10-13.md).

Zápisy pokusů o kole na f57v, o sloupcích znaků na f49v a f66r a o testech teorie kola. Co na kole stojí, je na stránce [Analýza kola](remotefox_analyza_kola.md). Zkratky: **K1** vnější kolo nastavené na stránku nebo arch, **K2** vnitřní kolo nastavené znakem **z₀** na začátku řádku a pak posledním znakem každého slova, **K3** kolo navíc, které se po každém slově pootočí o krok.

### Sloupce písmen na okraji stránek

**Výsledek:** **platí.** Písmena se opakují, na f49v periodicky, takže to není abeceda; číslování v cyklu vyloučené není.

![Sloupec znaků na okraji f49v](images/cisla/f49v_sloupec_26.jpg)

**Soubory:** `docs/archiv/log_08.md`, FAKTA E17

### Kruh na f57v

**Výsledek:** **platí.** [Řada 17 znaků](docs/pozorovani/rada_znacek.md) stojí čtyřikrát za sebou; několik jejích znaků se jinde skoro nevyskytuje. Co řada znamená, není známo.

**Soubory:** `images/f57v.jpg`, FAKTA I7

### Jsou v rukopisu číslice jako zvláštní znaky?

**Výsledek:** **platí** (nejsou). Řady znaků jsou tři: f57v (17 znaků čtyřikrát), f49v (třikrát táž šestice, vedle arabské 1–5) a f66r. Žádná prokazatelně nepočítá; čárky `i`, `ii`, `iii` čísla nejsou. Že číslice psala jiná ruka, sken nepotvrdil.

**Soubory:** `scripts/archive/analysis/numerals_hunt.py`, `docs/pozorovani/cisla.md`, FAKTA E18

### Je sloupec na f49v táž řada jako kruh na f57v? A sloupec na f66r?

**Výsledek:** **společná zásoba tvarů platí, pořadí staženo.** Pořadí kruhu vyšlo z přepisu na 7 z 20 000 zamíchání, ale s ztotožněními, která na skenech neobstála; s jistými tvary dá stejnou shodu 46 % všech pořadí šestice. Obstály společné tvary `p o r y k d`, dva tvary `r` a na f66r `c` a `@172` jako 16. a 17. místo kruhu (12 kroků zpět proti 14,5, 9 %).

![Znaky ze sloupce na f49v vedle téhož místa kruhu na f57v ve čtyřech opakováních](images/cisla/sloupec_kruh_srovnani.jpg)

**Soubory:** `scripts/archive/analysis/column_f66r.py`, `scripts/archive/analysis/column_ring_order.py`, `data/results/2026-10-02_column_f66r/column_f66r_run.txt`, FAKTA E22

### Co ukáže sken f49v v plném rozlišení?

**Výsledek:** `e` ze sloupce není znak 16. místa řady (tři čitelné výskyty jsou kulaté `c`); oblouček v řadě protějšek nemá. Číslice mají tvary jako foliace, ne jako značky složek; odstín to nepotvrzuje (tah 2,6 až 3,7 bodu proti 3,4 až 4,5 u sloupce). Kdo číslice psal, je otevřené.

![Číslice 1 až 5 z okraje f49v proti foliaci a značkám složek](images/znacky/f49v_cislice_proti_foliaci.jpg)

**Soubory:** `docs/pozorovani/skeny_dluhy.md`, `data/scans/f49v_full.jpg`, FAKTA E18, E22

### Jsou v přepisu nebo na okrajích skenů další zapsané značky?

**Výsledek:** další řada značek není. Hledání najde jen f49v a f57v (0 z 1000 zamíchání); `o r y e` se svisle nevrací. Nové: první znak řádku se pod sebou střídá se směrem (stejný znak pod sebou 267krát proti čekaným 492; `q` nad `ch` 37krát, obráceně 12krát), pevný cyklus to není.

**Soubory:** `scripts/archive/analysis/setting_marks.py`, `data/results/2026-10-02_setting_marks/setting_marks_run.txt`, `docs/pozorovani/znacky_nastaveni.md`, FAKTA E19, E20

### Je sada znaků na kole táž jako sada znaků, které v knize stojí na okraji?

**Výsledek:** **platí** (shoda sad); výklad „abeceda nastavení“ je **otevřený.** T = 21 z 23 druhů (neshodují se `a` a `n`); náhodná podmnožina dá stejnou shodu v 0,0098 %, losovaná podle četnosti v 0,0035 %; dvanáct nejčastějších znaků by dalo T = 15.
- **Opory:** náhoda pod 1 % ve všech 432 kombinacích prahů; nezávislé opory jsou dvě („poslední znak slova“, „před odstavcem“).
- **Proti:** se značkami prstenců T 19 (0,25 %); po opravě sloupce značek nad jiné seznamy nevyčnívají (f49v T 14, f66r T 16, popisky T 17); dělení „plná písmena proti tahům“ vysvětluje kolo líp (T 22 z 23).

**Meze:** test vidí jen zásobu G; zasazená kontrola není.

**Soubory:** `scripts/archive/analysis/wheel_alphabet.py`, `data/results/2026-10-06_wheel_alphabet/wheel_alphabet_run.txt`, [zpráva](docs/pozorovani/kolo_abeceda_nastaveni.md), FAKTA I44

### Střed f57v očima pěti čtenářů naslepo: z které strany je která postava a kdo na koho ukazuje

**Výsledek:** „jedna postava otočená čtyřikrát“ se nepotvrdila, ani ukazování dokola. Čtenáři se shodli na třech postavách: nahoře zezadu (4 z 5), vlevo zepředu (5), dole zezadu (4); pravá je sporná. Ruce spodní a pravé postavy jsou u sebe (5 z 5), horní sahá k levé (4); většinou končí u konců nápisů. Vychází spíš dvě dvojice než kruh.

![Střed f57v bez prstenců, jak ho dostali čtenáři](images/znacky/f57v_stred_bez_prstencu.jpg)

**Meze:** pět běhů téhož modelu; přiřazení paží je odhad.

**Soubory:** `scripts/archive/analysis/readers_f57v.py`, `data/results/2026-10-05_readers_f57v/readers_f57v_run.txt`, FAKTA I33

### Stojí znak `v` jinde než na kole?

**Výsledek:** **ne.** `v` stojí v přepisu patnáctkrát: čtrnáctkrát na f57v a jednou na f3r.9 (`sho vor sheoldam otchody ol`; tvar na skenu užší stříška, z jednoho výskytu nejde poznat). Znaky kola s nejvýš pěti výskyty jinde: 169, 170, 171, 172 a `v`. Tři ze čtyř `v` u znaku 169 leží do dvou stupňů na osách skenu.
- **Hypotézy RemoteFox, neměřené:** `v` je separátor (řadu dělí na 4, 4, 2, 2 znaky); `v` je zobáček ukazující na slovo nad sebou.

**Meze:** jeden výřez na f3r; úhel `v` uvnitř `169v`, `vs`, `vo` je odhad. Dřívější „dvanáctkrát“ (I7) opraveno.

**Soubory:** `scripts/figures/theory_page_figures.py`, `scripts/figures/f57v_quarters.py`, `data/results/2026-10-08_f57v_quarters/f57v_quarters_run.txt`, FAKTA I61

### Je na začátku prstenců nakreslená čára, a kde leží hranice čtvrtin?

**Výsledek:** **ano.** V prstencích 1, 2 a 3 je přes pás tah (asi 307°, 304°, 303° až 301°) a ty tři leží na jedné přímce, která nemíří do středu kola (míjí ho o 179 bodů skenu); ve čtvrtém prstenci tah není. Hranice čtvrtin 304,3°, 44,7°, 134,1°, 219,1°, šířky 100,4°, 89,4°, 85,0°, 85,1°; jen první leží v mezeře, ostatní procházejí slovem. Dřívější „není to jedna přímka“ opraveno.

**Meze:** konce tahů odečtené okem asi na půl stupně; přímka stojí na třech krátkých tazích.

**Soubory:** `scripts/figures/f57v_quarters.py`, `data/results/2026-10-08_f57v_quarters/f57v_quarters_run.txt`, `images/teorie/f57v_kolo_ctvrtiny.jpg`, FAKTA I62

### Co leží na jedné loukoti se znaky řady a kam míří nápisy středu?

**Výsledek:** Prstence proti sobě zarovnané nejsou: stejné místo řady nedá ve dvou čtvrtinách stejnou položku ani jednou. Přesně od středu je napsaný jen `aralarar`; osy ostatních míjejí střed o 23 až 45 bodů. Čtyři čáry vedené od znaku `d` (3. místo řady) skrz nápisy svých čtvrtin se sejdou na 1 až 2 body skenu (u ostatních míst řady 19 až 229). Je to konstrukce, která jde udělat, ne doklad, že ji písař udělal.
- **Kříž:** přímky protějšími nápisy svírají 89,8° a kříží se 30 bodů od středu.
- **Čtení RemoteFox, neměřené:** střed je přechodový graf mezi čtyřmi čtvrtinami ([stránka analýzy](remotefox_analyza_kola.md#prechodovy-graf-stredu)).

**Meze:** bez nuly a kontroly; shoda přesně na znak je náhoda asi jedna ku pěti (odhad).

**Soubory:** `scripts/figures/f57v_quarters.py`, `data/results/2026-10-08_f57v_quarters/f57v_quarters_run.txt`, `images/teorie/f57v_prechodovy_graf.svg`, FAKTA I63

### Jsou prstence 1 a 3 jeden text, který se čte od třetího?

**Výsledek:** Jeden text: **ano, slabě**, drží spoj (třetí končí `daro` `v`, první začíná `v` `sa`; první končí `saiin`, třetí začíná `daiin`). Pořadí „třetí, potom první“: **nerozhodnuto.** Důvod „nevešel se“: **ne**, třetí prstenec končí volnou mezerou.
- **Spoj:** konec 3. = začátek 1. při 22 z 1643 začátků (1,3 %); slova lišící se jedním písmenem na spoji 1 → 3 při 14 z 1643 (0,9 %); obojí naráz při jediném, skutečném (0,1 %; v rodině všech kombinací 0,18 %).
- **`v`** stojí u začátku ve všech třech prstencích s textem (naráz 0,06 %, ale s mezemi na pozorovaných hodnotách). Čtení RemoteFox, neměřené: `v` je značka skoku mezi prstenci.
- **Místo:** třetí prstenec končí mezerou 10,1° (jinde nejvíc 5,2°); stejnou mají prstence znaků, takže může jít o okraj u čáry. Písmo se ke konci rozšiřuje (první prstenec o 30 %, 0,4 % při novém rozdání slov).
- **Vedle sebe:** na jednom paprsku stojí jen `s y`; při pootočení to vyjde v 5 až 17 % poloh.

**Meze:** jeden list a jeden spoj; dvojic na spoji jsem si všimla před počítáním. Bez recenze.

**Soubory:** `scripts/archive/analysis/f57v_ring_order.py`, `data/results/2026-10-08_f57v_ring_order/f57v_ring_order_run.txt`, `images/teorie/f57v_kolo_prstence_1_3.jpg`, FAKTA I67

### Jdou sloupce listu f66r po některém prstenci kola?

**Výsledek:** nález to není, poctivě **nerozhodnuto.** Sloupec slov položený na čtvrtý prstenec proti směru hodin dá 8 slov z 15, která začínají nebo končí svou položkou (při přeházení v průměru 4,5; 0,03 %, po vynásobení 388 porovnáními 11,9 %). Kalibrace ale najde stejně vzácnou shodu na 4,3 % náhodných listů (2,5 až 7,3 %) a zasazená shoda osmi slov vypadá jako skutečný list. Dvě z osmi shod stojí na tom, že se týž tvar čte jednou `r`, jednou `s`; při jednotném čtení sedí 7 z 15 (0,28 % a 0,76 %), tedy běžně.
- **Přepočet 12. 10. 2026:** shoda stejná (8 z 15), vzácnost 0,0583 %, po násobení 22,6 %, náhodný list 6,3 %.
- **Slovo jako znak prstence, střed a znak ze sloupce** (`rary`, `salf`, `fary`): 4,04 %, vybráno po prohlédnutí.
- **Znaky vedle slov** proti kolu: 1. prstenec 0 společných, 3. prstenec 1, řada 3 (43,2 %). Sloupec znaků proti čtvrtému prstenci 8 z 34 (1,4 %).

![Slova sloupce f66r vyříznutá ze skenu vedle položek čtvrtého prstence kola, na které vycházejí](images/teorie/f66r_slova_proti_prstenci4.jpg)

**Meze:** jeden list, patnáct slov, 388 porovnání; nula mění jen pořadí slov.

**Soubory:** `scripts/archive/analysis/f66r_wheel_match.py`, `scripts/archive/analysis/f66r_match_calibration.py`, `data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt`, `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`, [kalibrace](docs/pozorovani/spojeni_kalibrace.md), FAKTA I70

### Co stojí ve sloupci znaků f66r a odkud z kola to je?

**Výsledek:** `169v` z řady jsou dva znaky (řada má 17 míst, 18 znaků). Sloupec 34 znaků má `sh` (na kole jen v prstencích 1 a 3) a 169 a 172, které stojí v řadě i ve třetím prstenci; odkud bere, nejde rozhodnout. Jako jednotlivý znak stojí v řadě 28 z 34, mezi značkami třetího prstence 27, ve čtvrtém 27, v prvním 23. Ve třetím prstenci na 173° až 179° nestojí `vo`, ale `v` a smyčka ze 169. Poloviny sloupce se s řadou neshodnou (46 % při přeházení).

![Znak 169 se svým v ve čtyřech čtvrtinách řady, dva drobné znaky třetího prstence, znak ze sloupce f66r a znak 170](images/teorie/f57v_f66r_znak_169.jpg)

**Meze:** tvary jsou čtené z výřezů, u 169 na listu jde o znaky velké pár bodů.

**Soubory:** `images/teorie/f57v_f66r_znak_169.jpg`, `data/f66r_sloupce.tsv`, FAKTA I71

### Liší se čtvrtiny kola, a jdou nápisy středu se čtvrtinami, které spojují?

**Výsledek:** **slabé.** Čtvrtiny se neliší víc, než unese sedm rysů (nejnižší p: koncovka slova 3,7 %, po násobení 26 %; vybočuje jen první čtvrtina, slova na `s`), a nápisy středu se slovům svých čtvrtin nepodobají víc než cizím (svým je podobnější 3 z 8).

**Meze:** 55 slov, 64 značek, osm nápisů; které čtvrtiny nápis spojuje, je čtení RemoteFox. Bez recenze.

**Soubory:** `scripts/archive/analysis/f57v_quarter_words.py`, `data/results/2026-10-08_f57v_quarter_words/f57v_quarter_words_run.txt`, FAKTA I73

## Pokusy o textu vedle značek

### Říká sloupec znaků na f49v něco o svých řádcích? (T5)

**Výsledek:** o obsahu řádku nic měřitelného; řada sama je pevná. Profil koncovek pod stejným znakem 0,537 proti 0,463 (p 0,07), jádra p 0,25, první slovo p 0,62. Řádky f49v začínají na `y`, `d`, `s` ve 12 % (medián stránek ruky 38 %). Se sloučením `f` = `p` a `@192;` = `r` je sloupec řada `p o r y e ɔ` třikrát přesně.

**Soubory:** `scripts/archive/analysis/column_f49v.py`, `data/results/2026-10-02_column_f49v/column_f49v_run.txt`, FAKTA E18

### Je f57v nákres kotouče, na kterém se proti značce čte slovo?

**Výsledek:** **neplatí** jako tabulka čtená po paprsku; obstojí jako výčet značek s textem. Jednotlivé znaky tvoří 32 % kusů v prvním prstenci, 35 % ve třetím, 79 % ve čtvrtém (jiné kruhy medián 3 %). Prstence zarovnané nejsou (stejně dobrých pootočení 43, 57 a 99 %); stejné slovo proti téže značce ve dvou čtvrtinách 0 ze 102 dvojic.

**Soubory:** `scripts/figures/ring_strips.py`, `scripts/f57v_drawing.py`, `docs/pozorovani/f57v_kotouc.md`, FAKTA I23, I24

### Je f66r slovník? (znak ↔ slovo)

**Výsledek:** **slabé.** Glosa k textu to není (0 z 15 slov v řádku vedle sebe) a „jeden znak = jedno slovo“ taky ne. Slovo končí znakem u sebe 4krát z 15 (při rozdání 1,66; 3,3 %), začíná jím 1krát; osm měr na patnácti slovech.

![Sloupec slov a sloupec znaků vlevo od textu f66r](images/cisla/f66r_sloupec.jpg)

**Soubory:** `scripts/archive/analysis/glossary_f66r.py`, `data/results/2026-10-02_glossary_f66r/glossary_f66r_run.txt`, FAKTA I25

### Co říkají položky „značky a slovo“ na f57v?

**Výsledek:** čtení „souřadnice v tabulce“ ani „klíč značka → hodnota“ položky nepodporují. Slovo za značkami ze značek složené není (2 z 20, jako kontrola); stejná značka na stejném místě nedá stejný okraj slova (0 z 18 dvojic). Značky stojí před dlouhými slovy (4,85 znaku proti 3,73, náhodou 0,10 %). Skupina značek končí stejným znakem jako slovo před ní: 3 ze 14, s f66r 7 z 29 (0,32 %). 75 % značek je z řady, z nich 83 % z prvních sedmi míst.

**Meze:** vyloučené jsou jen vztahy viditelné na znacích; recenze neproběhla.

**Soubory:** `scripts/archive/analysis/f57v_items.py`, `data/results/2026-10-05_f57v_items/f57v_items_run.txt`, FAKTA I31

### Jsou dvojice značek záměna, a jsou to znaky ze začátků slov?

**Výsledek:** nejsou to jen znaky ze začátků slov. Druhý znak dvojice je znak konce slova u pěti dvojic z osmi, první častěji znak začátku, ale ne vždy. Jako záměna jednoho znaku na okraji slova dvojice nevycházejí: nejvýš `l` → `o` na začátku (19. až 32. z 323 až 513) a `s` → `y` na konci (8. až 15. z 190 až 324), a to proto, že `o-` a `-y` jsou nejběžnější okraje. `ar` stojí v textu 331krát, `ol` 531krát.

**Meze:** nevidí pravidla měnící kus slova ani pravidla platná v jednom stavu; bez kontroly a recenze.

**Soubory:** `scripts/archive/analysis/f57v_mark_pairs.py`, `data/results/2026-10-06_f57v_mark_pairs/f57v_mark_pairs_run.txt`, FAKTA I37

### Poslední značka a první znak slova za ní k sobě patří

**Výsledek:** **platí,** ale: poslední značka skupiny a první znak slova za ní k sobě patří, ale nesou to čtyři položky ze třinácti (`k eeety`, `s aiin`, `f o rkedam`, `l o lkeeol`) a míra nerozliší, jestli je značka konec předchozího slova, nebo odtržený první znak téhož slova. Proti švu textu +0,49 až +0,87 bitu, přeházení pod 1 %; bez těch čtyř zbývá +0,18 až −0,12. Deset položek ze třinácti jde po směru švu (`f o rkedam` 4,6×, `s aiin` 5,0×). První značka dvojice roli nehraje (74 až 88 %); obyčejný šev bez značky vychází slaběji (2 až 12 %).

**Meze:** třináct položek na jedné stránce; prošlo osmou recenzí, která číslo potvrdila a výklad zúžila.

**Soubory:** `scripts/archive/analysis/f57v_marks_seam.py`, `data/results/2026-10-06_f57v_marks_seam/f57v_marks_seam_run.txt`, FAKTA I38

### Je skupina značek se slovem příklad pravidla švu, a jak se skupina čte?

**Výsledek:** **slabé** (pohled bez nuly, ale souhlasné). Poslední značka skupiny čtená jako konec předchozího slova dá slovu za skupinou nejčastější začátek po takovém konci u 12 skupin ze 14 (ruka 1: 11 ze 13); v prvním prstenci po značce 8 z 8, po slově 8 z 19. Čtení „první značka“ (4 z 9), „rám slova“ (1 z 12) a „výčet znaků, po kterých se nic nepřidává“ nesedí. Od textu ke kolu: ze 35 pravidel má na prstencích místo 14.

**Meze:** osmnáct skupin, bez nuly a kontroly; nejčastější začátek „nic“ sedí snadno.

**Soubory:** `scripts/archive/analysis/f57v_mark_readings.py`, `data/results/2026-10-10_f57v_mark_readings/f57v_mark_readings_run.txt`, `scripts/figures/seam_table_figure.py`, FAKTA I90

### Stojí osamělé znaky v běžném textu zvlášť jako značky na kole?

**Výsledek:** **zčásti** (po recenzi zúženo z „ne“). Dvě třetiny osamělých znaků visí na sousedním slově nejistou mezerou, na skenu úzkou jako uvnitř slova (0,11 až 0,13 rozteče řádku). Třetina má obě mezery jisté a stojí od sousedů 0,34 rozteče proti 0,11 uvnitř slova, o něco těsněji než obyčejné slovo (jistá mezera mezi slovy 0,41). Na f57v stojí značky proti slovům stejně (I60), odstup sám značku od krátkého slova neodliší.

**Meze:** rozdíl „zvlášť z obou stran“ (9 % proti 25 %) je hlavně značení přepisu, ne měření skenu.

**Soubory:** `scripts/archive/analysis/glyph_gaps.py`, `data/results/2026-10-07_glyph_gaps/glyph_gaps_run.txt`, FAKTA I45

### Stojí značky na kole f57v dál od sousedů než slova na kole?

**Výsledek:** **nestojí dál.** Značka na kole má od sousedního slova stejnou mezeru jako slovo od slova (prstenec 1: 2,07° proti 2,00°; prstenec 3: 3,37° proti 2,83°); dvě značky vedle sebe stojí těsněji (1,40° a 2,25°). Značka stojí jako krátké slovo: užší mezera 0,68 (21 značek), krátké slovo 0,70, dlouhé 0,95 v prstenci 1; v prstenci 3 rozdíl není. V běžném textu vychází osamělý znak 0,75 a slova 0,82 (I45).
**Meze:** značek je málo (21 a 11), úhly jsou z jednoho měření skenu a mezera v úhlech je na vnitřních prstencích kratší oblouk, takže se srovnává jen uvnitř prstence.
**Soubory:** `scripts/archive/analysis/f57v_mark_gaps.py`, `data/results/2026-10-07_f57v_mark_gaps/f57v_mark_gaps_run.txt`, FAKTA I60

### Vyhýbá se začátek řádku začátku řádku nad sebou, a která jeho část?

**Výsledek:** **platí.** Řádek nezačíná stejným znakem jako řádek nad ním, u všech tří rukou a silně: 230 stejných dvojic ze 3 150 (7,3 %) proti čekaným 434, tedy −11,4 odchylky; po rukou −8,2 / −6,8 / −4,5 (ruce 1 / 2 / 3). Vyhýbání patří prvnímu znaku řádku jako takovému, ne znaku navíc: ten sám se vyhýbá jen slabě (38 proti 50) a to, zda řádek znak navíc má, se pod sebou nestřídá (+0,2). O dva řádky níž se znak vrací častěji (393 proti 345, +3,1). Kontroly prošly (prosté rozdání +0,7, zasazené vyhýbání −23,0).
**Meze:** nula rozdává hodnoty uvnitř stránky, takže drží oblibu stránky, ne polohu v odstavci; bez prvních řádků odstavců vychází 215 z 2 495 proti čekaným 412, závěr drží.
**Soubory:** `scripts/archive/analysis/line_start_under.py`, `data/results/2026-10-07_line_start_under/line_start_under_run.txt`, FAKTA I46, E20

### Chybí začátek slova tam, kde by zdvojil znak před sebou?

**Výsledek:** **platí.** Platí pro `o` a `s` u všech rukou a ve všech podobách textu, pro `y` jen u ruky 1, pro `d` nestále; není to celé pravidlo švu, stejně silná vyhýbání jsou i tam, kde o zdvojení nejde. Poměr šancí po stejném znaku (ruce 2 a 3 / ruka 1): `o` po `-o` 0,10 / 0,09 (28 z 227 místo 117), `s` po `-s` 0,03 / 0,00, `y` po `-y` 0,70 / 0,27, `d` po `-d` 0,34 / 0,73. Mimo zdvojení: `d` po `-r` 0,07, `qo` po `-o` 0,13, `d` po `-y` přitahováno 11,7krát. Kontroly: bez pravidla 0,85 až 1,42, se zasazeným pravidlem 0,26 / 0,46 / 0,38.
**Meze:** `d` a `s` po `-d` a `-s` mají málo případů a široký rozptyl.
**Soubory:** `scripts/archive/analysis/doubled_start.py`, `data/results/2026-10-07_doubled_start/doubled_start_run.txt`, FAKTA I47

### Je začátek slova plně daný koncem předchozího slova a zbytkem slova?

**Výsledek:** **ne.** Začátek není plně daný: ruce 2 a 3 hádají začátek ze zbytku slova na 62,7 %, s koncem předchozího slova na 68,7 %, proti textu bez vazby 61,2 % (rukopis +7,5 bodu; zasazené plné pravidlo 94,0 %). Ruka 1: 68,5 → 68,8 % proti 67,3 % bez vazby, vazba slabší, ale je (+2 až +6 bodů podle podoby textu, I57). Víc o začátku říká zbytek slova sám.
**Meze:** hádá se nejčastější začátek, stav je jen poslední znak předchozího slova, první slova řádků se neměří.
**Soubory:** `scripts/archive/analysis/start_given_state.py`, `data/results/2026-10-07_start_given_state/start_given_state_run.txt`, FAKTA I55

### Je koncovka slova daná zbytkem slova a stavem?

**Výsledek:** Koncovku neurčuje ani zbytek slova, ani konec předchozího slova: ze slova bez koncovky jde uhodnout třetina (ruce 2 a 3 35,3 %, ruka 1 40,3 %; prosté hádání 14,4 a 18,4 %), s koncem předchozího slova 33,7 % proti 33,5 % u rozdaných znovu, tedy nic. Začátek jde ze zbytku uhodnout v 63 %, koncovka v 35 %.
**Meze:** stav daný místem v řádku, řádkem nebo stránkou test nevidí; závislost koncovky na místě v řádku je známá (D16).
**Soubory:** `scripts/archive/analysis/ending_given_state.py`, `data/results/2026-10-07_ending_given_state/ending_given_state_run.txt`, FAKTA I56

### Který stav říká něco o začátku a o koncovce slova?

**Výsledek:** O začátku slova říká něco předchozí slovo (ruce 2 a 3 +7,2 bodu, při držené stránce +5,3), o koncovce stránka (+3,9 až +4,5); u začátku dělá rozdíl mezi stránkami hlavně ruka a oddíl (ruka sama +2,2). První znak řádku (−0,5 až +0,6) a místo v řádku u rukou 2 a 3 neříkají nic; u ruky 1 má první znak řádku u začátků slabou stopu +0,5 až +1,1 i při držené stránce. Stav se slovem nenese dál než o jedno slovo (začátek předchozího slova +1). Zasazená kontrola: míra nevidí pravidlo v desetině slov, v polovině jasně (+9,1 / +18,7), „nic“ tedy znamená, že stav neřídí čtvrtinu slov a víc.
**Meze:** hádá se nejčastější tvar, stav měnící význam slova a ne tvar míra nevidí (I42, I50, I51); první slovo řádku se neměří.
**Soubory:** `scripts/archive/analysis/parts_given_states.py`, `data/results/2026-10-07_parts_given_states/parts_given_states_run.txt`, FAKTA I57, H17

### Sahá první znak řádku přes celý řádek, nebo jen k sousednímu slovu?

**Výsledek:** **otevřené.** U ruky 1 je stopa prvního znaku řádku přes všechna slova řádku mimo náhodu (+0,5 až +0,9 bodu, 2,4 až 3,2 odchylky, žádné ze čtyřiceti rozdání tak vysoko, ve všech pěti podobách) a šev ji vysvětlí jen zčásti (při drženém posledním znaku předchozího slova zbude +0,15 až +0,54, ve čtyřech podobách z pěti pořád mimo náhodu). Je velká asi jako zasazené pravidlo řádku ve čtvrtině slov (+0,27 a +0,89). Kde v řádku sedí, říct nejde (druhé slovo −0,4 až +0,3). U rukou 2 a 3 nic (−0,5 až +0,1). Dřívější závěr „sedí na druhém slově, je to řetěz přes první slovo“ je staženo.
**Meze:** rozdíly jsou zlomky bodu na čtyřiceti rozdáních; ruka 1 má 1 250 řádků, rozhodnout ji tímto měřením nejde.
**Soubory:** `scripts/archive/analysis/line_glyph_reach.py`, `data/results/2026-10-07_line_glyph_reach/line_glyph_reach_run.txt`, FAKTA I59, I42, I51

### Krátké řádky a zbytky popisků: dvě měření ke znaku na začátku

- **Znak navíc u krátkých řádků:** řádek o jednom slově ho má stejně často jako delší (10 z 29, 34 %; dva slova 27,1 %, tři 23,6 %, 4 až 6 slov 22,7 %, 7 a víc 24,1 %); opraveno, původní „1 z 29“ byla chyba měření. Že ho nemají popisky (I34), platí dál.
- **První znak popisku jako klíč ke zbytku:** neplatí. Zbytky popisků pod stejným prvním znakem jsou si podobnější (+0,077, +7,8 odchylky), ale obyčejná slova na místě popisků stejně (+0,088 až +0,136), jde o stavbu slov. Shoda posledních dvou znaků: rukopis +0,010 (0,1 odchylky), zasazené pravidlo +0,043 (6,0).

**Meze:** klíč, který mění celý zbytek slova k nepoznání, test nevidí; 966 popisků na 42 stránkách.
**Soubory:** `scripts/archive/analysis/label_first_glyph_key.py`, `data/results/2026-10-07_label_first_glyph_key/label_first_glyph_key_run.txt`, FAKTA I48

### Která slova kola stojí i jinde v knize, a kde stojí `dairal`?

**Výsledek:** Z 60 různých slov kola stojí 24 jen tady, 11 jinde nejvýš pětkrát a 25 je běžných. `dairal` odstavec ani stránku neotvírá; na začátku řádku je to nejspíš `airal` se znakem navíc. Vzácná slova kola se scházejí na stránkách s kruhy, ne tam, kde stojí `dairal`.
- **`dairal`:** čtyři výskyty jinde (f66r.68, f67v1.27, f86v6.36, f115v.39), v běžném textu 3, z toho 2 jako první v řádku (67 %); `air` první v řádku 0 z 64, `dair` 26 z 93 (28 %).

**Meze:** bez zasazené kontroly; shluk může říkat jen „kruhové texty sdílejí slovník“, správná nula (jiný kruhový text knihy na místě kola) není změřena; pravděpodobnosti jsou z Poissonova počtu.
**Soubory:** `scripts/archive/analysis/f57v_words.py`, `data/results/2026-10-08_f57v_words/f57v_words_run.txt`, `scripts/figures/theory_page_figures.py`, `data/results/2026-10-07_theory_page_figures/theory_page_figures_run.txt`, `scripts/figures/f57v_contained_words.py`, `data/results/2026-10-08_f57v_contained_words/f57v_contained_words_run.txt`, `images/teorie/f57v_kolo_stejna_slova.jpg`, `images/teorie/f57v_kolo_slova_v_slovech.jpg`, FAKTA I64, I65, I66

### Je první čtvrtina třetího prstence zápis přepisovacího pravidla se dvěma příklady?

**Výsledek:** **slabé.** Dva příklady (`o d` `okeeod`, `l o` `lkeeol`) jsou na kole jediné; pravidlo „značky oblékají slovo za sebou“ neplatí u žádné jiné skupiny a v textu knihy vidět není. Čtení jako zápis pravidla se tím nevyvrací ani nepotvrzuje.
- **Na kole:** celý rám (slovo začíná první značkou a končí oběma) sedí u 2 skupin z 15, rozdání dá 0,14 (0,51 %); „nejsou náhoda“ platí jen s rámem, který bere obě pořadí značek a byl ušitý na oba příklady, s jedním pořadím jsou to 25,17 % a 9,29 %. Slovo začíná první značkou jen v 2 z 22 skupin (rozdání 1,64).
- **V knize:** slov, která začínají glyfem ze svého konce, je o něco míň ve všech šesti podobách (2090 proti 2204, −4,1 odchylky v textu, jak je psán); `o…od` 21 proti 28,8, `l…ol` 37 proti 80,1.

**Meze:** jeden list a dva příklady; sloučení `k`/`t` bylo přidáno až po prvním běhu, 2 % je podíl mezi dvojicemi rámů, ne zkouška s nulou; pravidlo měnící slovo k nepoznání počty nevidí.
**Soubory:** `scripts/archive/analysis/f57v_rewrite_rule.py`, `data/results/2026-10-08_f57v_rewrite_rule/f57v_rewrite_rule_run.txt`, `images/znacky/f57v_dvojice_tvary.jpg`, FAKTA I68, I31, I37, I38, I45

### Čtou se prstence 1 a 3 zprava doleva?

- **Písmena ve slovech pozpátku:** neplatí. Z 48 slov obou prstenců stojí v textu odstavců popředu 35 a pozpátku 4, platný tvar 31 a 1; model glyfů dává přednost čtení popředu u 43 slov z 48 (+18,36 bitu na slovo).
- **Pořadí položek proti směru hodinových ručiček:** slabé. Šev po směru kolem nuly (−0,07 až +0,06), proti směru −0,55 až −0,34, rozdíl +0,37 až +0,48 (45 až 46 švů; při novém rozdání v 1,4 až 3,5 %), dělají ho dvojice přes skupinu značek. Text čtený pozpátku dá rozdíl jako kolo nejvýš v 1,6 % vzorků, prstence tedy nejsou text psaný proti směru.

**Výsledek:** **ne.** Písmena ve slovech pozpátku nejdou (platí); pořadí položek proti směru hodinových ručiček šev textu nemá; že prstence nejsou text čtený pozpátku, platí, že mají pořadí po směru, je slabé.
**Meze:** jeden list, 48 slov, 26 a 20 švů; obrácení je po glyfech; šev po směru je v absolutní hodnotě pod mediánem kontroly; bez nezávislé recenze.
**Soubory:** `scripts/archive/analysis/f57v_reading_direction.py`, `data/results/2026-10-08_f57v_reading_direction/f57v_reading_direction_run.txt`, FAKTA I69, I67

### Co dělá znak před řádkem s textem řádku na f66r a f49v?

**Výsledek:** **slabé.** Tabulka „znak → co se stane“ z listů f66r (32 řádků) a f49v (26 řádků) nevychází: ze 147 měr vyšlo pod 5 % dvanáct (náhodou asi 7,4), pod 1 % jedna (náhodou asi 1,5) a nejvzácnější (0,96 %) po vynásobení počtem měr nezbyde.
- **Položka čtvrtého prstence:** slov končících položkou svého bloku je 16 proti 27,7 po rozdání (3,7 %, oboustranně 7,4 %); zčásti stojí na `y` u bloku `saly`, a celé na zarovnání z I70, které neobstálo (I79).
- **Řádky téhož znaku na f66r:** méně podobné než náhodné, 50 dvojic slov se stejným jádrem proti 79,4 (1,3 %); na f49v obráceně (70 proti 42,8).

**Meze:** 32 a 26 řádků, jen sedm znaků na listu má aspoň dva řádky; na f49v je sloupec pevná řada, takže rozdání znaků tam není úplně fér nula; bez nezávislé recenze.
**Soubory:** `scripts/archive/analysis/f66r_line_parts.py`, `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt`, FAKTA I72, I70, I79

### Jdou přechody v textu téhož písaře najít na kole?

**Výsledek:** Podklad (začátky, jádra a koncovky s počty a teplotní mapy přechodů pro ruce 1, 2, 3 a 5, 86 obrázků v `images/spojeni/`) je hotový; úhlopříčka v pořadí řady v přechodech není. U čtvrtého prstence test zasazené pravidlo nevidí ani v polovině dvojic (14,3 %), takže tam je to otevřené.

![Ruka 1, šev a koncovka proti začátku dalšího slova](images/spojeni/mezi_r1_psan.png)

- **Šev na úhlopříčce:** u švu ruky 1 v pořadí řady leží na nejlepší úhlopříčce 20,5 % přebytku, náhodné pořadí dá 21,7 %; čtvrtý prstenec 7,7 % proti 8,6 %. Ze 64 kombinací není žádná vzácnější než 11,8 %.

**Meze:** ruka 5 má jen 476 slov; zasazené pravidlo „o čtyři místa dál“ odliší číslo u řady od náhodného pořadí až od pětiny dvojic (4,4 %); bez nezávislé recenze.
**Soubory:** `scripts/figures/scribe_transitions.py`, `data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt`, `docs/pozorovani/spojeni_prechody.md`, `images/spojeni/`, FAKTA I74

### Jsou slova kola psaná jako odstavce, jako popisky, nebo jako texty stránek s kruhy?

**Výsledek:** **platí s výhradou.** Slova kola jsou stavěná jako slova knihy a nejsou psaná jako odstavce rukou 1, 2, 3 a 5; od textů ruky 4, tedy od toho, čím se v knize píše na stránky s kruhy, je odlišit nejde, a tři prstence se čtou nejčastěji jako její odstavce. „Jako popisky“ platí jen pro devět nápisů středu. Výhrada: test vidí tvar slova, ne jeho úlohu.
- **Odstavce rukou 1, 2, 3, 5:** kolo leží od odstavců 1,06 až 1,72 bitu na slovo a tak daleko neleží žádný z 300 kusů; i při stejně vzácných slovech 0,0 % ve všech pěti podobách.
- **Odstavce ruky 4:** všech 11 prostých podílů prstenců leží v jejich rozsahu, popisků ruky 4 jen 8 až 9; celé kolo od nich odlišit nejde (22,3 / 12,0 / 0,0 / 20,0 / 21,3 %).

**Meze:** čtyři čtenáři a pět podob čtou tatáž slova, nejsou to nezávislá potvrzení; kruhy, paprsky i popisky psala skoro jen ruka 4, takže se čte hlavně ruka a písař se od oddílu nerozliší; že kolo psala ruka 1, je z hlavičky přepisu a ověřené to není.
**Soubory:** `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/druh/` (`wheel_kind.py`, `b_not_words.py`, `c_kind.py`, `d_contrasts.py`, `e_rates.py`, `f_position.py`, `h_check.py`, `i_transliteration.py`, `j_rings.py` s výpisy, `poznamky.txt`), `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/druh/oponent/`, `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/vysledek.json`, FAKTA I88

### Z čeho jsou slova, která stojí jen na kole, a kde na kole stojí?

**Výsledek:** **platí.** Slova, která jsou jen na kole (24 z 60 různých), se pořadím glyfů neliší od slov, která kniha píše jednou, a otevřený text psaný znak za znak to není. Slabé: tato slova stojí na prstencích 1 a 3 u skupin značek, a stojí to na čtení `vs`, `yf` a `vo` jako značek. Dvojice „otevřený tvar a zašifrovaný tvar“ nevyšla: sousední slova nemají žádný ze tří zkoušených stálých vztahů.
- **Stavba:** do vzorce slova sedí 6 z 24 (0,250, medián odstavců 0,250); model sousedních glyfů 3,390 bitu na krok, stejně nebo výš leží 11,9 % losů odstavců, 66,9 % popisků, 32,2 % kruhů. Latina psaná znak za znak má 7,26 bitu na krok.
- **U skupin značek:** slovo, které kniha nemá, stojí před skupinou 12krát z 21 (rozdání 7,35; 0,5 %), za ní 9krát z 21 (24,6 %); tah ke značkám s poměrem šancí 6 by test viděl v 94,2 %.

**Meze:** 24 slov na jednom listu; čtení kola vstupuje do měr samo (`vs`, `yf`, `vo` jako značky); dvojici `okeeod` a `lkeeol` a převod měnící délku test nevidí.
**Soubory:** `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/stavba/` (`structure.py`, `places.py`, `pairs.py`, `line_edges.py`, `endings_at_edges.py`, `material.py`, `figure.py` s výpisy, `poznamky.txt`), `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/stavba/oponent/`, `images/teorie/f57v_vlastni_slova_u_znacek.jpg`, FAKTA I89

### Je sloupec slov na f66r latina přepsaná znak za písmeno?

**Výsledek:** **ne.** V sedmnácti jazycích nedá žádná záměna 13 a víc slov z 15; v kastilštině a aragonštině (největší slovníky, 51 a 33 tisíc slov) sloupec 13 z 15 dá (`dado tant ved fado orien tano gado vesito feno talc veran venta dadan`), dvěma záměnami, které se neshodují skoro v ničem. Nula: 0 z 19 ve všech jazycích, u kastilštiny 1 ze 150 a u aragonštiny 0 ze 150. Kontrola: 15 z 15.
**Meze:** jen záměna jedna ku jedné, stará francouzština v korpusu není, čtení sloupce podle přepisu ZL; první běh měl chybný řešič, čísla jsou z opraveného běhu.
**Soubory:** `scripts/archive/f66r_column_latin.py`, `data/results/2026-10-12_f66r_column_latin/f66r_column_latin_run.txt`, `scripts/archive/f66r_column_languages.py`, `data/results/2026-10-12_f66r_column_languages/f66r_column_languages_run.txt`, `data/results/2026-10-12_f66r_column_languages_ofr/f66r_column_languages_ofr_run.txt`, `data/results/2026-10-12_f66r_column_bignull_castilian/f66r_column_bignull_castilian_run.txt`, `data/results/2026-10-12_f66r_column_bignull_aragonese/f66r_column_bignull_aragonese_run.txt`, FAKTA I92

### Je řada abeceda po pořádku a zobáček prstence 4 nastavení?

**Výsledek:** **ne, ve všech třech.**
- **Řada jako abeceda po pořádku:** sloupec nejvýš 5 až 6 z 15, kusy kola 2 až 8 (nula 1 až 6, kontrola 11 až 15); 9 slov sloupce z 15 se přes prstenec 4 přečíst nedá.
- **Zobáček `v` jako nastavení po slově:** index koincidence rukopisu je na nule (f66r 0,090 až 0,124 proti 0,086 až 0,135; ruka 1 0,079 až 0,114 proti 0,078 až 0,121), kontrola 0,15 až 0,24.
- **`v` a `vo` ukazují na prstenec 1:** celá položka pokryje 3,4 % slov listu, kraje 37 %, jiné kruhy knihy dají medián 5,4 % a 41 %.

**Meze:** nastavovalo se jen `v` prstence 4; prohození `v` a `vo` je bez otevřeného textu nerozlišitelné.
**Soubory:** `scripts/archive/f66r_wheel_alphabet.py`, `data/results/2026-10-12_f66r_wheel_alphabet/f66r_wheel_alphabet_run.txt`, `scripts/archive/analysis/f57v_index_setting.py`, `data/results/2026-10-12_f57v_index_setting/f57v_index_setting_run.txt`, `data/results/2026-10-12_f57v_index_setting_34/f57v_index_setting_34_run.txt`, FAKTA I93

### Jsou páry značek záměna, kterou je vidět ve slovníku?

**Výsledek:** Páry z kola jsou dvojího druhu a nejsilnější komplementární dvojice z kola nejsou. Vpředu se `o d` (3. ze 153, z −7,0) a `o k` (8., −4,8) na zbytcích nepotkávají, `l o` (+5,5) a `y f` (+5,8) se střídají; vzadu se `l m` (+15,9) a `o d` (+15,0) střídají nejsilněji (`dal`/`dam` 84×). Nejkomplementárnější v knize: `o`/`q` vpředu (−17,7) a `y` proti `n`, `r`, `l`, `m` vzadu (−32 až −15).
**Meze:** míra nerozliší náhradu od stavby slova.
**Soubory:** `scripts/archive/analysis/mark_pairs_inverse.py`, `data/results/2026-10-12_mark_pairs_inverse/mark_pairs_inverse_run.txt`, FAKTA I94

### Jde čtvrtina kola po řádku dopředu?

**Výsledek:** **slabě ano,** ale je to místo v řádku, ne stav: z kroků, kde se třída mění, jde dopředu 53,4 % (nula 50,0 ± 0,3 %, z +11; ruka 1 56 %, ruka 2 52,5 %, ruka 3 53 %), proti nule držící šev z +13,5, kontrola 92 %. S nulou držící místo v řádku náklon zmizí (z −2,0 až +0,9), třída slova závisí na jeho místě v řádku, ne na slovech před ním.
**Meze:** třídy jsou hrubé; od zvyku ruky při plnění řádku to míra nerozliší.
**Soubory:** `scripts/archive/analysis/quarter_walk.py`, `data/results/2026-10-12_quarter_walk/quarter_walk_run.txt`, `scripts/archive/analysis/quarter_walk_position.py`, `data/results/2026-10-12_quarter_walk_position/quarter_walk_position_run.txt`, FAKTA I95

### Jde s místem v řádku i počet `e` a smyčka vysokého znaku?

**Výsledek:** **počet `e` ne, smyčka ano.** Počet `e` po řádku skoro neklesá (1,42 → 1,37, z +2,2). Podíl dvou smyček roste od 30 % na druhém slově k 44 až 45 % u konce (z −9,9), u všech rukou; kontrola jen `k` proti `t` drží (`t` 27 % → 38 %, z −8,9). Volba `k`/`t` tedy jde s místem slova v řádku, nezávisle na třídě slova.
**Meze:** míra je spád po místech, ne tvar řady; kolo cvakané po slovech neodliší od zvyku ruky.
**Soubory:** `scripts/archive/analysis/line_position_profile.py`, `data/results/2026-10-12_line_position_profile/line_position_profile_run.txt`, FAKTA I96

### Jsou slova na prstencích kola jazyk přepsaný znak za písmeno?

**Výsledek:** **ne.** Prstenec 3 a prstenec 4 se středem nedají 14 ze 17 v žádném jazyce a čtení (80 kombinací). Prstenec 1, druhá půlka, 14 krátkých slov: 11 až 13 ze 14 v několika jazycích, ale nula to dá ve 2 až 8 sadách z 10.
**Soubory:** `scripts/archive/f66r_wheel_languages.py`, `data/results/2026-10-12_f66r_wheel_languages/f66r_wheel_languages_run.txt`, `data/results/2026-10-12_f66r_wheel_languages_ofr/f66r_wheel_languages_ofr_run.txt`, FAKTA I98

### Je osm nápisů ve středu kola jazyk přepsaný znak za písmeno?

**Výsledek:** **ne.** V žádné z 60 kombinací jazyk × čtení nedá záměna 6 z 8; nula 0 ze 100 ve 49 kombinacích, nejvýš 15 ze 100; kontrola 10 z 10 všude. Sloupec f66r pod čtením „rodina `a` jeden znak“ dá 12 z 15 ve všech jazycích, ale sedí jen krátká slova z krajů, ne slova s `k`, `t`, `e`: není to jazyk, je to délka slov po tom čtení.
**Soubory:** `scripts/archive/analysis/f57v_centre_languages.py`, `data/results/2026-10-12_f57v_centre_languages/f57v_centre_languages_run.txt`, `data/results/2026-10-12_f66r_wheel_languages_ofr/f66r_wheel_languages_ofr_run.txt`, FAKTA I97

### Je písmeno navíc na začátku řádku totéž co poslední znak slova před?

**Výsledek:** **zčásti.** Šev na dvojicích navíc ušetří 0,24 bitu (A) a 0,36 (B), nula −0,11 a −0,09, strop 0,51 a 0,62. Po písmenu navíc nikdy nestojí `q` (po `-y` uvnitř řádku v 33 %). Na f49v znak před řádkem první znak nepředpovídá (−0,13, nula −0,12), na f76r slabě (0,08, nula −0,6).
**Soubory:** `scripts/archive/analysis/line_start_seam.py`, `data/results/2026-10-12_line_start_seam/line_start_seam_run.txt`, FAKTA I99

### Vyrábí některé nastavení kola podle znaku slovo vedle něj?

**Výsledek:** **ne.** Z 825 konzistentních teorií má nejlepší na listech a kole z +3,2 až +3,8 (trefy 3 z 19, 1 z 5, 4 z 25, 4 z 15), tedy náhoda. Kniha dává až z +12, ale proti kolu s přeházenými položkami jen +1,3 až +3,0: trefy dělá tabulka písmene navíc (E14).
**Meze:** prostor teorií je zdegenerovaný, 76 teorií má na kontrole z ≥ 3.
**Soubory:** `scripts/archive/wheel_pair_solver.py`, `data/results/2026-10-12_wheel_pair_solver/wheel_pair_solver_run.txt`, `scripts/archive/wheel_pair_solver_null.py`, `data/results/2026-10-12_wheel_pair_solver_null/wheel_pair_solver_null_run.txt`, FAKTA I100

### Je přechodový graf středu krokem stroje, a je slovo výstup přechodu, nebo stavu?

**Výsledek:** **ne.** Druhy kroků se od nuly liší o 1 až 2 body. Třída 0,19 až 0,24 bitu, šev 0,11 až 0,23, třída + šev 0,28 až 0,46; třída slova před nepřidá nic nad šev. Slovo je výstup stavu a posledního znaku slova před, ne přechodu. `t` roste s místem v řádku (0,29 → 0,39), s místem v běhu třídy ne.
**Soubory:** `scripts/archive/analysis/quarter_graph_walk.py`, `data/results/2026-10-12_quarter_graph_walk/quarter_graph_walk_run.txt`, FAKTA I101

### Je některý text stranou jen jazyk přepsaný znak za písmeno, bez šifry?

**Výsledek:** **ne.** Ze 126 jednotek s 60 a více glyfy má rozdíl podílu proti přeházené jednotce medián 0,20 (kontrola s jazykem pod klíčem 0,42); 5 jednotek má 0,35 a víc, všechny do 181 glyfů, všech 22 nad 300 glyfů do 0,29. Vítězný jazyk je největší slovník, ne jazyk.
**Meze:** na kusech pod 120 glyfů test nerozliší jazyk od šumu ani u kontroly.
**Soubory:** `scripts/archive/substitution_climb.py`, `data/results/2026-10-12_substitution_climb/substitution_climb_run.txt`, `scripts/language_model.py`, FAKTA I102

### Drží se opakovaná slova stavu, a které rysy slova jsou klíč a které obsah?

**Výsledek:** Opakovaná slova se stavu drží skoro jen švem: celý stav 0,193 proti nule 0,172 (z +11,6), jen konec slova před 0,464 proti 0,420 (z +16,4), jen čtvrtina 0,385 proti 0,371. Klíč je začátek a vysoký znak (první glyf 0,194 bitu se koncem slova před), obsah spíš konec; nejméně vázané jsou poslední glyf (0,009), počet `e` (0,006) a koncovka (0,023).
**Soubory:** `scripts/archive/analysis/state_key_content.py`, `data/results/2026-10-12_state_key_content/state_key_content_run.txt`, `data/results/2026-10-12_state_key_content_normalized/state_key_content_normalized_run.txt`, FAKTA I103

### Říká znak před řádkem na f49v, f76r a f66r něco o celém řádku?

**Výsledek:** **ne.** f49v (20 řádků): podíl slov s `e` p 0,014, koncovky p 0,028, ostatní nic; f76r a f66r nic. Dvě hodnoty pod 0,05 z dvanácti testů jsou náhoda.
**Soubory:** `scripts/archive/analysis/leaf_sign_line.py`, `data/results/2026-10-12_leaf_sign_line/leaf_sign_line_run.txt`, FAKTA I104

### Chová se některý glyf jako mezera?

**Výsledek:** **předpověď nevyšla.** Předpověď, že mezera přeruší paměť nejvíc, nevyšla. Přes mezeru si glyf za ní drží 5,8 % své entropie, přes `a` 2,2 %, `sh` 3,4 %, `t` 3,7 %, `k` 4,3 %, `p` 5,4 %, `ch` 5,6 %; `o`, `d`, `y`, `s`, `e` paměť nesou (10 až 37 %).
**Meze:** míra nerozliší skrytou hranici od stavby slova.
**Soubory:** `scripts/archive/analysis/hidden_space.py`, `data/results/2026-10-12_hidden_space/hidden_space_run.txt`, `data/results/2026-10-12_hidden_space_normalized/hidden_space_normalized_run.txt`, FAKTA I105

### Je vysoký znak v lavici `e` + vysoký znak + `e`?

**Výsledek:** **sedí se složeninou.** Místo v řádku: E vpředu 0,459 (z −12,6), G vzadu 0,532 (z +13,2), B mezi 0,489 (z −1,9). B stejně daleko od E jako od G (0,22 a 0,22). Vysoký v lavici driftuje jako holý (0,42 → 0,53 proti 0,30 → 0,42). Tři čtvrtiny výskytů mají v knize dvojče s holým vysokým (`chckhy` ↔ `chky`).
**Meze:** psaní skoro nedává `e` před vysoký znak, `eke` takhle ověřit nejde.
**Soubory:** `scripts/archive/analysis/bench_gallows_as_e.py`, `data/results/2026-10-12_bench_gallows_as_e/bench_gallows_as_e_run.txt`, FAKTA I106

### Jsou lavice `ch` a `sh` běhy `e`?

**Výsledek:** `ch` → `ee` dvojče u 253 typů z 2412, `ch` → `e` 394; `sh` → `ee` 156 z 3934, `sh` → `eye` 0 z 1072. Místo v řádku E 0,489, C 0,506, S 0,431 (z −9,0). `ch` se chová jako `ee` nebo `e`; `sh` jako `ee` nebo `e` s něčím navíc, co táhne slovo k začátku řádku; co je v lavici `sh` vepsané, z textu nejde určit.
**Soubory:** `scripts/archive/analysis/benches_as_e.py`, `data/results/2026-10-12_benches_as_e/benches_as_e_run.txt`, FAKTA I107

### Nese nevázaná část slova jazyk, jedno písmeno na slovo?

**Výsledek:** **ne.** Ve všech 16 proudech jsou bity po nejlepší záměně rovné přeházenému proudu (rozdíl do 0,05; ruka 1 poslední glyf 3,30 proti 3,29), slovníkový podíl 2 až 8 bodů nad přeházeným. Skupiny podle prvního znaku (30 proudů): nejvýš o 0,08; jediný velký rozdíl (0,58 proti 0,10, řádky na `q`) je artefakt římských číslic ve slovníku `frm`.
**Soubory:** `scripts/archive/content_stream_climb.py`, `data/results/2026-10-12_content_stream_climb/content_stream_climb_run.txt`, `data/results/2026-10-12_content_stream_climb/2026-10-12_content_stream_climb_skupiny/content_stream_climb_skupiny_run.txt`, FAKTA I108

### Čte řada jako abeceda po pořádku s některým otáčením list f66r?

**Výsledek:** **ne.** Ze 7040 hypotéz je na f66r nejlepší 3,80 bitu (+6,4 sd nad mediánem pole 5,41), „staticky, jen koncovka, italská abeceda od 18 pozpátku“; všech 15 nejlepších je statických a z koncovek, žádné otáčení. Ruka 1 3,76 bitu. Jazyk by měl 3,0 až 3,3 bitu; je to přejmenování koncovek `y`/`dy`.
**Soubory:** `scripts/archive/wheel_brute.py`, `data/results/2026-10-12_wheel_brute/wheel_brute_run.txt`, `data/results/2026-10-12_wheel_brute_ruka1/wheel_brute_ruka1_run.txt`, FAKTA I109

### Má obsah slov v pořadí po řádku stavbu, bez jazyka?

**Výsledek:** **ano, malá a robustní.** Nad nulou držící šev i místo, vzdálenost 1, ruky 1/2/3: smyčky × počet `e` 0,042/0,038/0,050 bitu (z +12/+10/+17), koncovka 0,029/0,051/0,038, jádro 0,030/0,047/0,046. Vazba plocho do čtyř slov v ruce 1, dvě slova a pak nic v rukách 2 a 3.
**Meze:** nula pro všechny ruce dohromady míchá ruky, proto platí čísla po rukách; barva řádku z této nuly se v I112 ukázala jako barva stránky.
**Soubory:** `scripts/archive/analysis/content_sequence_mi.py`, `data/results/2026-10-12_content_sequence_mi/content_sequence_mi_run.txt`, `scripts/archive/analysis/content_distance_profile.py`, `data/results/2026-10-12_content_distance_profile/content_distance_profile_run.txt`, FAKTA I110

### Je holé `c` přepisu `e`?

**Výsledek:** **`c` není `e` na místě `e`, je to načatá lavice.** Holé `c`: 110 výskytů, 48 % na začátku slova, 64 % těsně před `t` (37 %) nebo `k` (27 %). Nejblíž je profil `cth` (0,32), `e` je daleko (0,65, vzorek `e` od `e` 0,07 ± 0,02, z +39). Je to první tah lavice bez druhého tahu.
**Soubory:** `scripts/archive/analysis/bare_c_as_e.py`, `data/results/2026-10-12_bare_c_as_e/bare_c_as_e_run.txt`, FAKTA I111

### Odkud se bere barva řádku: z řádku, nebo ze stránky?

**Výsledek:** **barva je stránky.** Stránka R² 0,22 / 0,26 / 0,27 (smyčky / `e` / A) proti nule 0,06; odstavec 0,23 / 0,27 / 0,28. Řádek nad ním koreluje r +0,25 / +0,30 / +0,30, po odečtení průměru stránky zbyde r +0,04 / +0,05 (z +2). Nastavení se mění po stránkách, ne po řádcích.
**Soubory:** `scripts/archive/analysis/line_colour_sources.py`, `data/results/2026-10-12_line_colour_sources/line_colour_sources_run.txt`, FAKTA I112

## Pokusy se stroji a koly

Pomůcky postavené podle f57v a sloupců a to, co napíšou.

### Jsou háčky čtvrtého prstence, které přepis čte r a s, jeden tvar?

**Výsledek:** **jeden tvar; čtení `r`/`s` arch nerozhodl.** Čtyři čtenáři naslepo na archu 24 znaků se shodli na všech 24: všech šest háčků čtvrtého prstence (i tři čtené `s`: 24°, 137°, 282°) má ocásek; `r` se známým čtením 9 z 10 ocásek, `s` 7 z 8 miska. Pro I70 stačí jeden tvar: při jednotném čtení sedí 7 slov z 15, čtené jako `r` v 0,28 % přeházení, jako `s` v 0,76 %.
**Meze:** čtenáři jsou běhy jednoho modelu a rys jim zadala autorka; miska může být způsob napojení, samostatně stojící miska je jedna.

![Arch, který čtenáři dostali: 24 znaků kola v náhodném pořadí](images/teorie/f57v_hacky_naslepo.jpg)

**Soubory:** `scripts/archive/analysis/f57v_hook_shapes.py`, `data/f57v_hook_shapes_raters.tsv`, `data/results/2026-10-08_f57v_hook_shapes/f57v_hook_shapes_run.txt`, FAKTA I79

### Jsou řádky f66r varianty jedné věty a proč mají stejný počet slov?

**Výsledek:** **slabé.** Slova na stejném místě dvou řádků jsou si podobnější než v přeházených řádcích o 0,2 až 1,2 % (opatrný řez 11,0 %), ale f66r je v tom mezi stránkami 27. až 70. z 90. Rozptyl počtu slov v 27 plných řádcích je 0,73 až 1,00 toho, co dá nové naplnění (tolik nebo míň v 16,5 až 55,7 %): stejný počet slov dává šířka řádku. Řádky u téhož slova sloupce nejsou podobnější než u různých slov (rozdíl −0,052 až +0,011).
**Soubory:** `scripts/archive/analysis/f66r_lines_alike.py`, `data/results/2026-10-08_f66r_lines_alike/f66r_lines_alike_run.txt`, FAKTA I78

### Co říkají sloupce f66r o sobě navzájem, bez řádků textu?

**Výsledek:** **slabé.** Znaky nejsou varianty slova a sloupec není běžící text; tři stopy:
- **Varianty (14):** tvary, které jsou slovo knihy, 19 (rozdání 17,1; 31,9 %); nic.
- **Běžící text (15):** šev mezi slovy pod sebou −2,27 (přeházený −1,02; 71,8 %); nic.
- **Počet znaků (16):** všech sedm slov se šablonou (souhláska, `a`/`o`, `r`/`l`, souhláska) má právě dva znaky; dva znaky má 9 slov z 15, při rozdání 0,56 %.
- **Znaky jako glyfy slova (17):** poslední glyf slova je mezi jeho znaky u 5 z 15 (rozdání 2,5; 5,2 %), všech pět má šablonu (0,4 %); čtyři z pěti jsou I25, nové je `saly`.
- **Slova z kola (18):** tři slova z 15 (`saiin`, `saly`, `dary`) psaná položkami kola, čekáno 0,68 (1,76 %).
**Meze:** patnáct slov a 34 znaků; šablona i „poslední glyf mezi znaky“ vybrané po prohlédnutí.
**Soubory:** `scripts/archive/analysis/f66r_column_alone.py`, `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt`, FAKTA I77

### Děje se s dvojicemi značek z kola něco v textu téhož písaře?

**Výsledek:** **slabé.** Text nedělá s dvojicemi z kola nic, co by nedělal s jinými dvojicemi podobných znaků, až na to, že oba znaky stojí ve slovech vedle sebe (`ol`, `ok`, `od`, `ar`): hladina 0,74 až 0,79 u ruky 1 (p 0,004 až 0,036), 0,74 až 0,77 u ruky 2, celý text 0,68 až 0,76. Psané pořadí se od obráceného neliší (p 0,17 až 0,85); rozdíl ruky 1 proti rukám 2 a 3 test nerozliší.
**Meze:** záměnu a oblékání kontrola u kola v realistické síle neviděla; měřitelných dvojic je deset.
**Soubory:** `scripts/archive/analysis/mark_pairs_in_text.py`, `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt`, `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run_first.txt`, `docs/pozorovani/spojeni_dvojice.md`, FAKTA I76

### Říká krok po čtvrtém prstenci šev ruky 1, a stojí to na tom, jak se prstenec čte?

**Výsledek:** **slabá stopa.** Stopa stojí na jediném slově prstence: `teodar` stojí dvě místa za `y`. Když slovo prstence dává svůj první glyf, zamíchané prstence dopadnou stejně nebo líp v 0,75 % (háčky jako v přepisu) a 2,25 % (jako `r`); bez toho pravidla 15,30 a 22,45 %. Ruce 2 a 3: 15,7 až 63,0 %.
**Meze:** je to jedno políčko rodiny I75, kolo je jedno; kontrola vidí krok od 4,2 % švů, ruka 1 má 4,0 %.
**Soubory:** `scripts/archive/analysis/wheel_ring4_step.py`, `data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run.txt`, `data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run_first.txt`, FAKTA I81

### Je šev řada a čtvrtý prstenec pootočené proti sobě?

**Výsledek:** Z 90 políček jsou pod 5 % dvě (náhodou 4,5), nejmenší 3,0 %; ruka 1 nevyčnívá v žádné části. Stálé pootočení test vidí od 10 až 20 % slov, krok po slově od 10 %, stav z prvního znaku řádku od 5 %. Pod desetinou slov zůstává otevřené.
**Soubory:** `scripts/archive/analysis/wheel_two_rings.py`, `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt`, `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt`, `scripts/archive/analysis/wheel_two_rings_hooks.py`, `data/results/2026-10-08_wheel_two_rings_hooks/wheel_two_rings_hooks_run.txt`, `docs/pozorovani/spojeni_dva_prstence.md`, FAKTA I80

### Je šev pootočení prstenců skutečného kola?

**Výsledek:** Šev na skutečném kole nevychází líp než na kole s rozdanými znaky: vzácných políček 61 z 1 050, zamíchaná kola průměrně 51,4. Jediná stopa u ruky 1: čtvrtý prstenec ob jedno místo, 908 zásahů proti 582,8 čekaným na 7 396 švech (zamíchaná kola 1,7 až 2,4 %), ale stojí na pravidle „slovo prstence dává první glyf“ (z jednotlivých znaků 17,7 až 35,7 %).
**Meze:** stopy vybrané po prohlédnutí; test dva prstence proti sobě vidí až od 37 % slov (zúžen v I80); kolo je jedno.
**Soubory:** `scripts/archive/wheel_rotation_search.py`, `data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt`, `data/results/2026-10-08_wheel_rotation_search_within/wheel_rotation_search_within_run.txt`, `docs/pozorovani/spojeni_otaceni.md`, FAKTA I75

### Kde v odstavcích f66r a f49v stojí číslované znaky a co stojí u druhých řádků?

**Výsledek:** **slabé.** Znaky 169 a 172 stojí u druhých řádků odstavců, které začínají na `t`, ale 195 tam nestojí: se všemi třemi dva ze tří (5,65 %), bez 195 dva ze dvou (2,02 %). Řádky na `sair` jsou na listu všechny tři druhé řádky odstavců 1, 4 a 5 (0,20 %), v knize mimo f66r jeden druhý řádek ze 735 (0,14 %). Odstavce nejsou tatáž věta ve variantách (0,223 proti 0,214; 19,2 %).
**Meze:** tři číslované znaky a pět odstavců, rysy vybrané po prohlédnutí.
**Soubory:** `scripts/archive/analysis/f66r_paragraphs.py`, `data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt`, FAKTA I82

### Je znak sloupce f66r počet nebo úhel na kole?

**Výsledek:** **slabé.** Jediná stopa na hraně: odpočítáno od konce prvního prstence padnou tři slova sloupce ze 13 na podobnou položku (`saiin` na `saiin`, `qokal` na `qokar`, `ykeol` na `shkeal`; rozdání 0,97 %), přes všech 27 čísel 3,6 %; s položkami podle přepisu 2,5 %, jmenovaná slova mizí. Na f49v nic (1 řádek ze 17, 85,9 %). Úhel (21) nic: 0,368 proti 0,345 (23,4 %). Tentýž znak nedává totéž slovo, funkce „znak → slovo“ to není.
**Meze:** třináct slov, druhá tabulka a teorie 21 přidané po prohlédnutí.
**Soubory:** `scripts/archive/analysis/f66r_counting.py`, `data/results/2026-10-08_f66r_counting/f66r_counting_run.txt`, FAKTA I83

### Jsou slova sloupce f66r blíž tomu, co je psáno na kole, než stejně vzácná slova knihy?

**Výsledek:** **platí s výhradou.** Průměrná podoba sloupce 0,757 proti 0,634 u stejně vzácných slov knihy (0,03 % tažených sloupců), ale nesou to tři slova psaná na kole celá (`saiin`, `saly`, `dary`) a jejich sourozenci; osm slov mimo rodiny a `saiin` kolu blíž není (0,669 proti 0,640; 26,00 %). Jen celé položky 1,46 %, čtvrtý prstenec sám 1,23 %.
**Meze:** kontrola se známou odpovědí není; které slovo z rodiny ponechat, bylo zvoleno po první tabulce.
**Soubory:** `scripts/archive/analysis/f66r_words_from_wheel.py`, `data/results/2026-10-08_f66r_words_from_wheel/f66r_words_from_wheel_run.txt`, `data/results/2026-10-08_f66r_words_from_wheel/f66r_words_from_wheel_run_first.txt`, FAKTA I84

### Je sloupec slov f66r blízko právě kolu f57v, a záleží na pořadí položek na kole?

**Výsledek:** Kolo f57v je první z 26 kruhových textů (0,122 nad slovy k porovnání; druhý f73v 0,074), ale s celými položkami deváté a z vlastních slov kola nic (0,019; 29,72 %). Na pořadí záleží (přeházené prstence 0,683 proti 0,757; 0,2 %), nese to `sa` `l` `y` na začátku prvního prstence (`saly` 0,6 %, po započtení patnácti slov asi 2,7 %). Mezery mezi `sa`, `l`, `y` čtení toho místa nerozhodnou.
**Meze:** platí jen při našem čtení toho místa jako tří položek; je-li `saly` jedno slovo, zkouška pořadí o něm nic neříká.

![Spoj prvního prstence: saiin, čára začátku, značka v, saly a soeos](images/teorie/f57v_zacatek_prvniho_prstence.jpg)

**Soubory:** `scripts/archive/analysis/f66r_words_from_circles.py`, `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt`, `scripts/archive/analysis/f57v_ring1_start.py`, `data/results/2026-10-08_f57v_ring1_start/f57v_ring1_start_run.txt`, `scripts/archive/analysis/f57v_ring1_gaps.py`, `data/results/2026-10-08_f57v_ring1_gaps/f57v_ring1_gaps_run.txt`, FAKTA I85

### Jsou slova sloupce f66r slova z okrajů řádků?

**Výsledek:** **měření drží, nález to není (je to známé A28).** Slova tvaru šablony stojí poslední v řádku v 51,1 % výskytů (93 ze 182), ale tři čtvrtiny končí na `-ry` nebo `-ly` a jiná slova na tyto konce tam stojí ve 47,1 %; proti slovům se stejnými dvěma posledními glyfy šablona nic nepřidává (51,4 % proti 51,7 %). Sloupec jako celek 14,5 %, 69 % výskytů je uprostřed řádku; slova kola na okrajích nestojí (9,1 % proti 12,8 %).
**Soubory:** `scripts/archive/analysis/f66r_column_line_edges.py`, `data/results/2026-10-08_f66r_column_line_edges/f66r_column_line_edges_run.txt`, FAKTA I86

### Stojí značky ve skupinách od sebe jako položky, nebo jako písmena slova?

**Výsledek:** **mezi obojím, blíž k položkám.** Na rozvinutých prstencích 1 a 3 je mezera mezi dvěma značkami skupiny v prvním prstenci medián 26,9 bodu, uvnitř slov 7,1, mezi značkou a slovem 41,4 a mezi dvěma slovy 38,9; devět dvojic značek z deseti leží pod mediánem dvojic slov. Skupiny značek jsou tedy na skenu skupiny, blíž k sobě než jiné položky a dál než písmena slova; třetí prstenec má tři dvojice (25,2) a sám nic neříká. Výjimky `l g` (3,9) a `f o` (6,3) neplatí: malé číslo dělá spodní tah a klička, mezi těly znaků je 19 až 48 bodu.

**Meze:** čtvrtý prstenec je vynechaný, dvojic značek je jen deset a tři a míra skoro jen opakuje tabulku úhlů položek (26,9 proti 27,0).

**Soubory:** `scripts/archive/analysis/f57v_mark_gaps.py`, `data/results/2026-10-07_f57v_mark_gaps/f57v_mark_gaps_run.txt`, `scripts/archive/analysis/f57v_ring1_gaps.py`, I87

### Šifry nad řadou sedmnácti značek (M8 až M11)

**Výsledek:** **padá.** Čtyři šifry (kolo se čtyřmi zastávkami, posuvný pásek, kolo s ukazatelem, tabulka 17 × 17) píšou v pořadí řeči (návaznost slov 0,42 až 0,92), slovo ze dvou písmen dá nejvýš 1 156 různých slov a zápis vyjde přes dvojnásobek vstupu. Napůl sedí jen pásek u prvního znaku řádku.

**Soubory:** `scripts/archive/cipher_marks.py`, `scripts/archive/mark_figures.py`, `data/results/2026-10-03_cipher_marks/cipher_marks_run.txt`, `docs/hypotezy_agenti/mechanismus.md` (M8 až M11)

### Je f57v doslovný nákres kotoučů? (F1 až F3)

**Výsledek:** **neplatí jako pomůcka na text.** Položky „značky + slovo“ nemají žádné pravidlo, sedm ze šestnácti značek řady se v textu skoro nevyskytuje, prázdné pásy jsou holý pergamen a F1 přečte jen 55 % znaků, F2 není jednoznačná, F3 pokryje šest dvojic. Pro nákres mluví kružnice z jednoho vpichu po stejném kroku (stejně pravidelné je 1 % náhodných sad poloměrů) a řada čtyřikrát, každé opakování nad jednou postavou.

**Soubory:** `scripts/archive/analysis/f57v_device.py`, `data/results/2026-10-03_f57v_device/f57v_device_run.txt`, `docs/pozorovani/f57v_nakres_kotoucu.md`, `docs/hypotezy_agenti/mechanismus.md` (F1 až F3)

### Kolo postavené přesně podle f57v a rodina strojů nad ním (zkušební běh)

![Kolo postavené podle f57v: co je na kterém úhlu a co se otáčí](images/znacky/f57v_kolo.svg)

**Výsledek:** Z 240 výkladů (13 kol, 9 912 běhů) skoro žádný nejde přečíst zpět (medián 5 %, aspoň 80 % jen jeden, který čte samu řadu značek) a skutečné kolo nedopadá líp než kontrolní: síto nejlepší výklad 2,64 proti kontrolním 2,44 až 4,02. Pod sedmnácti značkami stojí v prvním prstenci jen 10 až 13 různých věcí. Pořadí čtvrtin podle rukou postav (1 → 4 → 3 → 2) vyšlo mezi 24 pořadími na místech 1, 13, 22, 5, 23, 12, 7, 6; značky jako souřadnice najdou nejvýš 3 slova z 20, kontroly stejně nebo víc; sloupec z f49v jako rozvrh 113 výkladů z 1 970 pod pěti procenty.

**Meze:** zkoušeno 240 výkladů z 66 milionů, síto je osm hrubých čísel na 2 000 slovech.

**Soubory:** `scripts/archive/f57v_wheel.py`, `scripts/archive/analysis/f57v_wheels.py`, `data/results/2026-10-05_f57v_wheels/f57v_wheels_run.txt`, `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv`, `docs/pozorovani/f57v_kola.md`, I32

### Pomůcka podle teorie kola na krátkém textu (rychlý pokus)

**Výsledek:** Otáčení kol srazí návaznost slov desetkrát až dvacetkrát (stojící kola 0,40 až 0,50 u slabik a 0,05 až 0,10 u slov, otáčení 0,015 až 0,038 a 0,004 až 0,011) a text jde přečíst zpět; na úroveň rukopisu (0,005) se dostane jen jednotka slovo, slabika zůstává třikrát až osmkrát nad ním. Šev pomůcka nedělá (0,00 až 0,01 proti 0,24) a vazbu konce slova na jádro dalšího taky ne (−0,07 až +0,02 proti 0,08). Kolo o 68 políčkách je na text malé (68 různých slov, 5,9 bitu proti 8,9, zpět jde třetina až tři pětiny). Do rozsahu B padne pomůcce 10 až 21 měr z 36, stejně velkému kusu rukopisu 34 až 35.

Jedna věta, latina, jednotka slabika, vlastní políčko:

```
dovnitř: cae sar bel lum gal li cum i c iu li cae sa ris
ven:     dtam lo sar qo sain qol ain dar daiiin ypchedy okar lkeey tedy yteedy
```

**Meze:** jedna stavba kola z mnoha možných, dělení na slabiky je hrubé a u 3 500 slov drží i kus rukopisu jen 18 až 27 měr z 36.

**Soubory:** `scripts/archive/wheel_device_trial.py`, `data/results/2026-10-06_wheel_device_trial/wheel_device_trial_run.txt`, I39

### Pomůcka s krokem 2: začátek slova podle nastavení

**Výsledek:** S krokem 2 (tabulka 261 políček „poslední znak slova × první znak zbytku → začátek“, opsaná z podoby B) má pomůcka šev (pevné pravidlo 0,43, volně 0,14, rukopis 0,24), pořadí řeči zůstává schované (návaznost volně 0,000 až 0,018) a text jde číst zpět z 98 až 99 %. Šev je ale vložený tabulkou z rukopisu, takže nic nedokazuje; vazba konce slova na jádro dalšího se neobjevila (jen se stojícími koly 0,075, rukopis 0,082). Slovník je moc plochý (deset nejčastějších slov 11 až 16 % proti 23 %). Nejblíž je slabika s koly málo a krokem 2 volně, 16 až 18 měr z 36 (rukopis 34 až 36), ale kontrola se stojícími koly má 17 až 18.

**Meze:** jedna stavba z mnoha; tabulka vidí jen první znak zbytku. Bez recenze.

**Soubory:** `scripts/archive/wheel_device_step2.py`, `data/results/2026-10-06_wheel_device_step2/wheel_device_step2_run.txt`, I40

### Jde pomůcka rozlousknout z vlastního výstupu? (první lamač)

**Výsledek:** **nerozlouskl.** Lamač, který dostane jen napsané řádky a klade zbytky na kolo podle četností, pomůcku s krokem 2 nerozlouskl: návaznost po „odšifrování“ je stejná jako před ním (latina, slabika, kola naplno 208 → 190 tisícin bitu) a správně přečte 2 až 13 % textu (6 %, 2 %, 3 %, 13 %, 7 %, 6 % v šesti variantách). Chyba je v míře: pravé kolo dává 8,005 bitu, nepravé nalezené 7,91, takže nepravé je „lepší“ než pravda; na zbytek připadá v mediánu 9 pootočení a 55 % je vidět jen jednou. Kontrola na zamíchaném textu je čistá (2 až 10 tisícin bitu). Četnosti samy kolo neurčí, hledat se musí podle návaznosti slov (1 067 proti 208).

**Meze:** jeden lamač, jedna míra, 12 000 slov. Prošlo osmou recenzí.

**Soubory:** `scripts/archive/wheel_device_solver.py`, `data/results/2026-10-06_wheel_device_solver/wheel_device_solver_run.txt`, I41

### Stačilo by prvnímu lamači víc textu?

**Výsledek:** **nestačilo.** Při kolech točených naplno víc textu (12 až 96 tisíc slov) prvnímu lamači nepomůže (4 až 6 %, lamač 8,56 proti pravému kolu 8,27 bitu při 96 tisících, tedy už selhává hledání); při kolech točených málo pomáhá pomalu (11 → 21 %, návaznost přečtených jednotek 517 proti 474 tisícinám bitu). Svědectví na slovo s délkou textu neroste (medián 7 až 8 pootočení na zbytek). Tímhle lamačem se nedá říct, kolik textu by stačilo.

**Meze:** jeden lamač, jeden jazyk, jedno rozdání. Bez recenze.

**Soubory:** `scripts/archive/wheel_device_solver_scale.py`, `data/results/2026-10-07_wheel_device_solver_scale/wheel_device_solver_scale_run.txt`, I49

### Druhý lamač: jde pomůcka rozlousknout z návaznosti?

**Výsledek:** **zčásti.** Lamač s mírou na návaznosti sousedních jednotek přečte na neviděných řádcích 35 až 90 % slov (latina málo 64,8 %, naplno 90,4 %; italština málo 35,4 %, naplno 80,1 %), ale jen se známou čtvrtinou stránky a kolem 48 tisíc slov; na 12 tisících a bez čtvrtiny 0,0 až 5,5 %. Míra je v pořádku (z návaznosti se kolo poznat dá, z četností ne), vázne hledání; kontroly prošly. Výsledek je křehký. Pro rukopis při 24 tisících slov: 27 a 48 % u kol málo, 1 až 2 % u kol naplno, bez čtvrtiny 2 %; pouštět nemá smysl.

**Meze:** slabiky, naše pomůcka se známým pravidlem, parametry voleny s pohledem na pravdu. Bez recenze.

**Soubory:** `scripts/archive/wheel_device_solver2.py`, `data/results/2026-10-07_wheel_device_solver2/wheel_device_solver2_run.txt`, [zpráva](docs/pozorovani/lamac_kola_2.md), I54

### Třetí lamač: posun stránky jako další neznámá

**Výsledek:** **zčásti, a nespolehlivě.** Nastavení stránek se najít dá a pak lamač čte bez znalosti čtvrtiny stejně jako s ní (64,8 %, 80,1 %, 35,4 % při 48 tisících slov), ale jen ve 4 případech z 12 a při náhodném dělení řádků v jednom běhu ze čtyř. Tentýž případ dá při třech rozděleních řádků 64,8 %, 8,1 % a 2,4 %; rozpětí 21 až 62 bodů (platí zpětně i pro druhého lamače). Vážená míra nepomohla. Pro rukopis při 24 tisících slov jen latina málo, 27 %; pouštět nemá smysl.

**Meze:** rozptyl jen přes rozdělení řádků, pomůcka naše se známým pravidlem. Bez recenze.

**Soubory:** `scripts/archive/wheel_device_solver3.py`, `data/results/2026-10-07_wheel_device_solver3/wheel_device_solver3_run.txt`, [zpráva](docs/pozorovani/lamac_kola_3.md), I58

### Mění stav to, co následuje po slově? Vrstvy teorie jednotlivě a uvnitř archu

**Výsledek:** Jednotlivé vrstvy u rukou 2 a 3 padají: tabulka podle znaku na začátku řádku spolehlivě (rukopis −1,4 až +0,8 odchylky, zasazená tabulka by dala 7,6 až 9,9), podle místa v řádku (+1,4 až +4,7, zasazená 7,9 až 13,9) a podle archu (+1,3 až +5,8, zasazená 4,7 až 5,8) slabě; šev není (+0,3 až +3,3). Obě kola naráz zůstávají otevřená: tabulka měněná archem i švem naráz je v testu přes celou ruku slepá (−1,2) a uvnitř archu ji test vidí jen slabě (+2,2 až +3,7, rukopis +0,1 až +2,1). U ruky 1 test nerozhodne skoro nic; největší číslo je začátek řádku +3,6 (po očištění +1,1), stopa, ne nález.

**Meze:** stav je třída znaku (čtyři nejčastější a ostatní), nulová slova jen do čtvrtiny, jedno rozdání každé zasazené tabulky. Po recenzi 7. 10.

**Soubory:** `scripts/archive/analysis/state_kinds.py`, `data/results/2026-10-06_state_kinds/state_kinds_run.txt`, I42

### Kolik textu by test obou kol naráz potřeboval?

**Výsledek:** Na tabulku podle archu a švu by test potřeboval, aby každý arch nesl nejméně dvakrát víc slov (bez nulových slov) a čtyřikrát víc se čtvrtinou nul, při tabulce, která se s každým archem mění celá (19 archů bez nul: 1× +2,6 a +0,7, 8× +18,6 a +28,7). Rozhoduje počet slov na jedno nastavení kola, ne délka knihy, takže víc textu nepomůže. Kolo o čtyřech polohách v dnešní délce: šest rozdání +5,0 / +5,5 / +7,3 / +5,4 / +5,1 / +2,8, test tedy pozná většinou, ne pokaždé (opraveno proti I50).

**Meze:** delší text je tentýž rozvrh několikrát za sebou, čísla mezi dvěma rozdáními kolísají až o polovinu. Bez recenze.

**Soubory:** `scripts/archive/analysis/state_kinds_size.py`, `data/results/2026-10-07_state_kinds_size/state_kinds_size_run.txt`, I53

### Je kolo stránky nějaké jednoduché dělení stránek?

**Výsledek:** **padá slabě.** U rukou 2 a 3 žádné ze zkoušených dělení (stránka po dvou a čtyřech, líc a rub, arch po dvou a čtyřech, složka, druh stránky, ruka, arch) nevyčnívá nad 16 náhodných dělení do čtyř skupin (rukopis do +1,7, náhodná −1,6 až +1,9); kolo o čtyřech polohách, které by měnilo celou tabulku, tím padá. Kontrola síly: bez nul test pozná kolo o pěti a devíti polohách; pro devatenáct archů (+2,2 až +3,7), kolo s částí textu a ruku 1 sílu nemá.

**Meze:** špatné dělení dalo na zasazeném kole až +3,9, míra kolísá kolem ±1. Po recenzi 7. 10. (nález 6).

**Soubory:** `scripts/archive/analysis/state_groups.py`, `data/results/2026-10-07_state_groups/state_groups_run.txt`, `scripts/archive/analysis/state_groups_power.py`, `data/results/2026-10-07_state_groups_power/state_groups_power_run.txt`, `scripts/archive/analysis/state_groups_power2.py`, `data/results/2026-10-07_state_groups_power2/state_groups_power2_run.txt`, I50

### Dá se dělení archů najít hledáním, bez hádání?

**Výsledek:** **nerozhodnuto.** Zkouška na půlce řádků je slepá (pravé dělení zasazeného kola dá v půlce +1,8 a +1,2 proti +3,6 v celém textu) a hledání pravdu najde nanejvýš zčásti (shoda +0,22, jinak kolem nuly; nalezené dělení má míru 41,1 proti pravému 33,5, přeučuje). V rukopisu −1,9 až +0,7 odchylky, shoda půlek −0,08 až 0,00; opakuje se jen sdružení archů složky T (`T3 T5 T6`) v osmi dělení z deseti, tedy rozdíl rukou a oddílů.

**Meze:** jedno rozdání, druhý běh je jiné rozdání než první. Po recenzi 7. 10. (nález 3).

**Soubory:** `scripts/archive/analysis/state_groups_search.py`, `data/results/2026-10-07_state_groups_search/state_groups_search_run.txt`, I52

### Je v textu rozvrh nastavení po řádcích?

**Výsledek:** U rukou 2 a 3 není rozvrh, při kterém místo řádku v cyklu 2 až 7 samo mění celou tabulku: rukopis nejvýš +2,3 odchylky, zasazená tabulka +13,4 (bez nul +11,3 až +13,4, se čtvrtinou nul +3,0 až +7,7). Cyklus se švem naráz padá slabě (+2,4 až +4,5 bez nul), cyklus dvou −0,8 až +0,6. U ruky 1 test sílu nemá; cyklus tří vychází nad náhodná číslování (+2,5 až +3,8, šedesát náhodných nejvýš +2,4 až +3,1), ale polohu na stránce vyloučit nejde (třetina stránky +2,2 a +1,9). Stopa, ne nález.

**Meze:** jedno rozdání zasazené tabulky, šest délek, podoby textu na sobě závisejí. Po recenzi 7. 10. (nález 7).

**Soubory:** `scripts/archive/analysis/state_line_cycle.py`, `data/results/2026-10-07_state_line_cycle/state_line_cycle_run.txt`, `scripts/archive/analysis/state_line_cycle_hand1.py`, `data/results/2026-10-07_state_line_cycle_hand1/state_line_cycle_hand1_run.txt`, `scripts/archive/analysis/state_line_cycle_power.py`, `data/results/2026-10-07_state_line_cycle_power/state_line_cycle_power_run.txt`, I51

### Je v textu nastavení řádku, které není nikde zapsané?

**Výsledek:** U rukou 2 a 3 padá nastavení vlastní každému řádku, které by řídilo polovinu slov a víc: slovo se s vlastním řádkem neshoduje víc než se sousedním (−2,4 až +1,5 odchylky), zasazené nastavení v polovině slov dá u začátku +10,3 až +17,0 a u prvního znaku +6,9 až +10,2. Šev po řádcích nastavený není. Čtvrtinu slov test nevidí. U ruky 1 je u začátků slov stopa +1,6 až +2,1; ruka 5 (78 řádků) +0,6 a −0,4 proti +6 až +9.

**Meze:** pomalu se měnící nastavení test od plynulé změny textu po stránce (+4,1 až +5,8 u slova) neodliší. Bez recenze.

**Soubory:** `scripts/archive/analysis/line_setting.py`, `data/results/2026-10-10_line_setting/line_setting_run.txt`, `scripts/archive/line_setting_figure.py`, `data/results/2026-10-10_line_setting_figure/line_setting_figure_run.txt`, `images/teorie/nastaveni_radku.png`, I91

### Je šev pootočení kola? (jedno rozdělení začátků posunuté po kruhu)

**Výsledek:** **padá spolehlivě: šev není jedno rozdělení posunuté po kruhu.** Po různých koncích slova jsou začátky dalšího slova různě nerovné: entropie od 2,21 (`-n`, 3 487 dvojic) do 3,19 bitu (`-o`, 302 dvojic), při nejistotě kolem ±0,05 u častých konců; zasazený posun dá 2,83 až 2,97. Rozpětí je 0,3 až 1,3 bitu ve všech podobách a u všech rukou. Nejbližší dvojice konců `-y` a `-l` (vzdálenost 0,03 až 0,09) jedno rozdělení není ani tam. Každé nastavení má tedy vlastní tabulku, ne tutéž pootočenou.

**Meze:** zkouší jen čistý posun jednoho rozdělení přes všechny začátky. Po recenzi 7. 10. (nález 9).

**Soubory:** `scripts/archive/analysis/seam_as_shift.py`, `data/results/2026-10-06_seam_as_shift/seam_as_shift_run.txt`, I43

### Říká kolo, které znaky jsou písmena? (kostry slov ze znaků kola a ze zbytku)

**Výsledek:** **padlo spolehlivě pro obě podoby „kostra je písmeno, zbytek výplň“.** Kde kostra písmeno nese, vazba po redukci vyskočí (u rukou 2 a 3 ze 42 až 76 na 125 až 168 tisícin bitu na výskyt, 63 až 199 odchylek); v rukopisu ji redukce snižuje: celá slova 37,3, kostra ze znaků kola 23,5, bez `o` a `y` 15,8, vysoký znak 5,6, znaky mimo kolo 11,4, jejich počty 5,6. U ruky 1 a po opatrném řezu stejně. O jiných čteních kola to neříká nic.

**Meze:** zkouší jen čtení, kde jedno slovo nese jednu jednotku danou kostrou; nula nedrží místo v řádku (F23) a kontroly byly bez nulových slov.

**Soubory:** `scripts/archive/analysis/wheel_skeleton.py`, `data/results/2026-10-06_wheel_skeleton/wheel_skeleton_run.txt`, I35

### Je střed kola návod k přeskládání slov?

> !! **Upřesnění RemoteFox (6. 10. 2026 odpoledne):** „řetězce“ nejsou slova v řádku. Transpozicí myslel úpravu slova samého: „jsem myslel že nahrazuješ části slova, nebo přidáváš koncovky, nebo něco takového“, například `qo-` napsané jako `y-`.

**Výsledek:** Trasa přes 17 poloh a 4 čtvrtiny padá; prohazování po dvou, po čtyřech a obrácený řádek padají pro tabulku „písmeno na slovo“ do 45 % nul; volné přeházení slov v řádku je otevřené a od postupu bez paměti ho měření neodliší. Měří se pořadí slov, čtení středu jako úpravy slova (krok 2) tím změřené není.

- **Řetězce po sedmnácti nebo čtyřech:** zasazená trasa má vrchol na vzdálenosti 4 nebo 17 (46 až 73 tisícin bitu); rukopis nemá do 24 víc než 16,4 (F26).
- **Prohazování po čtyřech nebo dvou:** lamač se zpětným prohozením získá o −135 až +60 natů jinak než na zamíchaném, tabulka do 45 % nul by dala o 900 až 2 400 víc (F30).
- **Přeházení bez pevného vzoru:** u ruky 3 se pořadí od přeházeného neliší víc, než test rozliší (0,9 odchylky; tabulka bez nul 5,1, latina 10,9) (F25).
- **Skladba řádku:** kus slova s málo třídami vyvážení nenese (rukopis −4,6 až +1,2, nosič 14 až 39 odchylek) (F28).

**Soubory:** `scripts/archive/analysis/tie_by_distance.py`, `data/results/2026-10-06_tie_by_distance/tie_by_distance_run.txt`, `scripts/archive/analysis/line_composition.py`, `data/results/2026-10-06_line_composition/line_composition_run.txt`, `scripts/archive/table_solver.py`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_twos/table_solver_twos_run.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_fours/table_solver_fours_run.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_backwards/table_solver_backwards_run.txt`, F25, F26, F28, F30

### Otáčí tabulku poslední znak předchozího slova? (stav ze švu)

**Výsledek:** U rukou 2 a 3 padá pro tabulku s nejvýš čtvrtinou nulových slov (rukopis 8,7 tisíciny bitu na trojici, 1,4 odchylky, proti zasazené tabulce 66,1 a 10,1; se čtvrtinou nul 41,8 a 7,5), s polovinou nul padá slabě (21,8 a 3,5). Ruka 3 zvlášť 4,7 (0,6), ruka 2 13,1 (1,5); u ruky 1 test nerozhodne (16,3 až 19,7, 1,7 až 2,6 odchylky, zasazená tabulka tam 13,4 až 40,4). Tabulka se stavem vazbu sousedů schová, takže měření pořadí slov (F25) by ji neviděla; toto počítání ji vidí. Lamač potvrzuje počítání jen pro tabulku bez nul u rukou 2 a 3.

**Meze:** stav je třída posledního znaku (čtyři nejčastější a ostatní), každá kontrola je jedno rozdání a odchylky z deseti přeházení jsou hrubé. Prošlo sedmou recenzí.

**Soubory:** `scripts/archive/analysis/state_from_seam.py`, `data/results/2026-10-06_state_from_seam/state_from_seam_run.txt`, `scripts/archive/table_solver.py`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_state_bench/table_solver_state_bench.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_state/table_solver_state_run.txt`, I36

### Pravidla jako inverze: jak to potvrdit, a znak `x` v knize

**Výsledek:** žádný krok není hotový a rozhodnuté není žádné ze dvou čtení `x`. Pravidla kola čtená jako inverze ([oddíl na stránce analýzy kola](remotefox_analyza_kola.md#substitucni-pravidla-jako-inverze-co-bylo-nahrazeno-v-textu-neni)) se mají potvrdit třemi kroky od nejlevnějšího, žádný není hotový a u druhého je jen první pohled okem: čtyři skupiny značek (`v`, `o d`, `sh`, `s y`) stojí v 1. i 3. prstenci a slova kolem nich si odpovídají (`saiin` a `daiin`, `okees` a `okeeod`, `rkedam` a `kedar`; u `s y` se podobají slova za značkami). Třetí krok: pravidlo přečtené na jednom místě musí předpovědět druhé, na kole i na f66r.

- **`x` v knize:** 33 míst, ve slovech stojí jako obyčejný znak (10krát první, 11krát uvnitř, 8krát poslední, 4krát samo). Za ním stojí `o` nebo `a` u 23 z 28 míst. Ruka 1 ho nenapsala ani jednou na 112 stránkách, ruka 3 ho píše 14krát na 11 ze 33 stránek, ruka 4 devětkrát (všechno na růžicích), ruka 5 pětkrát (všechno na f66r), ruka 2 pětkrát (f46r, f55r). Ve sloupci f66r patří ke slovům `ykeol`, `doly` a `qolsa`, v jednom rozdání ze 455 se takhle kryjí.
- **Dvě čtení, rozhodnuté není žádné:** `x` je řádný znak, který šifra vydává zřídka a ne všem rukám (nesedí růžice, devět na jednom listu); nebo je strana pravidla, která se nahrazuje (nesedí růžice a to, že místa `x` nevypadají jako místa žádného znaku ani dvojice).

**Další pohled (otevřené otázky):** růžice (devět `x`, čtyři v popiscích a pět v kruzích; jedno stojí mezi jednotlivými znaky, `s y o d esha x k r` na fRos.62) a sedm míst, kde `x` stojí hned za `l` nebo `r` (`lxor`, `salxar`, `cholxy`, `opalxy`, `arxor`, `kedarxy`, `oeesysarx`): je před `x` na skenu mezera?

**Meze:** 33 míst je málo; při prahu 5 % projde ve srovnání okolí jeden znak z osmnácti i náhodou.

**Soubory:** `data/results/2026-10-10_kolo_jako_navod/hlavni/x_against_other_signs.py` (výpis `x_against_other_signs_run.txt`), `x_in_the_book.py` (výpis `x_in_the_book_run.txt`).

## Deník

Deník je v archivu.

## Podklady

- **Rozbory:** `docs/pozorovani/rada_znacek.md`, `docs/pozorovani/f57v_kotouc.md`, `docs/pozorovani/f57v_nakres_kotoucu.md`, `docs/pozorovani/skeny_dluhy.md`, `docs/pozorovani/cisla.md`, `docs/pozorovani/znacky_nastaveni.md`, `docs/pozorovani/okraje_skenu.md`, `docs/pozorovani/ocima_kontroly.md`, `docs/pozorovani/f57v_polozky_cteni.md`, `docs/pozorovani/f57v_kola.md`.
- **Recenze:** [druhá](docs/pozorovani/recenze_2026-10-05_b.md), [třetí](docs/pozorovani/recenze_2026-10-06.md), [čtvrtá](docs/pozorovani/recenze_2026-10-06_b.md).
- **Stroje podle f57v:** [F1 až F3, tři pomůcky postavené doslova podle f57v](docs/hypotezy_agenti/mechanismus.md#f1-az-f3-tri-pomucky-postavene-doslova-podle-f57v) s nákresy v `images/stroje/` (například [řetěz postav](images/stroje/f57v_04_retez_postav.svg)), stroje M8 až M11, testy T5 a T6 tamtéž, [přesná kopie kola s rodinou výkladů](docs/pozorovani/f57v_kola.md) (`images/znacky/f57v_kolo.svg`).
- **Znak navíc na začátku řádku:** [Vlastnosti, Řádek a odstavec](VLASTNOSTI.md#radek-a-odstavec), [normalizovaný korpus](docs/pozorovani/normalizovany_korpus.md), zápisy v `EXPERIMENTY.md` ([T6](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-zacatky-radku-pod-sebou-po-kruhu-t6), [pevné pořadí](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-znaky-navic-pred-radky-pod-sebou-v-pevnem-poradi), [dva klíče](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky), [čím řádek začíná](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym), [za kresbou](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku)), [seznam přestěhovaných zápisů](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#kolo-na-f57v-a-sloupce-znacek-na-f49v-a-f66r-prestehovano).
- **Skripty:** `scripts/archive/analysis/column_f49v.py`, `scripts/archive/analysis/column_f66r.py`, `scripts/archive/analysis/column_ring_order.py`, `scripts/archive/analysis/margin_key.py`, `scripts/archive/analysis/numerals_hunt.py`, `scripts/archive/analysis/setting_marks.py`, `scripts/archive/analysis/f57v_device.py`, `scripts/f57v_drawing.py`, `scripts/figures/ring_strips.py`, `scripts/archive/analysis/glossary_f66r.py`, `scripts/archive/cipher_marks.py`, `scripts/archive/mark_figures.py`, `scripts/archive/analysis/f57v_items.py`, `scripts/archive/analysis/readers_f57v.py`, `scripts/archive/f57v_wheel.py`, `scripts/archive/analysis/f57v_wheels.py`, `scripts/archive/analysis/line_initials.py`, `scripts/archive/analysis/todo_mechanism.py` (T5 a T6), `scripts/archive/analysis/marks_order.py`, `scripts/archive/analysis/marks_page.py`, `scripts/archive/analysis/drawing_restart.py`.
- **Data:** `data/f57v_prstence.tsv`, `data/f57v_polozky.tsv`, `data/f66r_sloupce.tsv`, `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv`, `data/readers_f57v/`, `data/corpus/tokens.tsv`.
- **Literatura:** [rešerše k f57v, f49v a f66r](docs/reserse/f57v_literatura.md); námět na článek v [námětech](docs/clanky/NAMETY.md), číslo 21.
- **Skeny:** `data/scans/f57v.jpg`, `data/scans/f49v.jpg`, `data/scans/f49v_full.jpg`, `data/scans/f66r.jpg`; výřezy v `images/cisla/` a `images/znacky/`.

### Jsou páry značek kola primitivní přepisovací pravidla?
RemoteFox (13. 10. 2026): „úplně primitivní debilní rewrite rules“: pár značek `o d` je pravidlo `o` → `d`, uplatněné od začátku slova po koncovku, obě strany, samo i s dalšími páry do ±6 políček na témž prstenci. Míra: z přepsaných slov podíl těch, která jsou slova knihy; nula 200 náhodných párů z 15 nejčastějších glyfů.

**Výsledek:** **ne.** Nejlepší `d` → `o` 0,50 (20. z 200 náhodných), `s` → `y` 0,55 (12.), `m` → `l` 0,61 (6., jen 105 slov); při 24 testech jsou dva pod 5 % čekané. Ostatní páry 0,01 až 0,28, uprostřed nuly (průměr 0,19). Okna ±6 políček nepřidávají.

**Meze:** jen záměna jednoho glyfu za jiný v začátku a jádru; slovo knihy jako měřítko říká, co text zná, ne co je čitelné; prstenec 4 a střed nezkoušené.

**Soubory:** `scripts/archive/analysis/wheel_pair_rules.py`, `data/results/2026-10-13_wheel_pair_rules/wheel_pair_rules_run.txt`, FAKTA I114

