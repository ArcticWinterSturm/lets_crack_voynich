# Obrázky: `figures`

Balík obrázků projektu. Ve fázi 1b refaktoringu (30. 10. 2026) v něm jsou jen pomocníci, které obrázky na toplevelu `scripts/` braly z archivovaných modulů (těla doslova); obrázky samotné se sem přestěhovaly ve fázi 3 (30. 10.).

| modul | co | odkud |
|---|---|---|
| `f66r_signs` | znaky f66r, jak je obrázky kreslí: `tokens`, `Token`, `groups_of_signs`, `shown`, `glyphs` | `f66r_wheel_match.py` (archiv) |
| `ring_words` | `is_word`: položka prstence f57v se čte jako slovo | `f57v_ring_order.py` (archiv) |
| `device_tables` | tabulky zařízení s krokem 2: `start_table`, `rest_of` | `wheel_device_step2.py` (archiv) |
| `device_text` | krátký text, na kterém se zařízení zkoušelo: `PLAIN`, `MADE_UP`, `LINE`, `ROW`, `units_of` | `wheel_device_trial.py` (archiv) |

Příklad: `from figures.f66r_signs import groups_of_signs`.

## Obrázky

Spouští se z `data/`: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/figures/<skript>.py`; co z nich staví web a kam, říká `scripts/tools/site/config.py`.

| skript | co dělá |
|---|---|
| `abeceda_table.py` | Vyrábí tabulku znaků EVA abecedy: četnost znaku v knize, jeho místo na kole f57v, výskyt ve sloupci znaků f66r a vzorky znaku vystřižené ze skenů (pro stránku remotefox_abeceda.md). |
| `alberti_formula_figure.py` | Kreslí Albertiho šifrovací kotouč podle De componendis cifris v jednom nastavení, s vytištěnými abecedami a zašifrovaným příkladem (do kapitoly o kole jako šifrovací pomůcce). |
| `alphabet_figure.py` | Skládá obrázek všech znaků přepisu vystřižených ze skenů, včetně vzácných písmen, běhů čárek a číslovaných znaků kola, a tiskne tabulku četností pro RUKOPIS.md. |
| `alphabet_sheet.py` | Vyrábí abecedu rukopisu k tisku na jedno A4: ke každému znaku písmeno, černou kresbu a vzorky vystřižené ze skenů podle rámečků řádků. |
| `bare_c_figure.py` | Vystřihuje ze skenů deset náhodných výskytů holého `c` v odstavcovém textu i se sousedními slovy a skládá je do jednoho obrázku pro oko. |
| `f49v_figure.py` | Kreslí sken listu f49v s přepisem sloupce značek před řádky (červeně) a slovy řádků (modře) pro stránku analýzy kola. |
| `f57v_beaks_figure.py` | Vyřezává z skenu každé v kola f57v (prstence 1 až 4) rozbalené a zvětšené, aby šlo posoudit, kam ukazuje zobáček; nic se neměří. |
| `f57v_contained_words.py` | Kreslí na sken kola s přepisem místa, kde slovo stojící samostatně leží uvnitř delšího slova kola; slovo ar má vlastní obrázek (dar do 2. 11. 2026, kdy se čte d as). |
| `f57v_frames_figure.py` | Kreslí dva obrázky k hypotéze, že prstence 1 a 3 ukazují rámce kolem jednoho jádra: úsek prstence 3 rozbalený z skenu s lavicí psanou jako e a závorky nad symetrickými slovy prstence 1. |
| `f57v_odd_signs_figure.py` | Vyřezává ze skenů znaky kola f57v, které přepis čte r, s nebo a a RemoteFox ne: úsek 4. prstence rozbalený a zvětšený a znaky druhého sloupce f66r čtené s, r nebo sh. |
| `f57v_quarters.py` | Kreslí čtvrtiny kola f57v: sken s hranicemi čtvrtin, začátek prstenců s čarami písaře, každou čtvrtinu narovnanou do řádků, paprsky přes řadu sedmnácti a čáry ze středových nápisů ven k okraji, s tabulkami, co protínají. |
| `f57v_readings_figure.py` | Vyřezává ze skenu každé místo, kde projekt čte kolo jinak než přepis (blok na řádek tabulky: pás prstence kolem položky se čtením pod ním), včetně e proti c. |
| `f57v_row_two_r_figure.py` | Čtvrté a dvanácté místo řady, které přepis čte oboje `r`, vyříznuté ze skenu vedle sebe, s osamělými znaky `s` a `r` prstenců 3 a 4 na srovnání. |
| `f57v_sign_192_figure.py` | Znak dvanáctého místa řady vedle míst, kde přepis píše znak 192: začátky řádků f49v, řádek 19 f1r a jeho páté slovo, vyříznuté ze skenů. |
| `f57v_strips.py` | Kolo f57v jako pásy pro agenty: sken rozvinutý po úhlu, pět pásů nad sebou (`dairal`, prstence 1 až 4), co stojí na jednom paprsku, stojí v jednom sloupci; dílky na naměřených začátcích položek řady číslované 1 až 17 ve čtvrtině, červeně začátky čtvrtin (nula 308,55° je čára začátku disků na pergamenu, ne zobáček; podle RemoteFoxe nejspíš pozdější, zobáčky jsou holá `v` vedle ní: r1 309,2°, r4 307,1°, r3 294,0°), pod každým pásem čtení položek z `box.sources.wheel`; šedé, po čtvrtinách ~120 kB. Výstupy `images/teorie/f57v_strips_q1.jpg` až `q4.jpg`, `f57v_strips_all.jpg` |
| `f57v_turntable.py` | Kolo f57v rozřezané na střed a čtyři prstence k ručnímu otáčení v prohlížeči; zapisuje stránku, SVG vrstvy a obrázky prstenců, nabízí `ring_items()` ostatním scriptům. |
| `f57v_v_arrows_figure.py` | Znak `v` kola čtený jako šipka ven z kola a jako proměnná: obrázky osamělých `v`, párů s jiným znakem, vsuvky `dairal` a čtvrtého prstence se seznamem toho, co čára od středu protíná. |
| `f57v_virtual_wheel.py` | Virtuální kolo f57v k ručnímu otáčení v kódu: čtyři prstence a nápisy středu, kroky `show`, `find`, `ray`, `turn`, `step`, `align`, `same`, `word`, `clicks`, `settings` z příkazové řádky. |
| `f66r_blocks_figure.py` | Které znaky druhého sloupce f66r patří ke kterému slovu prvního: čtení projektu a čtení RemoteFoxe nakreslené vedle skenu, s vyznačením slov, kde se pravidlo projektu a poloha rozcházejí. |
| `f66r_column_words_turned_figure.py` | Patnáct slov levého sloupce f66r vyříznutých ze skenu, každé čtyřikrát: jak stojí, zrcadlově, převrácené a otočené o půl otáčky. |
| `f66r_compound_signs_figure.py` | Dva obrázky k hypotézám o složených znacích: hrazda v lavici (`cth`, `ckh`) jako složenina a `ain`, `air`, `aiin` jako jeden znak, vyříznuté ze skenu spolu s odpovídajícími místy kola. |
| `f66r_corner_drawing_figure.py` | Kresba v levém dolním rohu f66r (ležící postava, dva kruhy, válec) zvětšená s popisky a rozměry inkoustu každé z tří věcí na skenu. |
| `f66r_corner_words_figure.py` | Slova latinkou u kresby v levém dolním rohu f66r vyříznutá ze skenu: roh listu a pod ním tři slova zvětšená se zvýšeným kontrastem. |
| `f66r_figure.py` | List f66r s přepisem napsaným přes sken: čtení slov, sloupce slov a znaků; poskytuje `read_rows()`, `paired_off` a polohy slov podél řádků pro scripty o f66r. |
| `f66r_paper_diff_figure.py` | Místa f66r, kde se papírový přepis RemoteFoxe liší od přepisu ZL, vyříznutá ze skenu a zvětšená, s oběma čteními pod každým výřezem. |
| `f66r_wheel_lines.py` | Kreslí kolo f57v s čtením vlevo a list f66r vpravo a spojuje čárami slova sloupce f66r s nejbližšími místy kola podle ručně vedené tabulky LINKS. |
| `f66r_wheel_parts.py` | Řeže slova sloupce f66r na části pravidly projektu a kreslí čárami, kde na kole f57v každá část stojí; nic se nevolí ručně. |
| `f76r_figure.py` | List f76r s přepisem napsaným přes sken: nad každým slovem čtení v notaci RemoteFox (normalizovaný přepis), vlevo červeně devět znaků okraje; obrázek pro stránku o kole. |
| `grammar_tables.py` | Vypisuje textem tabulky gramatiky slov dvou písařů (začátky, jádra, koncovky a co smí následovat přes šev); pro ruce 1 a 5, tedy kolo f57v a list f66r. |
| `label_crops.py` | Skládá pro každé slovo popisku použité aspoň MINIMUM_USES krát obrázek s dlaždicí na každé použití (popisek v červeném rámečku, kresba, miniatura skenu) k posouzení okem. |
| `label_images.py` | Kreslí pro stránky s popisky mapu stránky s očíslovanými popisky v kroužcích a detail každého popisku podle data/labels/<stránka>.json. |
| `label_pages.py` | Vyrábí stránku pro každý list s popisky: sken s očíslovanými popisky, u každého slova řádky textu se stejným slovem, přehled a slovník popisků, čtení po stránkách s vyznačenými popisky. Funkce `read` čtou i jiné scripty. |
| `lamac_design_figures.py` | Schémata pro `docs/distributed/system.md`: tok od textu přes jednotky, stav každé jednotky a klíč stavu k písmenům a skóre, a dvě místa, kde se klíč porovnává (náhodné stavy, kontrola). |
| `lamac_system_figures.py` | Kreslí obrázky pro stránky o lamači: architekturu lamače a život jedné úlohy, tři rodiny lamače, síto (měr z 36 proti nule), kontrolu lamače kola před opravou a po ní a jeden běh teorie po kusech s verdiktem. |
| `ring_strips.py` | Rozbalí čtyři prstence kola f57v do rovných pásů se společnou osou úhlu a podepíše je slovy z f57v_prstence.tsv v jejich úhlech. |
| `scribe_transitions.py` | Kreslí tabulky a obrázky přechodů mezi slovy pro ruce 1, 2, 3 a 5 a stejné tabulky s osami v pořadí prstenců kola f57v; list k prohlížení, ne test. |
| `seam_table_figure.py` | Kreslí šev jako tabulku: co poslední znak slova říká o začátku, prvním znaku a konci dalšího slova (sousední slova v řádku, obě delší než jeden znak). |
| `state_tagged_words_figure.py` | Kreslí k state_tagged_words.py dva pásy bodů v bitech na slovo: co říká sousední slovo tak, jak je napsáno, a po označení stavem. |
| `system_diagram.py` | Kreslí SVG schéma měřicího systému: zdroje textu, podoby korpusu, sada měr a porovnání dvou zdrojů; každé políčko odkazuje na svou stránku. |
| `theory_page_figures.py` | Kreslí obrázky a tabulky kola f57v pro stránky teorie a analýzy kola: kolo na skenu, přepis na bílé, přepis přes sken, pásy prstenců, stejná slova v prstencích, sken f66r. |
| `wheel_as_manual_figures.py` | Osm obrázků ke zkoušce 27: co z sedmi změřených pravidel textu stojí na kole (slova bez značky, řada sedmnácti, hranice kopií řady, o l d r, počty e, vysoké znaky). |

Popisy jsou ze stránek [scripts/INDEX.md](../INDEX.md) (psali je agenti z docstringů, řádek po řádku je nikdo neověřil); co dělá skript přesně, říká jeho docstring.
