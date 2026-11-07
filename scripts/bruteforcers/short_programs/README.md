# Krátké programy nad f58r: `short_programs`

RemoteFox 2. 11. 2026: „zkusit prostě programy délky 1-3 co nejsou úplně retardované“, „chci jednu stránku a pustit to na ní“. Zadání: [wheel_vm2_zadani_2026-10-29.md](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), od „Požadavky 2. 11. 2026“. Výsledky: [data/results/2026-11-02_short_programs](../../../data/results/2026-11-02_short_programs/README.md).

**Takhle jsem to pochopila.** Program je 1 až 3 kroky písaře nad polem kola (`steps.py`); kódová kniha [nastavení, 17 znaků řady, volba] → kus je jen složení lookupů. VM2 ji čte pozpátku bez jakéhokoli jazyka (`reading.py`); výstup je proud znaků řady. Teprve nad ním rovnák (`straighten.py`) hledá jednu záměnu znak → latinka pro stránku.

| soubor | co |
|---|---|
| `steps.py` | kroky, nastavení (273), skládání, pravidla mezery `setting` (jeho) a `letter` (rozšíření, ≥ 12 písmen) |
| `reading.py` | plochý model, kódová kniha jako svět VM2, nuly `dealt_words` (atomy), `dealt_pieces` (kusy), `dealt_read_words` (celá slova), `ties` |
| `pieces.py` | cíl rovnáku nad kusy: remízy se sčítají (`pairs`, `triples`, `exact` = dopředný algoritmus), žíhání |
| `straighten.py` | rovnák: nastavení, klíč nad kusy, čtení až nakonec |
| `scoring.py` | záznam programu: levný stupeň (filtr), čtení, rovnák, baterie, tři nuly, `gain_order`, `gain_words` |
| `plant.py`, `gate.py` | plant ve tvaru f58r a brána (kulatá cesta) |
| `unit_test.py` | unittest lamače: program pozpátku, neznámá záměna i nastavení, až na duplikáty, po losech a startech |
| `short_programs.py` | `list` (seznam → `scripts/short_programs_w1.json`), `run` (úloha; `--walks para|step|driven` vybere cesty, `--rule` pevný řez ze `scripts/short_programs_w1cut.json`), `jobs` (jména po rodinách: `w1`, `w1any`, `w1para`, `w1step`, `w1drive`, `w1cut_<pravidlo>`, `w1cutany_<pravidlo>`, `w1cutpara_<pravidlo>`; úloha bere prokládaně každý N-tý program, `--part k --parts N`, protože programy se cenou liší desetinásobně a seznam je seřazený) |
| `short_programs_floor.py` | výstup na koukání: programy podle V (bity nejlepší cesty), `any` ve vlastní tabulce, staré pořadí `gain_order` vedle, přiřazení znak → písmeno, odstavec 1 v latince, slova na `q-`; rodiny podle vstupu, cesty a pevného řezu, nejlepší program každé rodiny; shozené programy po rodinách a důvodech (`--dropped-names` jménem) |
| `cascade.py` | co lamač ukáže v testu na plantu: pokrytí slov, síto cest, ploché čtení, rychlý a plný rovnák, pořadí podle V |
| `practical.py` | praktický test (brána před poolem): je zasazený text čitelně v tom, co lamač ukáže? |
| `reserve.py` | rezerva pravdy proti falešnému klíči podle čtení (celé položky, pevný řez, řezy přes niť, volné řezy); falešné programy celého prostoru na vzorku |
| `wave_cost.py` | cena vlny po rodinách (vzorek, jedno jádro x86) |
| `cut_families.py` | pevné řezy jako rodiny: kontrolní čísla f58r, řezy řízené stavem, seznam `short_programs_w1cut.json`, cena, praktický test; sousední slova lišící se jen e/i |
| `ei_step.py` | krok e/i: varianty `e±1`, `i±1`, `opposite` opsaného kusu podle stavu (hodiny odstavec, písmeno, slovo, řádek, kvadrant); `ParaProgram` = stav po odstavci jako nastavení dvakrát (opsané, variované), jméno `<program>~<varianta>@para` |
| `ei_wave.py` | programy vlny 2: každý program pevného kvadrantu, pevných řezů podle niti a každá báze cest vlny 1 pod každou variantou, která knize opravdu něco mění (`ei_step.varies`) |
| `short_programs_ei.py` | vstupní bod vlny 2 s vlastní registrací (`short_programs.py` a registrace vlny 1 beze změny): `list` (→ `scripts/short_programs_w2.json`, všech 5 variant), `run --kind fixed\|cuts\|walks\|driven --variation …`, `jobs` (jména `w2fix_`, `w2cut_`, `w2step_`, `w2drive_` + `opp`/`ip1`/`im1`, prokládaně `--part k --parts N`; výchozí varianty `opposite`, `i+1`, `i-1`) |
| `state_cuts.py` | řezy řízené stavem: `StateCutProgram` (`<vstup>+<kroky>+first:A:B` = první kus slova podle A, zbytek podle B; `turns:A:B` = střídání po písmeni), A, B z 12 pravidel (`item`, `sign`, 7 podle niti, okna 2 a 3 znaků); kniha `[nastavení, 17, 4]` se sloty A a B, fáze jako cesta o dvou fázích (`steps.TAIL`, `p12.letter`); výčet `scripts/short_programs_w3cut.json`, `StateCoverage` (slova se stavem) |
| `short_programs_statecut.py` | vstupní bod vlny 3 s vlastní registrací: `list`, `run --family kind:A:B`, `jobs --kind first\|turns` (jména `w3cutfirst_A-B`, `w3cutturns_A-B`, prokládaně `--part/--parts`), `cost` (→ `scripts/short_programs_w3cut_seconds.json`) |
| `short_programs_statecut_floor.py` | výstup vlny 3 na koukání, jako floor vlny 1, rodina = druh a dvojice pravidel, u každého kusu řez A / B |
| `statecut_practical.py` | praktický test (práh `practical.py`) přes všechny rodiny vlny 3, rezerva pravdy (míra `reserve.py`), kontrolní čísla po rodinách |
| `short_programs_ei_floor.py` | výstup vlny 2 na koukání, jako `short_programs_floor.py` (z něj bere tabulky, z, latinku, shozené, `q-`): rodina = rodina vlny 1 + varianta, u odstavců stav (opsaný / variovaný), checkpoint jiné registrace odmítne |
| `tolerance.py` | druhý stupeň: klíč a nastavení z přesného čtení, pak `reading.SCRIBE_TOLERANCE` jen u slov, která přesné čtení nepřečetlo, a jen slovo nejvýš 1 úpravu od napsaného (`MAX_EDITS`; volné `loose` vedle); zachráněná slova s úpravami `x>y`, `-x`, `+y`; každý floor ho ukáže s `--tolerant` |
| `spans.py` | kus mezi dvěma nitěmi (6. 11., bez výplně): kniha `steps.Composer.span_book` [nastavení, 17, 18] (sloupec = další písmeno, poslední = ocas; `span_*` jen po směru hodin, `arc_*` kratší cestou; ocas `next` / `one` / `item`), zápis plantu touž knihou, los se ztrátou ≤ 0,2, rodina q1–q4; přísné čtení `SpanWalk` (registr slibu N, FAIL, `reading.read_walking` bere sloupec ze stavu po písmeni) |
| `spans_check.py` | kontrola kusu mezi nitěmi: pravý a falešné programy rodiny na plantu přes `score_program`, dV a dW proti `atoms` (I281), žvatlání plantu |
| `sieves.py` | třetí síto položky 10 (tvar plantu proti rukopisu a nule `kllmt`), z Fableho `plant_shape.py` |
| `thread_point.py` | bod niti ve znaku řady jako volba písaře: krok 0 na f66r a f58r, tři síta se středem a se třemi body, nula rozdaného kola, `known` = známá odpověď |
| `thread_point_gate.py` | brána bodu niti: otisky knih, tabulek vrstvy 1, světů VM2 a Programu 0 proti kódu před bodem |
| `retolerant.py` | druhý stupeň jako krok nad hotovými checkpointy kterékoli vlny, s vlastní registrací (vstupní body ani `score_program` se nemění, registrace vln platí): `run` (nejlepší podle přesného V, kandidáti, `--families`), `practical` (planty `practical.py` čisté i s chybami písaře); výsledky [2026-11-04_short_programs_tolerance](../../../data/results/2026-11-04_short_programs_tolerance/README.md) |

