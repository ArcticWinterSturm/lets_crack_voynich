# Results

Catalog of the folders of `data/results/`, generated from the headers of their README (the first `toml` block) by `scripts/tools/refaktor/results_readme.py catalog`; not written by hand. A folder = one run: `YYYY-MM-DD_name/`, several runs of one family in an envelope `YYYY-MM-DD_family/YYYY-MM-DD_name/`.

859 runs, 45 family envelopes; result written for 549, "not written" for 310.

## 2026-12-09

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [end_sets_next_start](2026-12-09_end_sets_next_start/README.md) | — | slabé: in the form in which the hypothesis was stated (pointer at the END of the item just written), no; the other endings at the turn that puts `y` under `q` hold the same or worse than on dealt wheels. With the point at the START of the item (turns 64 to 66) the other endings hold more often than on dealt wheels in hand 3 and, per paragraph, in hand 2 too; the difference is small (3 to 6 seams per hundred) and is carried mainly by `-n` / `-l` → `she-`. It is one of three tested forms of the point; a reader was not built | I445 | `workbench/b0/2026-12-09_lom/above_run.py, addendum above_more.py (shared above_common.py, tests test_above_common.py; wheel box.wheel.two_discs and two_beats, wheel nulls workbench/b0/2026-12-08_slozeni/beat_common.py, text and axis `clean` workbench/b0/2026-12-08_jednotky/unit_common.py, line shuffle workbench/b0/2026-12-09_sev/seam_common.py)` |
| [prefix_as_transition](2026-12-09_prefix_as_transition/README.md) | — | zčásti (popis, bez verdiktu o čtení): na předponě `qo` + `o` leží polovina švu ruky 2 a třetina švu ruky 3, s `l`, `y` 0,64 a 0,50, a celá ta část je `q`; `o` šev nenese. Předpona ale není funkce konce předchozího slova: ten o ní ví 0,14 z 1,52 bitu, vlastní jádro 0,67. V ruce 1 na předponě neleží skoro nic | I441 | `workbench/b0/2026-12-09_sev/seam_run.py (common seam_common.py, tests test_seam_common.py; texts and cleaning from workbench/b0/2026-12-08_stav/state_common.py)` |

