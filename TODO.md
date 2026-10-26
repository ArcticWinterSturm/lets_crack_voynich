# Co dál

Otevřené úkoly v hustém tvaru; plné znění (varianty, návody, zdůvodnění) je v [archivu](docs/archiv/TODO_2026-10-13.md). „T n“ = n-tá odrážka oddílu [Teď](docs/archiv/TODO_2026-10-13.md#ted) v archivu, „N n“ = číslovaný bod za ní; oddíly 1 až 9 mají v archivu stejné nadpisy (např. [4](docs/archiv/TODO_2026-10-13.md#4-zachytne-body-zvenku)). Úklid 17. 10. (hotové body, dlouhá těla): [archiv](docs/archiv/TODO_2026-10-17.md). Hotové pokusy `EXPERIMENTY.md`, změny `ZMENY.md`, hypotézy `HYPOTEZY.md`. Teorie o šifře a kole s tím, kdo je řekl, jestli se zkoušely pořádně a s jakým verdiktem: [rejstřík teorií](docs/teorie/README.md) (data v [`teorie.toml`](docs/teorie/teorie.toml)).

## Kde to stojí

Kolo na f57v je šifrovací pomůcka, text nese obsah, slova na sebe nenavazují (axiomy RemoteFox). Stroj ([remotefox_sifra_zjisteni.md](remotefox_sifra_zjisteni.md)): stav po stránkách, uvnitř řádku pomalý stav a jemné počítadlo, šev; slovo = rám (začátek, koncovka) + jádro (vysoký znak, běh `e`). Kolo, kde písmeno = položka a otočení jen po stránce nebo řádku, rukopis nevyrobí ani nečte; otevřené je kolo, které se otáčí během psaní ([rodiny pokusů](docs/rodiny/README.md)). Otevřené: co nastavuje stránku, jednotka (písmeno, slabika, kus). Souhrn [KARTA.md](KARTA.md), abeceda [remotefox_abeceda.md](remotefox_abeceda.md).

## Teď

### Teorie RemoteFoxe 26. 10. ([stránka](remotefox/remotefox_teorie.md#jak-se-to-ma-vyzkouset), řádek `postup_kolo_2026_10_26` v `teorie.toml`)

Pravidlo stránky: teorie je vyloučená až po všech hodnotách všech os vlnou 1 s prošlou kontrolou, když nic nepřečte nad maximum tří nul; do té doby je stav v `teorie.toml` nejvýš „zkoušeno zčásti“. „Ne“ u osy jen z testu, který postup vidí (čtení zpět, nula přeházené kolo se svázaným klíčem).

- **Předtest 1 · znak před řádkem jako nastavení** · HOTOVO (I210): nerozlišitelné za švem, s náznakem u první jednotky 2. slova (+3,2 sd) (nula stránka × poslední jednotka S +3,5 sd, první jednotka 2. slova +3,2, zbytek ≤ +1,6); f66r a f49v pod rozlišením. Otevřené: náznak nejlevněji vysvětlí cesta znak → začátek 1. slova (A23, 0,45 bitu) → začátek 2. slova (žvatlání, 17 až 21 % blízkých sousedních dvojic), kterou nula stránka × poslední jednotka nedrží; nula stránka × první × poslední jednotka by ji zavřela, ale s 508 řádky by skoro nic nepohnula; plochý zbytek (+1 až +1,6) nečíst.
- **Předtest 2 · druhá jednotka popisků** · HOTOVO, nepodporuje, slabé (I210): popisky za `o` jako slova v `o` uprostřed řádku (0,765 proti 0,767, nula 0,838), bez zasazené kontroly.
- **Předtest 3 · spoj uvnitř slova = šev mezi slovy** (tabulka přechodů na řezech kusů proti I145): počítá se jako výpis ve vlně 1.
- **P0 · Vlna 1: f66r, čtení RemoteFoxe s párováním z `papir_prepis.txt`.** Klíč ze sloupce jedním globálním pravidlem (3 hodnoty) × disky (`12|34`, `1|2|34`) × směr (2) × vstupní jednotka (písmeno s krokem / slabika / slovo) × kus (celá, půlka, znak) × tvar čtení (nit, pravítko, bez čáry, rovnocenně) × krok (žádný, o místo, o čtvrtinu, běžící klíč) × tolerance ±1 místo. Měří se čtením zpět (latinský LM po třídách řady); tři nuly s celým hledáním, ≥ 20 tahů (sloupec permutovaný mezi bloky, přeházené kolo s pravými znaky, řádky rozdané mezi bloky), verdikt proti maximu nul; plant latina jedním strojem vlny ve tvaru rukopisu (délky slov v kusech z rukopisu, 4 % místních chyb, F 0,1; F 0,5 jen jako druhý plant, 10 tahů) s vlastním sloupcem musí vyjít první mezi všemi stroji a číst zpět, a to dřív, než se čte rukopis (Fable 26. 10.: F 0,5 patří modelu s výplní, ne jeho teorii). Pod polovinou přečtených slov „nerozlišitelné“, ne „ne“. Rám jako pár, jádro podle stránky, 17 až 21 % blízkých sousedů, tvar délek, šev a f76r.3 jen jako síto; z I210 horní mez: stroj s nastavením ze znaku nesmí obarvit celý řádek.
- **P0 · Lavice: co v postupu vyrobí vysoký znak v lavici** (RemoteFox 26. 10.: „tohle prostě potřebujeme ověřit … má jít do todo a na testování“; jeho čtení: „první písmeno, co opisuju najednou z kruhu 2/4, dám do lavice, abych to zdůraznil“). Hned za vlnou 1, každý test s registrací před během: **T1b** hotovo: nerozlišitelné (I216); I215 přečtené znovu: lavice = tvar běhu `e` za vysokým znakem, přechod nepodporuje; zbývá lavice proti rozepsanému `e` po stránkách / podle pokračování (`bench_written_out`, běží); **T4** hotovo ✔ (I215: `sh` je táž lavice); **T3** hotovo ✔ (I215: první znak za lavicí z krajů řady `y e o`; krok +4 jen slabě); **T2** hotovo: slabé, skok o čtvrtinu / přes střed kolem lavice není (I217); otočení o 5° pod rozlišením. Hotovo: T1 (`bench_shape_page`): pravopis padá, spojené `ch` proti rozepsanému `ee` je po stránkách, ale je to kresba pod kanonem; za lavicí znaky řady 86 % proti 42 % za holým. Výklady a čísla: `vlna2` předávka controlleru; teorie `lavice_*` v `teorie.toml`.
- **P1 · Spojené `ch` proti rozepsanému `ee` po stránkách: písař, nebo přepisovač?** (z T1 lavice, `bench_shape_page`: z 5,3 / 7,1 / 4,1 nad počet `e`): porovnat ZL s jiným přepisem a s RemoteFoxovým čtením tam, kde je (f66r rozlišuje `(ch)` a `ee`).
- **P1 · Proč má ruka 1 slabší šev** (I214: 0,106 proti 0,22 / 0,24): jiné zařízení, nebo menší vzorek? Šev ruky 1 na stejném počtu tokenů po sekcích (herbář A proti zbytku).
- **P1 · Druhé svědectví po vlně 1:** stránka téže ruky a sekce; popisky s nastavením z prvního písmene (`label_readback`, Fable): ruka 2 pod rozlišením (plant 1 313. z 10 368, 134 jednoslovných řádků), rozhodne plant ruky 4 (669 popisků, v poolu od 26. 10. odpoledne; prošel → zbytek ruky 4, ne → popisky pod rozlišením vůbec); f49v pro pravidlo znak → nastavení. Jiná sekce = nová vlna, ne vyvrácení. Nápisy středu jako osa až ve druhé vlně.

### Z noci 25./26. 10. (P0 vede k přečtení, P1 zúží hledání, P2 kód a pořádek; pohled 26. 10. 08:30)

Směr: kolo je pomůcka, ne generátor kusů textu; RemoteFoxovo čtení z 6. 10. „kolo = abeceda nastavení, střed = transpozice ve slově, malá sada pravidel přepisu“ (`remotefox/remotefox_analyza_kola.md` ř. 249, 1713–1717, 1745, 1885–1913) je jediné čtení kola, kterému data neodporují. Ke kolu musí patřit ještě krok, který maže návaznost slov (1 až 1,3 bitu na slovo, I119).

- **P0 · Kódový plant z rámů kola** (po I204) · hotovo: ✖ (I206); žádný bod mřížky nesedí ve všech 11 sloupcích, rámy kola proti náhodné gramatice nic nenesou (čtvrté „ne“ pro kolo jako materiál); Zipfem podle délky krátká slova s nezávislým rámem. Zákon zkratky bez plantu · hotovo: ✔ jako latina, i s rodinou `a` po glyfech (I207); vylučuje kód s pevným tvarem slova. Jiný tvar než postup (stránka 26. 10.).
- **P0 · Kódová slova s přiřazením jinak než podle délky** (po I206: rám se volí jako pár; I207: zákon zkratky sám nic neříká, s jazykem sdílí rukopis tvar rozdělení délek): častý typ → plný rám, rám podle jádra, rám volený jako dvojice; nová osa a pravidlo úspěchu předem · nikdo na tom nedělá.
- **P0 · Atlas slovo → odkud na kole** (RemoteFox 26. 10.: „vezmeš slova třeba z 66 a koukáš na kolo, odkud musím vzít které věci“) · hotovo: `scripts/wheel_atlas.py`, `data/wheel_atlas_f66r.md`, `data/wheel_atlas_top200.md`. Dál: tahy, které atlas nemá: rám z dvojice značek s jádrem odjinud, počet `e` jako parametr s místem, „pod čím po otočení“ (dva disky), směr zobáčků · nikdo na tom nedělá. Rozklad sám je k postupu slepý (stránka 26. 10.: složit jde cokoli).
- **P0 · Pravidla nad atlasem** (šablony cest sdílené napříč slovy) · ✖ pro celou položku, část, znak a střed (I197); jeden posun řady na stránku ✖ (I198). Jiný tvar než postup (stránka 26. 10.).
- **P0 · Reverse constraint nad atlasem**: neznámá = pravidlo z malé gramatiky jeho tahů, stav = místo na kole po slově, omezení = slova řádku za sebou jedním pravidlem · čeká na tahy, které atlas nemá (šablony ✖).
- **P0 · Inverze substitucí** (RemoteFox 11. 10.) · hotovo: jako záměna písmen ✖ (I194); na místě `v`, `x`, 169–172 kniha píše častěji nic, slabé (I195); `v` jako oddělovač na 14 výskytech nerozhodne. Záměna jednoho znaku je jiný tvar než postup (stránka 26. 10.).
- **P0 · Kolo jako tabulka švu celé** · hotovo: ✖ (I192); I90 s nulou ✔; dvojice značek po směru = švy, 5 z 9 při liftu ≥ 2 (I193).
- **P0 · Kudy mizí návaznost slov** · hotovo, zčásti (I200): vazbu smaže každé přeházení od řádku výš; (A) barva stránky v rámu i jádru, stránka mění jádro mimo rám (I201); (B) záměna po písmenech ✖ (I203), slovo = typ hláskovaný poziční gramatikou (I204) → kódový plant ✖ (I206, výš). (B) a I206 jiný tvar než postup (stránka 26. 10.).
- **P1 · Přepočítat vazbu slov bez okrajových slov řádku** (I208): I162 a závěry ze starého `word_link` / `word_link_check` na řádcích bez prvního a posledního slova.
- **P2 · Lavice: jedna definice** (rozpor `sh` za: 77 % proti 63 % mezi `bench_neighbours` a `bench_shape_page --after`): `bench_shape_page` ať volá `bench_neighbours.occurrences()` / `Occurrence.row_only`, pak přepočítat I215 u `sh`.
- **P2 · Složení dvojlistů do `box.sources`** (`$Q $B $F`; dnes čte `bifolio_page_memory` přes `pages.voynich_pages`, rohatka to nevidí).
- **P2 · Třídová vazba slov** (volitelné, předregistrovat; voynich-24): typy do k = 17 a 9 tříd (Brown), kalibrace na plantu s pevným stavem; plant ≥ 0,2 a rukopis zřetelně míň = mez zase kouše. Až po A23 a popiscích.
- **P1 · Kolik variant na slovo dělají pravidla okrajů** · hotovo, slabé (I196): slovník velikosti slov jazyka s méně tvary než latina.
- **P1 · Umí hrubá síla po programech najít zasazený klíč při 50 / 70 / 85 % cizích kusů?** · hotovo: ✖ (I199); I143, I148, I184 nerozhodnuto.
- **P1 · Síto s podílem cizích kusů do režimu rukopisu** · kontrola neprošla (I205): kept set vybraný jen podle plantů téhož písaře. Dál: kept set i podle specifity; lamač síta `lamac_sito` čte mimo kanon (`t`→`k`, `f`→`p`, `sh` glyf, ZL), opravit před dalším během · nikdo na tom nedělá.
- **P1 · Pokus 28, počet `e` jako nastavení** · hotovo, zavřeno (I202).
- **P1 · Vnější kotvy**: roh f66r ve vyšším rozlišení, `u en mue clef` čtené naslepo, paleograf na číslice f49v · čeká.
- **P2 · Přepočítat staré výsledky nad f66r s jeho čtením** (ze 42 skriptů `f66r_*` jelo 35 nad ZL; teď přes `box.sources`): jen ty, na kterých stojí platný závěr; ostatní označit „nad ZL“ · čeká.
- **P2 · Čtení RemoteFoxe jako výchozí zdroj** všude, kde existuje (`remotefox/cteni/`), a test, který spadne při ZL bez výslovné volby; starší výsledky nad f66r jely nad ZL · čeká na doběhnutí běžících měření.
- **P2 · Architektura po krabičkách** (RemoteFox 26. 10.: „modul, co ostatní jen importují“): zdroje dat, reporting, chaining pater, checkpoint, úloha, kontrola se zasazeným textem (s negativní), rejstříky jako data (rodiny, teorie, TODO, měření a fakta: FAKTA a VLASTNOSTI generované z toml s poli kontrola, zdroj textu, model), zkušební běhy; každá s rozhraním, README a testy · návrh běží.
- **P2 · Archiv starých skriptů a testů, struktura repa** (vstupy / odvozené / výsledky po pokusech / archiv, README v každém adresáři, odkazy přepsat skriptem) · návrh běží.
- **P2 · TODO jako data** (`docs/todo/todo.toml`: priorita, stav, kdo, naposledy viděno; `TODO.md` generovaný; denní průchod) · v návrhu.

### Starší (projde se při převodu na data)

- **Přeměřit po změně čtení kola** (T3, T4, T16): `saly` jedno slovo (8. 10.), `y` místo `a` ve 4. prstenci, `m` místo `g` v 1., `e` na 16. místě řady, `c` 4. prstence a znaku f66r u řádku 70 (11. 10.), `chety` místo `eeety` ve 3. (12. 10.). Dotčené: I61 až I91 (I37, I74, I76, I85, I87; I88/I89 s 0,5 %, 3,5 %, 3,39 bitu; pokusy 26, 27), osm skriptů mimo `f57v_reading.joined()` (`f57v_mark_pairs.py`, `f57v_marks_seam.py`, `f57v_items.py`, `f57v_device.py`, `f57v_wheel.py`, `wheel_alphabet.py`, `owed_tests.py`, `ring_strips.py`), `scribe_transitions.py`, `images/spojeni/`, a šestnáct řádků tabulek na starém čtení korpusu (`docs/pozorovani/audit_verzi_korpusu.md`) přes pět podob. Výpisy v `data/` jsou staré.
- **Projít přepis znovu** (RemoteFox, 9. 10.): 16 míst kola, kde soubor čte jinak než sken; vše stojí na jednom přepisu ZL3b. Opravy jako vrstva v `scripts/corpus.py`; vlastní čtení ze skenu (kolo, sloupce f49v a f66r, popisky); ZL proti Takahashi (v101) a šev s koncovkami na obou; seznam podezřelých míst ze slov mimo `docs/gramatika/` (pokus 9. 10.: 531 z 35 070, skript nezůstal); `z` a další vzácné znaky na skenu. (T2)
- **Složené znaky** (RemoteFox, 11. a 16. 10.): `ckh`, `cth`, `cph`, `cfh` jsou všechny `e` + vysoký znak + `e`, pořadí (`ete`/`eet`/`tee`) otevřené u všech stejně, statistika spíš `tee` (I106). `sh` se chová jako `ch`, ale je nejspíš jiné: lavice s vepsaným `s`, `r` nebo `d` (`ese`/`ees`/`see`, `ere`…, `ede`…); `eye` kniha nepíše, dvojčata `e X e` má jen `s` a `d`, `r` za `e` se píše jako `s` (P51). Proti: `sh` stojí na kole samostatně jako značka. Převod bere všechna čtení jako alternativy (`canon_alphabet.unit_readings`). (T2)
- **Rodina `a`** (P52, `docs/gramatika/rodina_a.md`): jeden znak je rozhodnuto; otevřené: `ain`/`aiin` dva znaky, nebo zvyk písaře (14 až 39 % podle ruky); patří tam běh `e` s koncem `s`, `g`, `b`? (T2)
- **Patka za `o`:** nese `r` (2 185krát) proti `s` (409krát) informaci (slovo před, za, ruka, místo)? `-or`/`-os` na skenu. (T2)
- **Skripty f66r:** `f66r_ring_stretch_of_line.his_lines()` bere znak bez řádku jako další řádek; opravit `f66r_setting_by_sign.py` a `f66r_ring_stretch_of_line.py` před novým během. (T5)
- **Pokus 28:** Počet `e` jako nastavení: změřeno (FAKTA I202). Ne na řádek; ano na stránku, i pro totéž slovo bez `e`; paměť jen na sousední stránku; šifra proti zvyku písaře bez klíče nerozlišitelné. Zavřeno; další jen s klíčem. **Čtení od 4. prstence** (RemoteFox, 11. 10.): jeho `o` a zobáček `v` jako poloha. (T5)
- **Oko RemoteFox na skenu:** f66r: `t`,`o`,195 u řádků 73/74; .65 `ry`/`sy`; `pchchy`; řádek 60 (`air`); 9. znak sloupce (169/170); .58 `okeey`/`okchy`; `cholpchd` .50; háčky `r`/`s` (I79); f49v.38 (`g`/`d`). Kolo: `ar` za 171; `lkeeol`; `oty`+`pchchy`; 3. slovo 3. prstence; „dvojka“ `@192` (f1r.19, f72r3, 4. prstenec 104° až 108°; zatím `r?`); `saii` f67v1.27; f86v6.36/40/42. (T5, T6)
- **Menší pohledy z pokusů 26, 27:** `qo` v kruhu a odstavci téže ruky (f67 až f73, f85/86); smyčka vysokého znaku f72v2.1, f71r.1; `ee` po vysokém znaku po arších; znaky, kterými kniha nepíše, podle míst řady; vnitřní kolo 157° (f66r.50, f86v5.7, f43r.7); řezy 1. a 3. prstence; `daiin otey ofchey`; kruhy f85r2, f86v4; f34v.7, f103r.45, f108v.5, f107v.14; 472 slov s `l` před vysokým znakem; `pydaiin`; f75v, f76r. Pokus 27 bez zápisu ve spisu a řádků FAKTA. (T5)
- **Kolo po hře 8./9. 10.:** roztřídit samostatné znaky podle tvaru; hlouček pod 171 (spis, FAKTA, recenze); druhá poloha 3. prstence (63,5°); kolo jako tabulka švu; prostředek čtvrtiny jako přepínač `k`/`t`, `p`/`f`; znak před řádkem jako šev (f66r 11/16, f76r 3/7). **`v` na vnějším prstenci** (RemoteFox, 9. 10.): vsuvka, špičatější `v` pod `dairal`, nebo hvězdička (`v r` = „cokoliv `-r`“)? Vyříznout všechna `v`, změřit, předem říct, co by `vs`, `v r` vybíraly. (T6)
- **Kolo psané jako ruka 4** (I88, I89): písmo proti rukám 1 a 4 na skenu; text ruky 4 mimo kruhové stránky; slova bez knihy u skupin (12/21 proti 9/18) po rozhodnutí `v`; překreslit `kolo_druh.png`. (T7)
- **Nálezy o kole 7./8. 10. (I61 až I70, I76, I79, I81, I84, I85, I87) bez kontroly a recenze:** shluk vzácných slov proti jinému kruhu; `vor` f3r; čáry u `d`, čára na začátku z inkoustu; spoj prstenců 1 a 3 na jiných kruzích; rodina `o…od`/`l…ol`; směr čtení; obrázek f66r druhým čtenářem; hypotézy 7 až 9; háčky `r`/`s` 4. prstence (oprava `f57v_reading.py`); 169/170, 195/172; dvojice značek a skupiny jako kusy slov testem, který vidí stav; `sa l y` jedno slovo, nebo tři (čtení na RemoteFox); recenze `f57v_quarters.py`, `f57v_words.py`, `f57v_ring_order.py`, `f57v_rewrite_rule.py`, `f57v_reading_direction.py`. (T8)
- **Bucket korpus:** čtení (značka, bucket) v `scripts/corpus.py` a testy stavu nad ním; `machines_rerank.py` a `extreme_corpora.py machines` na bucketu; `table_solver.py --form`; práh 60 % pro `al`, `sal`, `sol`, `sor`; kus lepený dozadu; recenze vrstvy; A11 v `mechanismus.md`. (T9)
- **Šev a vazba:** lamač bez začátků slov (F29) po vrácení prohození nemá recenzi (T10); ruka 1 má nad šev vazbu jen u souseda (F25; z čeho: D18, `chol daiin`?) (T12); nula se švem má držet i místo v řádku (F23, F24, I35) (T14). **Tabulka se stavem** (I36): stav z celé koncovky, délky, místa v řádku; lamač přestavět; lamač tabulkové šifry (F27, F29, F30): tabulka po arších, dvojice písmen, další jazyky, nuly nad 50 %. (T13, T15)

- **Režim F a prostor programů po auditu 25. 10. (I188):** inventář kola pokryje text po jednotkách, programy s pevným výstupem a otočením na stránku nebo slovo jen 0,11 až 0,18 (I140); síto má F jako podíl cizích kusů 0,14 až 0,5 (`sieve_grammar.F_RANGE`), rukopis by podle I140 měl 82 až 89 %; kontrola hrubé síly losuje cizí kusy tak, aby nekolidovaly s tabulkou (`lamac_hruba.py` `chunk_units`). Rozhodnout (RemoteFox): prostor s jednotkou = znak a otočením po písmenu nebo volbou výskytu (teorie `otoceni_po_pismenu`, v hrubé síle nikdy), nebo F 0,8 až 0,9; do té doby nic nového do síta ani hrubé síly. Kontrola síly: plant `replace` F 0,85 bez losování mimo tabulku, jeden shard. Celý audit: předávka controllera `audit_2026-10-25.md`.

Dál v tomhle pořadí:

2. **Znak navíc na začátku řádku** (I34, I48, A35, A23): jen delší kus textu; za kresbou uprostřed řádku totéž; sloupec značek podél kresby, `<->`/`<~>`; oddělit `y`, `d` před `ch`, `sh` od slov na `to-`, `so-`, `ta-`; f49v řádek po řádku. (N2)
3. **Popisky, klíč nad celým slovem** (I28, I29): klíč měnící celé slovo; 20+ lidských párů; recenze `scripts/label_key.py`. (N3)
4. **Tři dluhy:** „koncovka → další jádro“ s nulou držící okraje (A 0,054, B 0,112 místo 0,030, 0,082) a opravit `docs/FAKTA.md`, `mechanismus.md`; perioda po arších (E24, E25) jinak než počítáním slov; vnitřky strojů O, P, W a T1 až T7. (N4)
5. **Konec řádku `-am`** (A30 až A33): záměna, nebo jiná slova? Sousedé, paralely (`docs/gramatika/PARALELY.md`), sken. (N5)
6. **Koncovky měnící strany obliby:** recenze `ending_swap.py`; `aiin`/`ain`; arch H2 ruky 3 (`am` 17 z 34); ruka 2 (6 % v lázních, 22 % jinde). (N6)
7. **Slova psaná jednou** (A36 až A44, P48): „slité“ proti „dlouhé“ (šířka mezer ze skenů, paralely); A40, A41; výklad C. (N7)
8. **Po přepočtu** (`docs/pozorovani/krajni_korpusy.md`): „text beze slov“ bez řetězu řádu 2, P46, pravítko A/B, jazyky (~590), šifra se samosrovnáním do tabulky rozlišujících měr, hesla ve zkratce, šev u šesti jazyků. (N8)
9. **Kola podle f57v** (I32, I33): list jako schéma s obsahem z textu, nebo čtení dávající kolu víc místa; `f`/`p` na 9. místě řady; kam končí ruce; stopa u f49v přeměřit nezávisle. (N9)
10. **List f66r proti kolu** (RemoteFox, 7. 10.): plné rozlišení, sloupec znak po znaku, `dairal`, `saly`, `okees` v knize, uložení f57 a f66 v archu, ruce ze skenu. (N11)

## 1. Korpusy a systém měření

- **Řez se učí i z f57v:** kus `d` jen z 5 míst kola (9,2 % proti 4,3 %, práh 5 %); rozhodnout, zda bez f57v (I88, I89).
- **Další vrstvy korpusu:** počet čárek, pravopis ruky, začátek podle předchozího konce ([korpusy](docs/system/korpusy.md#co-jeste-neni-vrstva)); desetina slov mimo vzorec po řezu (A18); zadní řez a opakovaný řez.
- **Do sady měr:** „co text žádá po zařízení“, dosah švu na vysoký znak (D18), rozsahy z víc kusů (`data/metrics/machines.jsonl`), rozsah pro „slov známých z B“.
- **Míra návaznosti** pro písma se třemi a více tvary (`scripts/todo_scripts.py order`).

## 2. Řádek a jeho začátek

- **Písmeno na začátku řádku:** posun koncovek ruky 3; základ proti popiskům; směr střídání po rukách a oddílech (`scripts/setting_marks.py`); kalibrace „vyhýbá se řádku nad sebou“ na jiných textech.

## 3. Stroje a šifry

- **[Šev](VLASTNOSTI.md#sev-mezi-slovy) za prvním znakem** (D18): srovnávací texty; poslední znak, nebo koncovka; zbytek nad nulou; slovo psané s mezerou.
- **Písmeno na slovo s homofony:** symbol ze tří rysů, výběr podle slova před (`SIFRA.md`); lamač slévání i štěpení písmen (`homophone_solver.py`); lamač přísné záměny na víc textech.
- **Mřížka mimo test periody** (`scripts/grille_test.py`): přední proti přednímu kusu, nad znaky, políčko = kus, velikost po arších.

## 4. Záchytné body zvenku

- **Sloupec f49v a kruh 17 znaků na f57v:** proč místa 1, 4, 9, 12, 15; kde řada začíná vůči postavám; číslice 1 až 5 u sloupce f49v mají tvar jako foliace (RemoteFox 24. 10., okem: pravděpodobně pozdější ruka foliátora, nerozhodnuto; inkoust měřen stejně sytý jako sloupec, `cisla.md`), jistotu dá jen paleograf (`docs/pozorovani/rada_znacek.md`, `skeny_dluhy.md`, `cisla.md`).
- **Herbář v plném rozlišení** (dnes 1 500 bodů v `data/scans/`). **Páry „táž rostlina dvakrát“ od lidí:** 20+ předem. **Popisky ve skutečných rukopisech:** dobové popsané obrázky (v projektu nejsou).
- **„Stav archu“ v literatuře dřív** (Sterneck, Polish a Bowern 2021)? **Tabulka `LINE` ve `scripts/glossary_f66r.py`** podle `data/f66r_sloupce.tsv` (znaky 26, 32).

## 5. Popisky a názvy

- **Popisky na skenech:** 878 z 1 037 (`data/labels/`), druhý čtenář u nejistých; paralela f76r.17 ↔ f83r.24 (čísla řádků, náhodnost); svislá vzdálenost popisku a řádku (f82v) chce souřadnice řádků.
- **Názvy hrubou silou** s volnějším zápisem, rozetami, farmacií a zodiakem proti [jménům rostlin](EXPERIMENTY.md#utok-pres-jmena-rostlin).

## 6. Obrázky očima

- **Herbář stránku po stránce, vztah kresby a textu, jaká kniha to je** (dobové herbáře, lázně; obrázky nejsou), **co je divné, herbář ruky 2 proti jejím lázním.** Pozorování, ne závěry.
- **Vyprávěcí hypotézy z obrázků** (RemoteFox, 5. 10.; I30): další kolo s oříznutými snímky, rolemi a měřitelnou předpovědí; růžice, kosmologické kruhy, farmacie.

## 7. Čísla

- **[Číslovky psané slovy](EXPERIMENTY.md#daji-se-najit-cislovky-psane-slovy):** síla 6 až 13 %; lepší metoda, nebo vzdát.

## 8. Prezentace

- **Vzhled v prohlížeči** nezkontrolován; **kliknutí na obrázek** vede na `data/`; **původ obrázků** doplnit do `IMAGE_ORIGINS` v `scripts/build_site.py` a sken pro 5 obrázků listů 85, 86.
- **Přepis nad skenem:** řádky má 194 z 227 listů (`scripts/line_boxes.py`); chybí f75r, 6 listů se sloupci, 4 v kruhu, 20 bez odstavců; hledač zahazuje krátká slova (`SHORTEST`, `without_margin`), oprava bez délek lokusů; zkouška konců (`line_box_ends.py`) nevidí vybledlá slova (f58r.9, f104v.11, f105r.36); ověřit na telefonu.
- **Odkaz stroj ↔ výsledky** (`mechanismus.md` ↔ `docs/system/vysledky_stroju.md`). **Znak navíc u prvního slova: 24,1 % (A21) proti 18,4 % (A35)** v `docs/FAKTA.md`: proč.

## 9. Údržba

- **`ruff`/`black`** nejsou.
- **Mimo axiom, nedělá se, dokud RemoteFox neřekne** ([archiv](docs/archiv/TODO_2026-10-13.md#ted)): úkoly o tom, zda je to šifra či generátor a zda slova navazují: N1 stroj, kde pravidla padají sama; N10 šev proti jazykům; T11 přeházení slov v řádku (F25, F28); N9 (c) kolo jako návod bez obsahu; oddíl 3: stroj lepící kusy, zdroj vzácných tvarů, obliba archu, kontrola s umělým vstupem, lokalita bez obsahu, M10, návod pro písaře.
- **Otisky mechanismu jako soudce** místo 36 měr (I128): kontrola prošla jen s pevným startem řádku, se startem podle odstavce ne; běh nad vzorkem chybí ([síto se stavem](docs/rodiny/sito_stavove.md)).
- **Page Key (I129): jazykový soudce s prošlou kontrolou** (dnes zasazený klíč nenajde: 5,95 bitu proti 3,06 otevřeného textu).
- **Zbylé 4 testy z auditu** ([studie e](docs/studie/e_audit_testu_lamacu.md)); test 2 hotový jako I127.
- **Otočení per řádek na f66r, v2 a dva zbylé řezy** ([studie c](docs/studie/f66r_c_rotace_per_radek.md); v1 řez 2/3 záporný).
- **Rosetta (I129) na řezech 23+12 / 23+34** (`f66r_stateful_wheel.py --cuts … --second-turn T`): řez 2/3 plným během 0 zásahů; druhý řez × 68 nastavení, napřed cena jednoho kusu.
- **Pevná tichá písmena**: kontrola patra 3 s tichou sadou samohlásek prošla (I132); zbývá nápis f66r bez samohlásek (`uen mue clef` → `n m clf`) a sady `top<N>`.
- **Hrubá síla s3b, po prevword:** indikátor + krok skórem s3b (kontrola prošla, I141; úlohy `data/hruba_s3b_indicator_jobs.txt`); kandidát = rank ≥ +0,15 po vyřazení tabulek, pak π-nula, čtení `cap1` i `cap2` a opakování na druhé půlce rukopisu.
- **Práh pro homofony:** plant s homofony při F 0,8 dává +0,145, těsně pod +0,15 (I143); ověřit na víc programech, než se práh pro rodiny s homofony použije.
- **Hrubá síla s3b, pokrytí 0,2 až 0,4:** hlavní běh žíhá jen programy s pokrytím ≥ 0,4, řídká šifra pod ním je slepá skvrna (kontrola k3 měla 0,27); doplněk `--min-cover 0.2 --max-cover 0.4` (stránka: `data/hruba_s3b_page_cov20to40_jobs.txt`).
- **Hrubá síla s3b, nula z jednoho losu je hlučná** (obchůzky 21. 10. 04:42 a 05:27): zisk úlohy stojí na jednom losu `regrouped_cells`; sd přes losy 0,07 u programů se 3 buňkami a 0,088 i u programu se všemi 16 (latin prevword k0 sh54: úloha +0,163, medián losů +0,021). Kandidáti se proto ověřují `scripts/hruba_s3b_cells_check.py` přes 20 losů (dosud 0 ze 4 nad +0,15). Skóre s3c (nula z úlomků programu, obsazení přesně, K = 5, překryv > 0,25 = neměřitelné; kontroly 12/12, `data/hruba_s3c_check_run.txt`): z 23 kandidátů s3b 21 neměřitelných, 2 kolem nuly; na rukopisu změří page ~71 %, indikátor k0 44 % / k3 73 %, prevword jen ~1 % programů. Rozhodnout: indikátor a komplement za s3c (`data/hruba_s3c_*_jobs.txt`, nezařazené), a pro prevword jiná nula (π-nula míst testuje pravidlo otočení), jinak je prevword neměřitelný. Třetí vada (obchůzka 08:27): žíhání nuly uvízne, losy jsou dvouvrcholové (frm prevword k1 sh93: 13 losů +0,24, 7 kolem 0; program 3,041 bitu, nula se k němu umí dostat), průměr K losů to nespraví → nejlepší los z K nebo delší žíhání nuly; týká se i s3c. Sledovaný `k2 quarter next proj_below + facing prev proj_below` (k1 nahoře v latin, italianmed, mhg) má tytéž dvouvrcholové losy.
- **Krok po řadě, k = 13** (po I146: krok +1 ne): skrytá poloha bere ve všech rukou k = 13, ale nuly švu a místa v řádku trhají řádek, takže nad nimi získá každé k; změřit k = 13 jen pod nulou, která drží šev i řádek (`scripts/seam_row_step.py`).
- **Síto strojů, model písaře** (po I152): patro 3 vyřadí všechny stroje gramatiky na `q` na začátku slova a podílu hapaxů; do gramatiky přidat `q-` jako začátek slova a uzavřenější slovník, pak test dosažitelnosti (dosáhne gramatika hodnot rukopisu vůbec?).
- **Prevring** (I153): kontrola prošla 3 ze 4, rukopis neměří (4 z 1 119 programů); čeká na skóre, které rukopis změří.
- **Síto měření 3 v poolu** (čtenář s jazykem, osy klíče a abecedy, I185 až I187; měření 2 dojelo, žádný přeživší nečte svou ruku, I184): běží osa výstupu od vstupní jednotky `l2u3` (25. 10. ráno 1 496 z 4 666 úloh, stav běhu), za ní `l2u3merge`, pak `l2xd3*`; po doběhu `sieve_pool.py summary --measure 3` a každého přeživšího ověřit luštěním (`sieve_survivor_read.py`, verze 2) se zasazenou kontrolou; co přežije, jde do hrubé síly.
- **Zbytek osy `l2u` (navržený klíč, drop) a `l2uo` (výstup na jiném prstenci):** job soubory hotové (`data/sieve_pool_l2u3*_cut_jobs.txt`, `data/sieve_pool_l2uo3*_cut_jobs.txt`), čeká na rozhodnutí o ceně.
- **Obrácené síto bez klíče** (24. 10., d86192ae, I178): vazba slov jako skóre kontrolou NEPROŠLA (pravý stroj 1. v 0 z 16; řídká čtení cizích strojů nafukují plug-in MI). Při stejném pokrytí je pravý 1. v 6/16 a do 4. místa ve 13/16 — signál slabý, ale je. Netestované záchrany: srovnání při stejném pokrytí; token odolný proti jedné chybné buňce (n-gramy buněk přes hranici slova, třídy nejčastějších slov). Funguje pokrytí (pravý 1. v 10/16 mezi náhodnými) a `cover_x` u víceznakových kusů → levné předsíto (~5 h na l2x) po doladění u jednoznakových. C hotové (~0,14 s/stroj).
- **Doplněk síta l2x: nejdřív vzorek** (23. 10.): pod měřením 2 odhad ~21 dní poolu (I180). Po doběhnutí řezu l2xd pustit náhodný vzorek doplňku (~3 %) a podle přeživších rozhodnout: skoro nic → doplněk zahodit (řez správné stroje nevyhazuje); hodně jiných přeživších → dojet, případně placené stroje. Do té doby doplněk v `pomalu` nebrat celý.
- **Sloupec f49v jako nastavení stroje** (RemoteFox 23. 10.: znaky nalevo od řádků odstavce mohou být explicitně napsané nastavení, nebo číslování/odrážky; obojí se nevylučuje, viz Albertiho indexové písmeno): po sítu vzít přeživší stroje s řidičem `indicator` a každý řádek f49v dešifrovat se znakem sloupce jako nastavením, proti řádkům s přeházenými znaky sloupce; měřit jazykem a `word_link`. Dosavadní „ne“ (I72, I99, I100) je z EVA a jednoduchých modelů kola.
- **Periodický skip jako osa síta** (I172): Rosetta ho od nul neodliší, pilot síta +11,8 % nad šumem jen ze 17 párů (šum 17,6 %); větší pilot, než se osa přidá do prostoru.
- **Čtení zpět jako tvrdá podmínka síta** (I158): ze 23 zasazených strojů síta projde 1 (v kontrole `sieve_pool` 22 z 23 jako značka); v `l2` je řezem s doplňkem, ověřit, že nevyřezává správné stroje s homofony, než se řezem pustí nad větším prostorem. Řez měření 2 měřil čtenáře bez jazyka: jeho „ne“ pro řadu sedmnácti a vstupy ze znaků (I180, I181) neplatí pro čtenáře s jazykem (I186, I187); měření 3 bere práh lmcer ≤ 0,10, hodnota je v záznamu, práh jde dolů bez přepočtu.
- **Vazba slovo → slovo jako standard?** (I162, I163, zkušební míra RemoteFoxe 23. 10.): je slepá ke klíči a všechno dosavadní je `degenerate`; o standardu rozhodnout až po hlášení falešných poplachů z hrubé síly s `wl_*`.
- **Adaptér hrubé síly na programy gramatiky síta**: přeživší síta (patra 1+2, I152) přeložit na programy lamače hrubé síly, ať se hrubá síla pouští jen nad nimi.
- **Přeměřit závěry na vadném hodnocení nebo čtení** (RemoteFox 21. 10.): seznam s prioritami `data/remeasure_audit_2026-10-21.md` (běží), pak přepočty podle priority 1.
- **Programy `first1` / `last1` v hrubé síle** (s3, kontrola napřed): písař vezme z položky jen první nebo poslední znak.
- **Otočení po každém písmenu** (teorie RemoteFoxe) jako pravidlo otáčení hrubé síly, stejnou cestou: kontrola s3, pak rukopis (solver s jedním krokem po znaku slabé, I156).
- **Kostra, patro 2, míra v3:** `k2c23copy4wholernearest` ne (I144); po doběhnutí zbylých dílů malé mřížky souhrn přes zařízení. „Stands out“ u kroku 0 se švem je shoda s nulovými koly na 3 místa (šum plovoucí čárky): v souhrnu k 0 vynechat z verdiktu, nebo dát ostrý okraj.
- **Kostra, skupina `word`:** vnitřní kontrola na zasazeném textu nepřečte nic (bity 0, pokrytí 0; `kostra_unwind.py` ř. 203, 222, 420, 451), takže 298 hotových dílů nic nevylučuje; zjistit proč (tvar zasazeného textu proti `Unwinder(align="coverage")`), než se skupina znovu pustí.
- **Kostra, druhá vlna** (po první vlně _s8, 20. 10.): (1) `data/kostra_p2v2_rest_jobs.txt`: podoba A a skupiny 2, 3, 4, 1 (5 120 úloh; skupinu `word` v něm nechat, dokud nemá kontrolu, která čte); (2) kde něco vystoupí, rozšířit mřížku: kroky 5 až 16 a ostatní, švy s pravděpodobností 0,8 a 0,6, sloučení p/f a r/s (`--folds sent`), q strip jako parametr, 19 nul místo 5; (3) patro 5 (`kostra_anneal`) po opravě skóre v lamac a nové kontrole; (4) patro 1 se jako síto nepoužívá (odřízne ~12 %).
- **Otočení řádku podle značky f66r + krok** (go RemoteFox 14. 10., kód není): první jednotka řádku (indikátor) a poslední znak předchozího slova jsou už v hrubé síle; kus teorie stojí minuty, běh desítky jádro-hodin.