## Co měření změnilo proti návrhu

Plochý model zůstává jen ve stupni 0; o nastaveních a kolizích rozhoduje jazyk naučený z výstupu programu (`--ties order` je přepínač). Není to abeceda v hledání: žádné pořadí abecedy se na řadu nepokládá, záměna je volná a vzniká z výstupu.

- **Plochý model nastavení neurčí.** Jiné nastavení je z velké části jen jiná záměna kus → znak, kterou rovnák pohltí: plant zapsaný pod 117, 130, 217 se celý přečetl pod 55, 66, 13. Rozhoduje jen záměna společná odstavcům.
- **Volba pořadím láme cíl řešiče.** Syntetická kniha, 3 kolize na nastavení: pravý klíč −4,05, nalezený −3,82 bitu na písmeno. Na plantu brány pořadí 0,574 písmen zpět a C −4,25, jazyk 0,735 a C −3,70.
- **Nula z atomů ani z kusů nestačí.** Zisk po písmenu dává kladné číslo i špatným programům. Slova rukopisu mají pevný vnitřní řád, který rozdání kusů rozbije a volná záměna ho má ráda: `q1+below+sign` +548 bitů proti kusům, +2 proti celým slovům. Proto kandidát potřebuje zisk i nad `words`.
- **Plant musí mít různá natočení.** Tři zobáčky na totéž natočení jsou jedna záměna; brána by pak prošla i s vypnutým krokem (`q1+thread4` 0,905 jako program brány).

