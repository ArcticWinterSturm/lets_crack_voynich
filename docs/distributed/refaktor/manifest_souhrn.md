# Refaktoring scripts/: manifest (fáze 0)

Stav 29. 10. 2026. Nic se nepřesunulo, tohle je jen třídění. Každý soubor z toplevelu `scripts/` (605 `.py`, 4 `.c`, 14 `.json`, 13 `.md`) a složky `dev/`, `wheels_decryption/` mají řádek v `docs/distributed/refaktor/manifest.toml` (cíl, důvod, poslední změna, importéři, pool, testy, FAKTA, hraniční, co vytáhnout do boxu); testy tamtéž jako `[[test]]`. Graf importů je z AST a počítá jen jména, která se opravdu používají.

## Počty podle cíle

| cíl | souborů |
|---|---|
| `archive/analysis` (stará měření) | 283, z toho 16 s `prepsat = true` |
| `archive` (lamače, generátory, nástroje, mrtvé rodiny, jejich data) | 178 |
| `figures` | 41 |
| `analysis/*` | 55 |
| `box/*` (celé moduly) | 36 |
| `toplevel` | 14 (`lamac_queue.py` a 13 rejstříků `.md`) |
| `pool` | 12 |
| `wheel_vm` | 11 |
| `bruteforcers/*` | 5 |
| `tools` | 3 |
| `smazat` | 0 (prázdný ani duplicitní soubor tu není) |

Hraničních je 62 (z toho 13 rejstříků `.md`).

## analysis/ (55)

- **stranka** (14): `bifolio_page_memory`, `e_i_one_knob`, `e_state_mark`, `f66r_column_e`, `gallows_e_setting`, `i_state_mark`, `minim_agreement`, `page_autocorrelation`, `page_colour_core_echo`, `page_colour_slots`, `page_e_given_skeleton`, `page_turn_jump`, `peel_page_layer`, `wheel_e_inverse`
- **kolo** (13): `beak_window_words`, `f76r_ruler_line`, `jump_map`, `wheel_atlas`, `wheel_atlas_page_turn`, `wheel_atlas_rules`, `wheel_coverage_bound`, `wheel_inversion_seam`, `wheel_letter_turn`, `wheel_ring_state`, `word_start_beaks`, `word_start_likelihood`, `word_start_ring`
- **lavice** (8): `bench_event`, `bench_neighbours`, `bench_reading_axis`, `bench_shape_page`, `bench_switch`, `bench_three_forms`, `bench_written_out`, `neighbour_wheel_steps`
- **sev** (5): `seam_row_step`, `seam_table_canon`, `seam_without_state`, `word_link_bound`, `word_order_operations`
- **slovo** (4): `abbreviation_law`, `codeword_grammar`, `icount_instruction`, `low_entropy_substitution`
- **q** (4): `q_anchor_sieve`, `q_origin`, `q_quarter_sign`, `qo_after_y_pages`
- **popisky** (4): `label_state`, `rosette_known_text`, `rosette_path_reverse`, `rosette_roman_read`
- **f66r** (3): `column_char_line_info`, `line_sign_turn`, `qline_moves`

Všech 55 čte přes `box.sources`, `canon_alphabet`, `page_readings` nebo `cipher_units` / `core_vocabulary` (nad kanonem), je změněných po 19. 10. a jejich FAKTA stojí ve `smer.md`, `remotefox_sifra_zjisteni.md` nebo jsou ✔ z posledních dní.

## box/

Celé moduly (36):

- **sources** (8): `canon_alphabet`, `corpus`, `q_marker`, `pages`, `page_readings` (+ `page_readings.json`), `reading_templates`, `f57v_glyph_angles` (měří data, která `box.sources.wheel` čte)
- **wheel** (3): `f57v_reading`, `f57v_drawing`, `figure_parts`
- **language** (17): `lines`, `word_parts`, `language_model`, `lm_gain`, `metrics`, `markov_match`, `variants`, `merge_test`, `kt_rule`, `substitute`, `word_link`, `cipher_units`, `cipher_units_slots`, `core_vocabulary`, `syllable_id`, `endings`, `burst`
- **plaintext** (4): `period_battery`, `real_scripts`, `forward`, `self_citation` (Timm)
- **score** (3): `geo_readback_floor`, `geo_readback2_floor`, `geo_readback3_floor` (`wheel_vm_power_merge` zůstává ve `wheel_vm/`, viz hraniční)
- **control** (1): `page_seed`
- **job, native, memory**: celý modul žádný. `box/job` dostane pomocníky úloh vytažené z `lamac.py` (checkpoint, status, `bundle_file`, `pid_alive`); `box/native` a `box/memory` jsou nový kód (ze čtyř vzorů `X.c + X_lib.py + build_X.py` je jeden zamčený ve `wheel_vm/` a tři patří mrtvým rodinám).