## 2026-12-08

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [f66r_stretch_all_readers](2026-12-08_f66r_stretch_all_readers/README.md) | — | ne: the gate passed on the first split 49 cells (ring C 3, R 6, R with merged `-eody` 6, R without anchor `e` 14, run A 2, I423 with a given setting 6, I421 2; plus 10 repetitions of reader R under another cell name) and on the second 8 (C 1, R 4, A 3) and the manuscript does not read under any. Undecided: B, S and I430 entirely, I423 with a searched shift and searched regime (the home of the section hypothesis) and most axes of A and I421: the plant does not come back from 218 words | I436, I437 | `workbench/b0/2026-12-08_usek66/stretch_gate.py (units stretch_units.py, families stretch_families.py, an extra family and an exception stretch_more.py, pieces for the pool stretch_pool.py, demo stretch_show.py, summary stretch_summary.py)` |
| [qok_fixed_place](2026-12-08_qok_fixed_place/README.md) | — | ne as a procedure: that a word in `qok-` has at least one turn says only that its ending is the ending of some item of ring 3 or 4 (a wheel with a dealt inner disc gives the same number per word, other stems the same share); the turns of neighbouring words do not hold or walk in small steps more than in a shuffled text or on a dealt wheel; with tolerance no word determines the turn uniquely. Nothing stands above the nulls in both hands | I426, I427 | `workbench/b0/2026-12-08_qok/qok_measure.py (sums), qok_describe.py (tables), qok_show.py (lines word by word), qok_mask.py (addendum: mask over an item, path at an unwritable word), shared qok_common.py; component scripts/box/wheel/two_discs.py unchanged` |
| [skip_step_two_discs](2026-12-08_skip_step_two_discs/README.md) | — | the step as a rule ne: the turn that writes `qokeody` and `qokeeody` writes with `o` skipped `qokedy` and `qokeedy` (from the same ray), other words in `-edy` not; neighbouring sections `-eody` and `-edy` do not share a common turn better than a wheel with dealt items and than shifted boundaries; `o` cannot be predicted from the state of the wheel, both forms are written by the same ray. On hands 2 and 3 the drawn wheel with the step writes more words in `-edy` than the dealt wheels, but the whole difference is `qokedy` and `qokeedy`, that is one cut `qok|ar` above `oteeody` (I290) counted a hundred times | I425 | `workbench/b0/2026-12-08_vynech/skip_measure.py (sums), skip_describe.py (tables), skip_show.py (demos), two_pointers.py (two pointers, bench), skip_extra.py (stems, ambiguity, sums with the highest draw), shared skip_common.py; component scripts/box/wheel/two_discs.py` |
| [state_across_seam](2026-12-08_state_across_seam/README.md) | — | ne (10 pohledů syrového textu a 18 pohledů dodatku na očištěném textu, 12 stran ruky 2 a ruky 3, latina, dvě semínka): žádný pohled nečte. Žádný plant se stavem nemá šev o síle knihy (nejvýš tři čtvrtiny, na očištěném textu v jedné ruce 0,83) a vazbu lavice na konec `-n -r -s` na syrovém textu nejvýš ze třetiny. Nerozhodnuto: S1 s posunem úpravy, S2P, S2M (plant nepřečten), celý úsek s f66r; S3 a S4 na rukopis nešly | I438, I439, I440 | `workbench/b0/2026-12-08_stav/state_run.py (shared state_common.py; pieces for the pool state_pool.py, demo state_show.py, tests test_state_common.py)` |
| [two_beats_two_pointers](2026-12-08_two_beats_two_pointers/README.md) | — | ne: two beats in this form do not write more than a wheel with a dealt inner disc and the bench as a resetting of the turn adds nothing, on the drawn wheel or on a single one of 160 draws; the reader was not built. The three words of gain from the step at a bench in the reader's probe are given by the same search also to dealt wheels and to benches laid randomly | I435, I266 | `workbench/b0/2026-12-08_slozeni/beat_measure.py (counts), beat_describe.py (tables), beat_show.py (demos, the reader's numbers, step, pairs `-y` `q-`, reading back), shared beat_common.py; component scripts/box/wheel/two_beats.py` |
| [two_letters_per_word](2026-12-08_two_letters_per_word/README.md) | — | ne (A: 23 pohledů, 12 stran ruky 2 a ruky 3, latina, dvě semínka): žádný pohled nečte. 47 pohledů nerozhodnuto (plant nepřečten), mezi nimi celá osa B, kratší úseky a úseky s f66r. Slepá skvrna na plantech existuje a čtečka ji zavírá; rukopis v ní není | I430, I431 | `workbench/b0/2026-12-08_dvojice/pair_run.py (shared pair_common.py; pieces for the pool pair_pool.py, demo pair_show.py, pairs without a word pair_describe.py, check of the search pair_search_check.py); component scripts/box/battery/many_to_one_groups.py` |
| [undecided_views_staged_search](2026-12-08_undecided_views_staged_search/README.md) | — | ne: ze 125 nerozhodnutých pohledů I422 / I423 / I428 je po výměně hledání rozhodnutelných 36 (všechny I428: A 3, B 14, C 6, Q 2, R 9, S 2; 12, 6 a 3 strany ruky 2 a ruky 3) a žádný nečte; úsek s f66r je poprvé rozhodnutý (čtečka I422 s kotvou z kola, učit f57r + f88v, číst f66r: 3 buňky) a nečte. 89 pohledů zůstává nerozhodnuto: 61 klíč nevrací (volná kotva I422 a B `k2s8` hledáním, ostatní mezí textu nebo neurčeno), 11 klíč vrací a plant neprojde nulami (z toho 6 na 87 písmenech f57r), 17 jsou pohledy I423, které se nehnuly. I419, I421 a I423 jsou podle vzorku mez, ne hledání | I432, I433, I434 | `workbench/b0/2026-12-08_hledani/staged_gate.py (replacement of the search staged_common.py, reader adapters staged_readers.py, inventory inventory.py, sample staged_sample.py, section with f66r staged_special.py and staged_stretch.py, registration by parts staged_scope.py, parts for the pool staged_pool.py)` |
| [units_per_word_and_step](2026-12-08_units_per_word_and_step/README.md) | — | ne (100 registrovaných pohledů, latina, dvě semínka): žádný pohled nečte, žádná z 374 buněk nestojí nad všemi losy všech svých nul. 232 pohledů nerozhodnuto nebo mimo rozsah (plant nepřečten, plant nedrží tvar, krok s posunem úpravy nepuštěn kvůli stropu). Vedle: slovy úseku „jednotka = písmeno“ jazyk napsat nejde; přebytek „stejná kotva ob jedno“ je střídání tříd slov a po rozříznutí `l`-slov zesílí | I442, I443, I444 | `workbench/b0/2026-12-08_jednotky/unit_run.py (common unit_common.py; parts for the pool unit_pool.py, demonstration unit_show.py)` |

## 2026-12-07

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [anchor_over_words](2026-12-07_anchor_over_words/README.md) | — | ne (první běh: B 19 pohledů, C 6 pohledů; dodatek z 8. 12.: A běh na kotvě 64 pohledů, dvojice ob slovo 18, B s hledanou fází 6, C se čtvrtí z úpravy 1, C s opraveným plantem 5; 12, 6 a 3 strany ruky 2 a ruky 3, latina): žádný ze 119 pohledů, které brána poznala, nečte. Nerozhodnuto 41 + 50 pohledů (plant nepřečten), mezi nimi celé f57r + f66r; u čtyř pohledů C z prvního běhu (tři na 12 stranách, jeden na 6) opravený plant bránou neprojde, jejich „ne“ stojí jen na bráně s prvním plantem. Popis vedle čteček: stejná kotva ob jedno slovo je v obou rukou nad zamíchaným řádkem, zčásti (I429) | I428, I429 | `workbench/b0/2026-12-07_spoj/spoj_run.py (shared spoj_common.py and spoj_text.py; runs run_lengths.py, entropy bound ring_entropy.py, demo spoj_show.py, pieces for the pool spoj_pool.py); components scripts/box/battery/stem_runs.py and scripts/box/wheel/rays.py` |
| [anchor_shift_reader](2026-12-07_anchor_shift_reader/README.md) | — | ne (12, 6 a 3 strany ruky 2 a ruky 3; kotva z kola ve třech pravidlech i volná kotva na ose `sum near`; latina, na užším výběru italština, okcitánština, středohornoněmčina): žádný z 31 pohledů, které brána poznala, nečte. f57r + f66r nerozhodnuto (brána tam neprošla), vedlejší pravidlo tam nestojí | I422 | `workbench/b0/2026-12-07_kotva/anchor_run.py (shared anchor_common.py; demo anchor_show.py, ceiling anchor_ceiling.py, pieces for the pool anchor_pool.py); component scripts/box/battery/additive_key.py` |
| [grouped_edit_reader](2026-12-07_grouped_edit_reader/README.md) | — | ne (27 pohledů v latině, každé slovo nese číslici; a 25 pohledů dodatku: italština, okcitánština, středohornoněmčina a osa s přeskakovanými slovy): žádný pohled nečte, obě ruce leží v nulách; `k4ending` a 29 pohledů dodatku nerozhodnuto (brána tam plant nepoznala, neměřeno) | I421 | `workbench/b0/2026-12-07_skupiny/grouped_run.py (demo grouped_show.py, description grouped_repeats.py); component scripts/box/battery/edit_digits.py; further box.battery.many_to_one, box.control.dealt_values, box.control.line_nulls, box.plaintext.folded17` |
| [section_setting_reader](2026-12-07_section_setting_reader/README.md) | — | ne (ruka 2 od f75r a ruka 3 od f103r, 12, 6 a 3 strany; posun po odstavcích a po stránkách, režim M = 2 a 3 po odstavcích a M = 2 po řádcích, režim daný vloženým `o` na ruce 3, posun a režim čtený z prvního slova odstavce; f57r + f66r + f88v jen posun daný okrajovým / prvním slovem): žádný z 20 pohledů, které brána poznala, nečte. 18 pohledů nerozhodnuto (plant čtečka nenašla, nebo ho nepřečetla brána: u režimu M = 2 po stránkách a na 6 stranách byl plant nalezen a brána neprošla), mezi nimi posun po řádcích a všechno ostatní na f57r + f66r + f88v | I423 | `workbench/b0/2026-12-07_usek/section_run.py (shared section_common.py; demo section_show.py, pieces for the pool section_pool.py); components scripts/box/battery/section_key.py and scripts/box/control/section_nulls.py` |
| [two_disc_section_reader](2026-12-07_two_disc_section_reader/README.md) | — | as a whole procedure ne: the encipherer writes with one turn per section 12% of the words (with the nest 19%), a wheel with dealt items 11% (17%), shifted section boundaries the same; reading of the manuscript undecided and not run, because at the share of words that the encipherer can do in the manuscript (5 to 16%) the reader does not reliably find planted Latin: of 20 sparse plants two passed and not one repeated with a second seed | I424 | `workbench/b0/2026-12-07_disky/disc_describe.py (description), disc_show.py (demo, breaks), disc_reader.py (reader, plant, nulls), disc_pool.py (pieces for the pool), shared disc_common.py; component scripts/box/wheel/two_discs.py` |

## 2026-12-05

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [homofon_reader](2026-12-05_homofon_reader/README.md) | — | ne (na 12 stranách ruky 2 a ruky 3, osa „vynechat“, latina; italština, okcitánština a středohornoněmčina na K64): žádný z 11 registrovaných pohledů nečte, obě ruce leží v nulách; f57r + f66r a délky 1 000 až 1 500 slov nerozhodnuto (brána tam neprošla, neměřeno) | I419 | `workbench/b0/2026-12-05_homofon/homofon_run.py (common homofon_common.py; example homofon_show.py); components scripts/box/battery/many_to_one.py, scripts/box/control/line_nulls.py, scripts/box/plaintext/folded17.py` |
| [selection_sieve](2026-12-05_selection_sieve/README.md) | — | ne pro filtr „šibenice“ (K48, 12 stran, obě ruce); nerozhodnuto pro `qo-`, lavici, `-dy` a „za `daiin` …“ (brána neprošla, na rukopisu neměřeno) | I420 | `workbench/b0/2026-12-05_homofon/sieve_run.py (shared sieve_common.py, reader homofon_common.py; demo sieve_show.py); null `subset_like` in scripts/box/control/line_nulls.py` |

## 2026-12-04

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [carrier_stem_walk](2026-12-04_carrier_stem_walk/README.md) | — | Ne (kontrola prošla): kmeny po sobě jdoucích slov po sousedních položkách prstence nechodí, ani v jedné ze 72 variant. Na f66r test nemá sílu (5 dvojic). | I411 | `workbench/b0/2026-12-04_kmen/stem_common.py (stem, match, step, nulls, walk in a line, planted text), stem_walk.py (registration, check, manuscript, gate, tables), stem_beside.py (side variants without a verdict), stem_show.py (example on words), test_stem_common.py, stem_slope.py (follow-up test A: slope along the line), stem_divider.py (follow-up test B: `daiin` as a divider), stem_language_a.py (follow-up test C: language A), test_stem_slope.py; from workbench/b0/2026-11-25_poradi/order_common.py nulls (a), (b) and p` |
| [e_o_d_by_paragraph](2026-12-04_e_o_d_by_paragraph/README.md) | — | Bez verdiktu (pohled). První odstavec f57r je jediný odstavec jazyka B s aspoň osmi znaky a nejvýš jednou výjimkou ve směru `o`; rozdané `o` takový odstavec nedá. Tabulka na kole lidský vzor pro odstavec neukáže: z 15 slov složí jedna dvojice položek tři. | I417 | `workbench/b0/2026-12-04_odstavec_o/paragraph_common.py (pattern, paragraphs, kinds of paragraphs, dealing `o`, runs of `e` outside the pattern), paragraph_show.py (parts counts, paragraphs, pages, beyond), wheel_table.py (table, null, dealt), test_paragraph_common.py; `install_at_source` was added to the component scripts/box/wheel/dealt_items.py with tests in tests/box/wheel/test_dealt_items.py` |
| [edit_sequence](2026-12-04_edit_sequence/README.md) | — | Nerozhodnuto podle registrace (kontrola neprošla): zpráva v číslicích bez stavu je v pořadí neviditelná, takže ji pořadí nevyloučí ani nepotvrdí. Co data říkají vedle: ruka 2 není „volba bez paměti“ (0,0273 bitu proti 0,0099 u nuly a, p 0,005; proti nule s 0,0184, p 0,005) a leží nad rozsahem zasazené zprávy (0,0024 až 0,0138); ruka 3 má 0,0083 proti 0,0034 (p 0,075) a nad nulami (b) a (s) nic; A nic. Je to 1 % bitů úpravy, ze 40 % opakování téhož symbolu, a přežije rozdání uvnitř řádku (p 0,030 a 0,915): úpravy se drží po řádcích, pořadí uvnitř řádku vidět není. | I413 | `workbench/b0/2026-12-04_retez/chain_common.py (chains, layout, baseline, measure, nulls, planted texts), chain_sequence.py (registration, parts of the run, gate), chain_battery.py (battery), chain_show.py (example on words), test_chain_common.py; stem and edit by import from workbench/b0/2026-12-04_kmen/stem_common.py and workbench/b0/2026-12-04_uprava/edit_common.py` |
| [ending_held_by_stretch](2026-12-04_ending_held_by_stretch/README.md) | — | Podle registrace NEROZHODNUTO na hlavní variantě (B ruka 2, N4, `y` / `dy`): držení má p 0,014, tedy mezi prahem „drží“ (0,01) a „volba na slovo“ (0,05). Věcně: nastavení držené po řádku nebo odstavci a přepínané skokem to není. Pokles na hranici řádku ani odstavce není (p 0,62; zasazený skok dává 5 až 13 rozptylů nuly, rukopis 0,3) a shoda je o 1,6 bodu nad nulou, ne o 6 až 13 jako u zasazeného nastavení. Vedle, na obou rukou B dohromady: drift (držení p 0,001, pokles p 0,71, místní p 0,001). | I415 | `workbench/b0/2026-12-04_konec/ending_common.py (pairs, table, values, nulls, planted texts), ending_held.py (registration, parts of the run, tables, gate), ending_show.py (example on words), ending_beside.py (post hoc lines), test_ending_common.py; stem and ending by import from workbench/b0/2026-12-04_kmen/stem_common.py and workbench/b0/2026-12-04_uprava/edit_common.py, dealing from workbench/b0/2026-12-04_fraze/phrase_common.py, table and `pooled` from workbench/b0/2026-11-24_meze/meze_line_unit.py` |
| [f57r_two_knobs](2026-12-04_f57r_two_knobs/README.md) | — | Bez verdiktu (pohled). Ukázka podporuje obě čtení zároveň a tím je nerozliší: slova prvního odstavce jsou v A (28 ze 41 je na tisíc slov častějších v A než v B) a jejich dvojčata bez `o` jsou běžná slova B (12 z 15). Kombinace není jediná: stejnou má odstavec f88v.15 až .20 v jazyce A (ruka 1) a těsněji f105r.14 až .16 v B (ruka 3). | I418 | `workbench/b0/2026-12-04_knofliky/two_knobs.py (parts show and table); pattern and paragraphs from workbench/b0/2026-12-04_odstavec_o/paragraph_common.py` |
| [inserted_o_across_bodies](2026-12-04_inserted_o_across_bodies/README.md) | — | Podle registrace NEROZHODNUTO (NIC SE NEDRŽÍ) na hlavní variantě (B ruce 2 a 3): nastavení přes těla tam není a dávku těla míra také nevidí. Po pohledu, bez verdiktu: na f66r je to dávka jednoho těla (`k y`), přes těla nic; jediné místo v B, kde `o` nesou různá těla pohromadě, je první odstavec f57r, rubu listu s kolem. | I416 | `workbench/b0/2026-12-04_vlozene_o/inserted_common.py (pattern, body, pairs, values, nulls, planted texts), inserted_held.py (registration, parts of the run, gates), inserted_probe.py (strength probes before registration), inserted_show.py (example on words), inserted_beside.py (description after looking), test_inserted_common.py, test_inserted_held.py; from workbench/b0/2026-12-04_konec/ending_common.py the table, drops and the null of shifted boundaries, from workbench/b0/2026-12-04_kmen/stem_common.py the stem, from workbench/b0/2026-12-04_fraze/phrase_common.py the dealing, from workbench/b0/2026-11-24_meze/meze_line_unit.py `pooled`` |
| [repeated_stem_runs](2026-12-04_repeated_stem_runs/README.md) | — | Podle registrovaného pravidla „H2: úpravy se opakují s kmeny“, těsně: B ruce 2 a 3, N4, dvojice kmenů, 119 116 dvojic míst, `positions` 0,2310 proti nule a 0,2091 (p 0,002) a nule s 0,2282 (p 0,008); znaménko drží v ruce 2 (+0,0025), v ruce 3 (+0,0036) i při N3 (+0,0005). Jako opakovaný text to ale číst nejde: nad nulou s je to 0,3 procentního bodu, každá složka sama leží na úrovni jedné nuly švu (předpona na nule s, běhy `e` a konec na nule n) a nula držící šev z obou stran (post hoc, x) bere všechno (dvojice p 0,675, trojice p 0,421), přičemž zasazené H2 nad ní stojí v 10 z 10 textů. Co se s kmeny vrací, je šev, ne slova. | I414 | `workbench/b0/2026-12-04_fraze/phrase_common.py (sequences of stems, pairs of sites, agreement, nulls, planted texts), phrase_runs.py (registration, parts of the run, tables, gate), phrase_show.py (example on words), phrase_split.py (post hoc: seam from both sides), test_phrase_common.py; stem and edit by import from workbench/b0/2026-12-04_kmen/stem_common.py and workbench/b0/2026-12-04_uprava/edit_common.py, quires from scripts/analysis/stranka/bifolio_page_memory.py` |
| [stem_edit_capacity](2026-12-04_stem_edit_capacity/README.md) | — | Úprava není pravopis okolí: po okolí jí zbývá 96,6 % (ruka 2) a 96,5 % (ruka 3) bitů, po předchozím šifrovém textu 94,8 % a 94,2 %. Brána proti jazyku vyšla po rukou různě (ruka 2 „víc pravopis než jazyk“, z −3,45; ruka 3 „jako jazyk“, z −1,96), tedy podle registrace nerozhodnuto; latina i italština mají podíl přesně 1,000, takže brána měří jen to, že okolí v rukopise bere 3,5 %. Kontrola prošla. | I412 | `workbench/b0/2026-12-04_uprava/edit_common.py (word, conditions, estimate, planted texts, cut of a language), edit_capacity.py (registration, parts of the run, tables, gate, babble), edit_show.py (example on words), test_edit_common.py; stem and edit by import from workbench/b0/2026-12-04_kmen/stem_common.py` |

## 2026-12-02

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bifolio_i_bench](2026-12-02_bifolio_i_bench/README.md) | — | ch_share: drží v M + T dohromady podle pravidla zapsaného předem, jiná složka B s aspoň 3 dvojlisty není; i_mean těsně ne; nesou to vnější a dnes sousedící dvojlisty, od polohy ve složce to nejde odlišit; jen přepis ZL | I408, I409, I410 | `workbench/b0/2026-12-02_dvojlist/bifolio_mirror.py; bifolio_common.py; bifolio_leave_out.py (added afterwards); bifolio_page_link.py; bifolio_k_share.py; bifolio_position.py` |

## 2026-11-30

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [wheel_second_reading](2026-11-30_wheel_second_reading/README.md) | — | Čísla druhého čtení sedí ve všech třech. 1: zarovnání není (formálně slabé, síla 0,77). 2: úzké tvrzení (na kole žádné `dy` hned za `e`) platí jako popis; obecné „kolo píše jako A“ ne. 3: okraj není vzorek textu ani popisků (platí); jestli je vzorkem nápisů prstence 1, nerozhodnuto. | I405, I406, I407 | `workbench/b0/2026-11-30_overeni/second_common.py (reading in the wheel alphabet, splitting a run of `e`, profile, draws), gallows_over_row.py, wheel_endings.py, margin_as_ring1.py, test_second_common.py` |

## 2026-11-25

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [margin_examples](2026-11-25_margin_examples/README.md) | — | Nápis jako výstup kola při nastavení podle znaků bloku: ne (kontrola prošla, síla 1,00). Varianta „nápis = kotva na prstenci 1 + znak řady pod jejím řezem“: slabé, jen náznak (po prohlédnutí, bez zasazené kontroly). | I401 | `workbench/b0/2026-11-25_okraj/margin_common.py (state of the wheel from signs, copy, measure, search), margin_test.py (test with a check and a sample), margin_table.py (table of compositions and three observations by eye), margin_name.py (variant: name of a setting); builds on workbench/b0/2026-11-24_sloupec_volba/ring_choice_common.py` |
| [ring1_word_order](2026-11-25_ring1_word_order/README.md) | — | Ne (kontrola prošla): začátky slov po prstenci 1 nechodí. „Ne“ sahá po chůzi u poloviny slov; chůzi u třetiny slov a slabší míra nevidí. | I404 | `workbench/b0/2026-11-25_poradi/order_common.py (measure, nulls, planted text), order_walk.py (registration, check, manuscript, axes, steps, lines), order_break.py (post hoc view of the break), test_order_common.py` |
| [thread_beak_flow](2026-11-25_thread_beak_flow/README.md) | — | Flow A, B1 a B2 (zarovnání kruhů na znak a čtení položky nad / pod znakem): křehké při nezávislých posunech položek (při chybě do půl místa řady se změní 0,63 až 0,96 slov, při desetině místa 0,18 až 0,42). Svázané překreslení (`redrawn_run.txt`): pootočení celého kruhu zarovnání značkou pohltí (0,00 až 0,04), ale s počtem na řadě se na tuhých kruzích při chvění položky o půl glyfu změní 0,38 až 0,61 slov (měřítko zapsané předem: padá nad 0,30) a s celou položkou 0,23 až 0,26 (křehké). Zkouška f66r proti rozdanému kolu: nerozhodnuto (kontrola neprošla). Flow C a D (počítání znaků po pásu): sonda bez registrace a zasazeného textu, nesouzeno; překreslení se jich z konstrukce netýká, píšou 0,18 až 0,30 slov f66r stejně jako rozdané kolo. | I402 | `workbench/b0/2026-11-25_flow/flow_common.py (wheel as a value, reading sign against sign, cut by count, flow tables, writer, reader), flow_show.py (unambiguity, samples, features, redrawing), flow_f66r.py (f66r with the check), flow_count.py (probe of flows C and D), flow_redrawn.py (bound redrawing), test_flow_common.py` |
| [three_piece_flow](2026-11-25_three_piece_flow/README.md) | — | Ne (kontrola prošla, síla 1,00): prostřední kus není znak řady častěji než na rozdaném kole. Flow E navíc nevypadá jako kniha a tolik slov f66r jako on napíše i rozdané kolo. | I403 | `workbench/b0/2026-11-25_flow/flow_three.py; builds on flow_count.py (bands, windows) and flow_common.py (wheel as a value, dealing)` |

## 2026-11-24

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [battery_limits](2026-11-24_battery_limits/README.md) | — | platí jako mez: s nulou rodin `words` baterie nevidí žádnou šifru bez stavu, která zachová slovo otevřeného textu jako slovo šifry (ani dokonale přečtenou prózu); týká se členů bez stavu souzených touto nulou (untwist_sweep a untwist_tongues s `none`, čtenář `letters` bez otočení, autokey_orders jen s klíčem nulovaným na začátku slova), ne last_orders; vidí jen jazyk, který běží přes hranice slov, a tam čte i maďarštinu a staročeštinu jako „přečteno“; slabičný kód nevidí nikdy | I386 | `workbench/b0/2026-11-24_meze/meze_battery_limits.py (texts, paths, battery, reader), meze_limits_table.py (table)` |
| [bench_choice](2026-11-24_bench_choice/README.md) | — | zčásti: lavice s vysokým znakem je z větší části pravopis okolí a švu, zbývá asi 0,2 bitu volby na výskyt (jazyk A víc, B míň); `ch` proti `ee` je pravopis; chochol `sh` proti `ch` je skoro volná volba. Otvírák ne, ligatura `e`+znak+`e` platí pro knihu a jazyk B; v jazyce A stojí lavice tam, kde holý vysoký znak (žádné `e` nepohltí). Vysoký znak nejblíž místu 16: slabé; nejblíž znaku před: ne. | I383, I384, I385 | `workbench/b0/2026-11-24_lavice/bench_choice.py (entropy, both, opener, nearest)` |
| [codebook_state](2026-11-24_codebook_state/README.md) | — | ne v této rodině: žádný z 54 členů mřížky ani z 18 členů osy obsahu nedá všechny rysy naráz; nejblíž je stav z poslední jednotky, hlava = první jednotka + lavice podle stavu, vazba naučená z rukopisu, reset na řádku a obsah = latinská slabika (5 ze 7: šev, návaznost, délka, mezery F1, lavice), mimo jsou bity na slovo a slova nalezená z mezer; s obsahem = latinské slovo nesedí bity ani návaznost nikdy | I389, I390 | `workbench/b0/2026-11-24_meze/meze_codebook_state.py (run, content, show), meze_neighbour_edit.py (word as an edit of the previous one)` |
| [codebook_unit](2026-11-24_codebook_unit/README.md) | — | ne: žádný kódovník bez stavu nedá šev a ostatní rysy knihy naráz; šev o síle rukou 2 a 3 dá jen slabičný kódovník, jehož rám a koncovka nesou okrajová písmena slabiky, a ten má návaznost slov 7× až 20× vyšší a o 2 bity méně na slovo | I387 | `workbench/b0/2026-11-24_meze/meze_codebook_unit.py` |
| [column_ring_choice](2026-11-24_column_ring_choice/README.md) | — | f66r, znak staví prstenec, který ho má, a řádek se píše z paprsku: ne (kontrola prošla, síla 1,00). f66r, znak říká jen prstenec, ze kterého se bere: nerozhodnuto (kontrola neprošla). f49v: nerozhodnuto pro obě rodiny (kontrola neprošla). Nápis bloku jako místo na prstenci 1 (hypotéza z lomu, test s kontrolou): ne (kontrola prošla, síla 1,00). | I399, I400 | `workbench/b0/2026-11-24_sloupec_volba/ring_choice.py (test), ring_choice_common.py (wheel as a value, family, states), ring_choice_table.py (tables), ring_choice_word.py (inscription of a block, after looking), ring_choice_word_test.py (inscription of a block with a check); builds on workbench/b0/2026-11-24_sloupec/column_common.py and column_state.py` |
| [column_state](2026-11-24_column_state/README.md) | — | ne (H1 slabé ne, H2 ne, výseč ne kde kontrola prošla, H3 ne; f/p na prvním řádku jen s rukou a jazykem): B se skutečným sloupcem +19,5 proti nejlepšímu z rodiny na přeházených sloupcích medián +18,5, max +26,1 (p 0,33) při prošlé kontrole; A skok na zvláštním znaku ne, opak (řádek se zvláštním znakem je předchozímu blíž) slabě a i na rozdaném kole, tedy vlastnost písmen, ne kola | I391, I392 | `workbench/b0/2026-11-24_sloupec/column_where.py, column_first.py, column_state.py (common column_common.py; for a run outside workbench merged by make_try.py into one file try_sloupec_state.py, with box.report), column_carry.py (H1), first_line_fp.py (H3 f/p); exploratory probes, not components` |
| [count_cuts](2026-11-24_count_cuts/README.md) | — | slabé ne: v tvaru stroje `two` (jedna čtvrtina, role one / next) se láme už ř. 6; s rolemi podle místa ve slově a písmenem na 68 místech ř. 5 projde (8/8, ř. 6 5/8), ale kolo rozdané `matched` píše kotvu stejně a jeho stránek stejně nebo víc; konstantní počet píše méně než nit | I370, I371 | `scripts/bruteforcers/short_programs/count_cuts.py (anchor, show, --matched); kinds of cut in scripts/box/wheel/dialing.py (BY_COUNT, row_count_table); exploration in the machine `two` by the scripts workbench/b0/2026-11-24_pocet/demo_*.py (only indicative, see Limits)` |
| [e_placeholder](2026-11-24_e_placeholder/README.md) | — | zčásti: v jazyce A platí proti nule (p 0,0016, opraveno 0,004), v B a na jeho stránkách slabé (p 0,10 a 0,044); přímá předpověď V = 0 neplatí nikde (A 0,10, B 0,35); v B se láme na `ch`/`sh` + `e` + `d` | I380 | `workbench/b0/2026-11-24_znak/e_placeholder.py (common.py), description of the breaks e_breaks.py` |
| [e_placeholder_repeat](2026-11-24_e_placeholder_repeat/README.md) | — | I380 drží na obou půlkách A i po rukách (p 0,0018 a 0,0008), ale naslepo to není: hypotéza vznikla na celém A; mimo A (B) dál slabé. Varianta `ch` drží na sudých stránkách A (p 0,001) a v B zlepší V z 0,35 na 0,18 a p z 0,10 na 0,019, pod 0,01 ale nejde: slabé. Po rukách: drží ruka 1 (i s lavicí čtenou jako holý vysoký znak), ruce 2 a 3 ne; uvnitř ruky 3 drží A stránky a B ne, takže vazba jde s jazykem jako chování lavice, ale čtení lavice ji nevysvětluje: dvě vlastnosti jazyka A, zda jeden mechanismus, otevřené | I380 | `workbench/b0/2026-11-24_znak/e_placeholder.py (unchanged; new text sets only in common.py), workbench/b0/2026-11-24_znak/e_placeholder_ch.py (explore, judge)` |
| [foreign_circles](2026-11-24_foreign_circles/README.md) | — | kolo se v těchto mírách chová jako vzorek kruhového textu knihy: I344 dá každý kruh i úsek textu (platí); I327 okna na prstenci 1 nejvýš ze 61, ale cizí kruhy dosahují z 2,85 (slabé); f57v je „cizí“ (3. z 227 stránek), ale stejně jako kruhové texty vůbec, ne kvůli čtení ZL (platí) | I373 | ``workbench/b0/2026-11-24_zdi/foreign_circles.py measure | strange | rows` (a probe, not a component); measures from `scripts/analysis/kolo/ring_windows.py` and `joints.py` called unchanged` |
| [joint_spaces](2026-11-24_joint_spaces/README.md) | — | spoj je zčásti nezapsaná mezera: platí pro spoje za `l` (tabulka jako šev, vzdálenost 0,25), obecně slabé (0,548 proti 0,571 u švů s přeházenými slovy); mezera za dokončenou položkou ne: nakreslené kolo nedává nic navíc proti kolu složenému ze slov knihy | I374, I375, I376 | ``workbench/b0/2026-11-24_zdi/joint_spaces.py pairs | ends | show | plant | matched [--dealt]` (a probe, not a component; takes `spaces_rule.py` alongside)` |
| [last_orders](2026-11-24_last_orders/README.md) | — | ne: žádný ze 42 784 členů rukopis nečte; nejlepší člen stojí +0,089 nad nulou a +0,049 nad ostatními pořadími, přečtený zasazený text v každé vlastnosti a řezu aspoň třikrát výš; souzeno ve všech sedmi vlastnostech (zasazený text přečten v 671 dílech ze 672) | I369 | `scripts/analysis/slovo/last_orders.py nad state_sweep.py, state_more.py, autokey_orders.py, autokey_reader.py, untwist.py` |
| [line_centre](2026-11-24_line_centre/README.md) | — | (1) platí: řádek drží vysoký znak a délku běhu `e`, slabě volbu před vysokým znakem a `ch`/`sh`, skoro vůbec první jednotku a koncovku; (2) platí na ZL, slabě: to, co řádek drží, se mění pomalu driftem bez návratu a na hranici odstavce skočí; (3) ne / otevřené: znak sloupce se středem řádku nesouvisí, jen krok znaku po řadě jde slabě s velikostí změny středu (r +0,33 až +0,37, p 0,06 až 0,10, 30 až 32 řádků) | I394 | `workbench/b0/2026-11-24_meze/meze_line_centre.py; meze_line_unit.py and meze_line_state.py (unit, states)` |
| [line_plan](2026-11-24_line_plan/README.md) | — | zčásti: drift tříd E→A jde po absolutní poloze (počítá slova), drift `k`→`t` po poměrné (délka řádku známá předem); znaky navíc na začátku řádku jsou z 72 % znaky řady a sloupci f66r bližší než znaky navíc uvnitř, ale ne totožné; volba před `k`/`t` nese po poloze a konci předchozího slova ještě 0,99 z 1,13 bitu (platí, kontroly prošly) | I388 | `workbench/b0/2026-11-24_meze/meze_line_plan.py, meze_choice_slot.py, meze_e_run.py` |
| [paragraph_unit](2026-11-24_paragraph_unit/README.md) | — | (0)/(1) ne: odstavec není jednotka nastavení, předěl vysokého znaku na hranici odstavce je celý v prvním řádku odstavce (hlavička), bez něj zmizí; (2) ne pro první znak a první slovo, slabé ano jen pro mod běhu `e` prvního řádku → zbytek (drift úseku, ne nastavení); (5) za hlavičkou zbude jen slabá hranice obsahu (volba, `ch`/`sh`, první jednotka, celé slovo), ne nastavení | I395, I396 | `workbench/b0/2026-11-24_meze/meze_paragraph_unit.py; meze_first_line_map.py (first line remapped)` |
| [reader_table](2026-11-24_reader_table/README.md) | — | ne: na f66r i jeho stránkách se čte jednoznačně 3 až 15 % slov; žádná jedna informace na řádek (čtvrtina, půlka, prstenec, prstenec + čtvrtina, otočení `12|34`, `12|3|4`, `1|2|34`) řádek nepřečte a nic není nad kolem `matched`; se sloupcem nic; jeden jednoznačný kus má jen 20 až 38 % slov, rám jím daný není a proud znaků baterie nečte. Doslovný postup „písmeno → znak řady → položka nad ním → kus“ není prostý ani pro pisatele. | I377, I378, I379 | `workbench/b0/2026-11-24_ctenar/reader_table.py (table, settings, read, control), reader_turns.py (lines, pages, control; H2), reader_frame.py (frame, stream; H1)` |
| [ring4_column](2026-11-24_ring4_column/README.md) | — | ne: prstenec 4 není táž posloupnost jako sloupec f66r ani f49v; klíč v pořadí nic neříká (nasycený jednopísmennými značkami) | I393 | `workbench/b0/2026-11-24_sloupec/ring4_column.py (an exploratory probe, without box.report)` |
| [run_length](2026-11-24_run_length/README.md) | — | platí (s mezí): sousedé a místo ve slově řeknou o délce běhu `e` málo (free share 0,84 až 0,96 kanon, 0,74 až 0,88 ee), o počtu `i` víc (0,50 až 0,57); volná je délka za vysokým znakem, za `ch`/`sh` je skoro vždy jedno `e`; v B nese délka stránku, předchozí běh v řádku a začátek řádku | I382 | `workbench/b0/2026-11-24_znak/run_length.py (common.py); first word of a line line_start_runs.py` |
| [spaces_rule](2026-11-24_spaces_rule/README.md) | — | platí z velké části: mezeru vrátí okolí dvou znaků s přesností 0,90 a úplností 0,88 (jazyky ve 17 třídách úplnost 0,38 až 0,78, nula 0,04 a níž); zbytek otevřený, není náhodný (`l` uvnitř slova, `y` před vysokým znakem, nejisté mezery přepisu) | I372 | ``workbench/b0/2026-11-24_zdi/spaces_rule.py measure | show | rings` (a probe, not a component)` |
| [wordwise_null](2026-11-24_wordwise_null/README.md) | — | ne: rukopisní členové `none` nejsou nad nulou `chain` tam, kde zasazená latina je; holá E 0,60 je past, dá ji každý text se stejnými dvojicemi symbolů | I397, I386 | `workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py; nulls scripts/box/battery/decrypt.py (Reading.shuffled_inside, Reading.drawn_by_pairs), tests tests/box/battery/test_decrypt.py` |
| [wordwise_units](2026-11-24_wordwise_units/README.md) | — | ne: rukopis se jako šifra bez stavu slovo za slovo po jednotkách kanonu nečte na žádné ze čtyř os; kandidát není | I398 | `workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py (`--set units`); nulls scripts/box/battery/decrypt.py` |
| [write_order](2026-11-24_write_order/README.md) | — | slabé: po opravě na výběr začátku z 1,2 až 1,7 (p 0,013 až 0,12), síla na polovičním efektu 0,03 až 0,14; řada f57v mezi nejlepšími pořadími není (stoupání najde 0,74 až 0,87 proti 0,73 až 0,76); začátek `e` je u řady f57v vždy nejlepší | I381 | `workbench/b0/2026-11-24_znak/write_order.py (common.py); items of the wheel ring_items_order.py` |

## 2026-11-23

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [untwist_tongues](2026-11-22_untwist_tongues/README.md) | — | ne: v žádném z 27 jazyků nedá žádné pravidlo ani řez z rukopisu text; kusy, které v poolu vyšly 0,25 až 0,35 bitu na symbol nad svými nulami, při opakování se šesti nulami nad nulami nestojí (skóre textu samo se mezi běhy hledání liší až o 0,4) a čtou směs písmen | I360 | `scripts/analysis/slovo/untwist_tongues.py` |
| [autokey_orders](2026-11-23_autokey_orders/README.md) | — | ne na osmi stránkách, slabé ne na jeho čtyřech: z 12 224 členů žádný nad prahem (nejvýš +0,090, práh 0,15, zasazené od +0,48) a žádný nemá dvě hladiny startů; ZL A a B nezařazeno | I366 | `scripts/analysis/slovo/autokey_orders.py nad scripts/analysis/slovo/autokey_reader.py` |
| [autokey_probes](2026-11-23_autokey_probes/README.md) | — | pořadí abecedy a tabulku naráz z náhodného startu najít nejde (šest hledání, 0 úspěchů); s daným pořadím tabulku EM najde (0,97 až 0,99 písmen); řez `across` rukopis nečte, ne | I367, I368 | `probes in this folder (`given_order.py`, `soft_em.py`, `window_climb.py`, `pair_rows.py`, `across_pieces.py`; they are not components, they were run from `workbench/b0/2026-11-23_autokey/` of the thread's branch); the scheme `across` is in `scripts/analysis/slovo/move_reader.py` and `state_sweep.py`; `scripts/analysis/slovo/autokey_reader.py` arose from `given_order.py`` |

## 2026-11-22

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [edy_line](2026-11-22_edy_line/README.md) | — | slabé ne: nejlepší báze `pair` napíše 37 z 80 výskytů `-edy`, všechny jako předpona + `d` + `y` (konec `saly` prstence 1) při jednom T, `matched` 27,8 (2 z 10 losů stejně nebo výš); přes 12 bází je nakreslené kolo nad všemi nebo skoro všemi losy `matched` u 5, u ostatních uvnitř; „při jednom T“ je triviální (týž kus) | I365 | `scripts/analysis/kolo/pair_readable.py` |
| [envelope_turns_dealt](2026-11-22_envelope_turns_dealt/README.md) | — | proti nule `dealt`: obálka ano (92 ze 106 bází nad všemi 10 losy, všech 92 `pair`), čtení ne (nakreslené minus rozdané +0,008 slov, 54 z 86 členů nad); proti férové nule `matched` je obálka `pair` jen z poloviny (50 z 96, +0,042; `2026-11-22_pair_readable/`). `pairgap` na rukopisu ne: 90 bází, 18 900 členů, latinu vrátí 2 493, nejlíp 0,344 slov jeho stránek, proti rozdanému +0,005 | I362, I364 | `scripts/analysis/kolo/envelope_turns.py` |
| [pair_readable](2026-11-22_pair_readable/README.md) | — | nula `dealt` natahovala znaky a dělala z poloviny artefakt; proti `matched` jednoznačnost ne (latinu vrátí 0,111 členů na nakresleném kole, 0,076 až 0,126 na `matched`, pod nakresleným 4 losy z 6), obálka `pair` jen z poloviny (nad všemi losy u 50 z 96 bází, +0,042; proti `dealt` bylo 92, +0,079), `pairgap` padá (5 z 96, +0,002) | I364 | `scripts/analysis/kolo/pair_readable.py` |
| [round_trip_prefix_short](2026-11-22_round_trip_prefix_short/README.md) | — | kontrola: jen `pairgap` je použitelná; `pairone` a `pairsecond` mají díru (jednoznakový kus se čte jako začátek páru) a na rukopis nešly. `pairgap` na rukopisu: `2026-11-22_envelope_turns_dealt/` (ne, strop 0,344) | I362 | `scripts/bruteforcers/short_programs/round_trip_prefix.py` |

## 2026-11-21

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [envelope_turns](2026-11-21_envelope_turns/README.md) | — | ne pro obálku jako míru kola: nakreslené kolo 0,7696 slov jeho stránek, rozdané v průměru 0,761 až 0,768 (2 až 5 z 10 losů stejně nebo výš); obálka `two3one` měří zásobu začátků položek prstenců 3 a 4, ne kde stojí. Jediná báze, kde uspořádání něco dělá, je `pair` (0,541 proti 0,468 ± 0,031, 0 z 10; z poloviny artefakt nuly, viz `2026-11-22_pair_readable/`). Otočení předpovídá jen šev | I363 | `scripts/analysis/kolo/envelope_turns.py` |
| [round_trip_prefix](2026-11-21_round_trip_prefix/README.md) | — | ne: z 390 096 členů várky `marknear2` vrátí latinu 61, aspoň 0,3 jeho stránek nerozebere nikdo, baterií nikdo; nejlepší 0,228 slov (q-slova 0,307); předpona z prstence 1 + jeden kus nenapíše `-edy` ani začátek `ch`/`sh` | I362 | `scripts/bruteforcers/short_programs/round_trip_prefix.py` |
| [round_trip_prefix_two](2026-11-21_round_trip_prefix_two/README.md) | — | ne: z 598 044 členů `two3one` vrátí latinu 18, nejlíp 0,322 slov jeho stránek, baterií nikdo; z 34 228 členů levných várek vrátí latinu 1 946, aspoň 0,3 nikdo (nejlíp 0,23); obálky složí až 0,77 slov, ale báze, které rukopis složí, nejdou jednoznačně číst | I362, I363 | `scripts/bruteforcers/short_programs/round_trip_prefix.py` |

## 2026-11-20

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [round_trip](2026-11-20_round_trip/README.md) | — | ne: z 1 045 580 členů baterií prošli 3 a žádný nestojí (C z 0,5 až 2,7, E z −0,8 až 1,0, latina nečitelná); strop okolo poloviny slov jeho stránek (nejlíp 0,514), slova `qo-` + cokoli jiného než `k` a lavice s vysokým znakem nečte skoro nikdo | I361 | `scripts/bruteforcers/short_programs/round_trip.py` |
| [untwist_sweep](2026-11-20_untwist_sweep/README.md) | — | ne: žádné pravidlo s viditelným pootočením nedá z rukopisu latinu, ani když se pořadí abecedy na řadě nepředpokládá; u kusů, které prošly baterií, leží ve slovech latinského slovníku nejvýš 0,49 písmen (medián 0,33), u zasazené latiny 0,56 až 0,74 | I359 | `scripts/analysis/slovo/untwist_sweep.py` |

## 2026-11-19

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [reader_sweep](2026-11-18_reader_sweep/README.md) | — | ne: žádné rozdělení slova na dva symboly pod žádným z pěti čtenářů nedá víc než pár setin bitu na symbol nad textem z vlastního řetězu; zasazená latina dává 0,3 až 0,5 | I341 | `scripts/analysis/slovo/reader_sweep.py` |
| [bench_sides](2026-11-19_bench_sides/README.md) | — | slabé ne: vliv lavice sahá jen o jedno slovo, řádek před a za lavicí se neliší, `p`/`f` se přes lavici nepřepíná; co se mění na sousedním slově, je známý šev (I330) nebo pravopis slova; jediná nová stopa (po slově s lavicí uvnitř nezačíná `ch`) je jen v jazyce A a na čtyřech stránkách a je vybraná po prohlédnutí | I343 | `scripts/analysis/kolo/bench_sides.py sides | split | same_start` |
| [joint_pieces](2026-11-19_joint_pieces/README.md) | — | rozsekání a místo řezu platí jako popis (slovo 2,07 až 2,25 kusu; hlava položky 3 znaky v 0,51 až 0,54); hypotézy na úhlech ne a podle jeho věty na přesných úhlech postup stát nemůže; v jednotkách položek a 68 poloh ne (slabé); místo řezu neurčuje nic mimo slovo, ani čtvrtina, ani prstenec (slabé ne); jeden pevný šev na položku nepíše víc než náhodné švy, takže „šev je vlastnost položky“ jako postup neobstálo | I348, I349, I350, I351, I352, I353 | `scripts/analysis/kolo/joint_pieces.py cut | thread | row_marks | row_marks_turned | row_piece | items | counts | count_quarters | count_purity | fixed_seam` |
| [joints](2026-11-19_joints/README.md) | — | popis platí: 0,84 / 0,80 / 0,88 dvojic uvnitř slova stojí uvnitř položky kola, spojů je krátký seznam stejný na čtyřech stránkách, v A i v B; natočení dvou prstenců, které by spoje položilo na paprsek, ne (slabé); spoj jako hranice sousedních položek ne (slabé); volná místa zvednou trojice jen na 0,58 až 0,66 | I344, I345, I346, I347 | `scripts/analysis/kolo/joints.py table | turns | borders | slots | after` |
| [state_sweep](2026-11-19_state_sweep/README.md) | state_sweep | ne: žádné pravidlo nemá ostrou špičku jednoho násobku; největší je +0,029 bitu na symbol, zasazené pravidlo dává +0,3 až +0,5. Co získá nad žádné pravidlo (nejvýš +0,048), získá pod každým násobkem stejně, tedy třídí slova. Platí pro abecedu položenou na řadu popořadě. | I358 | `scripts/analysis/slovo/state_sweep.py` |
| [step_reader](2026-11-19_step_reader/README.md) | — | ne: rukopis má pod nejlepším krokem nejvýš +0,016 bitu na symbol nad žádným krokem (v šesti případech z osmi je nejlepší krok 0), text se slovy řádku v jiném pořadí si najde až +0,020; zasazená latina +0,52 až +0,55 | I342 | `scripts/analysis/slovo/step_reader.py` |
| [word_marks](2026-11-19_word_marks/README.md) | — | slabé ano pro `q`, `ch` a `dy` jako značky mimo kus kola (zbytek slova je jedním kusem dvakrát častěji, mezi trojicemi 3. z 397, 90. z 791, 1. z 259); značky prstenec ani čtvrtinu neříkají (ne); vysoké místo má čtyři hlavní začátky `ok`, `ot`, `ch`, `sh` a rámy jsou položky kola, sloučení šestice jen mírně nad náhodné šestice; začátek a konec slova po položkách kola ne, prstenec 4 přes mezeru je táž věc jako I327 / I328 | I354, I355, I356, I357 | `scripts/analysis/kolo/word_marks.py out | use | high | start_end` |

## 2026-11-18

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [disc_reader](2026-11-18_disc_reader/README.md) | — | ne: rukopis má pod čtenářem dvou disků +0,021 a +0,022 bitu na symbol, text vylosovaný jen z jeho vlastního řetězu symbolů +0,018 až +0,034; zasazená latina +0,50 a +0,54 | I339 | `scripts/analysis/slovo/disc_reader.py` |
| [move_reader](2026-11-18_move_reader/README.md) | — | ne: rukopis má pod čtenářem posunů desetinu toho, co zasazená latina, a stejně nebo víc dá text vylosovaný jen z vazby sousedních symbolů rukopisu; smíšený čtenář podle švu nic | I338 | `scripts/analysis/slovo/move_reader.py` |
| [setting_reader](2026-11-18_setting_reader/README.md) | — | ne: značky řádky třídí (pravé značky nad rozdanými +0,040 a +0,087 bitu na symbol), ale rozdaná pořadí řádků tabulky dají totéž co pootočení (−0,009 a −0,005; u zasazené latiny je pootočení o +0,31 výš) a pořadí slov pod tím jazyk nenese | I340 | `scripts/analysis/slovo/setting_reader.py` |

## 2026-11-17

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bench_battery](2026-11-17_bench_battery/README.md) | — | ne: kandidát rukopis jako jazyk nečte; přečte čtvrtinu slov, míň než tentýž krok s náhodným mířením, a nad nulou celých slov nestojí. Kandidát byl artefakt chyby ve `steps.py` (I331 staženo), takže tohle čtení o kole nic neříká. | I332 | `scripts/bruteforcers/short_programs/bench_sieve.py battery_control | battery` |
| [dial_foursome](2026-11-17_dial_foursome/README.md) | — | ne (jen pro rodinu jednoho nože na disk): pořadí dokola nepíše víc než pořadí křížem, v žádném ze tří rozvržení a při žádném z obou počítání | I336 | `scripts/analysis/kolo/dial_foursome.py` |
| [foursome_rays](2026-11-17_foursome_rays/README.md) | — | ne pro kusy `whole` (celá položka), kde má míra sílu (se slovem jako čtveřicí slabý náskok pořadí dokola, 14 slov z 1 135); s řezanými kusy (`cut`) míra pořadí čtvrtin nevidí a rukopis se na ní nepouštěl | I337 | `scripts/analysis/kolo/foursome_rays.py` |

