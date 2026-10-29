# Závěry k přeměření (audit 21. 10. 2026)

Zdroj: `docs/FAKTA.md`, `docs/distributed/rodiny/README.md`, `docs/distributed/rodiny/rodiny.toml`, `remotefox/remotefox_sifra_zjisteni.md`, `docs/archiv/KARTA_2026-10-29.md` (Vyloučeno), audit převodu 19. 10., stav hrubé síly 21. 10. ~03:00. Fronta nekontrolována; „zařazeno“ a „čeká“ jsou podle zápisů z 21. 10. ~03:00. Nic nepřepočítáno.

Vady (zkratky ve sloupci „vada“):

- **s2**: skóre s2 hrubé síly nevidí částečnou šifru (I140).
- **s3**: nula s3 `regrouped_cells` nedrží obsazení buněk (N26, opraveno jako s3b).
- **plant**: zasazený text ve tvaru „word“, 18,7 glyfu na slovo proti 4,5 v rukopisu (kontroly hrubé síly do 20. 10.); u kostry 5,8 proti 3,55 znaku.
- **čtení**: rukopis čtený před kanonem. `t`→`k`, `f`→`p`, lavice s `t` → `k e e`, lavice se znakem `s`/`r`/`d` jedním čtením na knihu nebo jako jeden glyf, `ee` jako jeden glyf, rodina `a` řezaná na `a`, `i`, `n`, načatá lavice (holé `c`) jako `e`, `corpus` `merged`, `lines.GLYPHS` nad EVA.
- **lamač15**: kontrola lamače kola do 15. 10. (kvóta zahazování, bez prohození dvou písmen).
- **nula**: nula nedrží šev, místo v řádku nebo stránku.

Priorita: 1 přímo blokuje luštění (rodina hrubé síly nebo lamač, jehož „ne“ zavírá směr), 2 podpůrné, 3 jen tvar textu.

## Priorita 1