Vytažená jména (pole `vytahnout`; modul pak jde do svého cíle bez nich): do **wheel** z `geo_readback` (41: `World`, `Page`, `WheelTable`, `Machine`…), `geo_readback2` (14), `icount_instruction`, `wheel_atlas`, `lamac_kolo.load_rings`, `wheel_programs.Wheel`, `f57v_device.fold`; do **language** z `word_order_operations` (25), `seam_table_canon`, `word_link_bound`, `e_state_mark`, `sieve_grammar`, `lamac_ramstav` (`core_span`, `unit_kind`, `Reading`), `class_search` a pěti dalších po jednom jménu; do **sources** z `unglued` (6, rozdělování slepených slov v `corpus`), `label_pages.read`, `slot_rings.cut`; do **plaintext** z `geo_readback` (`LatinModel`, `PLANT_TEXT`, `fold`, `letters_back`…); do **score** z `geo_readback`, `wheel_e_inverse` (pásma sigma), `lamac_view.piece_verdict`; do **control** z `page_e_given_skeleton`, `bench_shape_page` a nuly, které předepisuje skill: `order_beyond_seam.seam_shuffle`, `null_readings.permuted`; do **figures** pomocníci knihoven figur z `wheel_device_trial`, `wheel_device_step2`, `f66r_wheel_match`.

## Živé mimo analysis a box

- **bruteforcers/geo_readback**: `geo_readback`, `geo_readback2`, `geo_readback3`, `geo_readback_qonly_probe`; **bruteforcers/label_readback**: `label_readback`
- **wheel_vm** (11, beze změny do VM2): `wheel_vm`, `wheel_vm.c`, `wheel_vm_lib`, `build_wheel_vm`, `wheel_vm_power`, `wheel_vm_power_merge`, `wheel_vm_power_rerank`, `wheel_vm_power_rerank_probe`, `wheel_vm_known`, `wheel_vm_known_scribe`, `wheel_vm_bench`
- **pool** (12): `lamac_api`, `lamac_api_setup`, `lamac_bootstrap`, `lamac_dashboard`, `lamac_deploy`, `lamac_put_aside`, `lamac_view`, `lamac_metrics`, `lamac_pull`, `move_pool_outputs`, `pool_outputs`, `box_bundle_probe`
- **tools** (3): `build_site`, `clean_sync`, `corpus_table`
- **figures** (41): knihovny figur (`f57v_turntable`, `f66r_figure`, `theory_page_figures`, `f57v_virtual_wheel`, `label_pages`) a obrázky, které stojí jen na nich, na boxu a na `f57v_strips`. 16 dalších obrázků jde do archivu s měřením, které kreslí.

## Uzávěr

Kontrola (`manifest_check.py`, mimo repo; počítá graf znovu z kódu): 638 záznamů na 638 souborů, **0 hran z živého kódu do archivu** mimo vytažená jména, **0 hran mezi cílovými složkami** mimo `box/`, 15 hran, které fáze 1 řeže (pole `rez`: `metrics` zahodí 9 importů tabulek strojů, tři `*_floor` importy své rodiny). Zkouška opaku: `lines.py` přepsaný v kopii manifestu na `archive` dá 11 porušení a exit 1.

Výjimky v kontrole: `toplevel` ↔ `pool` (runner a jeho klient), import z `wheel_vm/` (do VM2 se nesahá; `q_anchor_sieve` z něj bere interpret) a `box/control/examples`, které dnes importují analýzy `abbreviation_law` a `page_e_given_skeleton` (ve fázi 1 se přestěhují k nim).

## Top 20 hraničních