## 2026-11-16

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bench_seam](2026-11-16_bench_seam/README.md) | — | platí: lavice na začátku slova se řídí koncem předchozího slova. Po `-n`, `-r`, `-s` je skoro vždy, po `-y` a `-o` zřídka, první slovo řádku ji nemá. Drží uvnitř téhož slova i uvnitř téže stránky, v jazyce A i B. | I330 | `scripts/analysis/kolo/bench_seam.py shares | within | sieve` |
| [bench_sieve](2026-11-16_bench_sieve/README.md) | — | staženo pro kandidáta: člen, který pravidlo držel, byl artefakt chyby ve `steps.py` (opravené 17. 11.); rodina jako celek nad nulou nestojí. | I331 | `scripts/bruteforcers/short_programs/bench_sieve.py list | control | run | summary | confirm | jobs` |
| [ring_windows](2026-11-16_ring_windows/README.md) | — | slabé ano pro prstenec 1: jeho pořadí položek je v textu vidět nad vlastní přeházení i mimo čtyři stránky; proti běžnému textu stočenému do kruhu je nejvýš ze 41, ne o řád. Prstence 3 a 4 ne. | I327, I328 | `scripts/analysis/kolo/ring_windows.py count | looks | borders | text | plant | spaces | seams` |
| [seam_thread](2026-11-16_seam_thread/README.md) | — | ne: text tu polohu nepodporuje. Špička druhů švu při jednom pootočení (úhel na prstenci 3 = úhel na prstenci 4 + 66,15°) je vlastnost kresby: při něm leží nejvíc hranic prstence 4 nad stejným znakem prstence 3. Text z toho, co kresba nabízí, píše právě tolik, kolik dají samotné četnosti konců a začátků slov. | I329 | `scripts/analysis/kolo/seam_thread.py turns | kinds | nulls | lines | index | offer` |

## 2026-11-15

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [settings](2026-11-15_settings/README.md) | — | ne na obě otázky: stejný konec není jedno nastavení a slovo s málo způsoby většinou drží volný kus o jednom znaku, ne poloha kola | I335 | `scripts/analysis/kolo/line_ways.py settings` |

## 2026-11-14

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bench_letter](2026-11-14_bench_letter/README.md) | — | slabé ne: znaky z lavic nejsou u žádného postupu a disku mezi nejlepším procentem přiřazení; bez zasazeného textu, platí pro rodinu dvou disků z 13. 11. | I323 | `scripts/analysis/kolo/bench_letter.py` |
| [bench_through](2026-11-14_bench_through/README.md) | — | slabé ne pro oba dotazy v tomhle tvaru solveru; bez zasazeného textu, 53 lavic | I333 | `scripts/analysis/kolo/line_ways.py through` |
| [dial_alphabets](2026-11-14_dial_alphabets/README.md) | — | ne: žádný postup tvaru nedá každému písmenu vlastní kus; nejvýš 12 ze 17, a značky na vylosovaných úhlech dají aspoň tolik (kolo je na nich nebo pod nimi) | I325, I326 | `scripts/analysis/kolo/dial_alphabets.py` |
| [dial_plant](2026-11-14_dial_plant/README.md) | — | síta fungují: pravý postup najdou podle pokrytí, stav čtvrtiny i písmeno v lavici vidí; podmínka „čtenář čte jedním způsobem“ při volné kopii znaku splnit nejde ani pravým postupem | I324 | `scripts/analysis/kolo/dial_plant.py` |
| [dial_quarters](2026-11-14_dial_quarters/README.md) | — | slabé ne: lavice jako místa změny čtvrtiny ani disku nepíšou víc slov než stejný počet změn kdekoli; bez zasazeného textu, platí pro rodinu dvou disků z 13. 11. a 1 159 jejích postupů | I322 | `scripts/analysis/kolo/dial_quarters.py` |
| [neighbour_look](2026-11-14_neighbour_look/README.md) | — | pohled bez verdiktu; počtem nad nulou nic, test na 64 dvojicích nemá sílu | I334 | `scripts/analysis/kolo/neighbour_look.py` |
| [paragraph_start](2026-11-14_paragraph_start/README.md) | — | ne, obráceně: první řádek odstavce je vůči kolu nejdrobnější; celá slova kola na něm nepřevažují ani s vloženým znakem | I321 | `scripts/analysis/kolo/paragraph_start.py` |

## 2026-11-13

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [dial_seam](2026-11-13_dial_seam/README.md) | — | ne: kolo, jak je, nedrží sousedství textu líp než značky na vylosovaných úhlech; jediný přebytek nad pootočenými (oba kusy pod jedním nožem) je stejný i se značkami kdekoli | I320 | `scripts/analysis/kolo/dial_seam.py` |
| [dial_sieve](2026-11-13_dial_sieve/README.md) | — | ne, i s nulou: značky na vylosovaných úhlech dají přes celý tvar totéž co zvláštní znaky jako značky (5 losů), takže čitelné abecedy nejsou nález o značkách; zlom na `ch` na značkách nestojí a platí. Dříve: ne pro tvar „dva disky, jeden nůž a jeden druh kusu na disk“: z 4 198 400 postupů nemá žádný zároveň aspoň 0,7 slov stránek a aspoň 0,5 rozeznatelných písmen; čitelné abecedy napíšou polovinu slov a nepíšou hlavně slova s `ch`. První várka `dial_sieve.py run` (čtvrtina řady pevná pro disk na celý řádek) nejela, běžel jen její zkušební díl: není to výsledek | I314, I315, I316, I317, I318, I319 | `scripts/analysis/kolo/dial_sweep.py (run, jobs, summary, read); scripts/analysis/kolo/dial_sieve.py (line, read, list, run, jobs, summary); scripts/box/wheel/dialing.py` |
| [forward_sieve](2026-11-13_forward_sieve/README.md) | — | ne pro pevnou tabulku; ne pro roh se stavem (jeden otočný díl, jeden výstupní prstenec) | I299, I300 | `scripts/bruteforcers/short_programs/forward_sieve.py; scripts/bruteforcers/short_programs/seam_autokey.py (rule plain.* in wheel_rules.py)` |
| [practical_today](2026-11-13_practical_today/README.md) | — | beze změny proti 3. 11. | — | `scripts/bruteforcers/short_programs/practical.py` |

## 2026-11-11

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [autokey](2026-11-11_autokey/README.md) | — | ne pro tenhle tvar (slabé: bez zasazené kontroly; 80 ze 112 klíčů před `q` je `y`) | I306 | `scripts/analysis/kolo/line_ways.py autokey, module scripts/box/wheel/ways.py` |
| [between](2026-11-11_between/README.md) | — | ne pro tenhle tvar (bez nuly a plantu): kus z prostředka při jedné poloze skoro nic nepřidá | I310 | `scripts/analysis/kolo/line_ways.py wirings|taken --between, modules scripts/box/wheel/knife.py (spans, middles, Between), scripts/box/wheel/ways.py (Wired between)` |
| [inner](2026-11-11_inner/README.md) | — | autoklíč uvnitř slova: ne pro tyhle tři klíče (slabé); pevné lidské pootočení: ne; rozepsaná lavice: ne; znak pod značkou jako kus: slabá stopa u `ch` a `sh` (čtení, malé počty, bez plantu) | I311, I312 | `scripts/analysis/kolo/line_ways.py chain|turns|gain, switches --on and --on-signs; modules scripts/box/wheel/ways.py (Wired on), scripts/box/wheel/knife.py (On, lain)` |
| [layouts](2026-11-11_layouts/README.md) | — | rozvržení ani zapojení záporné výsledky nezpůsobuje; ř. 5 rozvržení nevybírá (čtení, bez nuly) | I307 | `scripts/analysis/kolo/line_ways.py layouts` |
| [left_out](2026-11-11_left_out/README.md) | — | `ch` a `sh` uvnitř slova se nechovají jako opsaný znak: bez nich je zbytek obyčejné slovo kola (čtení se srovnáním, bez losované nuly a bez zasazené kontroly) | I308 | `scripts/analysis/kolo/line_ways.py left_out` |
| [marks](2026-11-11_marks/README.md) | — | který disk se točí, je vlastnost solveru, ne textu; přeskočený znak pod druhou značkou: ne; všechny zvláštní znaky jako značky naráz: ne; `-eedy` na kole není (pozorování) | I313 | `scripts/analysis/kolo/line_ways.py marks|beaks, module scripts/box/wheel/ways.py (Wired.pointing, Wired.lies, Wired more, writes); the probes in `put_in_probe_run.txt` have no command` |
| [never](2026-11-11_never/README.md) | — | seznam: 161 členů z 1 175 nenapíše žádná kombinace; společné mají hlavně `ch` nebo `sh` uvnitř slova (čtení) | I307 | `scripts/analysis/kolo/line_ways.py never` |
| [orders](2026-11-11_orders/README.md) | — | ne pro pevný cíl (slabé: bez zasazené kontroly, 127 slov) | I305 | `scripts/analysis/kolo/line_ways.py orders, module scripts/box/wheel/ways.py` |
| [stepped](2026-11-11_stepped/README.md) | — | nerozhodnuto: tenhle tvar pevný krok nevidí (křivka je plochá, skoro každé otočení napíše skoro totéž) | I309 | `scripts/analysis/kolo/line_ways.py stepped` |
| [taken](2026-11-11_taken/README.md) | — | nerozhoduje (čtení, bez nuly): dva úseky napíšou skoro každé slovo u každého znaku; místo holého `ch` určuje mez solveru, ne písař | I308 | `scripts/analysis/kolo/line_ways.py taken, modules scripts/box/wheel/ways.py (sources, item), scripts/box/wheel/knife.py (cuts)` |

## 2026-11-10

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [knife_hold](2026-11-10_knife_hold/README.md) | — | ne | I302 | `scripts/analysis/kolo/knife_sieve.py hold, module scripts/box/wheel/knife.py` |
| [knife_sieve](2026-11-10_knife_sieve/README.md) | — | ne | I301 | `scripts/analysis/kolo/knife_sieve.py sieve, module scripts/box/wheel/knife.py` |
| [line_ways](2026-11-10_line_ways/README.md) | — | nerozhodnuto | I303, I304 | `scripts/analysis/kolo/line_ways.py, module scripts/box/wheel/ways.py` |

## 2026-11-09

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [column_beak](2026-11-09_column_beak/README.md) | — | ne | — | `scripts/analysis/kolo/four_discs.py column (plant, power, f66r), modules scripts/box/wheel/thread.py and moves.py` |
| [fewer_discs](2026-11-09_fewer_discs/README.md) | — | ne | — | `scripts/analysis/kolo/column_three_discs.py, scripts/analysis/kolo/lazy_continuity.py, module scripts/box/wheel/moves.py (round 1 four_discs.py lazy)` |

## 2026-11-08

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [four_discs](2026-11-08_four_discs/README.md) | — | ne | — | `scripts/analysis/kolo/four_discs.py (data, walk, plant, gate, breaks, probe), module scripts/box/wheel/moves.py` |
| [thread_envelope](2026-11-08_thread_envelope/README.md) | — | ne | I296, I297, I298 | `scripts/analysis/kolo/thread_extract.py, scripts/analysis/kolo/thread_tables.py, scripts/bruteforcers/thread_envelope/thread_envelope.py (pool), module scripts/box/wheel/thread.py` |

## 2026-11-07

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [positions](2026-11-07_positions/README.md) | — | ne | I292 | `scripts/bruteforcers/short_programs/positions.py (`control`, `demo`, `rules-control`, `rules`, `rules-greedy`, `rules-uncovered`, `rules-read`, `rules-demo`, `i290`); readers of VM2 reading.py (`blocks_reader`, `offset_reader`, `Coverage.written`), spans.py (`ring_copies_reader`, `offset_span_reader`); the center of the wheel box/wheel/angle_rings.py (`centre`), steps.py (`Wheel(centre=True)`, `thread0`, `ray0`)` |
| [ring1_cut_angles](2026-11-07_ring1_cut_angles/README.md) | — | platí | I293 | `scripts/analysis/kolo/ring1_cut_angles.py` |
| [thread_path](2026-11-07_thread_path/README.md) | — | pozorování | I290 | `scripts/analysis/kolo/thread_path.py` |
| [thread_point](2026-11-07_thread_point/README.md) | — | ne | I291 | `scripts/bruteforcers/short_programs/thread_point.py (`known`, `measure`, `null`, `structure`); gate scripts/bruteforcers/short_programs/thread_point_gate.py; components steps.py, spans.py, reading.py, sieves.py, box/wheel/angle_rings.py (dealt), box/wheel/geometry_vm.py, vm2/views.py, vm2/program0.py` |
| [thread_walk](2026-11-07_thread_walk/README.md) | — | ne | I294, I295 | `scripts/bruteforcers/short_programs/thread_walk.py (`control`, `calibrate`, `measure`, `best`, `demo`); reader of VM2 reading.py (`thread_walk_reader`, `thread_walk_model`)` |

## 2026-11-06

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [beak](2026-11-06_beak/README.md) | — | ne v prostoru: q1–q4 i `any`, 1–3 kroky, výstup prstenec 1/3/4, zarážka `v` nebo `v` + číslovaný znak | I285 | `scripts/bruteforcers/short_programs/beak_coverage.py; operation steps.py (span_book, BEAKS, SpanRing.stop, gap none)` |
| [frame_seam_turn](2026-11-06_frame_seam_turn/README.md) | — | ne pro 12|34 (efekt ≥ 6 rámů / ≥ 8 silných švů); slabé pro 1|2|34 a pro menší efekt | I286 | `scripts/analysis/kolo/frame_seam_turn.py` |
| [instructions](2026-11-06_instructions/README.md) | — | ne v prostoru: q1–q4, 1–3 kroky, výstupy `item`, `sign` a 34 pevných řezů, přepnutí na prstenec 1/3/4 (pro písmeno, nebo stav mezi vlastním a jedním dalším prstencem), lavice se znakem řady | I287 | `scripts/bruteforcers/short_programs/instructions_coverage.py, instructions_check.py; operation scripts/bruteforcers/short_programs/instructions.py` |
| [null_power](2026-11-06_null_power/README.md) | — | platí: v modelu bez výplně (F = 0) jsou programy vln 1–4 vyloučené, kandidáti floor byli šum; pravidlo floor je slepé vždy | I281 | `scripts/bruteforcers/short_programs/null_power.py, atoms_fit_scan.py` |
| [ring1_splice](2026-11-06_ring1_splice/README.md) | — | ne pro F1 a F2 jako celé skládání slova (bez výplně); ne pro slovo z 1–3 kusů jedné čáry při natočení vnitřního disku společném řádku (kontrola prošla) | I282 | `scripts/analysis/kolo/ring1_splice.py` |
| [seam_autokey](2026-11-06_seam_autokey/README.md) | — | ne v prostoru: q1–q4, 1–3 kroky (P-A), výstupy `item`, `sign` a 34 pevných řezů, zobáček na tentýž znak řady (8 variant) i na místo kusu na kole | I288 | `scripts/bruteforcers/short_programs/seam_autokey.py; operation scripts/bruteforcers/short_programs/wheel_rules.py (Rules.aim, aim_targets, piece_places)` |
| [seam_shape](2026-11-06_seam_shape/README.md) | — | ne v prostoru (mez pro 19 097 knih, hledání pro 6 ze 124 knih z prstence 1): q1–q4, 1–3 kroky, výstupy `item`, `sign` a pevné řezy | I289 | `scripts/bruteforcers/short_programs/seam_shape.py (`bound`); operation scripts/bruteforcers/short_programs/wheel_rules.py (Rules.aim_table, table_keys, aim_targets)` |
| [spans](2026-11-06_spans/README.md) | — | ne v prostoru: kratší cestou i jen po směru hodin, vstup q1–q4, 0–2 kroky, výstup prstenec 1/3/4 | I283 | `scripts/bruteforcers/short_programs/spans.py, spans_check.py, spans_page.py; operation steps.py (span_book), reading reading.py (read_walking)` |
| [todo_uklid](2026-11-06_todo_uklid/README.md) | — | — | — | not written |
| [word_grammar](2026-11-06_word_grammar/README.md) | — | ne v prostoru: všech 4 962 gramatik `A:B:Z` s q1–q4 a 0–1 krokem, role `first1`/`first2`/`sign`/`item`/`before`/`after` na prstencích 1, 3, 4; pásmo „nic“ na obou stránkách, nad rodinovou nulou na obou 0 gramatik, nejlepší gramatika přečte jen 0,24–0,31 slov | I284 | `scripts/bruteforcers/short_programs/word_grammar.py, word_grammar_control.py, word_grammar_family.py` |

## 2026-11-05

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [short_programs_w3ei](2026-11-04_short_programs_eiclocks/2026-11-05_short_programs_w3ei/README.md) | — | slabé | I279 | `scripts/bruteforcers/short_programs/short_programs_eiclock.py` |
| [short_programs_w4rot](2026-11-04_short_programs_tworot/2026-11-05_short_programs_w4rot/README.md) | — | slabé | I280 | `scripts/bruteforcers/short_programs/short_programs_tworot.py` |
| [h2_tworot](2026-11-05_h2_tworot/README.md) | — | nic (kontrola prošla); slabé, čtení f66r stojí na volnosti | — | `scripts/analysis/f66r/h2_tworot.py` |
| [rules_fingerprints](2026-11-05_rules_fingerprints/README.md) | — | nerozlišitelné (kontrola neprošla: planty s pravidlem a bez se překrývají) | — | `scripts/analysis/kolo/rules_doublets.py, scripts/analysis/kolo/rules_qtail.py, scripts/analysis/kolo/rules_qtail_pages.py` |

