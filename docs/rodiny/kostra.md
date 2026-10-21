# Kostra kola se stavem

## Myšlenka

Jeden postup (program kola + klíč) pro celou knihu; mění se jen nastavení otočných dílů kola. Stroj se skládá z „kostry“ odečtené z kola f57v: co je vstupní kruh, kde se kolo otáčí, co se z položky opisuje, kdy a o kolik se kolo otočí, jak působí šev z prstenců 1 a 3. Každá z těch voleb je parametr, žádná se nevybírá od stolu; vylučuje jen měření s prošlou kontrolou. Hypotézy (pořadí běhů) jsou RemoteFoxovy. Kostra luští jako řetěz dešifrování: patro 2 zúží prostor, patro 3 čte latinku z řady sedmnácti.

## Jak

Prostor: vstupní kruh 2 (řada sedmnácti) nebo 4; řez 2/3 nebo 3/4; opis z kruhu 3 nebo 4 (celá položka, první nebo poslední 1 až 3 znaky, půlka, značka, kus sousedního prstence) nebo jen značky z kruhu 2 nebo 4; co písař vezme, když pod místem nic není (nic, nejbližší, další položku); čtení přes řez (pod úhlem, nebo kruh 3 nad položkou kruhu 4); otočení po řádku, po slově knihy nebo po písmenu, o každý krok vstupního kruhu; 13 podob švu (žádný, dopředu nebo dozadu, přepsat nebo předsadit, vždy / 80 % / 60 %); písmeno smí nebo nesmí psát nic (prázdné písmeno); kolik písmen otevřeného textu jde na slovo knihy (napřed celé slovo, pak 2 až 4); sloučení `p`/`f` a `r`/`s` jen jako parametr, výchozí zvlášť; `q` na začátku slova zůstává. Celkem 384 zařízení.

**Malá mřížka `_s8`** (tag čtení v jménu úlohy; starší `_sb` je stará mřížka přes všechny konfigurace): `q` se nechává, sloučení `p`/`f` a `r`/`s` jen jako výchozí „zvlášť“, 5 podob švu (žádný, dopředu a dozadu s přepsáním, dopředu a dozadu s předsazením, vždy), kroky 0 až 4 a čtvrtiny (17, 34, 51), 5 nul (p nejméně 1/6). Zařízení se dělí na dva díly (`_1of2`, `_2of2`, kolem 35 minut každý). První vlna: skupiny `word` (slovo otevřeného textu jako skupina) a 2 až 4, podoba B, 512 zařízení × 2 díly; druhá vlna: podoba A a skupiny 2, 3, 4, 1. Vnitřní kontrola skupiny (zasazený text zašifrovaný týmž zařízením) rozhoduje, zda se její díly hodnotí.

Čtení: rukopis i kusy, které zařízení píše, jdou v abecedě jednotek ze sdílené knihovny (`canon_alphabet.unit_readings`, jako [hrubá síla](hruba_sila.md)): `ee` jsou dvě `e`, znak v lavici `e` + znak + `e` ve všech třech pořadích, lavice s `s`, `r` nebo `d` devět čtení, rodina `a` jedna jednotka, holé `c` `e` nebo načatá lavice, `k`/`t` a `p`/`f` zvlášť; všechna čtení slova jsou alternativy.

Patra jdou od nejlevnějšího, každé čte, co patro pod ním nechalo stát, a má vlastní kontrolu, zasazený text zašifrovaný týmž zařízením. Za hrubou silou běží patro 2 na malé mřížce `_s8` a za ním poběží patro 3; patro 1 se vynechává:

| patro | co se ptá | kontrola | stav |
|---|---|---|---|
| 0 | tabulka švu proti celým rodinám, bez klíče | slovo 115 ze 120 rodin, písmeno slepá | hotovo |
| 1 | otisky mechanismu (šev, drift po řádku) jako rukopis, bez klíče | v abecedě jednotek prošla (13 ze 13 švů, I139), rozlišovací síla malá | vynechává se (odřízne jen osminu špatných kroků) |
| 2 | rukopis rozvinutý na místa kola lépe než na zamíchaném kole | míra v2 bez pokuty za nerozsekané slovo: v abecedě jednotek prošla (13 ze 13, síla 100 %, I139); vnitřní kontrola skupiny `word` na zasazeném textu nic nepřečte, skupiny 2 až 4 prošla | skupina 2 až 4 na malé mřížce uzavřená: 512 z 512 dílů, nejvyšší pokrytí rukopisu 0,4665, nic neměřeno (I142); skupina `word` nic nevylučuje; pod pokrytím 0,5 neměřeno; míra v3 (d proti textu se zamíchanými slovy): `k2c23copy4wholernearest` ne (I144), zbylé díly běží |
| 3 | latinka na řadě sedmnácti po abecedě, bez hledání klíče | v abecedě jednotek prošla v 10 ze 13 (I139; staré čtení 7 a 8 ze 13), latinka bez samohlásek s tichou sadou 12 ze 13 | čte díly patra 2 téhož shardu; nad skupinou 2 až 4 malé mřížky nemá co číst (nic neměřeno), díly skupiny `word` se nepouštějí |
| 4 | nápis latinkou na f66r | prošla | 300 čtení a čtení písmeno po písmenu hotovo, slabé (cíl ve čtení před kanonem, [audit](../../data/remeasure_audit_2026-10-21.md) ř. 13), přepočítává se; substituční tabulka čeká |
| 5 | klíč žíhaný pod detektorem jazyka | neprošla (0 a 6 ze 13 větví) | nepouštěno |

## Kontrola

V abecedě jednotek (I139, jedno zařízení `k2c23copy4whole`, skupina 2 až 4, podoba B): patro 1 prošlo ve 13 ze 13 švů, patro 2 bez pokuty ve 13 ze 13 (3,23 až 3,93 bitu proti nulám 4,02 až 4,54, síla 100 %), patro 3 v 10 ze 13 (45 až 57 % písmen zasazeného textu správně). Čísla pater 1 až 3 níž jsou ze čtení před abecedou jednotek.

- **Patro 2 na malé mřížce `_s8`:** skupina 2 až 4 má prošlou vnitřní kontrolu (13 ze 13, `kostra_p2v2_check_s8`) a doběhla (kontroly v dílech 220 ze 476 švů prošly, I142); skupina `word` má vnitřní kontrolu, která na zasazeném textu nepřečte nic (bity 0, pokrytí 0 u pravého kola i nul a špatných kroků), takže její hotové díly (298) jsou „slabé“ a nic nevylučují a čekající díly se nepouštějí.

- **Patro 2, míra v3:** d = bity na rozsekané písmeno minus totéž zařízení na textu se slovy zamíchanými přes řádky (stránky, odstavce a délky řádků drží), měřeno při rozsekání aspoň 1 294 slov; kontroly s nulami v zasazeném textu F 0 a F 0,25 prošly v 5 z 5 švů, síla 100 % (I144). Zasazený text má slova delší než rukopis (5,8 proti 3,55 znaku), kontrola je tedy snazší; nula se zamíchanými slovy nedrží šev ani místo v řádku, proto se věří hlavně srovnání se zamíchanými koly ([audit](../../data/remeasure_audit_2026-10-21.md) ř. 8).