## Unittest

RemoteFox 2. 11.: „pokud nefunguje tahle jednoduchá záměna jako unittest, tak je to piece of shit“. Výpis `data/results/2026-11-02_short_programs/unit_test_run.txt`. Nic neříká o rukopisu.

**Míra.** Až na duplikáty (`plant.up_to_duplicates`): vrácené písmeno je jedno z písmen, která pod PRAVÝM nastavením odstavce píšou týž kus; po slovech plantu, v pořadí (nejdelší společná podposloupnost), jmenovatel = zapsaná písmena, nepřečtené slovo = špatně. Vedle stojí náhoda (táž míra pod náhodnou záměnou) a strop (pravý klíč po výstupu na témž cíli).

**Písmeno v mezeře.** Plant ho vypouští a počítá (`left_out`); text bez něj je prostě kratší a bez toho písmene. Platný los (`valid_draw`): náhodná nastavení, náhodná záměna, duplikáty kdekoli i na častých písmenech, ale žádný odstavec neztratí víc než `LEFT_OUT_MAX` = 0,2 písmen. Mez je jen na plantu a je z přesných znaků: nad ~0,2 bere falešný klíč víc než pravda i při známých znacích (rozdíl až +317 bitů, 0,09 písmen při ztrátě 0,31), to je zničený text, ne řešič. Přísné pravidlo („můžeme to celé zahodit“) mezu nepotřebuje, ztráta je 0; tenhle program ale pod ním nemá žádné nastavení, proto test obsahuje i jiný program pod přísným pravidlem (`--gap setting`).

**Proč rovnák vypadá takhle.** Po sobě, každý krok je změřený:

1. Tvrdé čtení zamyká kolize: řešič na něm přizpůsobí klíč první volbě. Proto se klíč hledá nad kusy.
2. Bez členu za mezery prohrává pravé nastavení se sousedem (2 ze 6 plantů), protože pravda platí za písmena, která napsat nejde.
3. Podmínění krok po kroku (přečíslovat přes zapisovatelné) naopak osvobodí falešný klíč od placení za častá písmena v mezeře: rezerva pravdy spadla ze stovek bitů na ~35. Proto nepodmíněný součet plus člen se stropem `GAP_SHARE`.
4. `pairs` falešné klíče přebíjejí pravý, `triples` o desítky bitů, Viterbi taky (přeučí remízy): rozhoduje `exact`, součet přes všechny cesty.

5. Jeden běh občas uvízne na špatných nastaveních (0,48 proti 0,99 na témž plantu). `exact` to pozná: běží dva nezávislé pokusy, vyhrává vyšší.

**Výsledek** (`unit_test_run.txt`, před opravou `unit_test_run_before_repair.txt`, 3 starty na plant, stabilní = nejhorší start ≥ 0,9): stabilních 15 z 22 plantů, před opravou 2 z 22. Příznivé 5 z 5, přísné 2 z 2, jiné programy 3 z 3, platné programu brány 5 z 10.