## 2026-11-04

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [envelope_ring_offsets](2026-11-04_envelope_ring_offsets/README.md) | — | ne pro kusy slova po jedné niti napříč prstenci (od ~30 % slov); pro programy lamače (kus na písmeno) bez síly; rozdělení disků nezúženo | I273 | `scripts/analysis/kolo/envelope_ring_offsets.py` |
| [f66r_colops](2026-11-04_f66r_colops/README.md) | — | slabé (kontrola prošla; f66r nic nad náhodu, programy stránku nečtou) | I277 | `scripts/analysis/f66r/colops.py` |
| [f66r_column_agreement](2026-11-04_f66r_column_agreement/README.md) | — | kontrola zčásti (4 ze 7 plantů podle kritérií předem): sloupec najde 5 z 5 se správným k, nezávislý plant nic 2 z 2; kulatá cesta po řádcích čte jen při ztrátě písmen do ~0,2; vlna nad f66r připravená, nezařazená | I275 | `scripts/bruteforcers/short_programs/short_programs_f66rcol.py` |
| [short_programs_eiclocks](2026-11-04_short_programs_eiclocks/README.md) | — | platí; podmnožina slovo a řádek s periodou 2 doběhla, na f58r nic čitelného (slabé, I279, 2026-11-05_short_programs_w3ei/) | I271 | `scripts/bruteforcers/short_programs/short_programs_eiclock.py` |
| [short_programs_statecuts](2026-11-04_short_programs_statecuts/README.md) | — | platí (kontrola prošla); vlna 3 doběhla, na f58r nic čitelného (slabé, I274, 2026-11-04_short_programs_w3cut/) | I270 | `scripts/bruteforcers/short_programs/statecut_practical.py` |
| [short_programs_w3cut](2026-11-04_short_programs_statecuts/2026-11-04_short_programs_w3cut/README.md) | — | slabé | I274 | `scripts/bruteforcers/short_programs/short_programs_statecut.py` |
| [short_programs_tolerance](2026-11-04_short_programs_tolerance/README.md) | — | platí pro příznivé planty s chybami (zkouška); na vlnách 1 a 2 nic čitelného (slabé) | I272 | `scripts/bruteforcers/short_programs/retolerant.py` |
| [short_programs_tworot](2026-11-04_short_programs_tworot/README.md) | — | platí (kontrola prošla zčásti); vlna doběhla 5. 11., na f58r nic čitelného, dvě natočení nic nepřidají nad volnost (slabé, I280, 2026-11-05_short_programs_w4rot/) | I276 | `scripts/bruteforcers/short_programs/tworot_practical.py` |
| [short_programs_w2](2026-11-04_short_programs_w2/README.md) | — | slabé | I269 | `scripts/bruteforcers/short_programs/short_programs_ei.py` |
| [sign172_arm](2026-11-04_sign172_arm/README.md) | — | pozorování: rameno skloněné po směru hodin o 10 až 15° ve čtvrtinách 2 až 4; čtvrtina 1 bledá | — | `scripts/analysis/kolo/sign172_arm.py` |
| [wheel_rules](2026-11-04_wheel_rules/README.md) | — | kontrola prošla (16 ze 16 plantů, words nula 3 ze 3); rukopis f58r a f66r na dvou programech nic nad nulou (slabé) | I278 | `scripts/bruteforcers/short_programs/wheel_rules_probe.py` |

## 2026-11-03

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [ei_wave2](2026-11-03_ei_wave2/README.md) | — | platí | I267 | `scripts/bruteforcers/short_programs/short_programs_ei.py` |
| [ei_wheel](2026-11-03_ei_wheel/README.md) | — | zčásti | I265, I266 | `scripts/bruteforcers/short_programs/ei_wheel.py` |
| [short_programs_cuts](2026-11-03_short_programs_cuts/README.md) | — | platí jako počet; zčásti jako čtení | I263, I264 | `scripts/bruteforcers/short_programs/cut_families.py` |
| [short_programs_w1](2026-11-03_short_programs_w1/README.md) | — | slabé | I268 | `scripts/bruteforcers/short_programs/short_programs.py` |
| [short_programs_walks](2026-11-03_short_programs_walks/README.md) | — | zčásti | I259, I260, I261, I262 | `scripts/bruteforcers/short_programs/practical.py` |

## 2026-11-02

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [f58r_blind](2026-11-02_f58r_blind/README.md) | f58r_blind | nerozhodnuto | — | `scripts/bruteforcers/f58r_blind/f58r_blind.py` |
| [lang_power](2026-11-02_lang_power/README.md) | — | platí | — | `scripts/analysis/lang_power.py` |
| [short_programs](2026-11-02_short_programs/README.md) | — | ne (brána FAILED; nahrazena praktickým testem) | I260 | `scripts/bruteforcers/short_programs/gate.py` |
| [vm2_l34](2026-11-02_vm2_l34/README.md) | — | platí | — | `scripts/vm2/run0.py` |

## 2026-11-01

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bench_flag](2026-11-01_bench_flag/README.md) | — | ne | I251, I252 | `scripts/analysis/kolo/bench_flag.py` |
| [bench_ligature_opener](2026-11-01_bench_ligature_opener/README.md) | — | ne | I250 | `scripts/analysis/kolo/bench_ligature_opener.py` |
| [envelope_catalog](2026-11-01_envelope_catalog/README.md) | — | popis | — | `scripts/analysis/kolo/envelope_catalog.py` |
| [vm2_gate](2026-11-01_vm2_gate/README.md) | — | platí | — | `scripts/vm2/gate.py` |
| [wheel_rules](2026-11-01_wheel_rules/README.md) | — | zčásti | I253, I254, I255 | `scripts/analysis/kolo/wheel_rules.py` |

## 2026-10-31

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [analysis_remotefox_canon](2026-10-31_analysis_remotefox_canon/README.md) | — | description | I231, I198, I197, I188, I217, I215, I216, I160, I232, I234, I145, I90, I214, I207, I222, I220 | `scripts/analysis/run_all.py` |
| [analysis_zl_canon](2026-10-31_analysis_zl_canon/README.md) | — | description | I231, I198, I197, I188, I217, I215, I216, I160, I232, I234, I145, I90, I214, I207, I222, I220 | `scripts/analysis/run_all.py` |
| [neighbour_swap_steps](2026-10-31_neighbour_swap_steps/README.md) | — | ne | — | `scripts/analysis/slovo/neighbour_swap_steps.py` |

## 2026-10-30

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [analysis_remotefox_canon](2026-10-30_analysis_remotefox_canon/README.md) | — | description | I231, I198, I197, I188, I217, I215, I216, I160, I232, I234, I145, I90, I214, I222, I220 | `scripts/analysis/run_all.py` |
| [analysis_zl_canon](2026-10-30_analysis_zl_canon/README.md) | — | description | I231, I198, I197, I188, I217, I215, I216, I160, I232, I234, I145, I90, I214, I222, I220 | `scripts/analysis/run_all.py` |
| [baterie_b](2026-10-30_baterie_b/README.md) | baterie_b | popis | I146, I161, I200, I201, I203, I204, I206, I207, I210 | `scripts/analysis/run_all.py` |
| [analysis_remotefox_canon](2026-10-30_baterie_b/2026-10-30_analysis_remotefox_canon/README.md) | — | popis | I207, I201, I200, I206, I203, I204, I210, A23, I146, I161 | `scripts/analysis/run_all.py` |
| [analysis_zl_canon](2026-10-30_baterie_b/2026-10-30_analysis_zl_canon/README.md) | — | popis | I207, I201, I200, I206, I203, I204, I210, A23, I146, I161 | `scripts/analysis/run_all.py` |
| [geo_readback_readings_control](2026-10-30_geo_readback_readings_control/README.md) | — | platí | I248, I223, I238, I244, I246, I247 | `scripts/geo_readback_readings_control.py` |

## 2026-10-29

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [geo_readback2e](2026-10-29_geo_readback2e/README.md) | — | slabé / s výhradou | I246 | `scripts/bruteforcers/geo_readback/geo_readback2_floor.py` |
| [geo_readback2e_controls](2026-10-29_geo_readback2e_controls/README.md) | — | slabé / s výhradou | I246 | nezapsáno |
| [geo_readback3d](2026-10-29_geo_readback3d/README.md) | — | slabé | I247 | `scripts/bruteforcers/geo_readback/geo_readback3_floor.py` |

## 2026-10-28

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [geo_readback2c_controls](2026-10-27_geo_readback2/2026-10-28_geo_readback2c_controls/README.md) | geo_readback2 | ne / s výhradou | I238 | nezapsáno |
| [geo_readback2c_floor](2026-10-27_geo_readback2/2026-10-28_geo_readback2c_floor/README.md) | geo_readback2 | — | — | nezapsáno |
| [geo_readback2d](2026-10-27_geo_readback2/2026-10-28_geo_readback2d/README.md) | geo_readback2 | ne / s výhradou | I238 | `scripts/bruteforcers/geo_readback/geo_readback2_floor.py` |
| [geo_readback2d_floor](2026-10-27_geo_readback2/2026-10-28_geo_readback2d_floor/README.md) | geo_readback2 | — | — | nezapsáno |
| [geo_readback3b](2026-10-27_geo_readback3/2026-10-28_geo_readback3b/README.md) | geo_readback3 | ne / s výhradou | I244 | `scripts/bruteforcers/geo_readback/geo_readback3.py` |
| [geo_readback3b_controls](2026-10-27_geo_readback3/2026-10-28_geo_readback3b_controls/README.md) | geo_readback3 | ne / s výhradou | I244 | nezapsáno |
| [geo_readback3b_floor](2026-10-27_geo_readback3/2026-10-28_geo_readback3b_floor/README.md) | geo_readback3 | — | — | nezapsáno |
| [geo_readback3c](2026-10-27_geo_readback3/2026-10-28_geo_readback3c/README.md) | geo_readback3 | ne / s výhradou | I244 | `scripts/bruteforcers/geo_readback/geo_readback3_floor.py` |
| [geo_readback3c_floor](2026-10-27_geo_readback3/2026-10-28_geo_readback3c_floor/README.md) | geo_readback3 | — | — | nezapsáno |
| [geo_readback_qonly_probe](2026-10-28_geo_readback_qonly_probe/README.md) | — | — | — | `scripts/bruteforcers/geo_readback/geo_readback_qonly_probe.py` |
| [jump_map](2026-10-28_jump_map/README.md) | — | s výhradou | I243 | `scripts/analysis/kolo/jump_map.py` |
| [line_sign_turn](2026-10-28_line_sign_turn/README.md) | — | slabé / s výhradou | I245 | `scripts/analysis/f66r/line_sign_turn.py` |
| [qline_moves](2026-10-28_qline_moves/README.md) | — | slabé / s výhradou | I242 | `scripts/analysis/f66r/qline_moves.py` |

## 2026-10-27

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bench_switch](2026-10-27_bench_switch/README.md) | — | ne / platí | I241 | `scripts/analysis/lavice/bench_switch.py` |
| [geo_readback2_floor](2026-10-27_geo_readback2/2026-10-27_geo_readback2_floor/README.md) | geo_readback2 | — | — | `scripts/bruteforcers/geo_readback/geo_readback2_floor.py` |
| [geo_readback2b2](2026-10-27_geo_readback2/2026-10-27_geo_readback2b2/README.md) | geo_readback2 | ne | — | nezapsáno |
| [geo_readback2b2_floor](2026-10-27_geo_readback2/2026-10-27_geo_readback2b2_floor/README.md) | geo_readback2 | — | — | nezapsáno |
| [geo_readback2b2_floor2](2026-10-27_geo_readback2/2026-10-27_geo_readback2b2_floor2/README.md) | geo_readback2 | ne | — | `scripts/bruteforcers/geo_readback/geo_readback2_floor.py` |
| [geo_readback2c2](2026-10-27_geo_readback2c2/README.md) | — | ne | — | nezapsáno |
| [geo_readback2c2_floor](2026-10-27_geo_readback2c2_floor/README.md) | — | — | — | nezapsáno |
| [geo_readback3_show](2026-10-27_geo_readback3/2026-10-27_geo_readback3_show/README.md) | geo_readback3 | — | — | `scripts/bruteforcers/geo_readback/geo_readback3.py` |
| [icount_instruction](2026-10-27_icount_instruction/README.md) | — | zčásti / s výhradou / platí | I239, I240 | `scripts/analysis/slovo/icount_instruction.py` |
| [q_anchor_sieve](2026-10-27_q_anchor_sieve/README.md) | — | — | — | `scripts/analysis/q/q_anchor_sieve.py` |
| [wheel_vm_power](2026-10-27_wheel_vm_power/README.md) | — | — | — | `scripts/wheel_vm_power.py` |
| [wheel_vm_power_rerank](2026-10-27_wheel_vm_power_rerank/README.md) | — | — | — | `scripts/wheel_vm_power_rerank.py` |
| [wheel_vm_power_rerank_probe](2026-10-27_wheel_vm_power_rerank_probe/README.md) | — | — | — | `scripts/wheel_vm_power_rerank_probe.py` |
| [wheel_vm_power_rerank_probe_bound](2026-10-27_wheel_vm_power_rerank_probe_bound/README.md) | — | — | — | `scripts/wheel_vm_power_rerank_probe.py` |
| [wheel_vm_power_try](2026-10-27_wheel_vm_power_try/README.md) | — | — | — | `scripts/wheel_vm_power.py` |

## 2026-10-26

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [hruba_replace_strength](2026-10-19_hruba_old/2026-10-26_hruba_replace_strength/README.md) | hruba_old | ne | I199 | `scripts/archive/analysis/hruba_replace_strength.py` |
| [lamac_ramstav_fixed_control](2026-10-21_lamac_ramstav/2026-10-26_lamac_ramstav_fixed_control/README.md) | lamac_ramstav | ne | I191 | `scripts/archive/lamac_ramstav.py` |
| [lamac_ramstav_shift](2026-10-21_lamac_ramstav/2026-10-26_lamac_ramstav_shift/README.md) | lamac_ramstav | ne | I191 | `scripts/archive/lamac_ramstav.py` |
| [sieve_targets_remotefox](2026-10-22_sieve_targets/2026-10-26_sieve_targets_remotefox/README.md) | sieve_targets | — | — | `scripts/archive/analysis/sieve_targets.py` |
| [sieve_pool_check_m4](2026-10-23_sieve_pool/2026-10-26_sieve_pool_check_m4/README.md) | sieve_pool | kontrola neprošla / ne | I205 | `scripts/archive/sieve_pool.py` |
| [sieve_pool_check_m4_zl](2026-10-23_sieve_pool/2026-10-26_sieve_pool_check_m4_zl/README.md) | sieve_pool | — | — | `scripts/archive/sieve_pool.py` |
| [sieve_pool_negative_m4](2026-10-23_sieve_pool/2026-10-26_sieve_pool_negative_m4/README.md) | sieve_pool | kontrola neprošla / ne | I205 | `scripts/archive/sieve_pool.py` |
| [abbreviation_law_a_glyphs](2026-10-26_abbreviation_law_a_glyphs/README.md) | — | platí | I207 | `scripts/analysis/slovo/abbreviation_law.py` |
| [beak_window_items](2026-10-26_beak_window_words/2026-10-26_beak_window_items/README.md) | beak_window_words | nerozhodnuto / s výhradou | I231 | `scripts/analysis/kolo/beak_window_words.py` |
| [beak_window_words_look1](2026-10-26_beak_window_words/2026-10-26_beak_window_words_look1/README.md) | beak_window_words | nerozhodnuto | — | `scripts/analysis/kolo/beak_window_words.py` |
| [beak_window_words_look2](2026-10-26_beak_window_words/2026-10-26_beak_window_words_look2/README.md) | beak_window_words | nerozhodnuto | — | `scripts/analysis/kolo/beak_window_words.py` |
| [bench_event](2026-10-26_bench_event/README.md) | — | slabé / s výhradou | I217 | `scripts/analysis/lavice/bench_event.py` |
| [bench_neighbours](2026-10-26_bench_neighbours/README.md) | — | platí | I215 | `scripts/analysis/lavice/bench_neighbours.py` |
| [bench_shape_page](2026-10-26_bench_shape_page/README.md) | — | s výhradou | I216 | `scripts/analysis/lavice/bench_shape_page.py` |
| [bench_three_forms](2026-10-26_bench_three_forms/README.md) | — | zčásti / s výhradou | I221 | `scripts/analysis/lavice/bench_three_forms.py` |
| [bench_written_out](2026-10-26_bench_written_out/README.md) | — | s výhradou | I218 | `scripts/analysis/lavice/bench_written_out.py` |
| [bifolio_page_memory](2026-10-26_bifolio_page_memory/README.md) | — | ne | I209 | `scripts/analysis/stranka/bifolio_page_memory.py` |
| [box_control_abbreviation_law](2026-10-26_box_control_abbreviation_law/README.md) | — | platí | — | nezapsáno |
| [codeword_grammar](2026-10-26_codeword_grammar/README.md) | — | ne | I206 | `scripts/analysis/slovo/codeword_grammar.py` |
| [column_char_line_info](2026-10-26_column_char_line_info/README.md) | — | s výhradou | I210 | `scripts/analysis/f66r/column_char_line_info.py` |
| [core_vocabulary](2026-10-26_core_vocabulary/README.md) | — | slabé / s výhradou | I196 | `scripts/core_vocabulary.py` |
| [e_i_one_knob](2026-10-26_e_i_one_knob/README.md) | — | s výhradou | I222 | `scripts/analysis/stranka/e_i_one_knob.py` |
| [e_state_mark](2026-10-26_e_state_mark/README.md) | — | platí | I219 | `scripts/analysis/stranka/e_state_mark.py` |
| [f57v_glyph_angles_centre](2026-10-26_f57v_glyph_angles/2026-10-26_f57v_glyph_angles_centre/README.md) | f57v_glyph_angles | — | — | `scripts/f57v_glyph_angles.py` |
| [f57v_glyph_angles_ring1](2026-10-26_f57v_glyph_angles/2026-10-26_f57v_glyph_angles_ring1/README.md) | f57v_glyph_angles | — | — | `scripts/f57v_glyph_angles.py` |
| [f57v_glyph_angles_ring2](2026-10-26_f57v_glyph_angles/2026-10-26_f57v_glyph_angles_ring2/README.md) | f57v_glyph_angles | — | — | `scripts/f57v_glyph_angles.py` |
| [f57v_glyph_angles_ring3](2026-10-26_f57v_glyph_angles/2026-10-26_f57v_glyph_angles_ring3/README.md) | f57v_glyph_angles | — | — | `scripts/f57v_glyph_angles.py` |
| [f57v_glyph_angles_ring4](2026-10-26_f57v_glyph_angles/2026-10-26_f57v_glyph_angles_ring4/README.md) | f57v_glyph_angles | — | — | `scripts/f57v_glyph_angles.py` |
| [f76r_ruler_line](2026-10-26_f76r_ruler_line/README.md) | — | — | — | `scripts/analysis/kolo/f76r_ruler_line.py` |
| [gallows_e_setting](2026-10-26_gallows_e_setting/README.md) | — | — | — | `scripts/analysis/stranka/gallows_e_setting.py` |
| [geo_readback_beside](2026-10-26_geo_readback/2026-10-26_geo_readback_beside/README.md) | geo_readback | — | — | `scripts/bruteforcers/geo_readback/geo_readback.py` |
| [geo_readback_controls](2026-10-26_geo_readback/2026-10-26_geo_readback_controls/README.md) | geo_readback | slabé | — | `scripts/bruteforcers/geo_readback/geo_readback.py` |
| [geo_readback_floor](2026-10-26_geo_readback_floor/README.md) | — | slabé / s výhradou | I223 | `scripts/bruteforcers/geo_readback/geo_readback_floor.py` |
| [i_state_mark](2026-10-26_i_state_mark/README.md) | — | platí | I220 | `scripts/analysis/stranka/i_state_mark.py` |
| [i_state_mark_k1](2026-10-26_i_state_mark_k1/README.md) | — | — | — | `scripts/analysis/stranka/i_state_mark.py` |
| [label_readback_fRos](2026-10-26_label_readback/2026-10-26_label_readback_fRos/README.md) | label_readback | s výhradou | I227 | `scripts/bruteforcers/label_readback/label_readback.py` |
| [label_readback_fRos_floor](2026-10-26_label_readback/2026-10-26_label_readback_fRos_floor/README.md) | label_readback | s výhradou | I227 | `scripts/bruteforcers/label_readback/label_readback.py` |
| [label_readback_floor](2026-10-26_label_readback/2026-10-26_label_readback_floor/README.md) | label_readback | s výhradou | I227 | `scripts/bruteforcers/label_readback/label_readback.py` |
| [label_readback_h1_plant](2026-10-26_label_readback/2026-10-26_label_readback_h1_plant/README.md) | label_readback | — | — | `scripts/bruteforcers/label_readback/label_readback.py` |
| [label_readback_h1_plant_err](2026-10-26_label_readback/2026-10-26_label_readback_h1_plant_err/README.md) | label_readback | — | — | `scripts/bruteforcers/label_readback/label_readback.py` |
| [low_entropy_substitution](2026-10-26_low_entropy_substitution/README.md) | — | ne / platí | I203, I204 | `scripts/analysis/slovo/low_entropy_substitution.py` |
| [minim_agreement](2026-10-26_minim_agreement/README.md) | — | — | — | `scripts/analysis/stranka/minim_agreement.py` |
| [neighbour_wheel_steps](2026-10-26_neighbour_wheel_steps/README.md) | — | slabé / s výhradou | I213 | `scripts/analysis/lavice/neighbour_wheel_steps.py` |
| [page_autocorrelation](2026-10-26_page_autocorrelation/README.md) | — | — | — | `scripts/analysis/stranka/page_autocorrelation.py` |
| [page_colour_core_echo](2026-10-26_page_colour_core_echo/README.md) | — | platí | I201 | `scripts/analysis/stranka/page_colour_core_echo.py` |
| [page_colour_slots](2026-10-26_page_colour_slots/README.md) | — | platí | I201 | `scripts/analysis/stranka/page_colour_slots.py` |
| [page_turn_jump](2026-10-26_page_turn_jump/README.md) | — | — | — | `scripts/analysis/stranka/page_turn_jump.py` |
| [peel_page_layer](2026-10-26_peel_page_layer/README.md) | — | zčásti / s výhradou | I226 | `scripts/analysis/stranka/peel_page_layer.py` |
| [q_quarter_sign](2026-10-26_q_quarter_sign/README.md) | — | nepodpořeno / s výhradou | I232 | `scripts/analysis/q/q_quarter_sign.py` |
| [qo_after_y_pages](2026-10-26_qo_after_y_pages/README.md) | — | slabé / s výhradou | I234 | `scripts/analysis/q/qo_after_y_pages.py` |
| [rosette_known_text](2026-10-26_rosette_known_text/README.md) | — | uvnitř nul; teorii netestuje | — | `scripts/analysis/popisky/rosette_known_text.py` |
| [rosette_path_reverse_free](2026-10-26_rosette_path_reverse_free/README.md) | — | uvnitř nul; teorii netestuje | — | `scripts/analysis/popisky/rosette_path_reverse.py` |
| [rosette_roman_read](2026-10-26_rosette_roman_read/README.md) | — | uvnitř nul; teorii netestuje | — | `scripts/analysis/popisky/rosette_roman_read.py` |
| [seam_without_state](2026-10-26_seam_without_state/README.md) | — | platí | I214 | `scripts/analysis/sev/seam_without_state.py` |
| [sieve_word_length_gate](2026-10-26_sieve_word_length_gate/README.md) | — | kontrola neprošla | — | `scripts/archive/sieve_word_length_gate.py` |
| [wheel_atlas_f66r](2026-10-26_wheel_atlas/2026-10-26_wheel_atlas_f66r/README.md) | wheel_atlas | — | — | `scripts/analysis/kolo/wheel_atlas.py` |
| [wheel_atlas_top200](2026-10-26_wheel_atlas/2026-10-26_wheel_atlas_top200/README.md) | wheel_atlas | — | — | `scripts/analysis/kolo/wheel_atlas.py` |
| [wheel_atlas_page_turn](2026-10-26_wheel_atlas_page_turn/README.md) | — | ne | I198 | `scripts/analysis/kolo/wheel_atlas_page_turn.py` |
| [wheel_atlas_rules](2026-10-26_wheel_atlas_rules/README.md) | — | ne | I197 | `scripts/analysis/kolo/wheel_atlas_rules.py` |
| [wheel_e_inverse](2026-10-26_wheel_e_inverse/README.md) | — | platí | I224 | `scripts/analysis/stranka/wheel_e_inverse.py` |
| [wheel_inversion_seam](2026-10-26_wheel_inversion_seam/README.md) | — | platí / ne / s výhradou | I90, I192, I193, I194, I195 | `scripts/analysis/kolo/wheel_inversion_seam.py` |
| [wheel_ring_state](2026-10-26_wheel_ring_state/README.md) | — | platí / ne | I211, I212 | `scripts/analysis/kolo/wheel_ring_state.py` |
| [wheel_vm_bench](2026-10-26_wheel_vm_bench/README.md) | — | — | — | `scripts/wheel_vm_bench.py` |
| [wheel_vm_check](2026-10-26_wheel_vm_check/README.md) | — | — | — | `scripts/build_wheel_vm.py` |
| [wheel_vm_known_overlap](2026-10-26_wheel_vm_known_overlap/README.md) | — | dvě vady opravené, přeměření slabé / s výhradou | I230 | `scripts/wheel_vm_known_scribe.py` |
| [wheel_vm_known_scribe](2026-10-26_wheel_vm_known_scribe/README.md) | — | dvě vady opravené, přeměření slabé | — | `scripts/wheel_vm_known_scribe.py` |
| [word_order_operations](2026-10-26_word_order_operations/README.md) | — | zčásti / s výhradou | I200 | `scripts/analysis/sev/word_order_operations.py` |
| [word_start_beaks](2026-10-26_word_start_beaks/README.md) | — | slabé | — | `scripts/analysis/kolo/word_start_beaks.py` |
| [word_start_likelihood](2026-10-26_word_start_likelihood/README.md) | — | slabé | — | `scripts/analysis/kolo/word_start_likelihood.py` |
| [word_start_ring](2026-10-26_word_start_ring/README.md) | — | slabé | — | `scripts/analysis/kolo/word_start_ring.py` |