- **Patro 0**: s jednotkou slovo prošla ve 115 ze 120 rodin; s jednotkou písmeno je slepá (119 ze 120 neprošlo).
- **Patro 1** (zařízení opis celé položky z kruhu 4, s prázdným písmenem): prošla ve všech 39 větvích otočení a švu, ale správný krok kola odliší jen od jednoho z devíti jiných (síla 11 %, v jedné větvi 22 %).
- **Patro 2** (míra v2): stránky se zarovnají na nastavení, které rozvine nejvíc jejich slov, rozdělení položek se odhadne věrohodností (EM), bity na písmeno jdou jen přes rozsekaná písmena; konfigurace, která rozseká méně než polovinu slov rukopisu, je neměřená, ne vyloučená. Kontroly staré míry (nerozsekané slovo platilo pevnou pokutu) jsou v [souhrnu](../../data/kostra_p2v2/summary.md); měly pokrytí 1,00, rukopis nejvýš 0,48.
- **Patro 3**: s prázdným písmenem neprošla (0 ze 13, písmen správně 7 až 8 %). Bez prázdného písmene: s „nejbližší položkou“ 8 ze 13 (písmen správně 30 až 52 %), s „další položkou“ 7 ze 13 (34 až 61 %).
- **Patro 3, tichá písmena** (písař samohlásky vůbec nepíše; detektor s tichou sadou `--silent vowels`, učený na stejně upravených textech): zasazená latinka bez samohlásek prošla ve 12 ze 13 švů (písmen správně 31 až 57 %); bez sady tentýž text 0 ze 4 (2 až 13 %). Kalibrace: detektor bez sady drží latinu jako jazyk, i když samohlásky vypadávají jen občas (odstup od nul +1,16 při 0,1, +0,69 při 0,6, +0,29 bez všech); tiché písmeno tedy potřebuje vlastní sadu jen tam, kde chybí úplně ([I132](../EXPERIMENTY.md#ticha-pismena-pro-patro-3-kostry-latinka-bez-samohlasek-i132)).
- **Patro 4, 300 čtení**: zasazený nápis nalezen ve 14 011 ze 14 011 případů, 0 minuto (v 1 004 větvích zasadit nešlo).
- **Patro 4, čtení písmeno po písmenu**: nalezen 55 916×, 0 minuto (3 988 větví bez zasazení); kontrola 39 z 39.
- **Patro 4, substituční tabulka** (12 párů z prstenců 1 a 3: `a-r d-l d-o f-o f-y k-o l-m l-o o-v r-v s-v s-y`): zasazený nápis nalezen 39×, 0 minuto.
- **Patro 5**: s prázdným písmenem neprošla v žádné ze 13 větví; s „nejbližší položkou“ v 6 ze 13. Žíhání končí na 3,60 až 3,92 bitu, otevřený text má 3,10 až 3,34.

## Co vyšlo

- **Patro 0, tabulka švu: celé slovo otevřeného textu jako jednotka na slovo knihy je odříznuté.** 30 výpisů (podoba A a B, 10 jazyků), 4 způsoby, jak se nastavení mění (text, stránka, řádek, místo na řádku): všech 120 rodin odříznuto aspoň v jednom z pěti rozdělení korpusu, 81 ve všech pěti. Písmeno nebo skupina 2 až 3 písmen na slovo: odříznuté 0 ze 120, ale kontrola je slepá, tedy bez verdiktu.
- **Patro 2 a dopředná brána ve starém čtení: staženo** ([FAKTA N20 až N22](../FAKTA.md#n-stazene-a-opravene-zavery-nevracet-se-k-nim)): míra platila nerozsekanému slovu pevnou pokutu a zařízení rozsekala nejvýš 0,48 slov rukopisu, stejně na pravém i zamíchaném kole; testy navíc četly rukopis jedním čtením na knihu. Brána se nepouští.
- **Patro 4, nápis na f66r: 0 z 2 950 272 konfigurací** nesloží nápis z žádného ze 300 čtení latinky, pro `ykeeschem` ani `ykeischem`; žádné hledání nezůstalo nedokončené. Čtení písmeno po písmenu (RemoteFox: `[uacdj][ea][nu] m[uv][os] [gca][lI][ea][fp]`, 1 920 čtení v 41 vzorech rovnosti; nula jako zkratka za 1 až 3 neznámá písmena, 2 880 čtení v 123 vzorech), po slovech i slitě, na všech 384 zařízeních: **0 z 11 801 088 konfigurací**, 0 nedokončených. Rozepsané na [stránce šifry](../../remotefox/remotefox_sifra_zjisteni.md#napis-latinkou-na-f66r-se-stavovym-kolem-16-az-18-10). Cíl četl `fingerprints.piece_glyphs`: rodina `a` řezaná (`daiin` = `d a i n`), lavice s vysokým znakem jen `kee`, lavice se znakem `s`/`r`/`d` jako glyf; výsledek je proto slabý a přepočítá se přes `fp.piece_readings(..., alphabet="units")` ([audit](../../data/remeasure_audit_2026-10-21.md) ř. 13).
- **Patro 2, malá mřížka `_s8`, skupina 2 až 4: nic měřitelného ([I142](../EXPERIMENTY.md#patro-2-kostry-na-male-mrizce-skupina-2-az-4-i142)).** 512 z 512 dílů (256 zařízení, podoba B), 1 530 konfigurací rukopisu, nejvyšší pokrytí 0,4665 (`k2c34copy3proj_belowrnearest`, bez švu, krok 0), žádná nedosáhla 0,5, takže žádná není měřená ani „vystupuje“; 334 z 512 větví nemá dost píšících položek. Mřížka o skupině 2 až 4 nerozhodne. Díly skupiny `word` jsou slabé (viz Kontrola).
- **Patro 2, míra v3, zařízení `k2c23copy4wholernearest` (skupina 2 až 4, podoba B, `_s8`): ne ([I144](../EXPERIMENTY.md#patro-2-kostry-mira-v3-zarizeni-k2c23copy4wholernearest-i144)).** Nejlepší d rukopisu −0,080 proti nejlepším nulovým kolům −0,100 až −0,078, p 0,83; dno ze zamíchaného textu d −0,014 až +0,068, medián +0,005. Rukopis jde pod dno, ale nulová kola na rukopisu stejně hluboko: posun nese pořadí slov přes švy, ne kolo.

Verdikt: **ne** pro slovo jako jednotku (patro 0); nápis latinkou na f66r s klíčem písmeno → jedna položka (patro 4) **slabé, přepočítává se** (čtení cíle); zbývá patro 4 se substituční tabulkou. Patra 1 až 3 bez verdiktu: kontroly v abecedě jednotek prošly (I139); patro 1 se vynechává, patro 2 na malé mřížce pro skupinu 2 až 4 nic neměřilo (pokrytí rukopisu pod 0,5, I142), mírou v3 je `k2c23copy4wholernearest` ne (I144) a skupina `word` nic nevylučuje, patro 3 nad nimi nemá co číst. Patro 5 bez prošlé kontroly.

## Co z toho plyne pro stroj

Slovo knihy nenese celé slovo otevřeného textu (šev to nepustí). Nápis na f66r: ve čtení před kanonem ho žádná varianta kostry s klíčem písmeno → jedna položka nesložila; v abecedě kola se přepočítá. Varianta se substituční tabulkou párů z prstenců 1 a 3 se počítá.

## Meze

- Patro 0 nerozhodne jednotku písmeno, dokud kontrola nevidí.
- Patro 1: rozlišovací síla kontroly 11 až 22 %.
- Patro 2: konfigurace, která rozseká méně než polovinu slov rukopisu, je neměřená, ne vyloučená; zařízení bez stavu patro 2 neměří; 19 nul, nejmenší možné p 0,05; míra v3 zatím jen 5 nulových kol (p nejméně 1/6) a jedno zařízení.
- Patro 3 a 5: kontrola prošla jen zčásti nebo vůbec; zařízení s prázdným písmenem je pro ně slepé. Kontrola tichých písmen jen na jednom zařízení a v latině, jiné tiché sady než samohlásky neměřeny.
- Skupina `word` patra 2: proč vnitřní kontrola na zasazeném textu nic nepřečte, se teprve zjišťuje (tvar zasazeného textu proti rozvinutí podle pokrytí); do té doby její díly nic nevylučují.
- Patro 4: cíl ve čtení před kanonem (přepočet); klíč písmeno → jedna položka; homofony, dvě cesty po kole a jiné jednotky nejsou v testu; nápis může být něco jiného než přepis.

## Soubory a kódy

- Scripty: `scripts/kostra.py` (kostra), `scripts/seam_constraints.py` (patro 0), `scripts/kostra_fingerprints.py` (1), `scripts/kostra_unwind.py` (2, `--measure v2`, `--measure v3`), `scripts/kostra_p2v2_join.py` (2, spojení kusů), `scripts/kostra_gate.py`, `scripts/kostra_gate_summary.py` (brána, nepouští se), `scripts/kostra_alphabet.py` (3, `--silent`), `scripts/silent_vowels_calibration.py` (3, kalibrace), `scripts/kostra_inscription.py`, `scripts/kostra_inscription_variants.py` (4), `scripts/kostra_anneal.py` (5), `scripts/kostra_inscription_report.py` (součet patra 4).
- Výpisy: `data/kostra_run.txt` (kostra), `data/kostra_p2v3_k2c23copy4wholernearest_run.txt` (2, míra v3), `data/lamac_seamc_*_run.txt` (patro 0), `data/kostra_fingerprints_run.txt` (kontrola 1), `data/kostra_unwind_run.txt`, `data/kostra_unwind_run_nearest.txt` (kontrola 2, míra v1), `data/kostra_p2v2/summary.md` (2, míra v2, vzorek a kontroly), `data/kostra_p2v2_join_run.txt`, `data/kostra_p2v2_join_*_run.txt` (2, spojené kusy, `scripts/kostra_p2v2_join.py`), `data/kostra_alphabet_run*.txt` (kontrola 3), `data/kostra_alphabet_silent_*_run.txt`, `data/silent_vowels_calibration_run.txt` (3, tichá písmena), `data/kostra_p3v2/estimate_cost_run.txt` (co patro 2 nechá stát), `data/kostra_p2v2_coverage_run.txt` (pokrytí patra 2), `data/kostra_p2v2_s8_g24_summary_run.txt` (malá mřížka, skupina 2 až 4, `scripts/kostra_p2v2_s8_g24_summary.py`), `data/kostra_gate_run.txt`, `data/kostra_gate_summary_run.txt` (brána), `data/kostra_inscription_run.txt`, `data/kostra_inscription_report_run.txt`, `data/kostra_inscription_variants_run.txt`, `data/kostra_inscription_variants_report_run.txt`, `data/kostra_inscription_subst_run.txt` (4), `data/kostra_anneal_run*.txt` (kontrola 5).
- FAKTA: I130 až I132, I139, I142, I144 v [tabulkách měření](../FAKTA.md), I133 až I135 stažené ([N20 až N22](../FAKTA.md#n-stazene-a-opravene-zavery-nevracet-se-k-nim)).
- Zápisy: [nápis, 300 čtení](../EXPERIMENTY.md#napis-latinkou-na-f66r-kostrou-kola-se-stavem-i130), [nápis, čtení písmeno po písmenu](../EXPERIMENTY.md#napis-latinkou-na-f66r-kostrou-kola-cteni-pismeno-po-pismenu-i131), [tichá písmena](../EXPERIMENTY.md#ticha-pismena-pro-patro-3-kostry-latinka-bez-samohlasek-i132), [spojené zařízení](../EXPERIMENTY.md#patro-2-kostry-zarizeni-spojene-z-kusu-i133), [patro 2 nearest](../EXPERIMENTY.md#patro-2-kostry-s-dosahem-nearest-nenecha-stat-nic-i134), [dopředná brána](../EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135).

Stav: **ne** pro slovo jako jednotku, nápis na f66r slabé, přepočítává se (16. až 18. 10.); patra 1 až 3 v abecedě jednotek: kontroly prošly (I139), patro 1 se vynechává, patro 2 na malé mřížce pro skupinu 2 až 4 uzavřené bez měření (pokrytí nejvýš 0,4665, I142; 20. 10.), mírou v3 `k2c23copy4wholernearest` ne (I144; 21. 10.), skupina `word` nic nevylučuje; zbývá druhá vlna mřížky a substituční tabulka patra 4.