**Mez.** Kolo samo: u 48 ze 132 živých nastavení programu brány je 4 nebo 5 různých kusů. Co neprošlo: `near` < 0,9 (`ceiling`: i klíč vedle pravdy čte 0,78; s chybami písaře pravý klíč 0,76 až 0,78, protože slova s cizími kusy se nepřečtou), `limit` (nalezený klíč má vyšší `exact` než klíč vedle pravdy a čte méně: losy s 4 až 7 kusy, 0,74 až 0,89 proti 0,91 až 0,93) a `search` (nalezený klíč je pod ním: dva losy s kusy [5, 5, 8] a [5, 6, 9]: 0,27 až 0,91, start tam dál rozhoduje). Jeden los programu `q2+find4+item` nemá platnou trojici nastavení.

## Filtr

Levný stupeň před jazykem (`scoring.why_dropped`, RemoteFox: „aiaiaiaiiiiiaiaaiai ... to ani nemá smysl porovnávat“) nad plochým čtením, 0,7 s na program. `reads_too_little`: méně než 50 přečtených písmen. `degenerate`: entropie po písmenu `h1` < 1,2, po předchozím `h2` < 1,0 nebo dvě nejčastější místa `top2` > 0,9. Záznam programu zůstává s `dropped` a `shape`, `run` je sečte; nikdo nezmizí bez záznamu. Nad plochým čtením, ne nad latinkou: záměna entropii nemění.

Cut pod minimem plantů (531 plantů přes 150 + 132 programů, losy `valid`, `favourable`, s chybami písaře a bez, 0 vyhozených): h1 ≥ 1,276, h2 ≥ 1,239, top2 ≤ 0,852, písmen ≥ 168. Na f58r shodí 914 z 1 519 (860 čte málo, 54 degenerovaných; `quarter` 637 z 922, `any` 277 z 597).

## Kvadranty

Začínají, kde se opakuje řada: místa 1, 18, 35, 52 (`box.sources.wheel`; úhly 308,55°, 46,25°, 135,2°, 219,85°). Řada se opakuje přesně až na místo 9 (`f` v kvadrantech 1, 2, `p` ve 3, 4). `next2`, `prev2`, `opposite2` skáčou o +17, −17, +34 míst, cena 1. Kvadranty nejsou stejně dlouhé, místo +34 leží 186,65° nebo 173,6° daleko: `opposite2` není `opposite`. Ve VM2 je skok v Programu 0 jeden řádek; `program0.Options(jump=...)` ho přepíná (`next`, `prev`, `opposite`), výchozí je beze změny.

## Volby a čí jsou

| co | volba | čí |
|---|---|---|
| mezera | vlna `letter`, u každého programu `strict_settings` a `strict_chosen` | přísné jeho, `letter` rozšíření (controller) |
| „opiš ze 4“ | krok `thread4` přes mezeru na 3; dva `below` zůstávají a slučují se | controller |
| niť po pod / nad / naproti | drží přímku; `find`, `next`, `prev` ji přesadí na střed znaku | agentka |
| „najdi znak“ | nejbližší k niti; volba mezi výskyty je pro další vlnu, teď není v kódu | agentka |
| místa na zobáček | 68 | agentka |
| „v lavici → z 2“ | `bench2`: výjimka mezery | agentka |
| kolize kusů | klíč přes součet všech cest (`exact`), čtení nakonec `--ties language` | agentka, viz Unittest |
| písmeno v mezeře v plantu | vypadne a počítá se; platný los ≤ 0,2 z odstavce | agentka nad volbou controlleru, viz Unittest |
| cut filtru | h1 < 1,2, h2 < 1,0, top2 > 0,9 | agentka |
| žolík `_` | až druhá vlna; `--unsure` zatím jen `defined` | RemoteFox |
| řazení | `z` přes rodinu z `gain_order` (bity cesty, ne C po písmenu), jazyk ve 17 třídách vedle; tabulka podle `gain_words` | controller, upřesnila agentka |

## Ceny (jedno jádro x86, f58r, 373 slov)

| stupeň | čas |
|---|---|
| složení kódové knihy | 1,6 ms |
| stupeň 0, plochý model, volné nastavení | ~0,6 s; `any` ~1,2 s |
| filtr (ploché čtení) | ~0,7 s |
| rovnák na jedné stránce (2 pokusy) | ~68 s na plantu, nejvýš 90 s; `any` ~6 s na pokus (bez `exact`) |
| program, který projde filtrem (text + 3 nuly, odhad 2× změřený jeden pokus, 2 programy) | ~110 a ~200 s; `any` ~40 s |
| špička paměti | 127 MB (sestavení seznamu 530 MB) |