## 2026-10-25

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [lamac_ramstav_shift_control](2026-10-21_lamac_ramstav/2026-10-25_lamac_ramstav_shift_control/README.md) | lamac_ramstav | ne | I191 | `scripts/archive/lamac_ramstav.py` |
| [sieve_survivor_read2](2026-10-24_sieve_survivor_read/2026-10-25_sieve_survivor_read2/README.md) | sieve_survivor_read | ne / s výhradou | I184 | `scripts/archive/sieve_survivor_read.py` |
| [cipher_units_slots](2026-10-25_cipher_units_slots/README.md) | — | zčásti / s výhradou | I190 | `scripts/cipher_units_slots.py` |
| [cipher_units_slots_band](2026-10-25_cipher_units_slots_band/README.md) | — | zčásti / s výhradou | I190 | `scripts/cipher_units_slots.py` |
| [sieve_f_regime_check](2026-10-25_sieve_f_regime_check/README.md) | — | — | — | `scripts/archive/sieve_f_regime_check.py` |
| [wheel_coverage_bound](2026-10-25_wheel_coverage_bound/README.md) | — | platí | I188 | `scripts/analysis/kolo/wheel_coverage_bound.py` |
| [wheel_letter_turn_blocks](2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_blocks/README.md) | wheel_letter_turn | ne | I189 | `scripts/analysis/kolo/wheel_letter_turn.py` |
| [wheel_letter_turn_counter](2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_counter/README.md) | wheel_letter_turn | ne | I189 | `scripts/analysis/kolo/wheel_letter_turn.py` |
| [wheel_letter_turn_counter_1of2](2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_counter_1of2/README.md) | wheel_letter_turn | — | — | `scripts/analysis/kolo/wheel_letter_turn.py` |
| [wheel_letter_turn_counter_2of2](2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_counter_2of2/README.md) | wheel_letter_turn | — | — | `scripts/analysis/kolo/wheel_letter_turn.py` |
| [wheel_letter_turn_letter_1of2](2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_letter_1of2/README.md) | wheel_letter_turn | — | — | `scripts/analysis/kolo/wheel_letter_turn.py` |
| [wheel_letter_turn_letter_2of2](2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_letter_2of2/README.md) | wheel_letter_turn | — | — | `scripts/analysis/kolo/wheel_letter_turn.py` |

## 2026-10-24

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [sieve_pool_check_m3](2026-10-23_sieve_pool/2026-10-24_sieve_pool_check_m3/README.md) | sieve_pool | kontrola prošla / platí | I187 | `scripts/archive/sieve_pool.py` |
| [sieve_pool_check_m3u](2026-10-23_sieve_pool/2026-10-24_sieve_pool_check_m3u/README.md) | sieve_pool | kontrola prošla / platí | I187 | `scripts/archive/sieve_pool.py` |
| [sieve_pool_span_cost](2026-10-23_sieve_pool/2026-10-24_sieve_pool_span_cost/README.md) | sieve_pool | — | — | `scripts/archive/sieve_pool.py` |
| [cipher_units](2026-10-24_cipher_units/README.md) | — | ne | I182 | `scripts/cipher_units.py` |
| [cipher_units_rs](2026-10-24_cipher_units_rs/README.md) | — | ne | I182 | `scripts/cipher_units.py` |
| [hand2_survivor_read](2026-10-24_hand2_survivor_read/README.md) | — | žádný ruku 2 nečte / s výhradou | I179 | `scripts/archive/analysis/hand2_survivor_read.py` |
| [inverse_sieve_bench](2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_bench/README.md) | inverse_sieve | kontrola neprošla | — | `scripts/archive/analysis/inverse_sieve.py` |
| [inverse_sieve_check](2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_check/README.md) | inverse_sieve | kontrola neprošla / ne | I178 | `scripts/archive/analysis/inverse_sieve.py` |
| [inverse_sieve_check_records](2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_check_records/README.md) | inverse_sieve | — | — | `scripts/archive/analysis/inverse_sieve.py` |
| [inverse_sieve_check_small](2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_check_small/README.md) | inverse_sieve | kontrola neprošla | — | `scripts/archive/analysis/inverse_sieve.py` |
| [inverse_sieve_manuscript](2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_manuscript/README.md) | inverse_sieve | kontrola neprošla / ne | I178 | `scripts/archive/analysis/inverse_sieve.py` |
| [l2xd2_compl](2026-10-24_l2xd2_compl/README.md) | — | — | — | nezapsáno |
| [native_sieve_selfcheck_span_aarch64](2026-10-24_native_sieve/2026-10-24_native_sieve_selfcheck_span_aarch64/README.md) | native_sieve | — | — | `scripts/archive/native_sieve.py` |
| [native_sieve_selfcheck_span_x86](2026-10-24_native_sieve/2026-10-24_native_sieve_selfcheck_span_x86/README.md) | native_sieve | — | — | `scripts/archive/native_sieve.py` |
| [sieve_alphabet_check](2026-10-24_sieve_alphabet/2026-10-24_sieve_alphabet_check/README.md) | sieve_alphabet | platí | I185 | `scripts/archive/analysis/sieve_alphabet.py` |
| [sieve_alphabet_letters](2026-10-24_sieve_alphabet/2026-10-24_sieve_alphabet_letters/README.md) | sieve_alphabet | platí | I185 | `scripts/archive/analysis/sieve_alphabet.py` |
| [sieve_alphabet_regress](2026-10-24_sieve_alphabet/2026-10-24_sieve_alphabet_regress/README.md) | sieve_alphabet | platí | I185 | `scripts/archive/analysis/sieve_alphabet.py` |
| [sieve_fix_impact](2026-10-24_sieve_fix_impact/README.md) | — | platí | I180 | `scripts/archive/analysis/sieve_fix_impact.py` |
| [sieve_fix_impact_cost](2026-10-24_sieve_fix_impact_cost/README.md) | — | platí | I180 | `scripts/archive/analysis/sieve_fix_impact.py` |
| [sieve_profile_native](2026-10-24_sieve_profile/2026-10-24_sieve_profile_native/README.md) | sieve_profile | platí | — | `scripts/archive/sieve_profile.py` |
| [sieve_profile_python](2026-10-24_sieve_profile/2026-10-24_sieve_profile_python/README.md) | sieve_profile | — | — | `scripts/archive/sieve_profile.py` |
| [sieve_readback_audit_control](2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_control/README.md) | sieve_readback_audit | zčásti | — | `scripts/archive/analysis/sieve_readback_audit.py` |
| [sieve_readback_audit_control_designed](2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_control_designed/README.md) | sieve_readback_audit | zčásti | — | `scripts/archive/analysis/sieve_readback_audit.py` |
| [sieve_readback_audit_examples](2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_examples/README.md) | sieve_readback_audit | — | — | `scripts/archive/analysis/sieve_readback_audit.py` |
| [sieve_readback_audit_measure](2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_measure/README.md) | sieve_readback_audit | zčásti | — | `scripts/archive/analysis/sieve_readback_audit.py` |
| [sieve_readback_audit_measure_designed](2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_measure_designed/README.md) | sieve_readback_audit | zčásti | — | `scripts/archive/analysis/sieve_readback_audit.py` |
| [sieve_readback_audit_sample](2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_sample/README.md) | sieve_readback_audit | zčásti | — | `scripts/archive/analysis/sieve_readback_audit.py` |
| [sieve_survivor_read2_check](2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read2_check/README.md) | sieve_survivor_read | ne / s výhradou | I184 | `scripts/archive/sieve_survivor_read.py` |
| [sieve_survivor_read2_jobs](2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read2_jobs/README.md) | sieve_survivor_read | — | — | `scripts/archive/sieve_survivor_read.py` |
| [sieve_survivor_read_groups](2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read_groups/README.md) | sieve_survivor_read | — | — | `scripts/archive/sieve_survivor_read.py` |
| [sieve_survivor_read_nulltarget](2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read_nulltarget/README.md) | sieve_survivor_read | — | — | `scripts/archive/sieve_survivor_read.py` |
| [sieve_survivor_read_probe](2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read_probe/README.md) | sieve_survivor_read | slabé | — | `scripts/archive/sieve_survivor_read.py` |
| [sieve_survivor_read2_check1](2026-10-24_sieve_survivor_read2_check1/README.md) | — | ne | — | nezapsáno |
| [sieve_two_phase](2026-10-24_sieve_two_phase/README.md) | — | ne | I176 | `scripts/archive/sieve_two_phase.py` |
| [sieve_two_phase_sample](2026-10-24_sieve_two_phase_sample/README.md) | — | — | — | `scripts/archive/sieve_two_phase.py` |

## 2026-10-23

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [kostra_p4c_readback](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_readback/README.md) | kostra_p4c | slabé | — | `scripts/archive/analysis/kostra_p4c_readback.py` |
| [kostra_p4c_readback_remotefox](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_readback_remotefox/README.md) | kostra_p4c | — | — | `scripts/archive/analysis/kostra_p4c_readback.py` |
| [kostra_p4c_readback_seeded](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_readback_seeded/README.md) | kostra_p4c | ne | I164 | `scripts/archive/analysis/kostra_p4c_readback.py` |
| [kostra_p4c_readback_seeded_remotefox](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_readback_seeded_remotefox/README.md) | kostra_p4c | ne | I164 | `scripts/archive/analysis/kostra_p4c_readback.py` |
| [kostra_p4c_skip_readback](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback/README.md) | kostra_p4c | nerozhodnuto / s výhradou | I172 | `scripts/archive/analysis/kostra_p4c_skip_readback.py` |
| [kostra_p4c_skip_readback_control](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback_control/README.md) | kostra_p4c | nerozhodnuto | — | `scripts/archive/analysis/kostra_p4c_skip_readback.py` |
| [kostra_p4c_skip_readback_control_seeded](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback_control_seeded/README.md) | kostra_p4c | nerozhodnuto | — | `scripts/archive/analysis/kostra_p4c_skip_readback.py` |
| [kostra_p4c_skip_readback_control_seeded_remotefox](2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback_control_seeded_remotefox/README.md) | kostra_p4c | nerozhodnuto | — | `scripts/archive/analysis/kostra_p4c_skip_readback.py` |
| [line_start_state_remotefox](2026-10-22_line_start_state/2026-10-23_line_start_state_remotefox/README.md) | line_start_state | — | — | `scripts/archive/analysis/line_start_state.py` |
| [line_start_state_seeded](2026-10-22_line_start_state/2026-10-23_line_start_state_seeded/README.md) | line_start_state | s výhradou | I159 | `scripts/archive/analysis/line_start_state.py` |
| [line_start_state_seeded_remotefox](2026-10-22_line_start_state/2026-10-23_line_start_state_seeded_remotefox/README.md) | line_start_state | s výhradou | I159 | `scripts/archive/analysis/line_start_state.py` |
| [marker_position_five_reps30_seeded](2026-10-22_marker_position/2026-10-23_marker_position_five_reps30_seeded/README.md) | marker_position | žádný verdikt fakta se neobrátil / s výhradou | I165 | `scripts/archive/analysis/marker_position.py` |
| [marker_position_five_reps30_seeded_remotefox](2026-10-22_marker_position/2026-10-23_marker_position_five_reps30_seeded_remotefox/README.md) | marker_position | žádný verdikt fakta se neobrátil / s výhradou | I165 | `scripts/archive/analysis/marker_position.py` |
| [marker_position_remotefox](2026-10-22_marker_position/2026-10-23_marker_position_remotefox/README.md) | marker_position | — | — | `scripts/archive/analysis/marker_position.py` |
| [marker_position_seeded](2026-10-22_marker_position/2026-10-23_marker_position_seeded/README.md) | marker_position | s výhradou | I165 | `scripts/archive/analysis/marker_position.py` |
| [marker_position_seeded_remotefox](2026-10-22_marker_position/2026-10-23_marker_position_seeded_remotefox/README.md) | marker_position | — | — | `scripts/archive/analysis/marker_position.py` |
| [q_origin_remotefox](2026-10-22_q_origin/2026-10-23_q_origin_remotefox/README.md) | q_origin | — | — | `scripts/analysis/q/q_origin.py` |
| [q_origin_seeded](2026-10-22_q_origin/2026-10-23_q_origin_seeded/README.md) | q_origin | — | — | `scripts/analysis/q/q_origin.py` |
| [q_origin_seeded_remotefox](2026-10-22_q_origin/2026-10-23_q_origin_seeded_remotefox/README.md) | q_origin | — | — | `scripts/analysis/q/q_origin.py` |
| [quarter_automaton_hmm_f49v_remotefox](2026-10-22_quarter_automaton/2026-10-23_quarter_automaton_hmm_f49v_remotefox/README.md) | quarter_automaton | — | — | `scripts/archive/analysis/quarter_automaton.py` |
| [quarter_automaton_hmm_f66r_seeded_remotefox](2026-10-22_quarter_automaton/2026-10-23_quarter_automaton_hmm_f66r_seeded_remotefox/README.md) | quarter_automaton | — | — | `scripts/archive/analysis/quarter_automaton.py` |
| [quarter_automaton_remotefox](2026-10-22_quarter_automaton/2026-10-23_quarter_automaton_remotefox/README.md) | quarter_automaton | — | — | `scripts/archive/analysis/quarter_automaton.py` |
| [quarter_automaton_seeded](2026-10-22_quarter_automaton/2026-10-23_quarter_automaton_seeded/README.md) | quarter_automaton | s výhradou | I166 | `scripts/archive/analysis/quarter_automaton.py` |
| [quarter_automaton_seeded_remotefox](2026-10-22_quarter_automaton/2026-10-23_quarter_automaton_seeded_remotefox/README.md) | quarter_automaton | s výhradou | I166 | `scripts/archive/analysis/quarter_automaton.py` |
| [seam_physics_remotefox](2026-10-22_seam_physics/2026-10-23_seam_physics_remotefox/README.md) | seam_physics | — | — | `scripts/archive/analysis/seam_physics.py` |
| [seam_physics_seeded_remotefox](2026-10-22_seam_physics/2026-10-23_seam_physics_seeded_remotefox/README.md) | seam_physics | — | — | `scripts/archive/analysis/seam_physics.py` |
| [seam_ring_place_remotefox](2026-10-22_seam_ring_place/2026-10-23_seam_ring_place_remotefox/README.md) | seam_ring_place | — | — | `scripts/archive/analysis/seam_ring_place.py` |
| [seam_ring_place_seeded_remotefox](2026-10-22_seam_ring_place/2026-10-23_seam_ring_place_seeded_remotefox/README.md) | seam_ring_place | — | — | `scripts/archive/analysis/seam_ring_place.py` |
| [sieve_pilot_marker](2026-10-22_sieve_grammar/2026-10-23_sieve_pilot_marker/README.md) | sieve_grammar | žádná poloha není pseudonáhodná značka / s výhradou | I165 | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_targets_bench_e](2026-10-22_sieve_targets/2026-10-23_sieve_targets_bench_e/README.md) | sieve_targets | rozhodnutí remotefoxe 23. 10 / s výhradou / platí | I173, I175 | `scripts/archive/analysis/sieve_targets.py` |
| [sieve_targets_m28](2026-10-22_sieve_targets/2026-10-23_sieve_targets_m28/README.md) | sieve_targets | — | — | `scripts/archive/analysis/sieve_targets.py` |
| [bench_reading_axis_seeded](2026-10-23_bench_reading_axis/2026-10-23_bench_reading_axis_seeded/README.md) | bench_reading_axis | — | — | `scripts/analysis/lavice/bench_reading_axis.py` |
| [bench_reading_axis_seeded_zl](2026-10-23_bench_reading_axis/2026-10-23_bench_reading_axis_seeded_zl/README.md) | bench_reading_axis | — | — | `scripts/analysis/lavice/bench_reading_axis.py` |
| [bench_reading_axis_zl](2026-10-23_bench_reading_axis/2026-10-23_bench_reading_axis_zl/README.md) | bench_reading_axis | — | — | `scripts/analysis/lavice/bench_reading_axis.py` |
| [canon_recount](2026-10-23_canon_recount/README.md) | — | závěry drží kromě tří / platí / s výhradou | I169, I170, I171 | `scripts/archive/analysis/canon_recount.py` |
| [l2xd_cut](2026-10-23_l2xd_cut/README.md) | — | — | — | nezapsáno |
| [l2xd_cut_cost](2026-10-23_l2xd_cut_cost/README.md) | — | — | — | nezapsáno |
| [page_readings](2026-10-23_page_readings/README.md) | — | — | — | `scripts/page_readings.py` |
| [sieve_pool_check](2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/README.md) | sieve_pool | kontrola prošla, cena je známá / rozhodnutí remotefoxe 23. 10 / kontrola prošla / platí | I168, I181 | `scripts/archive/sieve_pool.py` |
| [sieve_pool_check_3lang](2026-10-23_sieve_pool/2026-10-23_sieve_pool_check_3lang/README.md) | sieve_pool | — | — | `scripts/archive/sieve_pool.py` |
| [sieve_pool_pilot_l2](2026-10-23_sieve_pool/2026-10-23_sieve_pool_pilot_l2/README.md) | sieve_pool | kontrola prošla, cena je známá / platí | I168 | `scripts/archive/sieve_pool.py` |
| [sieve_pool_pilot_l2_m1](2026-10-23_sieve_pool/2026-10-23_sieve_pool_pilot_l2_m1/README.md) | sieve_pool | kontrola prošla, cena je známá | — | `scripts/archive/sieve_pool.py` |
| [sieve_pool_skip_pilot](2026-10-23_sieve_pool/2026-10-23_sieve_pool_skip_pilot/README.md) | sieve_pool | nerozhodnuto / s výhradou | I172 | `scripts/archive/sieve_pool.py` |
| [word_link_check_machines](2026-10-23_word_link_check/2026-10-23_word_link_check_machines/README.md) | word_link_check | platí | I162 | `scripts/archive/analysis/word_link_check.py` |
| [word_link_check_remotefox](2026-10-23_word_link_check/2026-10-23_word_link_check_remotefox/README.md) | word_link_check | — | — | `scripts/archive/analysis/word_link_check.py` |
| [word_link_check_seeded_remotefox](2026-10-23_word_link_check/2026-10-23_word_link_check_seeded_remotefox/README.md) | word_link_check | — | — | `scripts/archive/analysis/word_link_check.py` |
| [word_link_retro](2026-10-23_word_link_check/2026-10-23_word_link_retro/README.md) | word_link_check | slabé / s výhradou | I163 | `scripts/archive/analysis/word_link_check.py` |
| [word_link_sieve](2026-10-23_word_link_check/2026-10-23_word_link_sieve/README.md) | word_link_check | platí | I162 | `scripts/archive/analysis/word_link_check.py` |
| [word_link_retro_reads](2026-10-23_word_link_retro_reads/README.md) | — | slabé | — | `scripts/word_link.py` |

## 2026-10-22

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [hruba_s3c_prevring](2026-10-19_hruba_old/2026-10-22_hruba_s3c_prevring/README.md) | hruba_old | nerozhodnuto / s výhradou | I153 | nezapsáno |
| [solver_kolo_motion](2026-10-21_solver/2026-10-22_solver_kolo_motion/README.md) | solver | slabé / s výhradou | I156 | `scripts/archive/solver_kolo_motion.py` |
| [solver_kolo_motion_check](2026-10-21_solver/2026-10-22_solver_kolo_motion_check/README.md) | solver | slabé / s výhradou | I156 | `scripts/archive/solver_kolo_motion.py` |
| [solverkolo_B_summary](2026-10-21_solverkolo/2026-10-22_solverkolo_B_summary/README.md) | solverkolo | ne / s výhradou | I147 | nezapsáno |
| [solverkolo_Bs_summary](2026-10-21_solverkolo/2026-10-22_solverkolo_Bs_summary/README.md) | solverkolo | ne / s výhradou | I147 | nezapsáno |
| [solverkolo_motion](2026-10-21_solverkolo/2026-10-22_solverkolo_motion/README.md) | solverkolo | — | — | `scripts/archive/solver_kolo_motion.py` |
| [solverkolo_motion_m3](2026-10-21_solverkolo/2026-10-22_solverkolo_motion_m3/README.md) | solverkolo | — | — | nezapsáno |
| [kostra_p4c_candidates](2026-10-22_kostra_p4c/2026-10-22_kostra_p4c_candidates/README.md) | kostra_p4c | ne | I155 | `scripts/archive/kostra_p4c_candidates.py` |
| [kostra_p4c_candidates_nulls](2026-10-22_kostra_p4c/2026-10-22_kostra_p4c_candidates_nulls/README.md) | kostra_p4c | — | — | `scripts/archive/kostra_p4c_candidates.py` |
| [kostra_p4c_candidates_shape](2026-10-22_kostra_p4c/2026-10-22_kostra_p4c_candidates_shape/README.md) | kostra_p4c | — | — | `scripts/archive/kostra_p4c_candidates.py` |
| [kostra_p4s_canon_check](2026-10-22_kostra_p4s_canon_check/README.md) | — | slabé / s výhradou | I150 | `scripts/archive/kostra_inscription_canon_check.py` |
| [label_state](2026-10-22_label_state/README.md) | — | popisky stav nepotřebují / platí | I161 | `scripts/analysis/popisky/label_state.py` |
| [navrh_sev_jako_podminka_2026-10-22](2026-10-22_navrh_sev_jako_podminka_2026-10-22/README.md) | — | ne / s výhradou | I151 | nezapsáno |
| [row_shift_geometry](2026-10-22_row_shift_geometry/README.md) | — | vlastnost kola, ne textu / platí | I157 | `scripts/archive/analysis/row_shift_geometry.py` |
| [sieve_axes_survivors](2026-10-22_sieve_grammar/2026-10-22_sieve_axes_survivors/README.md) | sieve_grammar | — | — | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_check](2026-10-22_sieve_grammar/2026-10-22_sieve_check/README.md) | sieve_grammar | platí | I152 | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_check3](2026-10-22_sieve_grammar/2026-10-22_sieve_check3/README.md) | sieve_grammar | platí | I152 | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_check3_axes](2026-10-22_sieve_grammar/2026-10-22_sieve_check3_axes/README.md) | sieve_grammar | — | — | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_check3_marker](2026-10-22_sieve_grammar/2026-10-22_sieve_check3_marker/README.md) | sieve_grammar | — | — | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_check3_seam](2026-10-22_sieve_grammar/2026-10-22_sieve_check3_seam/README.md) | sieve_grammar | — | — | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_pilot](2026-10-22_sieve_grammar/2026-10-22_sieve_pilot/README.md) | sieve_grammar | platí | I152 | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_pilot3](2026-10-22_sieve_grammar/2026-10-22_sieve_pilot3/README.md) | sieve_grammar | platí | I152 | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_pilot3_noM20](2026-10-22_sieve_grammar/2026-10-22_sieve_pilot3_noM20/README.md) | sieve_grammar | platí | I152 | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_pilot3_survivors](2026-10-22_sieve_grammar/2026-10-22_sieve_pilot3_survivors/README.md) | sieve_grammar | — | — | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_pilot_axes](2026-10-22_sieve_grammar/2026-10-22_sieve_pilot_axes/README.md) | sieve_grammar | — | — | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_pilot_seam](2026-10-22_sieve_grammar/2026-10-22_sieve_pilot_seam/README.md) | sieve_grammar | — | — | `scripts/archive/analysis/sieve_grammar.py` |
| [sieve_readback_check](2026-10-22_sieve_readback/2026-10-22_sieve_readback_check/README.md) | sieve_readback | řeže silně / s výhradou | I158 | `scripts/archive/analysis/sieve_readback.py` |
| [sieve_readback_pilot](2026-10-22_sieve_readback/2026-10-22_sieve_readback_pilot/README.md) | sieve_readback | řeže silně / s výhradou | I158 | `scripts/archive/analysis/sieve_readback.py` |
| [sieve_readback_survivors](2026-10-22_sieve_readback/2026-10-22_sieve_readback_survivors/README.md) | sieve_readback | — | — | `scripts/archive/analysis/sieve_readback.py` |