| # | kód / rodina | co tvrdí | vada | stav | cena přepočtu |
|---|---|---|---|---|---|
| 1 | `hruba_ind_*` (12 rodin: krok k0 až k3, km1, km2, ± rev), I140 | indikátor + krok: nejlépe +0,16 nad čtením bez kola, nic | s2, plant | rodiny `old`, přepočet s3b **nezařazen**, chybí řídká kontrola (nula na začátku řádku mění otočení) | `lamac_hruba.py` umí (`s3b`, `--null-text shuffled`, `--plant-shape manuscript`); napřed 2 až 4 řídké kontroly indikátoru, pak generátor jobů jako u prevword. Plán 20. 10.: ~3 400 úloh, ≥ 13 h; při 12 rodinách × 9 jazyků × 100 jako u prevword až ~10 800 úloh, ~45 h (odhad, ~2× prevword) |
| 2 | `hruba_s3_prevword_*` (6 rodin), I141 | předchozí slovo nastavuje otočení; s2 verze nic (+0,19, čtení šum) | nula: `nsh` míchá slova přes řádky, šev mezi slovy zmizí, takže prevword dostane šev zadarmo (20. 10. 23:41: ohon z 6,4 až 7,3 = artefakt); π-nula je až ve 2. stupni | zařazeno 5 454 úloh (~22 h) | stupeň 1 nechat; každého kandidáta nad rank +0,15 přes π-nulu (20 losů, script existuje); nula, která drží šev, už ve stupni 1 by znamenala přepsat `--null-text` (permutace otočení mezi slovy se stejnou poslední jednotkou) |
| 3 | `hruba_s3_page`, I141 | otočení na stránku: s2 verze nic (+0,125) | s2 (stará), u s3b pokrytí < 0,4 bez žíhání | běží, ~744 úloh čeká | dojede samo; komplement pokrytí 0,2 až 0,4 ~17 h (viz ř. 5) |
| 4 | rozhodnutí 20. 10. „řadit bez homofonů (`cap1`), `cap2` jen u kandidátů“ | `cap2` u otočení na stránku +0,111 < `cap1` +0,125 | s2: obě čísla jsou ze slepého skóre | celý přepočet s3b jede jen `cap1` | 1 až 2 zkušební běhy: plant `cap2` ve tvaru rukopisu, s3b, otočení na stránku; neprojde-li `cap1` → `cap2` rodiny znovu (~910 úloh na rodinu stránky) |
| 5 | prefiltr `--min-cover 0,4` v s3b | programy pod pokrytím 0,4 se nežíhají | stanoven na s3 se špatnou nulou (20. 10. ~22:00); plant k3 s pokrytím 0,27 jím neprojde | komplement čeká (rozhodnutí RemoteFoxe u prevword) | `--min-cover 0.2 --max-cover 0.4` existuje; ~49 s/program: stránka ~17 h, prevword ~4 dny |
| 6 | I120 | hrubá síla 14.–15. 10. a stroj teorie: kolo nečte líp než žádné kolo | lamač15, s2, plant | staženo do přepočtu; nahrazuje ho ř. 1 až 3 | nic navíc |
| 7 | N26 | s3: rukopis diff medián +0,006, kontroly rank 1 | s3 | staženo; kontroly s3b hotové (I141), rukopis běží (ř. 2, 3) | nic navíc |
| 8 | `kostra_p2v3_s8_g24` | patro 2 kostry, míra v3 (bity na rozsekané písmeno proti zamíchaným slovům, bez brány 0,5) | nula: slova zamíchaná přes řádky nedrží šev ani místo v řádku (rozdíl proti zamíchaným kolům to zčásti vyruší, neověřeno); plant 5,8 proti 3,55 znaku na slovo, kontrola snazší | zařazeno 427 dílů, kontroly F 0 a F 0,25 prošly | běží; pro nulu se švem přepsat nulu v `kostra_unwind.py --measure v3` na `order_beyond_seam.seam_shuffle` / `null_readings.permuted`, plant s délkami slov rukopisu; díl ~15 min x86 / ~45 min Pi (odhad, ověřit), celkem ~5 h |
| 9 | I142, N19 | patro 2, malá mřížka, skupina 2 až 4: nic měřitelného (pokrytí ≤ 0,4665 < 0,5) | míra v2 s branou pokrytí 0,5, která vylučuje právě částečnou šifru | nahrazeno ř. 8 | nic navíc |
| 10 | `kostra_p3v2_s8_g24`, `kostra_p3v2_s8` (rejstřík `reads`) | patro 3 čte latinku z checkpointů patra 2 | stojí na p2v2 (ř. 9): patro 2 nic nezměřilo, patro 3 nemá co číst | job soubory `data/kostra_p3v2_jobs.txt` ve v2 | přegenerovat patro 3 z checkpointů p2v3 (generátor jobů; cena jako patro 2) |
| 11 | `kostra_p2v2_rest_jobs.txt` (druhá vlna, rejstřík `kostra_p2v2_s8` `reads`) | podoba A a skupiny 2, 3, 4, 1 | míra v2 (ř. 9) | čeká, nezařazeno | přegenerovat ve v3; 5 120 dílů ≈ 12× první vlna v3, ~60 h (odhad) |
| 12 | kostra, skupina `word` (298 dílů) | nic | vnitřní kontrola na zasazeném textu nepřečte nic (bity 0, pokrytí 0), díly nic nevylučují | čeká na opravu kontroly (`TODO.md`) | najít příčinu v `kostra_unwind.py` ř. 203, 222, 420, 451 (tvar plantu proti `Unwinder(align="coverage")`), pak díly znovu |
| 13 | I130, I131, `kostra_p4s` | kostra nesloží nápis f66r: 0 z 2 950 272 konfigurací (300 čtení), 0 z 11 801 088 (písmeno po písmenu); substituční tabulka „se počítá“ | čtení: cíl přes `fingerprints.piece_glyphs` (rodina `a` řezaná, takže `daiin` = `d a i n`; lavice s vysokým znakem jen `kee`; lavice se znakem `s`/`r`/`d` jako glyf); kusy kola tehdy ve stejném čtení; `kostra_inscription_subst.py` přes `to_alphabet` | hotové 17.–18. 10., přepočet nezařazen; `kostra_p4s` v rejstříku `old`, výsledek nikde | `kostra_inscription.target_words` a `kostra_inscription_subst` přepnout na `fp.piece_readings(..., alphabet="units")` jako `kostra.Device.piece`; běh stejně velký jako 17.–18. 10. (dobu z dokumentů nevyčtu) |
| 14 | I123 | stroj podle teorie v 10 jazycích: ne (frm `page` nerozhodnuto) | čtení: `lamac.lines_of` + `lines.GLYPHS` nad EVA (`ee` a lavice jako glyfy, lavice se znakem `s`/`r`/`d` jako glyf, rodina `a` řezaná, načatá lavice jako znak) | hotové 15.–16. 10., kontrola prošla po opravě lamač15 | `kolo.WheelJob` bere jeden řetěz znaků, alternativy po výskytu nemá → přepsat vstup; nebo ověřit, že programy teorie („řada → políčko pod ním → průmět prstence 3“, `o2_v13`) stojí v seznamu hrubé síly, a nechat verdikt na ř. 3 (otočení na stránku + řádek = `pageline`) (hypotéza) |
| 15 | I125, I126 | reverzní solver: slova řádku se jedním otočením nesloží líp než zpřeházená; žebřík volnosti se neodlepí | čtení: `corpus` `merged` (`t`→`k`, lavice se `s`/`r`/`d` → `ee`), lavice s `t`/`f` sloučené do `k`/`p` (`BENCH_GALLOWS`); jedno nevysvětlené slovo zabije řádek (čeká 100 % rozsekání); plant plného pokrytí | hotové, rejstřík `solver` `old`; v plánu 19. 10. „přepočítává se“, ve frontě nic | přepsat vstup na `fp.readings(alphabet="units")`, plant tvaru rukopisu s nulami a kritérium (podíl rozsekaných slov proti nule místo celého řádku) = nový model; 144 střípků |
| 16 | I116 | kolo jako tabulka pravidel po úhlu text jazyku nepřiblíží | lamač15 (13. 10. přes `lamac_kolo`, bez prohození, se starou kvótou); kontrola se zasazeným textem není; čtení `lines.GLYPHS` nad EVA | hotové, rodina `kolo_pravidla` „ne“ | `wheel_table_rules.py` s dnešním `lamac_kolo` + zasazená kontrola + vstup v jednotkách; 250 řádků × 150 000 tahů, malé |
| 17 | I109, I93 | řada jako abeceda s otáčením f66r ani ruku 1 nečte (7 040 kombinací) | čtení: `lines.GLYPHS` nad EVA | hotové, rodina `rada_abeceda` „ne“ | `wheel_brute.py`, `f66r_wheel_alphabet.py`: vstup na jednotky s alternativami; 7 040 hypotéz, malé |
| 18 | I100 | „nastav kolo podle znaku a čti“ nevyrábí slovo vedle znaku (825 teorií) | čtení: slova přes `extra_letter.read` a `lines.GLYPHS` nad EVA | hotové, rodina `nastaveni_znakem` „ne“ | `wheel_pair_solver.py`: vstup na jednotky; 825 teorií, malé |
| 19 | I113, I115, I117 | klíč podle stavu (třída, část řádku, znak před, místo ve slově, stránka) text nečte | čtení: lavice a `ee` jako znaky, lavice se znakem `s`/`r`/`d` jeden znak (s volným klíčem 0 až 3 písmena skoro nadmnožina, dopad malý); bez prohození dvou písmen (oprava 7abc7bee jen v `lamac_kolo`; kontroly vrací 18 až 49 % písmen, prošly na bitech) | hotové 13. 10. | `lamac.py`: tah prohození jako `lamac_kolo` + vstup v jednotkách; běhy 13. 10. byly hodiny na Pi |
| 20 | I121 | jádro slova jako písmeno ani slabika text nečte | čtení: `lines.GLYPHS` + `word_parts` nad EVA (jádro s `ee` a lavicí jako glyfem; u záměny jádro → písmena hlavně přejmenování typů, dopad malý) | hotové 14.–15. 10., kontrola prošla v 15 z 20 | `lamac_jadro.py`: `word_parts` nad jednotkami; 20 běhů |