## Meze

- Brána po opravě (`gate_run_after_repair.txt`) neprošla stejně jako před ní na témž kole (`gate_run_wheel_s*.txt`), ale v jiných kontrolách: slepé čtení 0,927 prošlo, pořadí v prostoru ne. Program brány je 4. podle `gain_order` (610), nad ním dvojčata `q2+thread4+sign` (660), `q2+thread4+bench2+sign` (652) a `any+next2+thread4+item` (648). Pořadí mezi dvojčaty bylo rozptyl už před opravou (1. při 5802, 2. při 5803).
- `any` má po opravě nafouklý `gain_order` (648 proti 94, s chybami písaře 1 274 při 0,20 písmen zpět): klíč jen přes `pairs` čte text i nulu jinak. Kandidáta `any` nedává (floor), ale jeho zisk se nedá číst.
- `any` nemá na vlastním plantu zisk (−30 bitů, 0,15 písmen): kandidáta nedává, proto vlastní job soubor.
- Přísné pravidlo: z 218 programů je 135 `any`, tedy bez prokázané síly, a 83 s jedním kvadrantem; program brány pod přísným pravidlem nemá žádné nastavení.
- Program, který píše každé slovo zvlášť a přes slova nic nenese, nemá `gain_words`; kandidátem tu být nemůže. Čte se z tabulky podle `gain_order`.

## Stav po kvadrantech (3. 11.)

RemoteFox 3. 11.: „stav = posouváš se po kvadrantech. tzn třeba první písmeno vezmeš z kvadrantu 1. pak pokračuješ na kvadrantu 2.“ Vstup programu je pak cesta po kvadrantech (`steps.Walk`), zbytek programu (kroky, výstup) stejný. Klíč je jeden: znak řady je písmeno ve všech kvadrantech, protože místo k v kvadrantu = písmeno k.

**Co je ve výčtu** (`steps.walks`, vše jako samostatné programy, nic se nevybírá):

| rodina | co | cest (perioda ≤ 4) |
|---|---|---|
| `para` | jeden kvadrant na odstavec, volný | 1 |
| `next`, `prev`, `opp` × `letter`, `word`, `line` | +1, −1, +2 po písmeni, slově, řádku, start volný | 9 |
| `p…` × hodiny | každý pevný cyklus kvadrantů do periody 4, start volný | 246 |
| `p….letter.word`, `p….letter.line`, `p….word.line` | každá posloupnost od začátku slova nebo řádku (sem patří +1, −1, +2 se započítaným startem) | 936 |
| `*.driven` | posun podle místa řady, nastavení podle místa, šibenice na řadě, délky kusu, šibenice v kusu | 5 |

Programů = 327 základů (kroky a výstup; knihy `any` různé i po otočení o kvadrant, `next2` jen přejmenuje kvadranty) × 1 197 cest = 391 419. Perioda 5: 1 592 163, 6: 6 193 053, 8: 96 602 013. **Nevyjmenováno:** posun libovolnou funkcí znaku nebo kusu (4^17, 4^25 funkcí); krok po odstavci s vázaným startem (pohlcený `para`); písmeno v mezeře, které stav posune nebo přeskočí do dalšího kvadrantu (čtení ho nevidí, chtělo by `CHOOSE` přes skryté písmeno; ×2, další vlna).

**Čtení.** VM2 drží fázi v registru vedle nastavení (`reading.compiled_walk`); po slově, které se nepřečte, se fáze u hodin po písmeni zvolí znovu (slovo skrylo, kolik mělo písmen). Kulatá cesta (plant dopředu, VM2 pozpátku) sedí pro všech 17 tvarů rodin (`tests/bruteforcers/test_short_programs_walks.py`). Jiná cesta pod stejným nastavením přečte z odstavce 70 % slov, pravá 100 %.