1. `lamac.py` → archive. Je to lamač z 13. 10., ale i výchozí skript úlohy bez prefixu v `lamac_queue` a zdroj `pull_checkpoint`, `put_status`, `bundle_file`, `pid_alive` pro runner, `geo_readback` a `box.report` → ty do `box/job`.
2. `geo_readback.py` → bruteforcers. Zároveň je to de facto knihovna světa kola pro `wheel_vm`, `label_readback` a osm analýz: z jeho 131 jmen jich 51 jde do boxu (38 %). Druhá možnost: celý modul do `box/wheel` a vlna 1 zvlášť.
3. `metrics.py` → box/language. Jen se střihem: tabulky strojů (`machines_*`, `cipher_family`, `facts`, `core_gain`…) jdou do archivu.
4. `wheel_vm_power_merge.py` → wheel_vm. Zadání ho chce v `box/score`, ale `wheel_vm*` je do VM2 zamčené.
5. `verify_collect.py` → archive. Zadání ho řadí do pool, jenže ověřuje jen checkpointy síta (`sieve_axes`, `sieve_pool`).
6. `word_order_operations.py` → analysis/sev. Osm analýz stránky bere 25 z jeho 58 jmen; možná rovnou celý do `box/language`.
7. `fingerprints.py` → archive. Skill voynich (Kanon, bod 3) ho jmenuje jako kanonickou čtečku, živý kód ho ale neimportuje a nahradil ho `box.sources`.
8. `facts.py` → archive. Síto faktů (FAKTA oddíl M, `test_facts.py`); živě ho používal jen `metrics` a to se řeže.
9. `canon_recount.py` → archive/analysis (`prepsat`). Nese I169 až I171 (ve `smer.md`), ale stojí na osmi starých měřeních.
10. `quarter_automaton.py` → archive/analysis (`prepsat`), stojí na mrtvém `solver_kolo` (jeho `Wheel` a vlastní `Progress`).
11. `seam_ring_place.py`, `seam_physics.py` → archive/analysis (`prepsat`), stojí na vnitřku `lamac_hruba` a na `solver_kolo`.
12. `order_beyond_seam.py`, `null_readings.py` → archive/analysis. Nuly `seam_shuffle` a `permuted`, které skill předepisuje, jdou do `box/control`.
13. `wheel_e_inverse.py` → analysis/stranka. Jeho pásma sigma bere vlna 2 i její floor, ta jdou do `box/score`.
14. `label_pages.py` → figures. Jeho čtečka popisků `read()` čte ZL napřímo, patří do `box/sources`.
15. `f57v_virtual_wheel.py` → figures. Překrývá se s `box.wheel`, dnes ho importují už jen figury.
16. `figure_parts.py` → box/wheel. Kreslicí primitiva pod `f57v_drawing`; žádný jiný box se nehodí.
17. `reading_templates.py` → box/sources. Je to nástroj (šablony jeho čtení), ale `page_readings` z něj čte stránky.
18. `page_seed.py` → box/control. Pevná náhoda po stránkách; patří spíš do control než do sources.
19. `box_bundle_probe.py` → pool. Sonda nasazení, nikdo ji neimportuje.
20. Měření nad mrtvými rodinami s FAKTA ve `smer.md` / `sifra_zjisteni` (16, např. `hruba_replace_strength` = I199, `sieve_grammar` = I205) → archive/analysis, ne archive. Do toho 4 obrázky, které jmenuje tabulka původu v `build_site` (`grille_figures`, `mark_figures`, `mechanism_figures`, `synthesis_figures`), a 13 rejstříků `.md`, které se po přesunu přegenerují.

## Testy

Ze 129 souborů v `tests/` (1 774 testů v `--collect-only`, 93 dalších integration; `test_lamac_native.py` padá při sběru bez dockeru):

- **smazat 59 souborů, 534 testů**, z měření 26. 10. dohromady ~580 s: všechny `test_kostra*`, `test_sieve*`, `test_sito*`, `test_lamac*` kromě `test_lamac_api`, `_bootstrap`, `_dashboard`, `_metrics`, `_queue`, `_try`, `_view`, `test_solver_kolo*`, `test_reverzni_solver`, `test_wheel_programs`, `test_key_cap`, `test_night`, `test_facts`, `test_fingerprints*`, `test_f66r_stateful_wheel`, `test_inverse_sieve`, `test_native_sieve`, `test_seam_constraints`, `test_marker_position`, `test_quarter_automaton`, `test_wheel_part_gate`, `test_wheel_ring3_parts`, `test_wheel_assembly`, `test_bench_reading`, `test_verify_collect`
- **zůstává 51** (přesune se se svým předmětem), **do boxu 9** (`test_canon_alphabet`, `test_page_readings` → box/sources; `test_language_model*`, `test_cipher_units_slots` → box/language; `test_geo_readback_floor` → box/score; tři z `tests/box`)
- **rozdělit 10**: test živého modulu, který sahá i do archivu: `test_lamac_queue` (`lamac.PUSH_EVERY`…, spouští `lamac_verdict.py`), `test_bundle_subdir`, `test_lamac_view` (`lamac_hruba_rank`), `test_move_pool_outputs` (`verify_collect`), `test_page_seed` (`marker_position`, `quarter_automaton`), `test_corpus` (`words_once`), `test_word_link` (`lamac_hruba.read_lines`), `test_label_readback` a `box/test_report_progress` (`lamac` jako modul), `box/test_sources_parity` (srovnání s `fingerprints.readings` a `f66r_wheel_match`)