## Priorita 2

| # | kód / rodina | co tvrdí | vada | stav | cena přepočtu |
|---|---|---|---|---|---|
| 21 | `hruba_plant`, `hruba_plant_ind`, `hruba_plant_prevword` (rejstřík `control`, „FOUND, rank 1“); README rodin („rank 1 zhruba z 50 v 9 jazycích, `cap1` 16 až 19 z 19“); `remotefox_sifra_zjisteni.md` e) | hrubá síla pravý program pozná | plant, s2 | nahrazeno kontrolami s3b ve tvaru rukopisu (I141) | nic; texty přepsat na I141 |
| 22 | I139 | kontroly pater kostry v jednotkách: patro 1 13/13, patro 2 13/13, patro 3 10/13 | plant 5,8 proti 3,55 znaku na slovo (snazší než rukopis) | hotové | plant s délkami slov rukopisu v `kostra_unwind.py`, 13 větví |
| 23 | I132 | patro 3 pozná latinku bez samohlásek jen s tichou sadou | plant jako ř. 22 | hotové | jako ř. 22 |
| 24 | kostra patro 0 (`kostra.md`) | celé slovo otevřeného textu jako jednotka na slovo knihy odříznuté (120 rodin) | čtení před 20. 10. (lavice se znakem glyf, jen `kee`, rodina `a` řezaná), tabulka švu v EVA | hotové | mimo axiom (slovo se skládá z kroků kola), nepřepočítávat |
| 25 | I90, D18 | tabulka švu a skupiny značek; vysoký znak po `-y`/`-n` (drží ho nuly) | čtení: v EVA; v jednotkách je konec `-ain`/`-air`/`-al`/`-am` jedna jednotka rodiny `a`, ne `-n`/`-r`/`-l`/`-m`, začátek `ee`/lavice začíná `e` nebo `s`/`r`/`d` | hotové | skill: „nepočítat znovu“ → rozhodne RemoteFox; prevword v hrubé síle čte poslední jednotku už v jednotkách |
| 26 | B1, B2 | `k`/`t`, `p`/`f`, lavice s `k`/`t`, `ee`/lavice se znakem `s` jsou volné varianty, volbu nic nepředpoví | zdroj sloučení ve čtení; vyvrací I96 (`t` přibývá po řádku), I106, I107 a kanon | hotové | nepřepočítávat; návrh do N |
| 27 | B4 | počet čárek `i` (`ain`/`aiin`) je zvyk písaře | zdroj sloučení běhů `i`; proti P29 (u rukou 2 a 3 jde s archem) | hotové | nepřepočítávat; v luštičích parametr |
| 28 | I36 | tabulka otáčená švem v textu rukou 2 a 3 není | čtení (pět podob EVA); měří vazbu přes dvě slova | hotové | rozhodne ř. 2 (prevword s3b) |
| 29 | I75, I80, I81 | šev není krok po prstenci ani dva prstence pootočené proti sobě (od 7 až 20 % slov) | čtení (EVA) | hotové | rozhodne ř. 2 a ř. 8 |
| 30 | I91 | nastavení vlastní řádku u rukou 2 a 3 není, pokud řídí polovinu slov a víc | čtení (EVA); při turn_cover 0,14 až 0,19 test nevidí | hotové | rozhodne ř. 3 (`pageline`) |
| 31 | I95, I101 | čtvrtina kola jako stav tažený slovy před je místo v řádku; přechodový graf středu není krok | čtení (třídy přes `ee` jako glyf, `t`/`k`) | hotové, KARTA Vyloučeno | `quarter_walk*.py`, `quarter_graph_walk.py` na jednotkách; malé |
| 32 | I99, I104 | znak před řádkem neříká nic o řádku (f49v, f76r, f66r) | čtení (EVA); měří přímé četnosti, ne šifru | hotové, KARTA Vyloučeno | rozhodne ř. 1 (indikátor s3b) |
| 33 | A23, A24, H17 | klíč posouvaný po slovech, řádcích, stránkách, arších nad koncovkami a jádry není | čtení (EVA) | hotové, KARTA Vyloučeno | rozhodne ř. 3 (otočení na stránku) |
| 34 | I92, I97, I98, I102 | sloupec f66r, střed kola, prstence, 126 kruhů a popisků nejsou jazyk přepsaný znak za písmeno | čtení: `lines.GLYPHS` nad EVA (rodina `a` řezaná, `ee` a lavice glyfy); jen záměna 1:1 | hotové, KARTA Vyloučeno | `substitution_climb.py`, `f66r_wheel_languages.py`, `f66r_column_languages.py`, `f57v_centre_languages.py` na jednotkách; malé |
| 35 | I108 | nevázaná část slova (proud koncovek, počtu `e`, jádra) nenese jazyk jako písmeno na slovo | čtení: `lines.GLYPHS` + `word_parts` nad EVA | hotové | `content_stream_climb.py` na jednotkách; 8 jazyků, žíhání |
| 36 | I114 | páry značek jako přepisovací pravidla nedávají slova knihy častěji než náhodné páry | čtení: syrový EVA („nothing merged“) | hotové, rodina `kolo_pravidla` „ne“ | `wheel_pair_rules.py` na jednotkách; malé |
| 37 | L, přísná záměna (KARTA Vyloučeno ř. 1) | lamač rozlomí 463 textů, rukopis ne | čtení (EVA); N12 už zúžilo na záměnu 1:1 se slovními mezerami | hotové | mimo kolo, nepřepočítávat |