**Klíč nad kusy** (`pieces.py`): token je kus v kvadrantu, ve kterém stál (u posunu podle místa i s kvadrantem po něm), takže jedna záměna přes víc tokenů. Kvadrant tokenu dává čtení (Viterbi), ne součet: kvadrant je slovy skoro určený. Jmenovatele trigramů se sčítají jen přes kvadrant třetího tokenu a jen přes to, co text má; u pevných programů vychází skóre stejně jako dřív na 1e-12. `straighten.Tables` čte pod cestou každé různé nastavení: pokrytí slov sjednocené přes kvadranty má na plantu ve shodě 8 až 20 základů a pravé nastavení u prvního stavového plantu mezi vybranými 24 nebylo.

## Řezy (3. 11.)

RemoteFox: „dostaneš z obálky různé varianty a počítáš to pro všechny“. Čtení přes řezy: kniha programu nese u písmene každý úsek zasažené položky, který vede přes niť (`thread`), každý úsek položky (`free`), nebo jeden pevný řez (`before` = po niť včetně, `after` = od niti), celá položka první (`steps.cuts_at`). Mříž je tatáž `lattices.build(..., pieces="world")` nad vesmírem se všemi úseky: 390 kusů místo 94, 11,2 úseku na typ slova místo 6,4. Rozklad slova na kusy dává čtení, ne součet; součet přes všechny rozklady a místa je `straighten.path_sum` (režim `sum` stroje).

**Kontrolní číslo:** slov f58r napsatelných jen z celých položek 61,4 %, s řezy 100 % (obálka: 373 tokenů, všechny rozložitelné, 4 736 rozkladů, medián 8, nejvýš 168). Slov na `q-` je na f58r 29 z 373 (7,8 %); `q` stojí jen v `qokar`.

## Praktický test (3. 11., nahrazuje „program musí být první“)

`practical.py`: lamač dostane plant, nezná program, klíč ani nastavení; čitelně = až na duplikáty ≥ 0,85 a přesně ≥ 0,70 písmen (práh v hlavičce výpisu před během, s příklady latinkou). Pořadí na obrazovce podle V. Test běží kaskádou (`cascade.py`: plné čtení jen na 2 nejlepších podle rychlého), aby se vešel do stroje; skutečná vlna (`short_programs run`) dává plné čtení každému programu, který projde filtrem nesmyslů. Souhrn proto ukazuje vedle obrazovky i „plné čtení pravého programu“. Výpis `data/results/2026-11-03_short_programs_walks/`.

## Bod niti ve znaku řady (7. 11.)

RemoteFox 7. 11. přes Fable: „souhlasím, že to není žádná nepřesnost“, „jo, má se rozšířit VM“. `steps.Wheel(points=POINTS)` dělá z bodu niti volbu písaře na každé písmeno: první buňka oblouku znaku řady, jeho střed, poslední buňka (znaky řady 1,5–6,9°, medián 2,6°). Volby knihy jsou čtvrtiny × body, čtvrtina nejpomalejší, takže kniha chůze drží čtyři bloky; skok do jiné čtvrtiny bod drží. Bez bodů (`None`) je jeden bod míření jako dosud; `points=("middle",)` píše tytéž knihy bit po bitu (`thread_point_gate.py`, 7. 11.: 24 z 24 otisků; tabulky vrstvy 1 s `row_points=(0.5,)` mají tatáž pole, meta navíc klíč `row_points`). Kód, který čte volby knihy jako čtvrtiny (`wheel_rules`, `ei_step`), s body odmítne (`Wheel.require_one_point`).

Kus mezi nitěmi: `span_book` bere i `any` a body, kniha [nastavení, 17 × C, 17 × C + 1] (C = kopie niti písmene: čtvrtiny × body; řádek = písmeno × C + kopie, sloupec = další písmeno × C + jeho kopie, poslední ocas); pro jednu čtvrtinu bez bodů je to kniha [nastavení, 17, 18] jako dosud. Stav čtenáře je kopie (`spans.SpanWalk(output, copies)`, slíbený řádek), písař kopii volí (`spans.write(..., copies=)`, s výhledem o písmeno). `ring_span_book` = prstenec volený na kus, pravidla výběru `spans.RING_RULES` (`free` na kus, `word` jeden na slovo, `section` jeden na odstavec). Cesty písaře a čtení čtenáře: `spans.chain_paths` / `chain_readings`, u kódové knihy `reading.Coverage.paths` / `readings`.

