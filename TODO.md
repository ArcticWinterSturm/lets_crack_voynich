# Co dál

Otevřené úkoly v hustém tvaru; plné znění (varianty, návody, zdůvodnění) je v [archivu](docs/archiv/TODO_2026-10-13.md). „T n“ = n-tá odrážka oddílu [Teď](docs/archiv/TODO_2026-10-13.md#ted) v archivu, „N n“ = číslovaný bod za ní; oddíly 1 až 9 mají v archivu stejné nadpisy (např. [4](docs/archiv/TODO_2026-10-13.md#4-zachytne-body-zvenku)). Hotové pokusy `EXPERIMENTY.md`, změny `ZMENY.md`, hypotézy `HYPOTEZY.md`.

## Kde to stojí

Kolo na f57v je šifrovací pomůcka, text nese obsah, slova na sebe nenavazují (axiomy RemoteFox). Stroj ([remotefox_sifra_zjisteni.md](remotefox_sifra_zjisteni.md), 12. 10.): stav po stránkách, uvnitř řádku pomalý stav a jemné počítadlo, šev; slovo = rám (začátek, koncovka) + jádro (vysoký znak, běh `e`). Klíč je začátek a vysoký znak; kandidáti na obsah: poslední znak, počet `e`, koncovka, nebo jádro jako celek, ne písmeno za slovo (I108). Nejbližší krok: sudoku po stavech (volná záměna glyf → písmeno pro každý stav, společné jazykové skóre) a co nastavuje stránku. Souhrn [KARTA.md](KARTA.md), abeceda [remotefox_abeceda.md](remotefox_abeceda.md).

## Teď

- **Přeměřit po změně čtení kola** (T3, T4, T16): `saly` jedno slovo (8. 10.), `y` místo `a` ve 4. prstenci, `m` místo `g` v 1., `e` na 16. místě řady, `c` 4. prstence a znaku f66r u řádku 70 (11. 10.), `chety` místo `eeety` ve 3. (12. 10.). Dotčené: I61 až I91 (I37, I74, I76, I85, I87; I88/I89 s 0,5 %, 3,5 %, 3,39 bitu; pokusy 26, 27), osm skriptů mimo `f57v_reading.joined()` (`f57v_mark_pairs.py`, `f57v_marks_seam.py`, `f57v_items.py`, `f57v_device.py`, `f57v_wheel.py`, `wheel_alphabet.py`, `owed_tests.py`, `ring_strips.py`), `scribe_transitions.py`, `images/spojeni/`, a šestnáct řádků tabulek na starém čtení korpusu (`docs/pozorovani/audit_verzi_korpusu.md`) přes pět podob. Výpisy v `data/` jsou staré.
- **Projít přepis znovu** (RemoteFox, 9. 10.): 16 míst kola, kde soubor čte jinak než sken; vše stojí na jednom přepisu ZL3b. Opravy jako vrstva v `scripts/corpus.py`; vlastní čtení ze skenu (kolo, sloupce f49v a f66r, popisky); ZL proti Takahashi (v101) a šev s koncovkami na obou; seznam podezřelých míst ze slov mimo `docs/gramatika/` (pokus 9. 10.: 531 z 35 070, skript nezůstal); `z` a další vzácné znaky na skenu. (T2)
- **Složené znaky** (RemoteFox, 11. a 16. 10.): `ckh`, `cth`, `cph`, `cfh` jsou všechny `e` + vysoký znak + `e`, pořadí (`ete`/`eet`/`tee`) otevřené u všech stejně, statistika spíš `tee` (I106). `sh` se chová jako `ch`, ale je nejspíš jiné: lavice s vepsaným `s`, `r` nebo `d` (`ese`/`ees`/`see`, `ere`…, `ede`…); `eye` kniha nepíše, dvojčata `e X e` má jen `s` a `d`, `r` za `e` se píše jako `s` (P51). Proti: `sh` stojí na kole samostatně jako značka. Lamače mají brát obojí jako parametr čtení. (T2)
- **Rodina `a`** (P52, `docs/gramatika/rodina_a.md`): jeden znak je rozhodnuto; otevřené: `ain`/`aiin` dva znaky, nebo zvyk písaře (14 až 39 % podle ruky); patří tam běh `e` s koncem `s`, `g`, `b`? (T2)
- **Patka za `o`:** nese `r` (2 185krát) proti `s` (409krát) informaci (slovo před, za, ruka, místo)? `-or`/`-os` na skenu. (T2)
- **Skripty f66r:** `f66r_ring_stretch_of_line.his_lines()` bere znak bez řádku jako další řádek; opravit `f66r_setting_by_sign.py` a `f66r_ring_stretch_of_line.py` před novým během. (T5)
- **Pokus 28, `e` jako nastavení** (počet `e` jako krok; další natočení oběma směry); kontrola vyšla jen na 5 %, chce silnější míru. **Inverze substitucí** (RemoteFox, 11. 10.): co na kole stojí a kniha nepíše (slova u skupin, `v`, 169 až 172, `d`/`r` před vysokým znakem) a co za to stojí v textu. **Čtení od 4. prstence** (RemoteFox, 11. 10.): jeho `o` a zobáček `v` jako poloha. (T5)
- **Oko RemoteFox na skenu:** f66r: `t`,`o`,195 u řádků 73/74; .65 `ry`/`sy`; `pchchy`; řádek 60 (`air`); 9. znak sloupce (169/170); .58 `okeey`/`okchy`; `cholpchd` .50; háčky `r`/`s` (I79); f49v.38 (`g`/`d`). Kolo: `ar` za 171; `kedar`/`tedar` (hypotézy 6, 9, 12; měnit `f57v_reading.py` jen na její pokyn); `lkeeol`; `oty`+`pchchy`; 3. slovo 3. prstence; „dvojka“ `@192` (f1r.19, f72r3, 4. prstenec 104° až 108°; zatím `r?`); `saii` f67v1.27; f86v6.36/40/42. (T5, T6)
- **Bloky f66r z přepisu RemoteFox** (`salf`, `raral`, `d` nad `saly`, `f` nad `fary` rozhodne ona), pak znovu zmrazené lamače, odchylky začátku od tabulky švu (62 z 260), `-edy`/`-ey` podle bloku, skupina značek jako konec slova (13 z 15), tvar z konce řádku podle znaku na okraji (11 z 20 proti 0 z 38; `t`, `aiir` po blocích), hranice kopií řady. `f66r_wheel_match.groups_of_signs` bere nejbližší znak, ne řádek. (T5)
- **Menší pohledy z pokusů 26, 27:** `qo` v kruhu a odstavci téže ruky (f67 až f73, f85/86); smyčka vysokého znaku f72v2.1, f71r.1; `ee` po vysokém znaku po arších; znaky, kterými kniha nepíše, podle míst řady; vnitřní kolo 157° (f66r.50, f86v5.7, f43r.7); řezy 1. a 3. prstence; `daiin otey ofchey`; kruhy f85r2, f86v4; f34v.7, f103r.45, f108v.5, f107v.14; 472 slov s `l` před vysokým znakem; `pydaiin`; f75v, f76r. Pokus 27 bez zápisu ve spisu a řádků FAKTA. (T5)
- **Kolo po hře 8./9. 10.:** roztřídit samostatné znaky podle tvaru; hlouček pod 171 (spis, FAKTA, recenze); druhá poloha 3. prstence (63,5°); kolo jako tabulka švu; prostředek čtvrtiny jako přepínač `k`/`t`, `p`/`f`; znak před řádkem jako šev (f66r 11/16, f76r 3/7). **`v` na vnějším prstenci** (RemoteFox, 9. 10.): vsuvka, špičatější `v` pod `dairal`, nebo hvězdička (`v r` = „cokoliv `-r`“)? Vyříznout všechna `v`, změřit, předem říct, co by `vs`, `v r` vybíraly. (T6)
- **Kolo psané jako ruka 4** (I88, I89): písmo proti rukám 1 a 4 na skenu; text ruky 4 mimo kruhové stránky; slova bez knihy u skupin (12/21 proti 9/18) po rozhodnutí `v`; překreslit `kolo_druh.png`. (T7)
- **Nálezy o kole 7./8. 10. (I61 až I70, I76, I79, I81, I84, I85, I87) bez kontroly a recenze:** shluk vzácných slov proti jinému kruhu; `vor` f3r; čáry u `d`, čára na začátku z inkoustu; spoj prstenců 1 a 3 na jiných kruzích; rodina `o…od`/`l…ol`; směr čtení; obrázek f66r druhým čtenářem; hypotézy 7 až 9; háčky `r`/`s` 4. prstence (oprava `f57v_reading.py`); 169/170, 195/172; dvojice značek a skupiny jako kusy slov testem, který vidí stav; `sa l y` jedno slovo, nebo tři (čtení na RemoteFox); recenze `f57v_quarters.py`, `f57v_words.py`, `f57v_ring_order.py`, `f57v_rewrite_rule.py`, `f57v_reading_direction.py`. (T8)
- **Bucket korpus:** čtení (značka, bucket) v `scripts/corpus.py` a testy stavu nad ním; `machines_rerank.py` a `extreme_corpora.py machines` na bucketu; `table_solver.py --form`; práh 60 % pro `al`, `sal`, `sol`, `sor`; kus lepený dozadu; recenze vrstvy; A11 v `mechanismus.md`. (T9)
- **Šev a vazba:** lamač bez začátků slov (F29) po vrácení prohození nemá recenzi (T10); ruka 1 má nad šev vazbu jen u souseda (F25; z čeho: D18, `chol daiin`?) (T12); nula se švem má držet i místo v řádku (F23, F24, I35) (T14). **Tabulka se stavem** (I36): stav z celé koncovky, délky, místa v řádku; lamač přestavět; lamač tabulkové šifry (F27, F29, F30): tabulka po arších, dvojice písmen, další jazyky, nuly nad 50 %. (T13, T15)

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

- **Sloupec f49v a kruh 17 znaků na f57v:** proč místa 1, 4, 9, 12, 15; kde řada začíná vůči postavám; kdo a kdy psal číslice 1 až 5 (`docs/pozorovani/rada_znacek.md`, `skeny_dluhy.md`, `cisla.md`). Stáří číslic: literatura nebo paleograf.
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

- **`.venv` v Syncthingu** (věc RemoteFox); **konfliktní kopie po `clean_sync.py`** ručně; **`ruff`/`black`** nejsou.
- **Mimo axiom, nedělá se, dokud RemoteFox neřekne** ([archiv](docs/archiv/TODO_2026-10-13.md#ted)): úkoly o tom, zda je to šifra či generátor a zda slova navazují: N1 stroj, kde pravidla padají sama; N10 šev proti jazykům; T11 přeházení slov v řádku (F25, F28); N9 (c) kolo jako návod bez obsahu; oddíl 3: stroj lepící kusy, zdroj vzácných tvarů, obliba archu, kontrola s umělým vstupem, lokalita bez obsahu, M10, návod pro písaře.
- **Lamač, fronta (16. 10., 03:10), pořadí od nejkratšího:** teorie `o2_v13_page` a `o2_v13_pageline` pro zbylých 8 jazyků (512 kusů, ~1 h; verdikty zapsat jako I123, pak `--put-aside`) → síto v2 dopočet (řez 2/3 z 58 %, dva řezy čekají, ~1 den; pak souhrn I122 pro v2) → hrubá síla.
- **Kolo-assembly (RemoteFox 16. 10., 03:30; po žebříku reverzního solveru):** jedna instrukční sada (~15 instrukcí: start kruh, skoky, opisy, `rotate`, stav `rotate_after word|line|page`, `rotate_by first_word|prev_glyph|f66r_sign`, `counter`, volba homofonu, `subst`, `reverse`, `swap`), program ≤ 10 řádků = hypotéza čitelná slovy; hledání nad programy (žíhání/mutace) s tvrdou bránou (zasazená šifra zpět) a cenou za délku. **Brány z žebříku jako gramatika** (RemoteFox 03:40): každý stupeň žebříku dává řádek „tahle instrukce musí / nesmí“ (stupeň 1: jeden recept nenapíše 22 % slov → program musí přepínat recept nebo přepisovat; kontrola: recepty píšící jednotlivé glyfy nechají všech 17 otočení → `rotate_*` jen s víceglyfovým opisem; stupeň 4 s kánonem: strop slovníku 100 %, `subst`/`reverse` tím pádem nic nevynucuje). **Dvě míry a obojí hledání** (03:50): rozsekatelnost (žebřík; stojí na předpokladu opisování položek) i dopředná statistika síta (36 měr; bez toho předpokladu, ale stav nevidí); brány platí jen pro první. Hledání bez bran pustit vedle hledání s branami: program, který bránu porušuje a na rukopisu proti nulám drží, znamená špatnou bránu nebo přefitování. Když žebřík neodskočí od nul na žádném stupni, rozsekatelnost odložit jako míru, ne ctít jako gramatiku; pak assembly jen s dopřednou mírou. **Žebřík (brána) i běh z poolu (I126, 144 střípků 3a) vyšly ne na každém stupni, assembly tedy bere jen dopřednou míru.**
- **Síto, dvě opravy k nasazení s pauzou po doběhnutí v2:** (1) slučovat volné tvary i na straně šifry (`encipher`, `corpus.glyphs_of(piece, True)` místo `GLYPHS.findall`), dnes jen rukopis; (2) brána proti rukopisu: ukázat, jestli vůbec nějaká šifra francouzštiny kolem padne do rozsahu rukopisu (zasazená dává 3 až 5/36 jako nula, `--plant` měří proti sobě). Dokud (2) není, verdikty síta říkají „žádný program z 743 tisíc“, ne „kolo ne“.
- **Tři nápady RemoteFox k f66r (16. 10. 2026, ~05:00, „ze sprchy“), zatím jen zapsané, ráno připomenout:**
  - **(a) Nápis dole na f66r, který vypadá latinsky** (vlastní teorie v `remotefox/`): lamač, který zkouší všechny konfigurace kola a znaků a hledá tu, pod kterou z toho nápisu vyleze voynichský nápis kus nad ním. Zapsat návrh, pak go.
  - **(b) f66r, „stejný text dvakrát“** (pravděpodobně nevyjde, ale zkusit): u každého slova předpokládat tutéž větu zakódovanou dvěma různými písmeny/kruhy. Constraint solver: **(b1)** stejná konfigurace pro obě verze, do ní jedna věta, na konci detektor jazyka; když jedno není jazyk, není ani druhé, netřeba testovat dál. **(b2)** chytřejší: vzít 20 tisíc francouzských slov a hrubou silou najít konfiguraci, pod kterou z jednoho voynichského slova vyleze slovo ze seznamu; tutéž konfiguraci nakrmit druhému kruhu/druhé verzi a kontrolovat, že i z ní vyleze slovo ze seznamu; když ne, další slovo.
  - **(c) f66r, hrubá síla jen na tuhle stránku:** stejný princip, stejná pravidla pro všechny řádky (když zrcadlo u jedné věty, tak u všech; mapování na písmena pro všechny stejné, včetně homofonů), ale **každý řádek může mít jinou počáteční rotaci**, zkusit všechny. Pravidla jsou pokaždé stejná, liší se konfigurace. Když jeden řádek vyjde jako garbage, celou kombinaci zahodit.
  - **(d) Bytecode stroj pro kolo** v C/Rustu/čemkoli na zrychlení, a k němu assembly (bod „Kolo-assembly“) na testování hrubou silou, jestli z toho leze text.
  - **(e) Máme dost testů, že lamače, síta a solvery opravdu fungují a něco vracejí?** Audit pokrytí: zasazený signál se vrátí, nula drží, výstup není prázdný.
  - **Studie proveditelnosti hotové (16. 10., 05:30), nic nepuštěno:** [a nápis](docs/studie/f66r_a_latinsky_napis.md) (v modelu písmeno = položka nevyjde pro žádný program; PoC jen s homofony, ~25 jádro-h), [b dvakrát](docs/studie/f66r_b_stejny_text_dvakrat.md) (ne: pod mezí určitosti, pokus 24 už testoval), [c rotace per řádek](docs/studie/f66r_c_rotace_per_radek.md) (v1 řez 2/3 záporný: žádný recept nepřežije všech 32 řádků f66r, nula prstenců totéž; otevřené v2 a dva řezy), [d bytecode](docs/studie/d_bytecode_stroj_kola.md) (kolo nekompilovat; zapamatovat `Wheel.run` + NumPy = síto 2,4×; žíhání v C 50 až 100×), [e audit testů](docs/studie/e_audit_testu_lamacu.md) (zasazený signál testem doložen jen u reverzního solveru a detektoru jazyka; hrubá síla bez kontroly; síto `--plant` sebereferenční; 5 chybějících testů se specifikací).
- **Hrubá síla jen nad programy, které síto pustí nad nulu** (RemoteFox 15. 10.): 1 440 střípků naslepo nad v2 zrušit, místo nich seznam v1 nad nulou (29 298, `wheel_programs_list_v1_nad_nulou.jsonl`) + v2 nad nulou po doběhnutí síta; 392 s na program, 1 až 3,5 dne.
- **Pravidla per řádek, stavový lamač** (go RemoteFox 14. 10., kód není): otočení řádku jako funkce prvního slova / posledního glyfu předchozího řádku / značky f66r + krok; kus teorie stojí minuty, běh desítky jádro-hodin.
- **Síto i pro další jazyky** (dnes jen ofr; 111 859 × 3,2 s ≈ 100 jádro-hodin na jazyk a řez): teprve pak hrubá síla v těch jazycích, jinak 65 dní naslepo.