Budoucí `tests/` po skupinách. Doby jsou z jednoho měření 26. 10. (x86, za běhu jiných agentek); testy psané později změřené nejsou.

| skupina | souborů | testů | unit s | integration s | neměřených souborů |
|---|---|---|---|---|---|
| box (dnešní `tests/box`) | 13 | 100 | ? | ? | 13 |
| box/sources | 3 | 50 | 11,3 | 0 | 0 |
| box/language | 4 | 35 | 2,7 | 43 | 0 |
| box/control | 1 | 3 | 3,6 | 22 | 0 |
| box/score | 1 | 2 | ? | ? | 1 |
| bruteforcers/geo_readback | 5 | 111 | ? | ? | 5 |
| bruteforcers/label_readback | 1 | 4 | ? | ? | 1 |
| wheel_vm | 4 | 41 | ? | ? | 4 |
| pool | 6 | 438 | 4,7 | 0 | 1 |
| toplevel (runner) | 2 | 179 | 0,7 | 0 | 1 |
| tools | 1 | 6 | 0,2 | 0 | 0 |
| analysis (8 témat) | 27 | 262 | 1,1 | 0 | 23 |

Nad 60 s sám o sobě není žádný změřený test, který zůstává; nejdelší jsou `test_language_model` (integration 43 s) a `test_page_seed` (integration 22 s). Nad 60 s jsou jen testy ke smazání: `test_sito_stateful` (integration 174 s) a `test_lamac_sito` (73 s). 502 testů ve 48 souborech po 26. 10. změřených není; než se rozhodne o slow markeru, potřebují jeden běh `--durations` po skupinách (dnes jsem ho nepouštěla, běží pool).

## Odkazy v dokumentech

- **Markdown odkazů do přesouvaných souborů je 0.** Všech 182 md odkazů do `scripts/` míří na `INDEX.md` a 12 tematických stránek. Ty zůstávají na místě, jen se přegenerují.
- **Kódových cest `scripts/X.py` v md je 3 438 (na 612 souborů)**: 1 413 v běžných dokumentech, 309 v `remotefox/`, 1 076 v `docs/archiv`, 640 v tematických stránkách. `build_site` z nich dělá odkazy přes přesnou cestu; po přesunu přestanou odkazovat, chybu to nehodí. Místo přepisu stačí jedno pravidlo v `build_site`: `scripts/X.py` najít podle jména souboru v novém stromu. Na `remotefox/` se tak nesahá (bez jeho pokynu se tam nepíše).
- Řetězce `scripts/X` v kódu: 216 (97 souborů), z toho 20 v tabulce původu obrázků v `build_site`.

## Proti seznamům z 26. 10.

- Skripty: z 535 tehdejších shoda archiv → archiv u 301. **86 tehdy živých jde do archivu**: hlavně rodiny hrubé síly, kostry, síta a solveru, které tehdy běžely, a generátory, které táhl `metrics` (teď řez). **38 tehdejších archivních je živých**: 34 figur a knihoven figur (26. 10. se figury braly jako archiv, pokud je nejmenovala tabulka `build_site`), `clean_sync`, `corpus_table`, `label_state`, `self_citation` (Timm, podlaha geometrického hledání). 70 skriptů je novějších než seznam.
- Testy: 32 tehdy živých se maže (stejné rodiny), 5 tehdy archivních zůstává (`test_cipher_units_slots`, `test_seam_row_step`, `test_seam_table_canon`, `test_wheel_atlas`, `test_wheel_letter_turn`), 37 testů je novějších.

## Co z toho plyne pro fázi 1

- Ploché importy (`import lines`) po přesunu do podsložek přestanou fungovat: změní se 469 importních hran v 271 živých souborech a 359 v testech. Buď balíčky (`from box.language import lines`), nebo `PYTHONPATH` přes všechny složky; je to rozhodnutí, ne mechanika.
- Balík kódu pro pool nese jen `scripts/*.py`, `scripts/*.json` a `scripts/box/`, takže `bruteforcers/` a `wheel_vm/` v něm nejsou. `lamac_queue.SCRIPTS` skládá cestu jako `"../scripts/" + jméno` a úloha bez prefixu spouští `lamac.py` (archiv).
- Tabulka původu obrázků v `build_site` jmenuje 10 skriptů, které jdou do archivu (`grille_figures`, `mark_figures`, `mechanism_figures`, `synthesis_figures`, `machine_prism`, `machines_*`, `f57v_device`, `wheel_periods`), a dalších sedm, které jdou do `figures/` a `box/`: 20 cest k přepisu, obrázky zůstanou.