**Rozdíl proti Fableho `any_spans_rings.py`:** dvě různé nitě, mezi kterými na výstupním prstenci neleží střed žádného znaku, `span_book` nenapíše nic (jeden znak opíše jen zdvojené písmeno na téže niti, 6. 11.); Fable v tom případě opíše jeden znak za nití. Jeden prstenec dává totéž (r1 0,077 / 0,131, r3 0,108 / 0,174, r4 0,049 / 0,131 na f66r / f58r), prstenec na kus 0,502 / 0,517 proti 0,509 / 0,528; s Fableho pravidlem vyjde přesně 0,509 / 0,528 (ověřeno 7. 11.). Jako osa `span_book` teď ne (agentka kola 7. 11.); důvod: zdvojené písmeno je pravidlo dohodnuté 6. 11., dvě různé nitě bez znaku mezi nimi jsou jiný případ a výchozí knihy drží bránu.

## Míření niti a P-A (3. 11.)

Niť vychází ze středu znaku řady; zásah do mezery písmeno ztratí. Osa `--aim`: `middle` (dosud), `start`, `end`, `nearest` (v mezeře vezme nejbližší položku). Přes 40 800 programů (bez `any`): živých 12 079 / 12 205 / 12 223 / 14 342, různých knih 913 / 908 / 909 / 3 077, písmen v mezeře 0,217 / 0,219 / 0,225 / 0,147. Pravidlo P-A (`docs/smer.md`; RemoteFox 3. 11.): program musí aspoň jednou z řady na jiný prstenec; ven 6 840 tvarů, v seznamu 1 480 programů místo 1 519, základů 327 místo 336. P-B (`find` na prstenci) jen sloupec `same_sign`.

## Cena první vlny (3. 11., `wave_cost_run.txt`, vzorek: filtr na 20, plné čtení na 2 programech na rodinu)

| rodina | programů | jádro-hodin, celé položky | jádro-hodin, řezy přes niť |
|---|---|---|---|
| pevný kvadrant | 907 | 3,9 | 35,7 |
| `any` (vlastní tabulka) | 573 | 1,4 | 24,9 |
| `para` | 327 | 2,4 | 7,9 |
| +1, −1, +2 (písmeno, slovo, řádek) | 2 943 | 28,0 | 85,6 |
| cykly do periody 4 | 80 442 | 949,6 | 3 242,8 |
| posloupnosti od začátku slova nebo řádku | 306 072 | 4 358,6 | 11 305,7 |
| řízené | 1 635 | 25,7 | 40,3 |
| celkem | | 5 369,6 | 14 742,9 |

Úloha = hodina jádra; paměť pod 230 MB. Plné čtení jednoho programu 28 až 270 s. Pod řezy přes niť projde filtrem 65 až 100 % programů (celé položky 15 až 55 %).

## Pevné řezy jako rodiny (3. 11.)

RemoteFox: „souhlasím že bysme měli používat pevný řez, akorát nevím který“, „v textu pak kolem toho budou okainy ... kde to zase používá skoro celá slova“. Pevný řez je výstup programu (`steps.FIXED_CUTS`, `fixed_cut`): položka pod nití se v celém programu řeže jedním pravidlem, každé pravidlo samostatná rodina. Napřed pravidla, kde délku dává místo niti (`before`, `after`, `beforex`, `afterx`, `unit` = jednotka pod nití s rodinou `a` celou, `unitbefore`, `unitafter`), pak okna kolem niti (`wnext2`, `wprev2`, `waround3`), pak pevná délka od okraje (`first1..6`, `last1..6`, `dropfirst1..6`, `droplast1..6`). Kolo potřebuje jejich tabulku před vesmírem kusů (`Wheel(fixed_cuts=True)`); kniha pevného řezu je obyčejná kniha s jedním kusem v buňce. Volné řezy (`thread`, `free`) zůstávají jen jako srovnání.

Kontrolní čísla f58r, seznam (12 029 programů, 2 629 základů cest), cena (pevný kvadrant a `any` 86 jádro-hodin, cesty 30 000+) a praktický test (10 z 12 plantů čitelně) jsou v [data/results/2026-11-03_short_programs_cuts](../../../data/results/2026-11-03_short_programs_cuts/README.md). Jedno pevné pravidlo nenapíše `oil` vedle `okain` kromě znaku pod nití; řez řízený stavem „první kus slova od začátku položky po niť, zbytek znak pod nití“ ano. Čtení řezů řízených stavem ve VM není postavené.