## 2026-10-21

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [kostra_p2v3_k2c23copy4wholernearest](2026-10-16_kostra/2026-10-21_kostra_p2v3_k2c23copy4wholernearest/README.md) | kostra | ne / s výhradou | I144 | `scripts/archive/kostra.py` |
| [kostra_p2v4_check](2026-10-16_kostra/2026-10-21_kostra_p2v4_check/README.md) | kostra | — | — | `scripts/archive/kostra.py` |
| [kostra_p2v4_tries](2026-10-16_kostra/2026-10-21_kostra_p2v4_tries/README.md) | kostra | — | — | `scripts/archive/kostra.py` |
| [kostra_p2v4_tries2](2026-10-16_kostra/2026-10-21_kostra_p2v4_tries2/README.md) | kostra | — | — | `scripts/archive/kostra.py` |
| [kostra_p3v4](2026-10-16_kostra_alphabet/2026-10-21_kostra_p3v4/README.md) | kostra_alphabet | — | — | `scripts/archive/kostra_alphabet.py` |
| [hruba_family_verdict](2026-10-19_hruba_old/2026-10-21_hruba_family_verdict/README.md) | hruba_old | ne / s výhradou | I148 | `scripts/archive/analysis/hruba_family_verdict.py` |
| [hruba_family_verdict_gain](2026-10-19_hruba_old/2026-10-21_hruba_family_verdict_gain/README.md) | hruba_old | ne / s výhradou | I148 | `scripts/archive/analysis/hruba_family_verdict_gain.py` |
| [hruba_s3b_candidate_prevword_k0](2026-10-19_hruba_old/2026-10-21_hruba_s3b_candidate_prevword_k0/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3b_candidate_prevword_k1](2026-10-19_hruba_old/2026-10-21_hruba_s3b_candidate_prevword_k1/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3b_candidate_prevword_km1](2026-10-19_hruba_old/2026-10-21_hruba_s3b_candidate_prevword_km1/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3b_cap2_plant](2026-10-19_hruba_old/2026-10-21_hruba_s3b_cap2_plant/README.md) | hruba_old | ne / s výhradou | I143 | nezapsáno |
| [hruba_s3b_controls](2026-10-19_hruba_old/2026-10-21_hruba_s3b_controls/README.md) | hruba_old | platí | I141 | nezapsáno |
| [hruba_s3b_gain_rerank](2026-10-19_hruba_old/2026-10-21_hruba_s3b_gain_rerank/README.md) | hruba_old | — | — | `scripts/archive/analysis/hruba_family_verdict_gain.py` |
| [hruba_s3b_indicator](2026-10-19_hruba_old/2026-10-21_hruba_s3b_indicator/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3b_page](2026-10-19_hruba_old/2026-10-21_hruba_s3b_page/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3b_page_check](2026-10-19_hruba_old/2026-10-21_hruba_s3b_page_check/README.md) | hruba_old | ne / s výhradou | I143 | `scripts/archive/hruba_s3b_family_check.py` |
| [hruba_s3b_page_cov20to40](2026-10-19_hruba_old/2026-10-21_hruba_s3b_page_cov20to40/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3b_prevword](2026-10-19_hruba_old/2026-10-21_hruba_s3b_prevword/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3c_check](2026-10-19_hruba_old/2026-10-21_hruba_s3c_check/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3c_indicator](2026-10-19_hruba_old/2026-10-21_hruba_s3c_indicator/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3c_nonsh_indicator](2026-10-19_hruba_old/2026-10-21_hruba_s3c_nonsh_indicator/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3c_nonsh_page_cov20to40](2026-10-19_hruba_old/2026-10-21_hruba_s3c_nonsh_page_cov20to40/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3c_page_cov20to40](2026-10-19_hruba_old/2026-10-21_hruba_s3c_page_cov20to40/README.md) | hruba_old | — | — | nezapsáno |
| [kostra_identity_check](2026-10-21_kostra_identity_check/README.md) | — | — | — | `scripts/archive/kostra_identity_check.py` |
| [kostra_identity_check_seamnone](2026-10-21_kostra_identity_check_seamnone/README.md) | — | — | — | `scripts/archive/kostra_identity_check.py` |
| [kostra_p2v3_s8_g24](2026-10-21_kostra_p2v3_s8_g24/README.md) | — | — | — | `scripts/archive/kostra_unwind.py` |
| [kostra_p2v4](2026-10-21_kostra_p2v4/README.md) | — | — | — | `scripts/archive/kostra_sieve.py` |
| [kostra_page_setting_check](2026-10-21_kostra_page_setting_check/README.md) | — | — | — | `scripts/archive/kostra_page_setting_check.py` |
| [lamac_ramstav_cap1_castilian](2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_cap1_castilian/README.md) | lamac_ramstav | ne / platí | I149 | `scripts/archive/lamac_ramstav.py` |
| [lamac_ramstav_cap1_latin](2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_cap1_latin/README.md) | lamac_ramstav | ne / platí | I149 | `scripts/archive/lamac_ramstav.py` |
| [lamac_ramstav_check](2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_check/README.md) | lamac_ramstav | ne / platí | I149 | `scripts/archive/lamac_ramstav.py` |
| [lamac_ramstav_tries](2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_tries/README.md) | lamac_ramstav | — | — | `scripts/archive/lamac_ramstav.py` |
| [ramstav_check](2026-10-21_ramstav_check/README.md) | — | ne / platí | I149 | nezapsáno |
| [remeasure_audit_2026-10-21](2026-10-21_remeasure_audit_2026-10-21/README.md) | — | — | — | nezapsáno |
| [s3b_cands](2026-10-21_s3b_cands/README.md) | — | — | — | nezapsáno |
| [s3b_rank](2026-10-21_s3b_rank/README.md) | — | — | — | nezapsáno |
| [seam_row_step](2026-10-21_seam_row_step/README.md) | — | ne / s výhradou | I146 | `scripts/analysis/sev/seam_row_step.py` |
| [seam_row_step_hmm_hook](2026-10-21_seam_row_step_hmm_hook/README.md) | — | ne / s výhradou | I146 | `scripts/analysis/sev/seam_row_step.py` |
| [seam_table_canon](2026-10-21_seam_table_canon/README.md) | — | platí / s výhradou | I145 | `scripts/analysis/sev/seam_table_canon.py` |
| [solver_kolo_check](2026-10-21_solver/2026-10-21_solver_kolo_check/README.md) | solver | ne / s výhradou | I147 | `scripts/archive/solver_kolo.py` |
| [solver_kolo_check_frame_tries](2026-10-21_solver/2026-10-21_solver_kolo_check_frame_tries/README.md) | solver | — | — | `scripts/archive/solver_kolo.py` |
| [solver_kolo_check_sieve_tries](2026-10-21_solver/2026-10-21_solver_kolo_check_sieve_tries/README.md) | solver | — | — | `scripts/archive/solver_kolo.py` |
| [solver_kolo_check_tries](2026-10-21_solver/2026-10-21_solver_kolo_check_tries/README.md) | solver | — | — | `scripts/archive/solver_kolo.py` |
| [solver_kolo_narrow17](2026-10-21_solver/2026-10-21_solver_kolo_narrow17/README.md) | solver | — | — | `scripts/archive/solver_kolo.py` |