## Priorita 3 (tvar textu; RemoteFox měření tvaru a brány ukončil 19. 10., nepouštět)

| # | kód / rodina | co tvrdí | vada | stav | cena přepočtu |
|---|---|---|---|---|---|
| 38 | I122, I127 (`sito`) | kolo bez stavu (písmeno = položka) z francouzštiny text tvaru rukopisu nevyrobí | čtení: `canon_alphabet.to_wheel` (`t`→`k`, lavice s `t` → `k e e`, lavice se znakem jedním čtením na knihu, rodina `a` řezaná) | zastaveno 19. 10.; KARTA a `remotefox_sifra_zjisteni.md` ho dál vedou jako zavřený směr, ale týž směr dešifrováním zkouší ř. 3 | nepouštět |
| 39 | I124 (`homofonni_sito`) | homofony síto nepřekonají | čtení jako ř. 38 | hotové | nepouštět |
| 40 | I128 (`sito_stavove`) | síto se stavem slabé | čtení: `fingerprints.to_alphabet` (lavice se znakem glyf, jen `kee`) | hotové | nepouštět |
| 41 | N20, N21, N22, N24, N25 | brány a testy tvaru (I133 až I135, I137, I138) | čtení, část slova jako jedna položka | staženo, čeká; RemoteFox větev ukončil | nepouštět |
| 42 | N23 | slotový stroj nedosáhne tvaru rukopisu (I136) | čtení (`merged`) | staženo, nevracet se | nepouštět |
| 43 | F22 až F30, I35, L (skryté kolo, kostra ze znaků kola, písmeno na slovo z tabulky, přeskládání, lamače slov bez začátku a po vrácení prohození) | návaznost slov a písmeno na slovo | čtení (EVA, `merged`); měří návaznost slov, kterou šifra smazala | hotové, část v KARTA Vyloučeno | mimo axiom, nepouštět |
| 44 | A1 až A49 (bez A23, A24), B3, B5 až B9, C1 až C18, D1 až D19 (bez D18), E1 až E25, F1 až F21, G1 až G12, H1 až H16, M, O, P1 až P52 | stavba slova, slovník, hranice, řádek a stránka, pořadí, koncovky, písaři, gramatika | čtení: pět podob nad EVA (`merged`, `lines.GLYPHS`, `metrics` default `merged=True`) | hotové | nepouštět; v jednotkách by se posunul šev a délky slov u všech řádků se `ee`, lavicí a rodinou `a` |
| 45 | I1 až I34 (bez I23, I24) | popisky, zodiak, obrázky | čtení (EVA) | hotové | nepouštět |
| 46 | I23, I24, I37 až I89 (bez I75, I80, I81), I96, I103, I105 až I107, I110 až I112, I118, I119 | popis kola a f66r, měření stavu a švu v pěti podobách, rozpočet informace | čtení (EVA); I71 navíc vede lavici se znakem na f66r jako samostatný znak, kanon to vylučuje | hotové | nepouštět |
| 47 | L, stroje a generátory (74 strojů, `gen_*`, zkratky, Naibbe, cipher_family, síto faktů) | žádný stroj nevyrobí rukopis celý | čtení (`merged`); tabulky strojů ze slitého rukopisu | hotové, KARTA Vyloučeno | nepouštět |
| 48 | drobná čtení: `j` vždy `d`, `z` bez pravidla, `q` mazané | 13 až 23 míst (`j`), 9 slov (`z`); `q` v kostře `_s8` už `keep` | čtení | | nepřepočítávat |

## Mimo řádky

- `remotefox/remotefox_sifra_zjisteni.md`, „Kde to stojí“: „z hrubé síly plyne, jak obsah na kole nesen není“ cituje I123 až I126 a síto jako zavřené; „Nejbližší krok“ a „patro 2 … se počítají znovu“ jsou ze stavu před 20. 10. Stejně KARTA Vyloučeno (síto, I109, I100, I92 až I102). Až dojedou ř. 1 až 3, přepsat.
- I129 (Rosetta, Stateful Wheel) na vypsaných vadách nestojí: cíl `o t ee o d aiin | ee t y | y k e e s ee e m` čte rodinu `a` jako jednu jednotku, `t`/`k` zvlášť a lavici se znakem v něm nemá. Pevné čtení načaté lavice jako `e` a `eXe` v `f66r_stateful_wheel.canon` cíl nemění.