## 2026-10-20

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [kostra_checks_units](2026-10-16_kostra/2026-10-20_kostra_checks_units/README.md) | kostra | platí | I139 | `scripts/archive/kostra.py` |
| [kostra_p2v2_rest](2026-10-18_kostra_p2v2/2026-10-20_kostra_p2v2_rest/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra.py` |
| [kostra_p2v2_s8_g24_summary](2026-10-18_kostra_p2v2/2026-10-20_kostra_p2v2_s8_g24_summary/README.md) | kostra_p2v2 | nerozhodnuto / s výhradou | I142 | `scripts/archive/kostra_p2v2_s8_g24_summary.py` |
| [hruba_indicator](2026-10-19_hruba_old/2026-10-20_hruba_indicator/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_plant_truth](2026-10-19_hruba_old/2026-10-20_hruba_plant_truth/README.md) | hruba_old | — | — | `scripts/archive/hruba_plant_truth.py` |
| [hruba_prevword](2026-10-19_hruba_old/2026-10-20_hruba_prevword/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s2_diag](2026-10-19_hruba_old/2026-10-20_hruba_s2_diag/README.md) | hruba_old | platí | I140 | nezapsáno |
| [hruba_s2_family_best](2026-10-19_hruba_old/2026-10-20_hruba_s2_family_best/README.md) | hruba_old | platí | I140 | `scripts/archive/hruba_s2_family_best.py` |
| [hruba_s3_page](2026-10-19_hruba_old/2026-10-20_hruba_s3_page/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_s3_prevword](2026-10-19_hruba_old/2026-10-20_hruba_s3_prevword/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_score_summary](2026-10-19_hruba_old/2026-10-20_hruba_score_summary/README.md) | hruba_old | platí | — | `scripts/archive/hruba_score_summary.py` |
| [hruba_units_s2](2026-10-19_hruba_old/2026-10-20_hruba_units_s2/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_units_s2_cap1](2026-10-19_hruba_old/2026-10-20_hruba_units_s2_cap1/README.md) | hruba_old | — | — | nezapsáno |
| [hruba_units_s2_cap2](2026-10-19_hruba_old/2026-10-20_hruba_units_s2_cap2/README.md) | hruba_old | — | — | nezapsáno |
| [lamac_hruba_plant_strong_try](2026-10-19_lamac_hruba/2026-10-20_lamac_hruba_plant_strong_try/README.md) | lamac_hruba | — | — | `scripts/archive/lamac_hruba.py` |
| [line_initial_units](2026-10-20_line_initial_units/README.md) | — | — | — | `scripts/archive/analysis/line_initial_units.py` |

## 2026-10-19

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [sito_lang](2026-10-16_sito/2026-10-19_sito_lang/README.md) | sito | — | — | nezapsáno |
| [sito_lang_sh](2026-10-16_sito/2026-10-19_sito_lang_sh/README.md) | sito | — | — | nezapsáno |
| [sito_sh_mini](2026-10-16_sito/2026-10-19_sito_sh_mini/README.md) | sito | — | — | nezapsáno |
| [kostra_p2v2_join_k2c23copy3wholernearest_g3_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c23copy3wholernearest_g3_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c23copy3wholernearest_g4_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c23copy3wholernearest_g4_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c23copy4wholernearest_g2-4_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g2-4_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c23copy4wholernearest_g3_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g3_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c23copy4wholernearest_g3_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g3_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c34copy4wholernearest_g2-4_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2-4_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c34copy4wholernearest_g2_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c34copy4wholernearest_g2_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c34copy4wholernearest_g3_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g3_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k2c34copy4wholernearest_g3_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g3_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c23copy3proj_abovernearest_g3_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g3_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c23signs2signrnearest_g3_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c23signs2signrnearest_g3_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c23signs2signrnearest_g4_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c23signs2signrnearest_g4_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34copy3wholernearest_g2-4_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g2-4_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34copy3wholernearest_g2_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g2_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34copy3wholernearest_g3_A](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g3_A/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34copy3wholernearest_g3_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g3_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34signs2signrnearest_g2-4_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g2-4_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34signs2signrnearest_g2_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g2_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34signs2signrnearest_g3_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g3_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2_join_k4c34signs2signrnearest_g4_B](2026-10-18_kostra_p2v2/2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g4_B/README.md) | kostra_p2v2 | — | — | `scripts/archive/kostra_p2v2_join.py` |
| [hruba_units](2026-10-19_hruba_old/2026-10-19_hruba_units/README.md) | hruba_old | — | — | nezapsáno |
| [kostra_canon_sh](2026-10-19_kostra_canon_sh/README.md) | — | neměřitelné / ne | — | `scripts/archive/kostra_canon_sh.py` |
| [kostra_gate](2026-10-19_kostra_gate/README.md) | — | ne | — | `scripts/archive/kostra_gate.py` |
| [kostra_gate_summary](2026-10-19_kostra_gate_summary/README.md) | — | ne | — | `scripts/archive/kostra_gate_summary.py` |
| [kostra_gate_word](2026-10-19_kostra_gate_word/README.md) | — | — | — | `scripts/archive/kostra_gate.py` |
| [lamac_hruba_cost_m2e4_try](2026-10-19_lamac_hruba/2026-10-19_lamac_hruba_cost_m2e4_try/README.md) | lamac_hruba | — | — | `scripts/archive/lamac_hruba.py` |
| [lamac_hruba_plant_canon_m1e6_try](2026-10-19_lamac_hruba/2026-10-19_lamac_hruba_plant_canon_m1e6_try/README.md) | lamac_hruba | — | — | `scripts/archive/lamac_hruba.py` |
| [lamac_hruba_plant_canon_m2e4_try](2026-10-19_lamac_hruba/2026-10-19_lamac_hruba_plant_canon_m2e4_try/README.md) | lamac_hruba | — | — | `scripts/archive/lamac_hruba.py` |
| [lamac_hruba_plant_m1e6_try](2026-10-19_lamac_hruba/2026-10-19_lamac_hruba_plant_m1e6_try/README.md) | lamac_hruba | — | — | `scripts/archive/lamac_hruba.py` |
| [lamac_hruba_plant_m2e4_try](2026-10-19_lamac_hruba/2026-10-19_lamac_hruba_plant_m2e4_try/README.md) | lamac_hruba | — | — | `scripts/archive/lamac_hruba.py` |
| [wheel_assembly_canon](2026-10-19_wheel_assembly/2026-10-19_wheel_assembly_canon/README.md) | wheel_assembly | — | — | `scripts/archive/wheel_assembly.py` |
| [wheel_assembly_canon_summary](2026-10-19_wheel_assembly/2026-10-19_wheel_assembly_canon_summary/README.md) | wheel_assembly | — | — | `scripts/archive/wheel_assembly.py` |
| [wheel_assembly_summary](2026-10-19_wheel_assembly_summary/README.md) | — | ne | — | `scripts/archive/wheel_assembly_summary.py` |
| [wheel_part_gate](2026-10-19_wheel_part_gate/README.md) | — | ne | — | `scripts/archive/analysis/wheel_part_gate.py` |
| [wheel_part_gate_old_reading](2026-10-19_wheel_part_gate_old_reading/README.md) | — | ne | — | `scripts/archive/analysis/wheel_part_gate.py` |
| [wheel_ring3_parts](2026-10-19_wheel_ring3_parts/README.md) | — | zčásti | — | `scripts/archive/analysis/wheel_ring3_parts.py` |
| [wheel_ring3_parts_old_reading](2026-10-19_wheel_ring3_parts_old_reading/README.md) | — | zčásti | — | `scripts/archive/analysis/wheel_ring3_parts.py` |

## 2026-10-18

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [kostra_p2v2nx_weak](2026-10-16_kostra/2026-10-18_kostra_p2v2nx_weak/README.md) | kostra | — | — | `scripts/archive/kostra.py` |
| [kostra_alphabet_silent_none](2026-10-16_kostra_alphabet/2026-10-18_kostra_alphabet_silent_none/README.md) | kostra_alphabet | platí | — | `scripts/archive/kostra_alphabet.py` |
| [kostra_alphabet_silent_vowels](2026-10-16_kostra_alphabet/2026-10-18_kostra_alphabet_silent_vowels/README.md) | kostra_alphabet | platí | — | `scripts/archive/kostra_alphabet.py` |
| [kostra_p2v2_join](2026-10-18_kostra_p2v2/2026-10-18_kostra_p2v2_join/README.md) | kostra_p2v2 | neměřitelné | — | `scripts/archive/kostra_p2v2_join.py` |
| [kostra_p2v2nx](2026-10-18_kostra_p2v2nx/README.md) | — | — | — | `scripts/archive/kostra_unwind.py` |
| [kostra_p3v2](2026-10-18_kostra_p3v2/README.md) | — | neměřitelné | — | nezapsáno |
| [kostra_p3v2_sv](2026-10-18_kostra_p3v2_sv/README.md) | — | — | — | `scripts/archive/kostra.py` |
| [pytest_durations](2026-10-18_pytest_durations/README.md) | — | — | — | nezapsáno |
| [silent_vowels_calibration](2026-10-18_silent_vowels_calibration/README.md) | — | platí | I132 | `scripts/archive/analysis/silent_vowels_calibration.py` |

## 2026-10-17

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [f66r_rosetta_summary](2026-10-17_f66r_rosetta_summary/README.md) | — | rosetta ne / s výhradou | I129 | `scripts/archive/f66r_rosetta_summary.py` |
| [kostra_inscription_report](2026-10-17_kostra_inscription_report/README.md) | — | ne / platí | I130 | `scripts/archive/kostra_inscription_report.py` |
| [kostra_inscription_subst](2026-10-17_kostra_inscription_subst/README.md) | — | — | — | `scripts/archive/kostra_inscription_subst.py` |
| [kostra_inscription_variants](2026-10-17_kostra_inscription_variants/README.md) | — | ne | — | `scripts/archive/kostra_inscription_variants.py` |
| [kostra_inscription_variants_report](2026-10-17_kostra_inscription_variants_report/README.md) | — | ne / platí | I131 | `scripts/archive/kostra_inscription_report.py` |
| [kostra_p2e1](2026-10-17_kostra_p2e1/README.md) | — | — | — | `scripts/archive/kostra_unwind.py` |
| [kostra_p4s](2026-10-17_kostra_p4s/README.md) | — | — | — | `scripts/archive/kostra.py` |
| [kostra_p4v](2026-10-17_kostra_p4v/README.md) | — | ne | — | `scripts/archive/kostra_inscription_variants.py` |
| [silent_letters_detector](2026-10-17_silent_letters_detector/README.md) | — | — | — | `scripts/archive/analysis/silent_letters_detector.py` |

## 2026-10-16

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [f66r_programs_c23_m5_k2](2026-10-16_f66r_programs_c23_m5_k2/README.md) | — | — | — | nezapsáno |
| [f66r_programs_c23_m5_k4](2026-10-16_f66r_programs_c23_m5_k4/README.md) | — | — | — | nezapsáno |
| [fingerprints_report](2026-10-16_fingerprints_report/README.md) | — | — | — | `scripts/archive/fingerprints_report.py` |
| [kostra_anneal](2026-10-16_kostra_anneal/README.md) | — | — | — | `scripts/archive/dev/kostra_anneal_heldout.py` |
| [kostra_fingerprints](2026-10-16_kostra_fingerprints/README.md) | — | — | — | `scripts/archive/kostra_fingerprints.py` |
| [kostra_inscription](2026-10-16_kostra_inscription/README.md) | — | ne | — | `scripts/archive/kostra_inscription.py` |
| [kostra_p1](2026-10-16_kostra_p1/README.md) | — | platí | — | `scripts/archive/kostra_fingerprints.py` |
| [kostra_p1_reach](2026-10-16_kostra_p1_reach/README.md) | — | — | — | `scripts/archive/kostra_fingerprints.py` |
| [kostra_p1null](2026-10-16_kostra_p1null/README.md) | — | — | — | `scripts/archive/kostra_fingerprints.py` |
| [kostra_p2](2026-10-16_kostra_p2/README.md) | — | — | — | `scripts/archive/kostra_unwind.py` |
| [kostra_p3](2026-10-16_kostra_p3/README.md) | — | — | — | `scripts/archive/kostra.py` |
| [kostra_p4](2026-10-16_kostra_p4/README.md) | — | — | — | `scripts/archive/kostra_inscription.py` |
| [kostra_p5](2026-10-16_kostra_p5/README.md) | — | — | — | `scripts/archive/dev/kostra_anneal_heldout.py` |
| [kostra_unwind](2026-10-16_kostra_unwind/README.md) | — | — | — | `scripts/archive/kostra_unwind.py` |
| [reverzni_solver](2026-10-16_reverzni_solver/README.md) | — | — | — | `scripts/archive/reverzni_solver.py` |
| [reverzni_solver_ladder](2026-10-16_reverzni_solver_ladder/README.md) | — | — | — | `scripts/archive/reverzni_solver.py` |
| [seam_constraints](2026-10-16_seam_constraints/README.md) | — | — | — | `scripts/archive/seam_constraints.py` |
| [sito_check](2026-10-16_sito/2026-10-16_sito_check/README.md) | sito | platí | I127 | `scripts/archive/analysis/sito_check.py` |
| [sito_lavice_check](2026-10-16_sito/2026-10-16_sito_lavice_check/README.md) | sito | — | — | `scripts/archive/analysis/sito_lavice_check.py` |
| [fingerprint](2026-10-16_sito_stateful/2026-10-16_fingerprint/README.md) | sito_stateful | — | — | `scripts/archive/sito_stateful.py` |
| [fingerprints](2026-10-16_sito_stateful/2026-10-16_fingerprints/README.md) | sito_stateful | — | — | `scripts/archive/sito_stateful.py` |

## 2026-10-15

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [lamac_sito_plant](2026-10-15_lamac_sito/2026-10-15_lamac_sito_plant/README.md) | lamac_sito | ne | I122 | `scripts/archive/lamac_sito.py` |
| [lamac_sito_summary](2026-10-15_lamac_sito/2026-10-15_lamac_sito_summary/README.md) | lamac_sito | ne | I122 | `scripts/archive/lamac_sito.py` |
| [lamac_system_figures](2026-10-15_lamac_system_figures/README.md) | — | — | — | `scripts/figures/lamac_system_figures.py` |

## 2026-10-14

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [information_budget](2026-10-14_information_budget/README.md) | — | platí | I119 | `scripts/archive/analysis/information_budget.py` |
| [lamac_teorie_proj_kalibrace](2026-10-14_lamac_teorie_proj_kalibrace/README.md) | — | s výhradou | I120 | `scripts/archive/lamac_teorie.py` |
| [wheel_programs](2026-10-14_wheel_programs/README.md) | — | ne | — | `scripts/archive/wheel_programs.py` |

## 2026-10-13

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [state_sudoku_position_latin](2026-10-12_state_sudoku/2026-10-13_state_sudoku_position_latin/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [state_sudoku_position_ofr](2026-10-12_state_sudoku/2026-10-13_state_sudoku_position_ofr/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [state_sudoku_position_oldczech](2026-10-12_state_sudoku/2026-10-13_state_sudoku_position_oldczech/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [bruteforcer_figures](2026-10-13_bruteforcer_figures/README.md) | — | — | — | `scripts/archive/bruteforcer_figures.py` |
| [f76r_figure](2026-10-13_f76r_figure/README.md) | — | — | — | `scripts/figures/f76r_figure.py` |
| [frame_core_counts](2026-10-13_frame_core_counts/README.md) | — | ne / platí | I118 | `scripts/archive/analysis/frame_core_counts.py` |
| [lamac_design_figures](2026-10-13_lamac_design_figures/README.md) | — | — | — | `scripts/figures/lamac_design_figures.py` |
| [state_sudoku_fast_ee_frm](2026-10-13_state_sudoku_fast/2026-10-13_state_sudoku_fast_ee_frm/README.md) | state_sudoku_fast | — | — | `scripts/archive/state_sudoku_fast.py` |
| [state_sudoku_fast_ee_latin](2026-10-13_state_sudoku_fast/2026-10-13_state_sudoku_fast_ee_latin/README.md) | state_sudoku_fast | — | — | `scripts/archive/state_sudoku_fast.py` |
| [state_sudoku_fast_ee_mhg](2026-10-13_state_sudoku_fast/2026-10-13_state_sudoku_fast_ee_mhg/README.md) | state_sudoku_fast | — | — | `scripts/archive/state_sudoku_fast.py` |
| [state_sudoku_fast_ee_ofr](2026-10-13_state_sudoku_fast/2026-10-13_state_sudoku_fast_ee_ofr/README.md) | state_sudoku_fast | — | — | `scripts/archive/state_sudoku_fast.py` |
| [state_sudoku_fast_ee_oldczech](2026-10-13_state_sudoku_fast/2026-10-13_state_sudoku_fast_ee_oldczech/README.md) | state_sudoku_fast | — | — | `scripts/archive/state_sudoku_fast.py` |
| [state_sudoku_fast_ee_position_latin](2026-10-13_state_sudoku_fast/2026-10-13_state_sudoku_fast_ee_position_latin/README.md) | state_sudoku_fast | — | — | `scripts/archive/state_sudoku_fast.py` |
| [state_sudoku_fast_ee_position_ofr](2026-10-13_state_sudoku_fast/2026-10-13_state_sudoku_fast_ee_position_ofr/README.md) | state_sudoku_fast | — | — | `scripts/archive/state_sudoku_fast.py` |
| [wheel_pair_rules](2026-10-13_wheel_pair_rules/README.md) | — | ne | — | `scripts/archive/analysis/wheel_pair_rules.py` |
| [wheel_table_rules_alt_class](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_alt_class/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |
| [wheel_table_rules_alt_parity](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_alt_parity/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |
| [wheel_table_rules_alt_quarter](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_alt_quarter/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |
| [wheel_table_rules_r1](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_r1/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |
| [wheel_table_rules_r3](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_r3/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |
| [wheel_table_rules_r31](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_r31/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |
| [wheel_table_rules_r314](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_r314/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |
| [wheel_table_rules_r4](2026-10-13_wheel_table_rules/2026-10-13_wheel_table_rules_r4/README.md) | wheel_table_rules | — | — | `scripts/archive/analysis/wheel_table_rules.py` |

## 2026-10-12

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bare_c_as_e](2026-10-12_bare_c_as_e/README.md) | — | — | — | `scripts/archive/analysis/bare_c_as_e.py` |
| [bench_gallows_as_e](2026-10-12_bench_gallows_as_e/README.md) | — | sedí se složeninou | — | `scripts/archive/analysis/bench_gallows_as_e.py` |
| [benches_as_e](2026-10-12_benches_as_e/README.md) | — | — | — | `scripts/archive/analysis/benches_as_e.py` |
| [content_distance_profile](2026-10-12_content_distance_profile/README.md) | — | ano, malá a robustní | — | `scripts/archive/analysis/content_distance_profile.py` |
| [content_sequence_mi](2026-10-12_content_sequence_mi/README.md) | — | ano, malá a robustní | — | `scripts/archive/analysis/content_sequence_mi.py` |
| [content_stream_climb_null10](2026-10-12_content_stream_climb/2026-10-12_content_stream_climb_null10/README.md) | content_stream_climb | — | — | `scripts/archive/content_stream_climb.py` |
| [content_stream_climb_skupiny](2026-10-12_content_stream_climb/2026-10-12_content_stream_climb_skupiny/README.md) | content_stream_climb | ne | — | `scripts/archive/content_stream_climb.py` |
| [f57v_centre_languages](2026-10-12_f57v_centre_languages/README.md) | — | ne | — | `scripts/archive/analysis/f57v_centre_languages.py` |
| [f57v_index_setting](2026-10-12_f57v_index_setting/README.md) | — | ne | — | `scripts/archive/analysis/f57v_index_setting.py` |
| [f57v_index_setting_34](2026-10-12_f57v_index_setting_34/README.md) | — | ne | — | `scripts/archive/analysis/f57v_index_setting.py` |
| [f66r_column_bignull_aragonese](2026-10-12_f66r_column_bignull_aragonese/README.md) | — | ne | — | nezapsáno |
| [f66r_column_bignull_castilian](2026-10-12_f66r_column_bignull_castilian/README.md) | — | ne | — | nezapsáno |
| [f66r_column_languages](2026-10-12_f66r_column_languages/README.md) | — | ne | — | `scripts/archive/f66r_column_languages.py` |
| [f66r_column_languages_ofr](2026-10-12_f66r_column_languages_ofr/README.md) | — | ne | — | `scripts/archive/f66r_column_languages.py` |
| [f66r_column_latin](2026-10-12_f66r_column_latin/README.md) | — | ne | — | `scripts/archive/f66r_column_latin.py` |
| [f66r_column_words_turned_figure](2026-10-12_f66r_column_words_turned_figure/README.md) | — | — | — | `scripts/figures/f66r_column_words_turned_figure.py` |
| [f66r_corner_words_figure](2026-10-12_f66r_corner_words_figure/README.md) | — | — | — | `scripts/figures/f66r_corner_words_figure.py` |
| [f66r_wheel_alphabet](2026-10-12_f66r_wheel_alphabet/README.md) | — | ne | — | `scripts/archive/f66r_wheel_alphabet.py` |
| [f66r_wheel_languages](2026-10-12_f66r_wheel_languages/README.md) | — | ne | — | `scripts/archive/f66r_wheel_languages.py` |
| [f66r_wheel_languages_ofr](2026-10-12_f66r_wheel_languages_ofr/README.md) | — | ne | — | `scripts/archive/f66r_wheel_languages.py` |
| [hidden_space](2026-10-12_hidden_space/README.md) | — | předpověď nevyšla | — | `scripts/archive/analysis/hidden_space.py` |
| [hidden_space_normalized](2026-10-12_hidden_space_normalized/README.md) | — | předpověď nevyšla | — | `scripts/archive/analysis/hidden_space.py` |
| [language_model](2026-10-12_language_model/README.md) | — | — | — | `scripts/language_model.py` |
| [leaf_sign_line](2026-10-12_leaf_sign_line/README.md) | — | ne | — | `scripts/archive/analysis/leaf_sign_line.py` |
| [line_colour_sources](2026-10-12_line_colour_sources/README.md) | — | barva je stránky | — | `scripts/archive/analysis/line_colour_sources.py` |
| [line_position_profile](2026-10-12_line_position_profile/README.md) | — | počet `e` ne, smyčka ano | — | `scripts/archive/analysis/line_position_profile.py` |
| [line_start_seam](2026-10-12_line_start_seam/README.md) | — | zčásti | — | `scripts/archive/analysis/line_start_seam.py` |
| [mark_pairs_inverse](2026-10-12_mark_pairs_inverse/README.md) | — | — | — | `scripts/archive/analysis/mark_pairs_inverse.py` |
| [normalized_transliteration](2026-10-12_normalized_transliteration/README.md) | — | — | — | `scripts/archive/normalized_transliteration.py` |
| [quarter_graph_walk](2026-10-12_quarter_graph_walk/README.md) | — | ne | — | `scripts/archive/analysis/quarter_graph_walk.py` |
| [quarter_walk](2026-10-12_quarter_walk/README.md) | — | slabě ano | — | `scripts/archive/analysis/quarter_walk.py` |
| [quarter_walk_position](2026-10-12_quarter_walk_position/README.md) | — | slabě ano | — | `scripts/archive/analysis/quarter_walk_position.py` |
| [state_key_content](2026-10-12_state_key_content/README.md) | — | — | — | `scripts/archive/analysis/state_key_content.py` |
| [state_key_content_normalized](2026-10-12_state_key_content_normalized/README.md) | — | — | — | `scripts/archive/analysis/state_key_content.py` |
| [state_sudoku_frm](2026-10-12_state_sudoku/2026-10-12_state_sudoku_frm/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [state_sudoku_latin](2026-10-12_state_sudoku/2026-10-12_state_sudoku_latin/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [state_sudoku_mhg](2026-10-12_state_sudoku/2026-10-12_state_sudoku_mhg/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [state_sudoku_ofr](2026-10-12_state_sudoku/2026-10-12_state_sudoku_ofr/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [state_sudoku_oldczech](2026-10-12_state_sudoku/2026-10-12_state_sudoku_oldczech/README.md) | state_sudoku | — | — | `scripts/archive/state_sudoku.py` |
| [substitution_climb](2026-10-12_substitution_climb/README.md) | — | ne | — | `scripts/archive/substitution_climb.py` |
| [wheel_brute](2026-10-12_wheel_brute/README.md) | — | ne | — | `scripts/archive/wheel_brute.py` |
| [wheel_brute_ruka1](2026-10-12_wheel_brute_ruka1/README.md) | — | ne | — | `scripts/archive/wheel_brute.py` |
| [wheel_pair_solver](2026-10-12_wheel_pair_solver/README.md) | — | ne | — | `scripts/archive/wheel_pair_solver.py` |
| [wheel_pair_solver_null](2026-10-12_wheel_pair_solver_null/README.md) | — | ne | — | `scripts/archive/wheel_pair_solver_null.py` |

## 2026-10-11

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [abeceda_table](2026-10-11_abeceda_table/README.md) | — | — | — | `scripts/figures/abeceda_table.py` |
| [bare_c_figure](2026-10-11_bare_c_figure/README.md) | — | — | — | `scripts/figures/bare_c_figure.py` |
| [f49v_figure](2026-10-11_f49v_figure/README.md) | — | — | — | `scripts/figures/f49v_figure.py` |
| [f57v_frames_figure](2026-10-11_f57v_frames_figure/README.md) | — | — | — | `scripts/figures/f57v_frames_figure.py` |
| [f57v_readings_figure](2026-10-11_f57v_readings_figure/README.md) | — | — | — | `scripts/figures/f57v_readings_figure.py` |
| [f66r_paper_diff_figure](2026-10-11_f66r_paper_diff_figure/README.md) | — | — | — | `scripts/figures/f66r_paper_diff_figure.py` |
| [f66r_reduced_alphabet](2026-10-11_f66r_reduced_alphabet/README.md) | — | — | — | `scripts/archive/analysis/f66r_reduced_alphabet.py` |
| [wheel_as_manual_figures](2026-10-11_wheel_as_manual_figures/README.md) | — | — | — | `scripts/figures/wheel_as_manual_figures.py` |

## 2026-10-10

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [f57v_aligned_pair](2026-10-10_f57v_aligned_pair/README.md) | — | — | — | `scripts/archive/analysis/f57v_aligned_pair.py` |
| [f57v_empty_bands](2026-10-10_f57v_empty_bands/README.md) | — | — | — | `scripts/archive/analysis/f57v_empty_bands.py` |
| [f57v_empty_bands_figure](2026-10-10_f57v_empty_bands_figure/README.md) | — | — | — | `scripts/archive/f57v_empty_bands_figure.py` |
| [f57v_join_four_times_figure](2026-10-10_f57v_join_four_times_figure/README.md) | — | — | — | `scripts/archive/f57v_join_four_times_figure.py` |
| [f57v_mark_readings](2026-10-10_f57v_mark_readings/README.md) | — | slabé | — | `scripts/archive/analysis/f57v_mark_readings.py` |
| [f57v_pair_shapes_figure](2026-10-10_f57v_pair_shapes_figure/README.md) | — | — | — | `scripts/archive/f57v_pair_shapes_figure.py` |
| [f57v_row_folded_figure](2026-10-10_f57v_row_folded_figure/README.md) | — | — | — | `scripts/archive/f57v_row_folded_figure.py` |
| [f57v_two_wheels](2026-10-10_f57v_two_wheels/README.md) | — | — | — | `scripts/archive/analysis/f57v_two_wheels.py` |
| [f66r_blocks_figure](2026-10-10_f66r_blocks_figure/README.md) | — | — | — | `scripts/figures/f66r_blocks_figure.py` |
| [f66r_corner_drawing_figure](2026-10-10_f66r_corner_drawing_figure/README.md) | — | — | — | `scripts/figures/f66r_corner_drawing_figure.py` |
| [f66r_ring_stretch_of_line](2026-10-10_f66r_ring_stretch_of_line/README.md) | — | — | — | `scripts/archive/analysis/f66r_ring_stretch_of_line.py` |
| [f66r_setting_by_sign](2026-10-10_f66r_setting_by_sign/README.md) | — | — | — | `scripts/archive/analysis/f66r_setting_by_sign.py` |
| [kolo_cteni](2026-10-10_kolo_cteni/README.md) | — | — | — | nezapsáno |
| [kolo_cteni_sev](2026-10-10_kolo_cteni_sev/README.md) | — | — | — | nezapsáno |
| [kolo_dve_nastaveni](2026-10-10_kolo_dve_nastaveni/README.md) | — | — | — | nezapsáno |
| [kolo_jako_navod](2026-10-10_kolo_jako_navod/README.md) | — | — | — | nezapsáno |
| [line_setting](2026-10-10_line_setting/README.md) | — | — | — | `scripts/archive/analysis/line_setting.py` |
| [line_setting_figure](2026-10-10_line_setting_figure/README.md) | — | — | — | `scripts/archive/line_setting_figure.py` |
| [opening_thrice_figure](2026-10-10_opening_thrice_figure/README.md) | — | — | — | `scripts/archive/opening_thrice_figure.py` |
| [state_tagged_words_figure](2026-10-10_state_tagged_words_figure/README.md) | — | — | — | `scripts/figures/state_tagged_words_figure.py` |
| [wheel_text_on_pages_figure](2026-10-10_wheel_text_on_pages_figure/README.md) | — | — | — | `scripts/archive/wheel_text_on_pages_figure.py` |

## 2026-10-09

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [a_family](2026-10-09_a_family/README.md) | — | — | P52 | `scripts/archive/analysis/a_family.py` |
| [alberti_formula_figure](2026-10-09_alberti_formula_figure/README.md) | — | — | — | `scripts/figures/alberti_formula_figure.py` |
| [alphabet_sheet](2026-10-09_alphabet_sheet/README.md) | — | — | — | `scripts/figures/alphabet_sheet.py` |
| [f57v_beaks_figure](2026-10-09_f57v_beaks_figure/README.md) | — | — | — | `scripts/figures/f57v_beaks_figure.py` |
| [f57v_ring3_second_place](2026-10-09_f57v_ring3_second_place/README.md) | — | — | — | `scripts/archive/analysis/f57v_ring3_second_place.py` |
| [f57v_sign_192_figure](2026-10-09_f57v_sign_192_figure/README.md) | — | — | — | `scripts/figures/f57v_sign_192_figure.py` |
| [f57v_under_171_figure](2026-10-09_f57v_under_171_figure/README.md) | — | — | — | `scripts/archive/f57v_under_171_figure.py` |
| [f57v_v_arrows_figure](2026-10-09_f57v_v_arrows_figure/README.md) | — | — | — | `scripts/figures/f57v_v_arrows_figure.py` |
| [f57v_words_among_kinds](2026-10-09_f57v_words_among_kinds/README.md) | — | — | — | `scripts/archive/analysis/f57v_words_among_kinds.py` |
| [f57v_words_elsewhere_figure](2026-10-09_f57v_words_elsewhere_figure/README.md) | — | — | — | `scripts/archive/f57v_words_elsewhere_figure.py` |
| [f66r_across_the_centre](2026-10-09_f66r_across_the_centre/README.md) | — | — | — | `scripts/archive/analysis/f66r_across_the_centre.py` |
| [f66r_along_rings](2026-10-09_f66r_along_rings/README.md) | — | — | — | `scripts/archive/analysis/f66r_along_rings.py` |
| [f66r_compound_signs](2026-10-09_f66r_compound_signs/README.md) | — | — | — | `scripts/archive/analysis/f66r_compound_signs.py` |
| [f66r_compound_signs_figure](2026-10-09_f66r_compound_signs_figure/README.md) | — | — | — | `scripts/figures/f66r_compound_signs_figure.py` |
| [f66r_f_and_p](2026-10-09_f66r_f_and_p/README.md) | — | — | — | `scripts/archive/analysis/f66r_f_and_p.py` |
| [f66r_gallows_and_e](2026-10-09_f66r_gallows_and_e/README.md) | — | — | — | `scripts/archive/analysis/f66r_gallows_and_e.py` |
| [f66r_lines_from_wheel](2026-10-09_f66r_lines_from_wheel/README.md) | — | — | — | `scripts/archive/analysis/f66r_lines_from_wheel.py` |
| [f66r_sign_address](2026-10-09_f66r_sign_address/README.md) | — | — | — | `scripts/archive/analysis/f66r_sign_address.py` |
| [f66r_sign_pairs](2026-10-09_f66r_sign_pairs/README.md) | — | — | — | `scripts/archive/analysis/f66r_sign_pairs.py` |
| [f66r_signs_under_numbers](2026-10-09_f66r_signs_under_numbers/README.md) | — | — | — | `scripts/archive/analysis/f66r_signs_under_numbers.py` |
| [f_and_p_paragraphs](2026-10-09_f_and_p_paragraphs/README.md) | — | — | — | `scripts/archive/analysis/f_and_p_paragraphs.py` |
| [grammar_tables](2026-10-09_grammar_tables/README.md) | — | — | — | `scripts/figures/grammar_tables.py` |
| [sign_b](2026-10-09_sign_b/README.md) | — | — | P50, P51 | `scripts/archive/analysis/sign_b.py` |

## 2026-10-08

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [f57v_contained_words](2026-10-08_f57v_contained_words/README.md) | — | — | — | `scripts/figures/f57v_contained_words.py` |
| [f57v_geometry_figure](2026-10-08_f57v_geometry_figure/README.md) | — | — | — | `scripts/archive/f57v_geometry_figure.py` |
| [f57v_hook_shapes](2026-10-08_f57v_hook_shapes/README.md) | — | one shape; the sheet did not decide the reading `r`/`s` / s výhradou | I79 | `scripts/archive/analysis/f57v_hook_shapes.py` |
| [f57v_odd_signs_figure](2026-10-08_f57v_odd_signs_figure/README.md) | — | — | — | `scripts/figures/f57v_odd_signs_figure.py` |
| [f57v_quarter_words](2026-10-08_f57v_quarter_words/README.md) | — | slabé | I73 | `scripts/archive/analysis/f57v_quarter_words.py` |
| [f57v_quarters](2026-10-08_f57v_quarters/README.md) | — | ne / ano / s výhradou | I62, I63 | `scripts/figures/f57v_quarters.py` |
| [f57v_reading_direction](2026-10-08_f57v_reading_direction/README.md) | — | ne | I69 | `scripts/archive/analysis/f57v_reading_direction.py` |
| [f57v_rewrite_rule](2026-10-08_f57v_rewrite_rule/README.md) | — | slabé / s výhradou | I68 | `scripts/archive/analysis/f57v_rewrite_rule.py` |
| [f57v_ring1_gaps](2026-10-08_f57v_ring1_gaps/README.md) | — | — | — | `scripts/archive/analysis/f57v_ring1_gaps.py` |
| [f57v_ring1_start](2026-10-08_f57v_ring1_start/README.md) | — | — | — | `scripts/archive/analysis/f57v_ring1_start.py` |
| [f57v_ring_order](2026-10-08_f57v_ring_order/README.md) | — | s výhradou | I67 | `scripts/archive/analysis/f57v_ring_order.py` |
| [f57v_row_two_r_figure](2026-10-08_f57v_row_two_r_figure/README.md) | — | — | — | `scripts/figures/f57v_row_two_r_figure.py` |
| [f57v_seam_figure](2026-10-08_f57v_seam_figure/README.md) | — | — | — | `scripts/archive/f57v_seam_figure.py` |
| [f57v_seam_on_wheel](2026-10-08_f57v_seam_on_wheel/README.md) | — | — | — | `scripts/archive/analysis/f57v_seam_on_wheel.py` |
| [f57v_sign_search](2026-10-08_f57v_sign_search/README.md) | — | — | — | `scripts/archive/analysis/f57v_sign_search.py` |
| [f57v_virtual_wheel](2026-10-08_f57v_virtual_wheel/README.md) | — | — | — | `scripts/figures/f57v_virtual_wheel.py` |
| [f57v_words](2026-10-08_f57v_words/README.md) | — | s výhradou | I64, I65, I66 | `scripts/archive/analysis/f57v_words.py` |
| [f66r_column_alone](2026-10-08_f66r_column_alone/README.md) | — | slabé / s výhradou | I77 | `scripts/archive/analysis/f66r_column_alone.py` |
| [f66r_column_line_edges](2026-10-08_f66r_column_line_edges/README.md) | — | s výhradou | I86 | `scripts/archive/analysis/f66r_column_line_edges.py` |
| [f66r_column_words](2026-10-08_f66r_column_words/README.md) | — | — | — | `scripts/archive/analysis/f66r_column_words.py` |
| [f66r_counting](2026-10-08_f66r_counting/README.md) | — | slabé / s výhradou | I83 | `scripts/archive/analysis/f66r_counting.py` |
| [f66r_letter_play](2026-10-08_f66r_letter_play/README.md) | — | — | — | `scripts/archive/analysis/f66r_letter_play.py` |
| [f66r_line_decoding](2026-10-08_f66r_line_decoding/README.md) | — | — | — | `scripts/archive/analysis/f66r_line_decoding.py` |
| [f66r_line_parts](2026-10-08_f66r_line_parts/README.md) | — | slabé / s výhradou | I72 | `scripts/archive/analysis/f66r_line_parts.py` |
| [f66r_lines_alike](2026-10-08_f66r_lines_alike/README.md) | — | slabé / s výhradou | I78 | `scripts/archive/analysis/f66r_lines_alike.py` |
| [f66r_match_calibration](2026-10-08_f66r_match_calibration/README.md) | — | — | I70 | `scripts/archive/analysis/f66r_match_calibration.py` |
| [f66r_paragraphs](2026-10-08_f66r_paragraphs/README.md) | — | slabé / s výhradou | I82 | `scripts/archive/analysis/f66r_paragraphs.py` |
| [f66r_rewrite_rules](2026-10-08_f66r_rewrite_rules/README.md) | — | — | — | `scripts/archive/analysis/f66r_rewrite_rules.py` |
| [f66r_wheel_lines](2026-10-08_f66r_wheel_lines/README.md) | — | — | — | `scripts/figures/f66r_wheel_lines.py` |
| [f66r_wheel_match](2026-10-08_f66r_wheel_match/README.md) | — | — | — | `scripts/archive/analysis/f66r_wheel_match.py` |
| [f66r_wheel_parts](2026-10-08_f66r_wheel_parts/README.md) | — | — | — | `scripts/figures/f66r_wheel_parts.py` |
| [f66r_words_from_circles](2026-10-08_f66r_words_from_circles/README.md) | — | s výhradou | I85 | `scripts/archive/analysis/f66r_words_from_circles.py` |
| [f66r_words_from_wheel](2026-10-08_f66r_words_from_wheel/README.md) | — | platí / s výhradou | I84 | `scripts/archive/analysis/f66r_words_from_wheel.py` |
| [line_box_ends](2026-10-08_line_box_ends/README.md) | — | — | — | `scripts/archive/analysis/line_box_ends.py` |
| [mark_pairs_in_text](2026-10-08_mark_pairs_in_text/README.md) | — | slabé / s výhradou | I76 | `scripts/archive/analysis/mark_pairs_in_text.py` |
| [reverse_index](2026-10-08_reverse_index/README.md) | — | — | — | `scripts/archive/reverse_index.py` |
| [scribe_transitions](2026-10-08_scribe_transitions/README.md) | — | s výhradou | I74 | `scripts/figures/scribe_transitions.py` |
| [wheel_ring4_step](2026-10-08_wheel_ring4_step/README.md) | — | slabá stopa / s výhradou | I81 | `scripts/archive/analysis/wheel_ring4_step.py` |
| [wheel_rotation_search](2026-10-08_wheel_rotation_search/README.md) | — | s výhradou | I75 | `scripts/archive/wheel_rotation_search.py` |
| [wheel_rotation_search_within](2026-10-08_wheel_rotation_search_within/README.md) | — | — | — | `scripts/archive/wheel_rotation_search.py` |
| [wheel_two_rings](2026-10-08_wheel_two_rings/README.md) | — | s výhradou | I80 | `scripts/archive/analysis/wheel_two_rings.py` |
| [wheel_two_rings_hooks](2026-10-08_wheel_two_rings_hooks/README.md) | — | — | — | `scripts/archive/analysis/wheel_two_rings_hooks.py` |

## 2026-10-07

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [alphabet_figure](2026-10-07_alphabet_figure/README.md) | — | — | — | `scripts/figures/alphabet_figure.py` |
| [doubled_start](2026-10-07_doubled_start/README.md) | — | platí | I47 | `scripts/archive/analysis/doubled_start.py` |
| [ending_given_state](2026-10-07_ending_given_state/README.md) | — | — | I56 | `scripts/archive/analysis/ending_given_state.py` |
| [f57v_mark_gaps](2026-10-07_f57v_mark_gaps/README.md) | — | do not stand further / between both, closer to the items / s výhradou | I60, I87 | `scripts/archive/analysis/f57v_mark_gaps.py` |
| [glyph_gaps](2026-10-07_glyph_gaps/README.md) | — | zčásti / s výhradou | I45 | `scripts/archive/analysis/glyph_gaps.py` |
| [label_first_glyph_key](2026-10-07_label_first_glyph_key/README.md) | — | s výhradou | I48 | `scripts/archive/analysis/label_first_glyph_key.py` |
| [line_glyph_reach](2026-10-07_line_glyph_reach/README.md) | — | otevřené / s výhradou | I59 | `scripts/archive/analysis/line_glyph_reach.py` |
| [line_start_under](2026-10-07_line_start_under/README.md) | — | platí | I46 | `scripts/archive/analysis/line_start_under.py` |
| [parts_given_states](2026-10-07_parts_given_states/README.md) | — | — | I57 | `scripts/archive/analysis/parts_given_states.py` |
| [start_given_state](2026-10-07_start_given_state/README.md) | — | ne | I55 | `scripts/archive/analysis/start_given_state.py` |
| [state_groups](2026-10-07_state_groups/README.md) | — | falls weakly | I50 | `scripts/archive/analysis/state_groups.py` |
| [state_groups_power](2026-10-07_state_groups_power/README.md) | — | falls weakly | I50 | `scripts/archive/analysis/state_groups_power.py` |
| [state_groups_power2](2026-10-07_state_groups_power2/README.md) | — | falls weakly | I50 | `scripts/archive/analysis/state_groups_power2.py` |
| [state_groups_search](2026-10-07_state_groups_search/README.md) | — | nerozhodnuto | I52 | `scripts/archive/analysis/state_groups_search.py` |
| [state_kinds_size](2026-10-07_state_kinds_size/README.md) | — | — | I53 | `scripts/archive/analysis/state_kinds_size.py` |
| [state_line_cycle](2026-10-07_state_line_cycle/README.md) | — | — | I51 | `scripts/archive/analysis/state_line_cycle.py` |
| [state_line_cycle_hand1](2026-10-07_state_line_cycle_hand1/README.md) | — | — | I51 | `scripts/archive/analysis/state_line_cycle_hand1.py` |
| [state_line_cycle_power](2026-10-07_state_line_cycle_power/README.md) | — | — | I51 | `scripts/archive/analysis/state_line_cycle_power.py` |
| [theory_page_figures](2026-10-07_theory_page_figures/README.md) | — | — | I61 | `scripts/figures/theory_page_figures.py` |
| [wheel_device_solver2](2026-10-07_wheel_device_solver2/README.md) | — | zčásti | I54 | `scripts/archive/wheel_device_solver2.py` |
| [wheel_device_solver3](2026-10-07_wheel_device_solver3/README.md) | — | zčásti | I58 | `scripts/archive/wheel_device_solver3.py` |
| [wheel_device_solver_scale](2026-10-07_wheel_device_solver_scale/README.md) | — | not enough | I49 | `scripts/archive/wheel_device_solver_scale.py` |

## 2026-10-06

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [audit_korpusu](2026-10-06_audit_korpusu/README.md) | — | — | — | nezapsáno |
| [f57v_mark_pairs](2026-10-06_f57v_mark_pairs/README.md) | — | — | I37 | `scripts/archive/analysis/f57v_mark_pairs.py` |
| [f57v_marks_seam](2026-10-06_f57v_marks_seam/README.md) | — | platí / s výhradou | I38 | `scripts/archive/analysis/f57v_marks_seam.py` |
| [hidden_wheel](2026-10-06_hidden_wheel/README.md) | — | — | F22 | `scripts/archive/analysis/hidden_wheel.py` |
| [line_composition](2026-10-06_line_composition/README.md) | — | — | F28 | `scripts/archive/analysis/line_composition.py` |
| [seam_as_shift](2026-10-06_seam_as_shift/README.md) | — | — | I43 | `scripts/archive/analysis/seam_as_shift.py` |
| [shape_or_word](2026-10-06_shape_or_word/README.md) | — | slabé / s výhradou | F24 | `scripts/archive/analysis/shape_or_word.py` |
| [sheet_period_example](2026-10-06_sheet_period/2026-10-06_sheet_period_example/README.md) | sheet_period | — | — | `scripts/archive/analysis/sheet_period.py` |
| [sheet_period_look](2026-10-06_sheet_period/2026-10-06_sheet_period_look/README.md) | sheet_period | — | — | `scripts/archive/analysis/sheet_period.py` |
| [sheet_period_power](2026-10-06_sheet_period/2026-10-06_sheet_period_power/README.md) | sheet_period | — | — | `scripts/archive/analysis/sheet_period.py` |
| [state_from_seam](2026-10-06_state_from_seam/README.md) | — | — | I36 | `scripts/archive/analysis/state_from_seam.py` |
| [state_kinds](2026-10-06_state_kinds/README.md) | — | — | I42 | `scripts/archive/analysis/state_kinds.py` |
| [table_solver_backwards](2026-10-06_table_solver/2026-10-06_table_solver_backwards/README.md) | table_solver | — | F30 | `scripts/archive/table_solver.py` |
| [table_solver_backwards_bench](2026-10-06_table_solver/2026-10-06_table_solver_backwards_bench/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_bench](2026-10-06_table_solver/2026-10-06_table_solver_bench/README.md) | table_solver | — | F27 | `scripts/archive/table_solver.py` |
| [table_solver_bench_first](2026-10-06_table_solver/2026-10-06_table_solver_bench_first/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_careful](2026-10-06_table_solver/2026-10-06_table_solver_careful/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_careful_bench](2026-10-06_table_solver/2026-10-06_table_solver_careful_bench/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_cleaned](2026-10-06_table_solver/2026-10-06_table_solver_cleaned/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_cleaned_bench](2026-10-06_table_solver/2026-10-06_table_solver_cleaned_bench/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_fours](2026-10-06_table_solver/2026-10-06_table_solver_fours/README.md) | table_solver | — | F30 | `scripts/archive/table_solver.py` |
| [table_solver_fours_bench](2026-10-06_table_solver/2026-10-06_table_solver_fours_bench/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_loose](2026-10-06_table_solver/2026-10-06_table_solver_loose/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_loose_bench](2026-10-06_table_solver/2026-10-06_table_solver_loose_bench/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_standing](2026-10-06_table_solver/2026-10-06_table_solver_standing/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_standing_bench](2026-10-06_table_solver/2026-10-06_table_solver_standing_bench/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [table_solver_state](2026-10-06_table_solver/2026-10-06_table_solver_state/README.md) | table_solver | — | I36 | `scripts/archive/table_solver.py` |
| [table_solver_state_bench](2026-10-06_table_solver/2026-10-06_table_solver_state_bench/README.md) | table_solver | — | I36 | `scripts/archive/table_solver.py` |
| [table_solver_tail](2026-10-06_table_solver/2026-10-06_table_solver_tail/README.md) | table_solver | — | F29 | `scripts/archive/table_solver.py` |
| [table_solver_tail_bench](2026-10-06_table_solver/2026-10-06_table_solver_tail_bench/README.md) | table_solver | — | F29 | `scripts/archive/table_solver.py` |
| [table_solver_twos](2026-10-06_table_solver/2026-10-06_table_solver_twos/README.md) | table_solver | — | F30 | `scripts/archive/table_solver.py` |
| [table_solver_twos_bench](2026-10-06_table_solver/2026-10-06_table_solver_twos_bench/README.md) | table_solver | — | — | `scripts/archive/table_solver.py` |
| [tie_by_distance](2026-10-06_tie_by_distance/README.md) | — | — | F25 | `scripts/archive/analysis/tie_by_distance.py` |
| [type_neighbours](2026-10-06_type_neighbours/README.md) | — | slabé / s výhradou | F23 | `scripts/archive/analysis/type_neighbours.py` |
| [variant_code](2026-10-06_variant_code/README.md) | — | — | B9 | `scripts/archive/analysis/variant_code.py` |
| [wheel_alphabet](2026-10-06_wheel_alphabet/README.md) | — | platí | I44 | `scripts/archive/analysis/wheel_alphabet.py` |
| [wheel_device_solver](2026-10-06_wheel_device_solver/README.md) | — | nerozlouskl | I41 | `scripts/archive/wheel_device_solver.py` |
| [wheel_device_step2](2026-10-06_wheel_device_step2/README.md) | — | — | I40 | `scripts/archive/wheel_device_step2.py` |
| [wheel_device_trial](2026-10-06_wheel_device_trial/README.md) | — | — | I39 | `scripts/archive/wheel_device_trial.py` |
| [wheel_skeleton](2026-10-06_wheel_skeleton/README.md) | — | — | I35 | `scripts/archive/analysis/wheel_skeleton.py` |
| [word_bits](2026-10-06_word_bits/README.md) | — | six tenths | A49 | `scripts/archive/analysis/word_bits.py` |

## 2026-10-05

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [cut_classes](2026-10-05_cut_classes/README.md) | — | — | — | `scripts/archive/analysis/cut_classes.py` |
| [cut_endings](2026-10-05_cut_endings/README.md) | — | — | — | `scripts/archive/analysis/cut_endings.py` |
| [cut_grammar_tests](2026-10-05_cut_grammar_tests/README.md) | — | — | — | `scripts/archive/analysis/cut_grammar_tests.py` |
| [cut_parallels](2026-10-05_cut_parallels/README.md) | — | — | — | `scripts/archive/analysis/cut_parallels.py` |
| [cut_texts](2026-10-05_cut_texts/README.md) | — | — | — | `scripts/archive/cut_texts.py` |
| [drawing_restart](2026-10-05_drawing_restart/README.md) | — | — | — | `scripts/archive/analysis/drawing_restart.py` |
| [ending_swap](2026-10-05_ending_swap/README.md) | — | — | — | `scripts/archive/analysis/ending_swap.py` |
| [f57v_items](2026-10-05_f57v_items/README.md) | — | — | — | `scripts/archive/analysis/f57v_items.py` |
| [f57v_wheels](2026-10-05_f57v_wheels/README.md) | — | — | — | `scripts/archive/analysis/f57v_wheels.py` |
| [found_spaces](2026-10-05_found_spaces/README.md) | — | — | A47 | `scripts/archive/analysis/found_spaces.py` |
| [label_first_glyph](2026-10-05_label_first_glyph/README.md) | — | ne | — | `scripts/archive/analysis/label_first_glyph.py` |
| [label_key](2026-10-05_label_key/README.md) | — | neplatí | — | `scripts/archive/analysis/label_key.py` |
| [line_boxes](2026-10-05_line_boxes/README.md) | — | — | — | `scripts/archive/line_boxes.py` |
| [line_boxes_control](2026-10-05_line_boxes_control/README.md) | — | — | — | `scripts/archive/line_boxes.py` |
| [line_end_hand1](2026-10-05_line_end_hand1/README.md) | — | — | — | `scripts/archive/analysis/line_end_hand1.py` |
| [line_end_m](2026-10-05_line_end_m/README.md) | — | — | — | `scripts/archive/analysis/line_end_m.py` |
| [line_end_shift](2026-10-05_line_end_shift/README.md) | — | — | — | `scripts/archive/analysis/line_end_shift.py` |
| [line_end_y](2026-10-05_line_end_y/README.md) | — | — | — | `scripts/archive/analysis/line_end_y.py` |
| [line_unit](2026-10-05_line_unit/README.md) | — | — | — | `scripts/archive/analysis/line_unit.py` |
| [line_unit_end](2026-10-05_line_unit_end/README.md) | — | s výhradou | A28 | `scripts/archive/analysis/line_unit.py` |
| [machines_rerank](2026-10-05_machines_rerank/README.md) | — | — | — | `scripts/archive/analysis/machines_rerank.py` |
| [machines_selfsync](2026-10-05_machines_selfsync/README.md) | — | — | — | `scripts/archive/machines_selfsync.py` |
| [readers](2026-10-05_readers/README.md) | — | — | — | `scripts/archive/analysis/readers_1450.py` |
| [readers_f57v](2026-10-05_readers_f57v/README.md) | — | — | — | `scripts/archive/analysis/readers_f57v.py` |
| [seam_languages](2026-10-05_seam_languages/README.md) | — | — | — | `scripts/archive/analysis/seam_languages.py` |
| [words_once](2026-10-05_words_once/README.md) | — | correction after the review: the narrower sentence holds | — | `scripts/archive/analysis/words_once.py` |

## 2026-10-04

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [line_start](2026-10-04_line_start/README.md) | — | this is done in most lines | — | `scripts/archive/analysis/line_start.py` |
| [marks_order](2026-10-04_marks_order/README.md) | — | it is not a sequence | — | `scripts/archive/analysis/marks_order.py` |
| [marks_page](2026-10-04_marks_page/README.md) | — | — | — | `scripts/archive/analysis/marks_page.py` |
| [rare_words](2026-10-04_rare_words/README.md) | — | — | — | `scripts/archive/analysis/rare_words.py` |
| [recheck](2026-10-04_recheck/README.md) | — | — | — | `scripts/archive/analysis/recheck_exclusions.py` |
| [sanskrit_check](2026-10-04_sanskrit_check/README.md) | — | — | — | `scripts/archive/analysis/sanskrit_check.py` |
| [syllable_units](2026-10-04_syllable_units/README.md) | — | — | — | `scripts/archive/analysis/syllable_units.py` |
| [word_joints](2026-10-04_word_joints/README.md) | — | ne | — | `scripts/archive/analysis/word_joints.py` |

## 2026-10-03

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [cipher_marks](2026-10-03_cipher_marks/README.md) | — | padá | — | `scripts/archive/cipher_marks.py` |
| [class_seam](2026-10-03_class_seam/README.md) | — | slabé | — | `scripts/archive/analysis/class_seam.py` |
| [f57v_device](2026-10-03_f57v_device/README.md) | — | neplatí jako pomůcka na text | — | `scripts/archive/analysis/f57v_device.py` |
| [fixed_offset](2026-10-03_fixed_offset/README.md) | — | slabé | — | `scripts/archive/analysis/fixed_offset.py` |
| [glued_words](2026-10-03_glued_words/README.md) | — | — | A17 | `scripts/archive/analysis/glued_words.py` |
| [grille_test](2026-10-03_grille_test/README.md) | — | mřížka pevné velikosti v rukopisu není | — | `scripts/archive/analysis/grille_test.py` |
| [group_keys](2026-10-03_group_keys/README.md) | — | platí | H17 | `scripts/archive/analysis/group_keys.py` |
| [kralyk_tests](2026-10-03_kralyk_tests/README.md) | — | platí | — | `scripts/archive/analysis/kralyk_tests.py` |
| [line_groups](2026-10-03_line_groups/README.md) | — | platí | — | `scripts/archive/analysis/line_groups.py` |
| [line_key_relations](2026-10-03_line_key_relations/README.md) | — | platí | — | `scripts/archive/analysis/line_key_relations.py` |
| [line_letter](2026-10-03_line_letter/README.md) | — | platí | — | `scripts/archive/analysis/line_letter.py` |
| [long_discs](2026-10-03_long_discs/README.md) | — | platí | A16 | `scripts/archive/analysis/long_discs.py` |
| [machine_prism](2026-10-03_machine_prism/README.md) | — | falls | — | `scripts/archive/machine_prism.py` |
| [machines_appended](2026-10-03_machines_appended/README.md) | — | — | — | `scripts/archive/machines_appended.py` |
| [machines_edges](2026-10-03_machines_edges/README.md) | — | falls on the vocabulary; the skeleton of the chain fits | — | `scripts/archive/machines_edges.py` |
| [machines_grille](2026-10-03_machines_grille/README.md) | — | — | — | `scripts/archive/machines_grille.py` |
| [machines_labels](2026-10-03_machines_labels/README.md) | — | falls as a cipher; two hold up as a description | — | `scripts/archive/machines_labels.py` |
| [machines_words](2026-10-03_machines_words/README.md) | — | falls on word length | — | `scripts/archive/machines_words.py` |
| [naibbe_tests](2026-10-03_naibbe_tests/README.md) | — | — | — | `scripts/archive/analysis/naibbe_tests.py` |
| [null_readings](2026-10-03_null_readings/README.md) | — | platí | — | `scripts/archive/analysis/null_readings.py` |
| [owed_tests](2026-10-03_owed_tests/README.md) | — | platí | — | `scripts/archive/analysis/owed_tests.py` |
| [seam_depth](2026-10-03_seam_depth/README.md) | — | platí | — | `scripts/archive/analysis/seam_depth.py` |
| [seam_key](2026-10-03_seam_key/README.md) | — | platí | — | `scripts/archive/analysis/seam_key.py` |
| [topic_locality](2026-10-03_topic_locality/README.md) | — | slabé | P43 | `scripts/archive/analysis/topic_locality.py` |
| [vocabulary_of_discs](2026-10-03_vocabulary_of_discs/README.md) | — | — | — | `scripts/archive/analysis/vocabulary_of_discs.py` |
| [wheel_periods](2026-10-03_wheel_periods/README.md) | — | platí | — | `scripts/archive/analysis/wheel_periods.py` |
| [wheel_periods_curves](2026-10-03_wheel_periods_curves/README.md) | — | — | — | `scripts/archive/analysis/wheel_periods.py` |

## 2026-10-02

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [agent_grammar](2026-10-02_agent_grammar/README.md) | — | platí | — | `scripts/archive/agent_samples.py` |
| [cipher_family](2026-10-02_cipher_family/README.md) | — | padá / sedí ve čtyřech mírách, padá na slovníku | — | `scripts/archive/cipher_family.py` |
| [column_f49v](2026-10-02_column_f49v/README.md) | — | — | — | `scripts/archive/analysis/column_f49v.py` |
| [column_f66r](2026-10-02_column_f66r/README.md) | — | — | — | `scripts/archive/analysis/column_f66r.py` |
| [crib_read](2026-10-02_crib_read/README.md) | — | — | — | `scripts/archive/label_crib.py` |
| [disc_cipher](2026-10-02_disc_cipher/README.md) | — | padá | — | `scripts/archive/disc_cipher.py` |
| [glossary_f66r](2026-10-02_glossary_f66r/README.md) | — | slabé | I25 | `scripts/archive/analysis/glossary_f66r.py` |
| [label_crib](2026-10-02_label_crib/README.md) | — | platí | — | `scripts/archive/label_crib.py` |
| [lazne_obrazky](2026-10-02_lazne_obrazky/README.md) | — | popis, ne test | P33 | nezapsáno |
| [margin_key](2026-10-02_margin_key/README.md) | — | — | — | `scripts/archive/analysis/margin_key.py` |
| [nospace_read](2026-10-02_nospace_read/README.md) | — | — | — | `scripts/archive/read_samples_nospace.py` |
| [numerals_hunt](2026-10-02_numerals_hunt/README.md) | — | — | — | `scripts/archive/analysis/numerals_hunt.py` |
| [partial_read](2026-10-02_partial_read/README.md) | — | slabé | — | `scripts/archive/read_samples_partial.py` |
| [seam_script_sieve](2026-10-02_seam_script_sieve/README.md) | — | otevřené | — | `scripts/archive/analysis/seam_script_sieve.py` |
| [setting_marks](2026-10-02_setting_marks/README.md) | — | platí | E19 | `scripts/archive/analysis/setting_marks.py` |
| [slot_pieces](2026-10-02_slot_pieces/README.md) | — | platí | A14 | nezapsáno |
| [slot_rings](2026-10-02_slot_rings/README.md) | — | platí | A13 | `scripts/archive/analysis/slot_rings.py` |
| [substitution_read](2026-10-02_substitution_read/README.md) | — | platí | — | `scripts/archive/read_samples_strict.py` |
| [substitution_solver](2026-10-02_substitution_solver/README.md) | — | platí | — | `scripts/archive/substitution_solver.py` |
| [todo_anchors](2026-10-02_todo_anchors/README.md) | — | platí | P41 | `scripts/archive/analysis/todo_anchors.py` |
| [todo_debts](2026-10-02_todo_debts/README.md) | — | — | — | `scripts/archive/analysis/todo_debts.py` |
| [todo_mechanism](2026-10-02_todo_mechanism/README.md) | — | otevřené; čistý kotouč se nepotvrdil / neplatí | E21 | `scripts/archive/analysis/todo_mechanism.py` |
| [todo_scripts](2026-10-02_todo_scripts/README.md) | — | — | — | `scripts/archive/analysis/todo_scripts.py` |
| [turing](2026-10-02_turing/README.md) | — | platí | — | nezapsáno |
| [variant_script_sieve](2026-10-02_variant_script_sieve/README.md) | — | slabé | — | `scripts/archive/analysis/variant_script_sieve.py` |

## 2026-10-01

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [gallows_split](2026-10-01_gallows_split/README.md) | — | platí | I9 | `scripts/archive/analysis/gallows_split.py` |
| [homophone_scan](2026-10-01_homophone_scan/README.md) | — | platí | F12 | `scripts/archive/analysis/homophone_scan.py` |
| [order_asymmetry](2026-10-01_order_asymmetry/README.md) | — | platí | F14 | `scripts/archive/analysis/order_asymmetry.py` |
| [parts_hmm](2026-10-01_parts_hmm/README.md) | — | platí | — | `scripts/archive/parts_hmm.py` |
| [rare_stream](2026-10-01_rare_stream/README.md) | — | platí | F13 | `scripts/archive/analysis/rare_stream.py` |
| [sieve_scan](2026-10-01_sieve_scan/README.md) | — | platí | — | `scripts/archive/sieve_scan.py` |
| [space_info](2026-10-01_space_info/README.md) | — | platí | E11 | `scripts/archive/analysis/space_info.py` |

## 2026-09-30

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [bruteforce](2026-09-30_bruteforce/README.md) | — | platí | — | `scripts/archive/bruteforce.py` |
| [bruteforce2](2026-09-30_bruteforce2/README.md) | — | platí | — | nezapsáno |

## 2026-09-29

| run | family | verdict | FAKTA | script |
|---|---|---|---|---|
| [forward_results](2026-09-29_forward_results/README.md) | — | platí | — | `scripts/forward.py` |
| [period_results](2026-09-29_period_results/README.md) | — | — | — | nezapsáno |
